"""Regression tests for the production validator's shipped layout contract."""

from __future__ import annotations

import copy
import hashlib
import json
import os
import shutil
import sys
from pathlib import Path
from types import SimpleNamespace

import pytest

import validator

SYSTEM_PATH_ENTRIES = frozenset(("/usr/bin", "/bin"))
INTERPRETER_PATH = "/u/u4w7/.venv/bin/python"


class ReplayCloneError(RuntimeError):
    """Raised when a replay clone path cannot be safely relocated."""


def clone_absolute_path(raw: object, label: str) -> Path:
    """Validate one absolute normalized path string for clone relocation."""
    if isinstance(raw, Path):
        text = str(raw)
    elif isinstance(raw, str):
        text = raw
    else:
        raise ReplayCloneError(f"{label}: path must be a string, got {type(raw).__name__}")
    if not text or "\\" in text or "\x00" in text:
        raise ReplayCloneError(f"{label}: unsafe path {raw!r}")
    if not os.path.isabs(text) or os.path.normpath(text) != text:
        raise ReplayCloneError(f"{label}: path is not absolute normalized: {text!r}")
    if "." in text.split("/") or ".." in Path(text).parts:
        raise ReplayCloneError(f"{label}: path contains traversal segments: {text!r}")
    return Path(text)


def symlink_component_hits(root: Path, candidate: Path) -> bool:
    """Whether any component from root to candidate is a symbolic link."""
    try:
        relative = candidate.relative_to(root)
    except ValueError:
        return True
    current = root
    for part in relative.parts:
        current = current / part
        if current.is_symlink():
            return True
    return False


def contained_clone_file(tmp_root: Path, raw: object, expected_root: Path | None,
                         label: str) -> Path:
    """Require an existing regular non-symlink file inside tmp_root before mutation."""
    candidate = clone_absolute_path(raw, label)
    resolved_tmp = tmp_root.resolve()
    try:
        candidate.relative_to(resolved_tmp)
    except ValueError as exc:
        raise ReplayCloneError(f"{label}: path {candidate} escapes tmp root {resolved_tmp}") from exc
    if symlink_component_hits(resolved_tmp, candidate):
        raise ReplayCloneError(f"{label}: path {candidate} crosses a symlink component")
    try:
        resolved_candidate = candidate.resolve(strict=True)
    except OSError as exc:
        raise ReplayCloneError(f"{label}: path {candidate} cannot be resolved ({exc})") from exc
    try:
        resolved_candidate.relative_to(resolved_tmp)
    except ValueError as exc:
        raise ReplayCloneError(f"{label}: resolved path escapes tmp root: {candidate}") from exc
    if expected_root is not None:
        resolved_expected = expected_root.resolve()
        for value in (candidate, resolved_candidate):
            try:
                value.relative_to(resolved_expected)
            except ValueError as exc:
                raise ReplayCloneError(f"{label}: path {value} escapes expected clone root "
                                       f"{resolved_expected}") from exc
    if candidate.is_symlink() or not candidate.exists():
        raise ReplayCloneError(f"{label}: path is missing or a symlink: {candidate}")
    if not candidate.is_file():
        raise ReplayCloneError(f"{label}: path is not a regular file: {candidate}")
    return candidate


def contained_tmp_target(tmp_root: Path, raw: object, expected_root: Path | None,
                         label: str) -> Path:
    """Require a safe path target inside tmp_root before creating or writing it."""
    candidate = clone_absolute_path(raw, label)
    resolved_tmp = tmp_root.resolve()
    try:
        candidate.relative_to(resolved_tmp)
    except ValueError as exc:
        raise ReplayCloneError(f"{label}: path {candidate} escapes tmp root {resolved_tmp}") from exc
    if symlink_component_hits(resolved_tmp, candidate):
        raise ReplayCloneError(f"{label}: path {candidate} crosses a symlink component")
    if expected_root is not None:
        try:
            candidate.relative_to(expected_root.resolve())
        except ValueError as exc:
            raise ReplayCloneError(f"{label}: path {candidate} escapes expected clone root") from exc
    if candidate.is_symlink() or candidate.is_dir():
        raise ReplayCloneError(f"{label}: path is a symlink or directory: {candidate}")
    return candidate


def ensure_clone_tree_has_no_symlinks(root: Path, label: str) -> None:
    """Refuse a copied tree containing any symbolic link before reading or writing."""
    if root.is_symlink():
        raise ReplayCloneError(f"{label}: root is a symlink: {root}")
    for current, directories, files in os.walk(root, followlinks=False):
        for name in sorted(directories + files):
            path = Path(current) / name
            if path.is_symlink():
                raise ReplayCloneError(f"{label}: copied tree contains symlink {path}")


def map_clone_path(raw: object, old_root: Path, new_root: Path, label: str) -> str:
    """Map one path component-wise from old bundle root to new bundle root."""
    source = clone_absolute_path(raw, label)
    if source == old_root:
        return str(new_root)
    try:
        relative = source.relative_to(old_root)
    except ValueError as exc:
        raise ReplayCloneError(f"{label}: path {source} is outside old bundle {old_root}") from exc
    return str(new_root / relative)


def rewrite_argv(command: dict, old_root: Path, new_root: Path, index: int) -> tuple[list[str], list[str]]:
    """Rewrite argv absolute arguments and verify template_argv expands to the result."""
    argv, template = command.get("argv"), command.get("template_argv")
    if not isinstance(argv, list) or not argv or any(not isinstance(item, str) for item in argv):
        raise ReplayCloneError(f"commands[{index}].argv must be a nonempty string array")
    interpreter = clone_absolute_path(argv[0], f"commands[{index}].argv[0]")
    if not interpreter.is_file() or not os.access(interpreter, os.X_OK):
        raise ReplayCloneError(f"commands[{index}].argv[0] is not an executable file: {argv[0]}")
    rewritten = []
    for position, item in enumerate(argv[1:], start=1):
        if item.startswith("-"):
            rewritten.append(item)
        elif item.startswith("/"):
            rewritten.append(map_clone_path(item, old_root, new_root,
                                            f"commands[{index}].argv[{position}]"))
        else:
            raise ReplayCloneError(f"commands[{index}].argv[{position}] is not absolute: {item!r}")
    result = [argv[0]] + rewritten
    if (not isinstance(template, list) or len(template) != len(result)
            or any(not isinstance(item, str) for item in template)):
        raise ReplayCloneError(f"commands[{index}].template_argv must match argv")
    for position, (template_item, actual) in enumerate(zip(template, result)):
        expanded = template_item.replace("{bundle}", str(new_root))
        if "{" in expanded or "}" in expanded or expanded != actual:
            raise ReplayCloneError(f"commands[{index}].template_argv[{position}] does not expand "
                                   f"to argv[{position}]")
    return result, list(template)


def rewrite_environment(environment: object, old_root: Path, new_root: Path,
                        index: int) -> dict:
    """Rewrite only PATH/PYTHONPATH entries; preserve every nonpath setting."""
    if not isinstance(environment, dict) or any(
            not isinstance(key, str) or not isinstance(value, str)
            for key, value in environment.items()):
        raise ReplayCloneError(f"commands[{index}].environment must be a string mapping")
    result = {}
    for key, value in environment.items():
        if key not in ("PATH", "PYTHONPATH"):
            result[key] = value
            continue
        entries = value.split(":")
        if any(not entry for entry in entries):
            raise ReplayCloneError(f"commands[{index}].environment.{key} has empty entries")
        mapped = []
        for position, entry in enumerate(entries):
            if key == "PATH" and entry in SYSTEM_PATH_ENTRIES:
                mapped.append(entry)
            else:
                mapped.append(map_clone_path(entry, old_root, new_root,
                                             f"commands[{index}].environment.{key}[{position}]"))
        result[key] = ":".join(mapped)
    return result


def rewrite_outputs(outputs: object, old_root: Path, new_root: Path, index: int) -> list[dict]:
    """Rewrite each output path while preserving payload and other fields."""
    if not isinstance(outputs, list):
        raise ReplayCloneError(f"commands[{index}].outputs must be an array")
    result = []
    for position, output in enumerate(outputs):
        if not isinstance(output, dict):
            raise ReplayCloneError(f"commands[{index}].outputs[{position}] must be an object")
        rewritten = copy.deepcopy(output)
        rewritten["path"] = map_clone_path(
            output.get("path"), old_root, new_root,
            f"commands[{index}].outputs[{position}].path")
        result.append(rewritten)
    return result


def rewrite_replay_paths(data: dict, old_bundle_root: Path, new_bundle_root: Path) -> dict:
    """Rewrite one replay record from old bundle root to new root component-wise."""
    if not isinstance(data, dict):
        raise ReplayCloneError("replay document must be a JSON object")
    old_root = clone_absolute_path(old_bundle_root, "old_bundle_root")
    new_root = clone_absolute_path(new_bundle_root, "new_bundle_root")
    if old_root == new_root:
        raise ReplayCloneError("old and new bundle roots are identical")
    isolated = data.get("isolated_root")
    if isolated != str(old_root):
        raise ReplayCloneError(f"isolated_root must equal old bundle root {old_root}: {isolated!r}")
    commands = data.get("commands")
    if not isinstance(commands, list):
        raise ReplayCloneError("replay commands must be an array")
    rewritten = copy.deepcopy(data)
    rewritten["isolated_root"] = str(new_root)
    new_commands = []
    for index, command in enumerate(commands):
        if not isinstance(command, dict):
            raise ReplayCloneError(f"commands[{index}] must be an object")
        argv, template = rewrite_argv(command, old_root, new_root, index)
        updated = copy.deepcopy(command)
        updated["argv"] = argv
        updated["template_argv"] = template
        updated["cwd"] = map_clone_path(command.get("cwd"), old_root, new_root,
                                       f"commands[{index}].cwd")
        updated["environment"] = rewrite_environment(command.get("environment"), old_root,
                                                     new_root, index)
        updated["outputs"] = rewrite_outputs(command.get("outputs"), old_root, new_root, index)
        new_commands.append(updated)
    rewritten["commands"] = new_commands
    return rewritten


def assert_clone_runtime_contained(tmp_path: Path, data: dict, new_root: Path) -> None:
    """Verify every rewritten runtime path stays under the new clone bundle."""
    resolved_tmp = tmp_path.resolve()
    if data.get("isolated_root") != str(new_root):
        raise ReplayCloneError("rewritten isolated_root is not the new clone bundle root")
    def require_under(raw: object, label: str) -> None:
        path = clone_absolute_path(raw, label)
        try:
            path.relative_to(new_root)
        except ValueError as exc:
            raise ReplayCloneError(f"{label}: {path} escapes clone bundle {new_root}") from exc
        try:
            path.resolve().relative_to(resolved_tmp)
        except ValueError as exc:
            raise ReplayCloneError(f"{label}: resolved {path} escapes tmp root") from exc
    for index, command in enumerate(data.get("commands", [])):
        for position, item in enumerate(command.get("argv", [])[1:], start=1):
            if item.startswith("/"):
                require_under(item, f"commands[{index}].argv[{position}]")
        require_under(command.get("cwd"), f"commands[{index}].cwd")
        for key in ("PATH", "PYTHONPATH"):
            for position, entry in enumerate(command.get("environment", {}).get(key, "").split(":")):
                if key == "PATH" and entry in SYSTEM_PATH_ENTRIES:
                    continue
                require_under(entry, f"commands[{index}].environment.{key}[{position}]")
        for position, output in enumerate(command.get("outputs", [])):
            require_under(output.get("path"), f"commands[{index}].outputs[{position}].path")


def minimal_fake_replay_data(raw_bundle: Path) -> dict:
    """Build a small fake replay record pointing at one external raw bundle."""
    return {
        "isolated_root": str(raw_bundle),
        "commands": [{
            "id": "fake-command",
            "argv": [INTERPRETER_PATH, str(raw_bundle / "cell" / "script.py")],
            "template_argv": [INTERPRETER_PATH, "{bundle}/cell/script.py"],
            "cwd": str(raw_bundle),
            "environment": {
                "LC_ALL": "C", "LANG": "C", "TZ": "UTC",
                "PYTHONDONTWRITEBYTECODE": "1", "PYTHONNOUSERSITE": "1",
                "PATH": str(raw_bundle / "bin") + ":/usr/bin:/bin",
                "PYTHONPATH": str(raw_bundle / "cell"),
            },
            "outputs": [{"path": str(raw_bundle / "out.json"), "payload": {"keep": True}}],
            "stdout": "preserve stdout",
            "stderr": "preserve stderr",
            "exit_code": 0,
        }],
        "bundle_digest": "a" * 64,
        "nonpath_marker": {"keep": "unchanged"},
    }


def write_fake_replay_case(case_root: Path, data: dict, tmp_root: Path) -> Path:
    """Write a fake replay case and bundle directory only under the test tmp root."""
    source_case = case_root / "replay" / "valid"
    source_bundle = source_case / "bundle"
    source_bundle.mkdir(parents=True, exist_ok=True)
    sentinel = contained_tmp_target(tmp_root, source_bundle / "sentinel.txt", source_case,
                                    "fake source sentinel")
    sentinel.write_text("fake source bundle", encoding="utf-8")
    document = contained_tmp_target(tmp_root, source_case / "replay.json", source_case,
                                    "fake replay document")
    document.write_text(json.dumps(data, indent=2), encoding="utf-8")
    return document


def file_signature(path: Path) -> tuple[int, int, str]:
    """Capture size, mtime_ns and sha256 of one live source file."""
    stat = path.stat()
    return stat.st_size, stat.st_mtime_ns, hashlib.sha256(path.read_bytes()).hexdigest()

CELL_ROOT = Path(__file__).resolve().parents[1]
MAP_ROOT = CELL_ROOT.parent / "mapeamento" / "v2"
MAP_CHECKS = MAP_ROOT / "checks"
EVALUATION_FILES = (
    "answer-key.json",
    "scenario-1.fixtures.json",
    "scenario-2.fixtures.json",
    "manual-inspection-template.json",
    "manual-inspection.schema.json",
    "objective-summary.schema.json",
    "evaluate.py",
    "pilot_gate.py",
    "run_arm.py",
    "pilot/objective-summary.json",
    "pilot/verdict.json",
    "pilot/log-manifest.json",
    "baseline/digest-corpus-a2.json",
)


def bare_checker(
    folder: Path,
    artifacts: dict[str, validator.Artifact] | None = None,
    exempt: list[str] | None = None,
) -> validator.Checker:
    """Build the minimal checker state for isolated document and limit behavior."""
    checker = object.__new__(validator.Checker)
    checker.folder = folder
    checker.external_roots = None
    checker.layout = {"version-label": "v2"}
    checker.canon = SimpleNamespace(exempt_documents=list(exempt or []))
    checker.artifacts = artifacts or {}
    checker.artifacts_file = "03-artifacts.json"
    checker.roles = set()
    checker.roles_dir = "04-roles"
    checker.gates_file = "06-gates.md"
    checker.gate_table = [["Gate", "Artifact", "Magnitude", "Limit", "Justification"]]
    checker.gate_rows = {}
    checker.size_ranges = {}
    checker.measurements = []
    checker.notes = []
    checker.current_artifact = ""
    return checker


def machine_checker(cell_root: Path, mapping_root: Path,
                    artifacts: dict[str, validator.Artifact] | None = None) -> validator.Checker:
    """Build a checker whose declared roots are the isolated temp mapping tree."""
    checker = bare_checker(cell_root, artifacts or {}, [])
    checker.external_roots = {
        "mapping": mapping_root,
        "evaluation": mapping_root / "evaluation",
    }
    return checker


def pilot_artifacts(gates: list[str] | None = None) -> dict[str, validator.Artifact]:
    """Return a minimal artifact map carrying the pilot-runs assignment."""
    return {"pilot-runs": validator.Artifact("pilot-runs", [], "evidence-verifier", [],
                                              gates=gates if gates is not None
                                              else ["p-references"])}


def pilot_machine_checker(cell_root: Path, mapping_root: Path,
                          gates: list[str] | None = None,
                          artifacts: dict[str, validator.Artifact] | None = None) -> validator.Checker:
    """Build a checker whose pilot-runs artifact carries p-references."""
    selected = artifacts if artifacts is not None else pilot_artifacts(gates)
    return machine_checker(cell_root, mapping_root, selected)


def pilot_document_rows(checker: validator.Checker) -> list[validator.Measurement]:
    """All p-references rows for pilot documents, excluding the manifest row."""
    return [row for row in checker.measurements
            if row.gate == "p-references"
            and row.document != "../mapeamento/v2/evaluation/pilot/log-manifest.json"]


def pilot_aggregate_row(checker: validator.Checker) -> validator.Measurement:
    """Return the one aggregate p-references measurement of the pilot manifest."""
    rows = [row for row in checker.measurements
            if row.gate == "p-references"
            and row.document == "../mapeamento/v2/evaluation/pilot/log-manifest.json"]
    assert len(rows) == 1, rows
    return rows[0]


def clone_evaluation_tree(tmp_path: Path) -> tuple[Path, Path]:
    """Copy the small evaluation files referenced by the eight machine docs."""
    cell = tmp_path / "cell"
    mapping = tmp_path / "mapeamento" / "v2"
    evaluation = mapping / "evaluation"
    cell.mkdir(parents=True)
    for relative in EVALUATION_FILES:
        if relative == "pilot/log-manifest.json":
            continue
        source = MAP_ROOT / "evaluation" / relative
        target = evaluation / relative
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(source, target)
    return cell, mapping


def clone_pilot_tree(tmp_path: Path) -> tuple[Path, Path]:
    """Copy the pilot manifest and the 40 run/observation files plus 140 logs."""
    cell, mapping = clone_evaluation_tree(tmp_path)
    evaluation = mapping / "evaluation"
    for relative in ("pilot/log-manifest.json",):
        shutil.copy2(MAP_ROOT / "evaluation" / relative, evaluation / relative)
    source_runs = MAP_ROOT / "evaluation" / "pilot" / "runs"
    target_runs = evaluation / "pilot" / "runs"
    for run_dir in sorted(source_runs.iterdir()):
        if not run_dir.is_dir():
            continue
        destination = target_runs / run_dir.name
        destination.mkdir(parents=True, exist_ok=True)
        for name in ("run.json", "observations.json"):
            shutil.copy2(run_dir / name, destination / name)
        for log in sorted(run_dir.glob("observations/*/observation.log")):
            target = destination / log.relative_to(run_dir)
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(log, target)
    return cell, mapping


def structured_reference_notes(checker: validator.Checker, doc: str, text: str) -> list[str]:
    """Return the p-references hits recorded for one isolated document call."""
    checker.notes.clear()
    checker.check_references(doc, text)
    return [note.text for note in checker.notes if note.text.startswith("p-references:")]


def structured_reference_row(checker: validator.Checker, doc: str) -> validator.Measurement:
    """Return the latest measurement row of one structured p-references call."""
    rows = [m for m in checker.measurements
            if m.document == doc and m.gate == "p-references"]
    assert rows, doc
    return rows[-1]


def validated_clone_bundle_root(tmp_path: Path, mapping: Path, case: str) -> Path:
    """Require the cloned replay bundle root to be a real directory under tmp_path."""
    new_root = mapping / "replay" / case / "bundle"
    if not new_root.is_dir() or new_root.is_symlink():
        raise ReplayCloneError(f"cloned bundle root is missing or a symlink: {new_root}")
    resolved_tmp = tmp_path.resolve()
    try:
        new_root.resolve(strict=True).relative_to(resolved_tmp)
    except (OSError, ValueError) as exc:
        raise ReplayCloneError(f"cloned bundle root escapes tmp root: {new_root}") from exc
    if symlink_component_hits(resolved_tmp, new_root):
        raise ReplayCloneError(f"cloned bundle root crosses a symlink: {new_root}")
    return new_root


def clone_replay_case(tmp_path: Path, case: str) -> tuple[Path, Path, Path]:
    """Copy one replay case and rewrite its recorded absolute root to the clone."""
    cell = tmp_path / "cell"
    mapping = tmp_path / "mapeamento" / "v2"
    cell.mkdir(parents=True)
    source = MAP_ROOT / "replay" / case
    target = mapping / "replay" / case
    if not source.is_dir() or source.is_symlink():
        raise ReplayCloneError(f"source replay case is missing or a symlink: {source}")
    source_document = source / "replay.json"
    if not source_document.is_file() or source_document.is_symlink():
        raise ReplayCloneError(f"source replay.json is missing or a symlink: {source_document}")
    if not (source / "bundle").is_dir() or (source / "bundle").is_symlink():
        raise ReplayCloneError(f"source replay bundle root is missing or a symlink: {source / 'bundle'}")
    shutil.copytree(source, target, symlinks=True)
    ensure_clone_tree_has_no_symlinks(target, "cloned replay case")
    document = contained_clone_file(tmp_path, target / "replay.json", target,
                                    "cloned replay.json before read")
    data = json.loads(document.read_text(encoding="utf-8"))
    if not isinstance(data, dict):
        raise ReplayCloneError("cloned replay.json must contain a JSON object")
    old_root = clone_absolute_path(data.get("isolated_root"), "cloned isolated_root")
    if (old_root.name != "bundle" or old_root.parent.name != case
            or old_root.parent.parent.name != "replay"):
        raise ReplayCloneError(f"cloned isolated_root is not a replay {case}/bundle root: {old_root}")
    new_root = validated_clone_bundle_root(tmp_path, mapping, case)
    rewritten = rewrite_replay_paths(data, old_root, new_root)
    assert_clone_runtime_contained(tmp_path, rewritten, new_root)
    document = contained_clone_file(tmp_path, document, target,
                                    "cloned replay.json before write")
    document.write_text(json.dumps(rewritten, indent=2), encoding="utf-8")
    return cell, mapping, document


def write_documents(folder: Path, paths: list[str]) -> None:
    """Create markdown documents under an isolated temporary cell."""
    for relative in paths:
        target = folder / relative
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text("# document\n", encoding="utf-8")


def test_shipped_layout_artifact_keys_merge() -> None:
    """Evaluation and replay roots in the shipped layout are recognized, not dropped."""
    layout = json.loads((CELL_ROOT / "layout.json").read_text(encoding="utf-8"))

    merged = validator.merge_layout(validator.DEFAULT_LAYOUT, layout)

    assert set(layout["artifacts"]) <= set(merged["artifacts"])
    assert merged["version-label"] == "v2"


def test_exempt_prefix_is_exact_recursive_and_boundary_safe(tmp_path: Path) -> None:
    """The fixture prefix recurses only into valid/ and never matches siblings."""
    folder = tmp_path / "cell"
    write_documents(folder, [
        "08-validator/report.md",
        "08-validator/new-undeclared.md",
        "08-validator/domain-fixtures/valid/cell/00-brief.md",
        "08-validator/domain-fixtures/valid/cell/04-roles/role.md",
        "08-validator/domain-fixtures/valid/mapping/inventario/README.md",
        "08-validator/domain-fixtures/other/escape.md",
        "08-validator/domain-fixtures/valid-suffix/escape.md",
    ])
    checker = bare_checker(folder, exempt=[
        "08-validator/report.md",
        "08-validator/domain-fixtures/valid/",
    ])

    undeclared = checker.undeclared_documents({})

    assert undeclared == [
        "08-validator/domain-fixtures/other/escape.md",
        "08-validator/domain-fixtures/valid-suffix/escape.md",
        "08-validator/new-undeclared.md",
    ]


def test_duplicate_declared_owner_is_still_a_declared_finding(tmp_path: Path) -> None:
    """A shared document remains an error under the real declared-document check."""
    folder = tmp_path / "cell"
    write_documents(folder, ["left.md", "right.md", "shared.md"])
    artifacts = {
        "left": validator.Artifact("left", ["left.md", "shared.md"], "owner", []),
        "right": validator.Artifact("right", ["right.md", "shared.md"], "owner", []),
    }
    checker = bare_checker(folder, artifacts, [])

    checker.check_declared_documents()

    assert len(checker.measurements) == 1
    assert checker.measurements[0].passed is False
    assert any("`shared.md` belongs to 2 artifacts (left, right)" in note.text
               for note in checker.notes)


def test_artifact_without_paths_remains_pending(tmp_path: Path) -> None:
    """Missing paths are visible as pending, not silently accepted as zero files."""
    checker = bare_checker(
        tmp_path / "cell",
        {"empty": validator.Artifact("empty", [], "owner", [])},
        [],
    )

    checker.check_declared_artifacts()

    assert len(checker.measurements) == 1
    assert checker.measurements[0].passed is None
    assert checker.measurements[0].magnitude == "declared without paths; no files to measure"
    assert checker.notes == []


def test_production_rubric_review_keeps_only_rubric_document() -> None:
    """RC3 removes only the two shared paths and preserves their true owners."""
    records = json.loads((CELL_ROOT / "03-artifacts.json").read_text(encoding="utf-8"))
    by_name = {row["name"]: row for row in records}

    assert by_name["production-rubric-review"]["paths"] == ["07-rubric.md"]
    assert "../mapeamento/{version}/revisao/independente.md" in by_name["independent-review"]["paths"]
    assert "open-notes.json" in by_name["open-notes"]["paths"]


def test_production_gate_rows_match_assigned_artifacts() -> None:
    """RC2 gate rows name exactly the artifact-table assignments without extras."""
    layout = json.loads((CELL_ROOT / "layout.json").read_text(encoding="utf-8"))
    merged = validator.merge_layout(validator.DEFAULT_LAYOUT, layout)
    _canon, artifacts = validator.load_control_documents(CELL_ROOT, merged)
    tables = validator.gate_tables((CELL_ROOT / "06-gates.md").read_text(encoding="utf-8"))
    table = validator.merged_gate_table(tables, "06-gates.md")

    assert validator.gate_map_hits(artifacts, table) == []


def test_production_limit_cells_match_applied_domain_limits() -> None:
    """RC2 domain limit cells state the numbers the applied results really enforce."""
    tables = validator.gate_tables((CELL_ROOT / "06-gates.md").read_text(encoding="utf-8"))
    table = validator.merged_gate_table(tables, "06-gates.md")
    i_limit = validator.column(table, "Limit")
    rows = {validator.clean_cell(row[0]): row for row in table[1:]}
    sources = {
        "d-citation-resolution": "citation-resolution.json",
        "d-coverage": "coverage.json",
        "d-dependency-evidence": "dependency-evidence.json",
    }
    for gate, filename in sources.items():
        result = json.loads((MAP_CHECKS / filename).read_text(encoding="utf-8"))
        applied = set(validator.NUMBER.findall(result["limit"]))
        cell = validator.cell_at(rows[gate], i_limit, "the gate table")
        assert set(validator.NUMBER.findall(cell)) == applied
        assert len(validator.clean_cell(cell).split()) >= 6


def test_production_canon_exempts_exact_valid_fixture_prefix() -> None:
    """RC7 declares only the valid fixture subtree and keeps raw docs explicit."""
    canon = json.loads((CELL_ROOT / "02-canon.json").read_text(encoding="utf-8"))
    exempt = canon["documents outside the artifact list"]

    assert "08-validator/domain-fixtures/valid/" in exempt
    assert "08-validator/*.md" not in exempt
    assert "08-validator/**" not in exempt
    assert "08-validator/report.md" in exempt
    assert "08-validator/sensitivity.md" in exempt


def test_limit_cell_mismatch_is_caught_by_references(tmp_path: Path) -> None:
    """A numeric cell divergent from the applied domain limit still fails."""
    row = ["`d-citation-resolution`", "`example`", "citations",
           "100 % resolved; 0 unreferenced structural claims",
           "[brief] valid justification with enough words"]
    checker = bare_checker(tmp_path / "cell", artifacts={}, exempt=[])
    checker.gates_file = "06-gates.md"
    checker.gate_table = [["Gate", "Artifact", "Magnitude", "Limit", "Justification"], row]
    checker.gate_rows = {"d-citation-resolution": row}
    checker.measurements = [validator.Measurement(
        "checks/citation-resolution.json", "d-citation-resolution", "183",
        "unresolved_citations lte 0 citation; failed_claims lte 0 claim", True)]

    checker.check_limit_column()

    assert len(checker.notes) == 1
    assert "p-references: the Limit cell of `d-citation-resolution` states 0, 100; " \
           "the validator applies 0" in checker.notes[0].text


def test_unjustified_limit_perturbation_is_caught_by_limit_gate() -> None:
    """The generic unjustified-limit mutant still fails p-limit."""
    gates = (CELL_ROOT / "06-gates.md").read_text(encoding="utf-8")
    perturbations = json.loads(
        (CELL_ROOT / "08-validator" / "perturbations.json").read_text(encoding="utf-8"))
    mutant = next(row for row in perturbations if row["name"] == "unjustified-limit inserted")
    assert mutant["old"] in gates
    mutated = gates.replace(mutant["old"], mutant["new"], 1)

    hits = validator.limit_hits(mutated, ["[method]", "[brief]", "[hypothesis]"], 6)

    assert any("justification without an origin label" in hit for hit in hits)
    assert any("justification with fewer than 6 words" in hit for hit in hits)


MACHINE_DOCUMENTS = (
    "../mapeamento/v2/audit-preflight.json",
    "../mapeamento/v2/replay/valid/replay.json",
    "../mapeamento/v2/replay/removed-input/replay.json",
    "../mapeamento/v2/evaluation/answer-key.json",
    "../mapeamento/v2/evaluation/evaluate.py",
    "../mapeamento/v2/evaluation/objective-summary.schema.json",
    "../mapeamento/v2/evaluation/pilot/objective-summary.json",
    "../mapeamento/v2/evaluation/pilot_gate.py",
)


def production_document_text(doc: str) -> str:
    """Read one production machine document through the cell-relative doc name."""
    return (CELL_ROOT / doc).read_text(encoding="utf-8")


def test_eight_machine_artifacts_pass_structured_references() -> None:
    """The eight JSON/Python p-references documents pass real structured checks."""
    checker = machine_checker(CELL_ROOT, MAP_ROOT)
    for doc in MACHINE_DOCUMENTS:
        checker.measurements.clear()
        notes = structured_reference_notes(checker, doc, production_document_text(doc))
        assert notes == [], (doc, notes)
        assert structured_reference_row(checker, doc).passed is True


def test_audit_preflight_rejects_inconsistent_inventory_counts(tmp_path: Path) -> None:
    """Changing a recorded pre-copy total without changing its parts fails."""
    cell, mapping = clone_evaluation_tree(tmp_path)
    shutil.copy2(MAP_ROOT / "audit-preflight.json", mapping / "audit-preflight.json")
    path = contained_clone_file(tmp_path, mapping / "audit-preflight.json", mapping,
                                "cloned audit-preflight.json")
    data = json.loads(path.read_text(encoding="utf-8"))
    data["pre_copy"]["by_kind"]["instrument"]["total_bytes"] += 1
    path.write_text(json.dumps(data), encoding="utf-8")
    checker = machine_checker(cell, mapping)

    notes = structured_reference_notes(checker, "../mapeamento/v2/audit-preflight.json",
                                       path.read_text(encoding="utf-8"))

    assert any("audit-preflight pre_copy.by_kind: total_bytes" in note
               and "differs from" in note for note in notes), notes
    assert structured_reference_row(checker, "../mapeamento/v2/audit-preflight.json").passed is False


def test_replay_valid_rejects_missing_or_altered_bundle_evidence(tmp_path: Path) -> None:
    """A valid replay clone passes; removing its output or changing bytes fails."""
    cell, mapping, document = clone_replay_case(tmp_path, "valid")
    checker = machine_checker(cell, mapping)
    doc = "../mapeamento/v2/replay/valid/replay.json"
    text = document.read_text(encoding="utf-8")
    assert structured_reference_notes(checker, doc, text) == []
    data = json.loads(text)
    output = contained_clone_file(tmp_path, data["commands"][0]["outputs"][0]["path"],
                                  Path(data["isolated_root"]), "cloned replay output")
    output.unlink()
    notes = structured_reference_notes(checker, doc, text)
    assert any("replay command 0 output 0" in note and "is missing" in note
               for note in notes), notes


def test_replay_valid_rejects_altered_bundle_payload_hash(tmp_path: Path) -> None:
    """Changing one declared bundle file breaks the asserted bundle digest."""
    cell, mapping, document = clone_replay_case(tmp_path, "valid")
    checker = machine_checker(cell, mapping)
    doc = "../mapeamento/v2/replay/valid/replay.json"
    data = json.loads(document.read_text(encoding="utf-8"))
    bundle = Path(data["isolated_root"])
    manifest = json.loads((bundle / "audit-manifest.json").read_text(encoding="utf-8"))
    row = next(item for item in manifest["files"] if item["kind"] == "map-input")
    target = contained_clone_file(tmp_path, bundle / row["bundle_path"], bundle,
                                  "cloned replay bundle payload")
    target.write_text(target.read_text(encoding="utf-8") + " ", encoding="utf-8")
    notes = structured_reference_notes(checker, doc, document.read_text(encoding="utf-8"))
    assert any("replay bundle payload" in note and "content digest differs" in note
               for note in notes), notes


def test_replay_removed_input_keeps_error_evidence_required(tmp_path: Path) -> None:
    """The error replay clone passes only while its missing-input evidence is true."""
    cell, mapping, document = clone_replay_case(tmp_path, "removed-input")
    checker = machine_checker(cell, mapping)
    doc = "../mapeamento/v2/replay/removed-input/replay.json"
    text = document.read_text(encoding="utf-8")
    assert structured_reference_notes(checker, doc, text) == []
    data = json.loads(text)
    data["error"]["message"] = "missing regular bundle file: no-such-declared.bin"
    notes = structured_reference_notes(checker, doc, json.dumps(data))
    assert any("named missing file no-such-declared.bin is not declared in the audit manifest"
               in note for note in notes), notes
    assert structured_reference_row(checker, doc).passed is False
    data["status"] = "pass"
    notes = structured_reference_notes(checker, doc, json.dumps(data))
    assert any("status must be 'error' for this case" in note for note in notes), notes
    assert structured_reference_row(checker, doc).passed is False


def test_corrupt_replay_json_raises_typed_input_error(tmp_path: Path) -> None:
    """Broken JSON is a typed input error, never an empty pass or generic crash."""
    cell, mapping, _document = clone_replay_case(tmp_path, "valid")
    checker = machine_checker(cell, mapping)
    with pytest.raises(validator.InputError):
        checker.check_references("../mapeamento/v2/replay/valid/replay.json", "{")


def test_relocated_replay_clone_rewrites_all_runtime_paths_under_tmp(tmp_path: Path) -> None:
    """Cloning a relocated replay source moves every runtime path into tmp_path."""
    source_case = MAP_ROOT / "replay" / "valid"
    watched = [source_case / "replay.json", source_case / "bundle" / "audit-manifest.json",
               source_case / "bundle" / "aux" / "mapper-tupi-evidence.json",
               source_case / "bundle" / "replay-outputs" / "mapping-summary.json"]
    before = {path: file_signature(path) for path in watched}
    cell, mapping, document = clone_replay_case(tmp_path, "valid")
    data = json.loads(document.read_text(encoding="utf-8"))
    new_root = (mapping / "replay" / "valid" / "bundle").resolve()
    assert Path(data["isolated_root"]) == new_root
    assert Path(data["isolated_root"]).resolve() == new_root
    assert new_root.is_relative_to(tmp_path.resolve())
    assert data["commands"][0]["argv"][0] == INTERPRETER_PATH
    for command in data["commands"]:
        for item in command["argv"][1:]:
            if item.startswith("/"):
                assert Path(item).resolve().is_relative_to(new_root)
        assert Path(command["cwd"]).resolve().is_relative_to(new_root)
        for key in ("PATH", "PYTHONPATH"):
            entries = command["environment"][key].split(":")
            for entry in entries:
                if key == "PATH" and entry in SYSTEM_PATH_ENTRIES:
                    continue
                assert Path(entry).resolve().is_relative_to(new_root)
        for output in command["outputs"]:
            assert Path(output["path"]).resolve().is_relative_to(new_root)
    ensure_clone_tree_has_no_symlinks(mapping / "replay" / "valid", "cloned valid replay")
    for path, signature in before.items():
        assert file_signature(path) == signature, path
    assert cell.is_dir() and mapping.is_dir() and document.is_file()


def test_clone_preserves_nonpath_replay_fields_and_system_paths(tmp_path: Path) -> None:
    """Nonpath environment/messages/payload and system interpreter paths stay identical."""
    source_data = json.loads((MAP_ROOT / "replay" / "valid" / "replay.json").read_text(
        encoding="utf-8"))
    _cell, _mapping, document = clone_replay_case(tmp_path, "valid")
    cloned = json.loads(document.read_text(encoding="utf-8"))
    for field in ("contract_version", "status", "exit_code", "coverage", "bundle_digest",
                  "external_fallback_detected"):
        assert cloned[field] == source_data[field], field
    for old_command, new_command in zip(source_data["commands"], cloned["commands"]):
        assert new_command["template_argv"] == old_command["template_argv"]
        for field in ("id", "exit_code", "stdout", "stderr", "stdout_sha256", "stderr_sha256"):
            assert new_command[field] == old_command[field], field
        for key in ("LC_ALL", "LANG", "TZ", "PYTHONDONTWRITEBYTECODE", "PYTHONNOUSERSITE"):
            assert new_command["environment"][key] == old_command["environment"][key]
        assert new_command["argv"][0] == INTERPRETER_PATH
        assert new_command["environment"]["PATH"].endswith(":/usr/bin:/bin")
        for old_output, new_output in zip(old_command["outputs"], new_command["outputs"]):
            assert new_output["payload"] == old_output["payload"]
            assert new_output["sha256"] == old_output["sha256"]
            assert new_output["bytes"] == old_output["bytes"]


def test_fake_raw_replay_bundle_is_untouched_by_clone(tmp_path: Path,
                                                      monkeypatch: pytest.MonkeyPatch) -> None:
    """A fake raw bundle remains byte-and-mtime identical when cloned elsewhere."""
    fake_map = tmp_path / "fake_map" / "mapeamento" / "v2"
    raw_bundle = tmp_path / "fake_raw" / "replay" / "valid" / "bundle"
    raw_bundle.mkdir(parents=True)
    raw_sentinel = raw_bundle / "sentinel.txt"
    raw_sentinel.write_text("raw untouched", encoding="utf-8")
    raw_signature = file_signature(raw_sentinel)
    raw_directory_mtime = raw_bundle.stat().st_mtime_ns
    data = minimal_fake_replay_data(raw_bundle)
    source_document = write_fake_replay_case(fake_map, data, tmp_path)
    source_signature = file_signature(source_document)
    monkeypatch.setattr(sys.modules[__name__], "MAP_ROOT", fake_map)
    clone_tmp = tmp_path / "clone_zone"
    _cell, mapping, document = clone_replay_case(clone_tmp, "valid")
    rewritten = json.loads(document.read_text(encoding="utf-8"))
    new_root = (mapping / "replay" / "valid" / "bundle").resolve()
    assert Path(rewritten["isolated_root"]) == new_root
    assert rewritten["nonpath_marker"] == {"keep": "unchanged"}
    assert rewritten["commands"][0]["stdout"] == "preserve stdout"
    assert rewritten["commands"][0]["outputs"][0]["payload"] == {"keep": True}
    assert file_signature(raw_sentinel) == raw_signature
    assert raw_bundle.stat().st_mtime_ns == raw_directory_mtime
    assert file_signature(source_document) == source_signature


def test_clone_rejects_unmapped_paths_before_document_write(
        tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """Bad cwd, type, prefix sibling, PYTHONPATH or output path raise before write."""
    mutations = {
        "cwd_etc": (lambda data: data["commands"][0].update(cwd="/etc"), "cwd"),
        "cwd_type": (lambda data: data["commands"][0].update(cwd=123), "cwd"),
        "outside_prefix": (lambda data: data["commands"][0].update(
            cwd=str(data["isolated_root"]) + "-sibling"), "cwd"),
        "argv_outside": (lambda data: data["commands"][0]["argv"].__setitem__(
            1, str(data["isolated_root"]) + "-other/script.py"), "argv[1]"),
        "pythonpath_outside": (lambda data: data["commands"][0]["environment"].update(
            PYTHONPATH="/etc"), "PYTHONPATH"),
        "output_outside": (lambda data: data["commands"][0]["outputs"][0].update(
            path="/tmp/escaped-output.json"), "outputs[0]"),
    }
    for name in sorted(mutations):
        mutator, expected = mutations[name]
        case_root = tmp_path / name
        case_root.mkdir()
        fake_map = case_root / "fake_map" / "mapeamento" / "v2"
        raw_bundle = case_root / "fake_raw" / "replay" / "valid" / "bundle"
        raw_bundle.mkdir(parents=True)
        data = minimal_fake_replay_data(raw_bundle)
        mutator(data)
        source_document = write_fake_replay_case(fake_map, data, case_root)
        source_before = file_signature(source_document)
        monkeypatch.setattr(sys.modules[__name__], "MAP_ROOT", fake_map)
        clone_root = case_root / "clone_zone"
        with pytest.raises(ReplayCloneError) as exc_info:
            clone_replay_case(clone_root, "valid")
        assert expected in str(exc_info.value), (name, str(exc_info.value))
        assert file_signature(source_document) == source_before
        cloned_document = clone_root / "mapeamento" / "v2" / "replay" / "valid" / "replay.json"
        assert cloned_document.read_bytes() == source_document.read_bytes()


def test_clone_rejects_symlink_in_source_tree_and_missing_layout(tmp_path: Path,
                                                                 monkeypatch: pytest.MonkeyPatch) -> None:
    """Missing case/bundle/replay or a symlink in the source case fails before reading."""
    fake_map = tmp_path / "fake_map" / "mapeamento" / "v2"
    raw_bundle = tmp_path / "fake_raw" / "replay" / "valid" / "bundle"
    raw_bundle.mkdir(parents=True)
    monkeypatch.setattr(sys.modules[__name__], "MAP_ROOT", fake_map)
    with pytest.raises(ReplayCloneError):
        clone_replay_case(tmp_path / "missing_case", "valid")
    data = minimal_fake_replay_data(raw_bundle)
    source_document = write_fake_replay_case(fake_map, data, tmp_path)
    source_signature = file_signature(source_document)
    link_target = tmp_path / "outside-link-target.txt"
    link_target.write_text("outside", encoding="utf-8")
    link = fake_map / "replay" / "valid" / "bundle" / "escape-link"
    link.symlink_to(link_target)
    with pytest.raises(ReplayCloneError) as exc_info:
        clone_replay_case(tmp_path / "symlink_case", "valid")
    assert "symlink" in str(exc_info.value)
    assert file_signature(source_document) == source_signature
    missing_map = tmp_path / "missing_bundle_map" / "mapeamento" / "v2"
    missing_case = missing_map / "replay" / "valid"
    missing_doc = contained_tmp_target(tmp_path, missing_case / "replay.json", missing_case,
                                       "missing-bundle replay document")
    missing_case.mkdir(parents=True, exist_ok=True)
    missing_doc.write_text(json.dumps(data, indent=2), encoding="utf-8")
    monkeypatch.setattr(sys.modules[__name__], "MAP_ROOT", missing_map)
    with pytest.raises(ReplayCloneError) as exc_info:
        clone_replay_case(tmp_path / "missing_bundle", "valid")
    assert "bundle" in str(exc_info.value)


def test_contained_clone_file_rejects_directory_symlink_and_outside(tmp_path: Path) -> None:
    """Mutation guards refuse directory, symlink and outside paths before any change."""
    clone_root = tmp_path / "clone_root"
    clone_root.mkdir()
    good = clone_root / "good.txt"
    good.write_text("good", encoding="utf-8")
    directory = clone_root / "subdir"
    directory.mkdir()
    outside = tmp_path / "outside.txt"
    outside.write_text("outside", encoding="utf-8")
    link = clone_root / "link.txt"
    link.symlink_to(outside)
    before = {path: file_signature(path) for path in (good, outside)}
    assert contained_clone_file(tmp_path, good, clone_root, "good") == good
    for raw, label in ((directory, "directory"), (link, "symlink"), (outside, "outside")):
        with pytest.raises(ReplayCloneError):
            contained_clone_file(tmp_path, raw, clone_root, label)
    for path, signature in before.items():
        assert file_signature(path) == signature
    assert link.is_symlink() and directory.is_dir()


def test_answer_key_rejects_missing_declared_reference(tmp_path: Path) -> None:
    """Deleting a scenario manifest named by the answer key fails p-references."""
    cell, mapping = clone_evaluation_tree(tmp_path)
    checker = machine_checker(cell, mapping)
    doc = "../mapeamento/v2/evaluation/answer-key.json"
    path = mapping / "evaluation" / "answer-key.json"
    text = path.read_text(encoding="utf-8")
    assert structured_reference_notes(checker, doc, text) == []
    target = contained_clone_file(tmp_path, mapping / "evaluation" / "scenario-2.fixtures.json",
                                  mapping / "evaluation", "cloned scenario-2 fixtures")
    target.unlink()
    notes = structured_reference_notes(checker, doc, text)
    assert any("answer-key: scenario_manifests.2 scenario-2.fixtures.json is missing" in note
               for note in notes), notes


def test_answer_key_rejects_missing_arm_source_directory(tmp_path: Path) -> None:
    """An absolute arm_sources directory that disappeared is not ignored."""
    cell, mapping = clone_evaluation_tree(tmp_path)
    checker = machine_checker(cell, mapping)
    doc = "../mapeamento/v2/evaluation/answer-key.json"
    path = mapping / "evaluation" / "answer-key.json"
    data = json.loads(path.read_text(encoding="utf-8"))
    data["arm_sources"]["new"]["cell"] = str(tmp_path / "missing-cell")
    notes = structured_reference_notes(checker, doc, json.dumps(data))
    assert any("arm_sources" in note or "missing-cell" in note for note in notes)


def test_evaluate_source_rejects_missing_sibling_module_and_syntax(tmp_path: Path) -> None:
    """evaluate.py binds its local command module; absence or bad syntax fails."""
    cell, mapping = clone_evaluation_tree(tmp_path)
    checker = machine_checker(cell, mapping)
    doc = "../mapeamento/v2/evaluation/evaluate.py"
    path = contained_clone_file(tmp_path, mapping / "evaluation" / "evaluate.py",
                                mapping / "evaluation", "cloned evaluate.py")
    assert structured_reference_notes(checker, doc, path.read_text(encoding="utf-8")) == []
    target = contained_clone_file(tmp_path, mapping / "evaluation" / "run_arm.py",
                                  mapping / "evaluation", "cloned run_arm.py")
    target.unlink()
    notes = structured_reference_notes(checker, doc, path.read_text(encoding="utf-8"))
    assert any("evaluate.py: imports local module run_arm, but run_arm.py is missing" in note
               for note in notes), notes
    with pytest.raises(validator.InputError):
        structured_reference_notes(checker, doc, "def broken(:\n")


def test_objective_schema_rejects_bad_draft_or_metaschema(tmp_path: Path) -> None:
    """The objective schema is checked through the real schema engine."""
    cell, mapping = clone_evaluation_tree(tmp_path)
    checker = machine_checker(cell, mapping)
    doc = "../mapeamento/v2/evaluation/objective-summary.schema.json"
    path = mapping / "evaluation" / "objective-summary.schema.json"
    data = json.loads(path.read_text(encoding="utf-8"))
    assert structured_reference_notes(checker, doc, json.dumps(data)) == []
    data["$schema"] = "https://example.invalid/unknown"
    notes = structured_reference_notes(checker, doc, json.dumps(data))
    assert any("objective-summary.schema.json: unsupported or missing $schema draft" in note
               for note in notes), notes
    assert structured_reference_row(checker, doc).passed is False
    data["$schema"] = "http://json-schema.org/draft-07/schema#"
    data["properties"]["runs"]["minItems"] = "twenty"
    assert structured_reference_notes(checker, doc, json.dumps(data)) != []


def test_objective_summary_rejects_schema_and_manifest_identity_drift(tmp_path: Path) -> None:
    """The aggregate must satisfy its schema and link only to manifest run ids."""
    cell, mapping = clone_pilot_tree(tmp_path)
    checker = machine_checker(cell, mapping)
    doc = "../mapeamento/v2/evaluation/pilot/objective-summary.json"
    path = mapping / "evaluation" / "pilot" / "objective-summary.json"
    data = json.loads(path.read_text(encoding="utf-8"))
    assert structured_reference_notes(checker, doc, json.dumps(data)) == []
    data["record_count"] = "20"
    assert structured_reference_notes(checker, doc, json.dumps(data)) != []
    data["record_count"] = 20
    data["history"][0]["run_id"] = "s9-r99-new"
    notes = structured_reference_notes(checker, doc, json.dumps(data))
    assert any("manifest" in note or "s9-r99-new" in note for note in notes)


def test_pilot_gate_source_binds_evaluate_and_schema_fields(tmp_path: Path) -> None:
    """pilot_gate.py statically agrees with the sibling module and real schemas."""
    cell, mapping = clone_evaluation_tree(tmp_path)
    checker = machine_checker(cell, mapping)
    doc = "../mapeamento/v2/evaluation/pilot_gate.py"
    path = contained_clone_file(tmp_path, mapping / "evaluation" / "pilot_gate.py",
                                mapping / "evaluation", "cloned pilot_gate.py")
    assert structured_reference_notes(checker, doc, path.read_text(encoding="utf-8")) == []
    target = contained_clone_file(tmp_path, mapping / "evaluation" / "evaluate.py",
                                  mapping / "evaluation", "cloned evaluate.py")
    target.unlink()
    notes = structured_reference_notes(checker, doc, path.read_text(encoding="utf-8"))
    assert any("pilot_gate.py: imports local module evaluate, but evaluate.py is missing" in note
               for note in notes), notes


def test_pilot_gate_rejects_constant_schema_drift(tmp_path: Path) -> None:
    """A local field tuple that disagrees with its real schema fails."""
    cell, mapping = clone_evaluation_tree(tmp_path)
    checker = machine_checker(cell, mapping)
    doc = "../mapeamento/v2/evaluation/pilot_gate.py"
    path = mapping / "evaluation" / "pilot_gate.py"
    text = path.read_text(encoding="utf-8").replace(
        '"runs", "history",', '"runs", "history", "extra",', 1)
    notes = structured_reference_notes(checker, doc, text)
    assert any("SUMMARY_FIELDS" in note or "schema" in note for note in notes)


def test_pilot_manifest_clone_passes_all_forty_documents(tmp_path: Path) -> None:
    """The isolated historical pilot clone validates 40 documents and one aggregate row."""
    cell, mapping = clone_pilot_tree(tmp_path)
    checker = pilot_machine_checker(cell, mapping)
    roots = sorted((mapping / "evaluation" / "pilot" / "runs").glob("*/*.json"))
    for path in roots:
        doc = "../mapeamento/v2/" + path.relative_to(mapping).as_posix()
        notes = structured_reference_notes(checker, doc, path.read_text(encoding="utf-8"))
        assert notes == [], (doc, notes)
    validator.check_pilot_manifest_aggregate(checker)
    rows = pilot_document_rows(checker)
    assert len(rows) == 40
    assert all(row.passed is True for row in rows)
    aggregate = pilot_aggregate_row(checker)
    assert aggregate.passed is True
    assert aggregate.magnitude.startswith("40/40 docs")
    assert checker.notes == []


def test_pilot_manifest_flipped_hash_fails_with_real_file_content(tmp_path: Path) -> None:
    """A single wrong manifest hash fails the single aggregate row with real content."""
    cell, mapping = clone_pilot_tree(tmp_path)
    manifest_path = contained_clone_file(tmp_path, mapping / "evaluation" / "pilot" / "log-manifest.json",
                                         mapping / "evaluation" / "pilot", "cloned log-manifest.json")
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    manifest["runs"][0]["run_record"]["sha256"] = "0" * 64
    manifest_path.write_text(json.dumps(manifest), encoding="utf-8")
    checker = pilot_machine_checker(cell, mapping)
    doc = "../mapeamento/v2/evaluation/pilot/runs/s1-r01-new/run.json"
    run_path = contained_clone_file(tmp_path,
                                    mapping / "evaluation" / "pilot" / "runs" / "s1-r01-new" / "run.json",
                                    mapping / "evaluation" / "pilot", "cloned run.json")
    text = run_path.read_text(encoding="utf-8")
    notes = structured_reference_notes(checker, doc, text)
    assert not any("pilot manifest: sha256 mismatch" in note for note in notes), notes
    validator.check_pilot_manifest_aggregate(checker)
    aggregate = pilot_aggregate_row(checker)
    assert aggregate.passed is False
    aggregate_notes = [note for note in checker.notes
                       if note.evidence == "../mapeamento/v2/evaluation/pilot/log-manifest.json"]
    assert any("pilot manifest: sha256 mismatch for s1-r01-new/run.json" in note.text
               for note in aggregate_notes), aggregate_notes
    assert any(note.target == "pilot-runs"
               and "pilot manifest: sha256 mismatch for s1-r01-new/run.json" in note.text
               for note in aggregate_notes)


def test_pilot_manifest_removed_run_keeps_denominator_and_fails(tmp_path: Path) -> None:
    """Removing one declared run.json keeps 40 document rows and fails aggregate."""
    cell, mapping = clone_pilot_tree(tmp_path)
    removed = contained_clone_file(tmp_path,
                                   mapping / "evaluation" / "pilot" / "runs" / "s2-r03-old" / "run.json",
                                   mapping / "evaluation" / "pilot", "cloned removed run.json")
    removed.unlink()
    checker = pilot_machine_checker(cell, mapping)
    roots = sorted((mapping / "evaluation" / "pilot" / "runs").glob("*/*.json"))
    for path in roots:
        check_path = contained_clone_file(tmp_path, path, mapping / "evaluation" / "pilot",
                                          "cloned pilot document")
        doc = "../mapeamento/v2/" + check_path.relative_to(mapping).as_posix()
        structured_reference_notes(checker, doc, check_path.read_text(encoding="utf-8"))
    validator.check_pilot_manifest_aggregate(checker)
    rows = pilot_document_rows(checker)
    assert len(rows) == 40
    missing_doc = "../mapeamento/v2/evaluation/pilot/runs/s2-r03-old/run.json"
    missing = next(m for m in rows if m.document == missing_doc)
    assert missing.passed is False
    assert any(n.evidence == missing_doc
               and "pilot manifest: declared file is missing: s2-r03-old/run.json" in n.text
               for n in checker.notes)
    passing_docs = {row.document for row in rows if row.document != missing_doc and row.passed}
    passing_rows = [row for row in rows if row.document != missing_doc]
    assert len(passing_docs) == 39 and all(row.passed is True for row in passing_rows)
    aggregate = pilot_aggregate_row(checker)
    assert aggregate.passed is False
    assert any("pilot manifest: declared file s2-r03-old/run.json is missing" in note.text
               for note in checker.notes)


def test_pilot_manifest_rejects_unlisted_extra_run_document(tmp_path: Path) -> None:
    """A run.json matching the artifact glob but absent from the manifest fails."""
    cell, mapping = clone_pilot_tree(tmp_path)
    extra = contained_tmp_target(tmp_path,
                                 mapping / "evaluation" / "pilot" / "runs" / "s9-r99-new" / "run.json",
                                 mapping / "evaluation" / "pilot", "extra run.json target")
    extra.parent.mkdir(parents=True)
    source_run = contained_clone_file(tmp_path,
                                      mapping / "evaluation" / "pilot" / "runs" / "s1-r01-new" / "run.json",
                                      mapping / "evaluation" / "pilot", "cloned source run.json")
    extra.write_text(source_run.read_text(encoding="utf-8"), encoding="utf-8")
    checker = pilot_machine_checker(cell, mapping)
    doc = "../mapeamento/v2/evaluation/pilot/runs/s9-r99-new/run.json"
    notes = structured_reference_notes(checker, doc, extra.read_text(encoding="utf-8"))
    assert any("not declared in the pilot manifest" in note for note in notes), notes
    validator.check_pilot_manifest_aggregate(checker)
    aggregate = pilot_aggregate_row(checker)
    assert aggregate.passed is False
    assert any("pilot run document s9-r99-new/run.json is not declared in the pilot manifest"
               in note.text for note in checker.notes), checker.notes


def test_pilot_manifest_absent_or_empty_fails_explicitly(tmp_path: Path) -> None:
    """A missing or empty manifest never becomes an all-pass aggregate result."""
    cell, mapping = clone_pilot_tree(tmp_path)
    manifest_path = contained_clone_file(tmp_path,
                                         mapping / "evaluation" / "pilot" / "log-manifest.json",
                                         mapping / "evaluation" / "pilot", "cloned log-manifest.json")
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    manifest["runs"] = []
    manifest_path.write_text(json.dumps(manifest), encoding="utf-8")
    checker = pilot_machine_checker(cell, mapping)
    validator.check_pilot_manifest_aggregate(checker)
    assert pilot_aggregate_row(checker).passed is False
    assert any("pilot manifest: runs must contain the 20 historical runs" in note.text
               for note in checker.notes), checker.notes
    doc = "../mapeamento/v2/evaluation/pilot/runs/s1-r01-new/run.json"
    run_path = contained_clone_file(tmp_path,
                                    mapping / "evaluation" / "pilot" / "runs" / "s1-r01-new" / "run.json",
                                    mapping / "evaluation" / "pilot", "cloned run.json")
    notes = structured_reference_notes(checker, doc, run_path.read_text(encoding="utf-8"))
    assert any("is not declared in the pilot manifest" in note for note in notes), notes
    manifest_path.unlink()
    checker = pilot_machine_checker(cell, mapping)
    validator.check_pilot_manifest_aggregate(checker)
    assert pilot_aggregate_row(checker).passed is False
    assert any("pilot manifest pilot/log-manifest.json is missing" in note.text
               for note in checker.notes), checker.notes
    notes = structured_reference_notes(checker, doc, run_path.read_text(encoding="utf-8"))
    assert any("cannot be verified: pilot manifest is unavailable" in note for note in notes), notes


def test_pilot_run_and_observations_reject_record_shape_and_link_drift(tmp_path: Path) -> None:
    """A record missing a required field or changing a fixture is a p-references fail."""
    cell, mapping = clone_pilot_tree(tmp_path)
    run_path = contained_clone_file(tmp_path,
                                    mapping / "evaluation" / "pilot" / "runs" / "s1-r01-new" / "run.json",
                                    mapping / "evaluation" / "pilot", "cloned run.json")
    run_data = json.loads(run_path.read_text(encoding="utf-8"))
    del run_data["logs"]
    checker = machine_checker(cell, mapping)
    run_doc = "../mapeamento/v2/evaluation/pilot/runs/s1-r01-new/run.json"
    notes = structured_reference_notes(checker, run_doc, json.dumps(run_data))
    assert any("pilot run: required field 'logs' is missing" in note for note in notes), notes
    assert structured_reference_row(checker, run_doc).passed is False
    obs_path = contained_clone_file(tmp_path,
                                    mapping / "evaluation" / "pilot" / "runs" / "s1-r01-new" / "observations.json",
                                    mapping / "evaluation" / "pilot", "cloned observations.json")
    obs_data = json.loads(obs_path.read_text(encoding="utf-8"))
    obs_data["fixtures"] = obs_data["fixtures"][:-1]
    obs_doc = "../mapeamento/v2/evaluation/pilot/runs/s1-r01-new/observations.json"
    notes = structured_reference_notes(checker, obs_doc, json.dumps(obs_data))
    assert any("pilot observations s1-r01-new: fixture ids differ from the scenario manifest"
               in note for note in notes), notes
    assert structured_reference_row(checker, obs_doc).passed is False


def test_pilot_missing_observation_log_fails_its_run_document(tmp_path: Path) -> None:
    """A declared observation log removed fails the aggregate row for its run identity."""
    cell, mapping = clone_pilot_tree(tmp_path)
    log = contained_clone_file(tmp_path,
                               mapping / "evaluation" / "pilot" / "runs" / "s1-r01-new" /
                               "observations" / "digest" / "observation.log",
                               mapping / "evaluation" / "pilot", "cloned observation log")
    log.unlink()
    checker = pilot_machine_checker(cell, mapping)
    roots = sorted((mapping / "evaluation" / "pilot" / "runs").glob("*/*.json"))
    for path in roots:
        check_path = contained_clone_file(tmp_path, path, mapping / "evaluation" / "pilot",
                                          "cloned pilot document")
        doc = "../mapeamento/v2/" + check_path.relative_to(mapping).as_posix()
        notes = structured_reference_notes(checker, doc, check_path.read_text(encoding="utf-8"))
        assert notes == [], (doc, notes)
    validator.check_pilot_manifest_aggregate(checker)
    aggregate = pilot_aggregate_row(checker)
    assert aggregate.passed is False
    assert any("pilot manifest: declared file "
               "s1-r01-new/observations/digest/observation.log is missing" in note.text
               for note in checker.notes), checker.notes
    assert len(pilot_document_rows(checker)) == 40
    assert all(row.passed is True for row in pilot_document_rows(checker))


def test_markdown_reference_grammar_and_command_path_mutant_remain_checked(
        tmp_path: Path) -> None:
    """Markdown still uses its grammar and a missing artifact command path still fails."""
    cell, _mapping = clone_evaluation_tree(tmp_path)
    checker = machine_checker(cell, tmp_path / "mapeamento" / "v2")
    notes = structured_reference_notes(checker, "05-contracts/example.md", "# no table\n")
    assert any("artifact table missing" in note for note in notes)
    artifact = validator.Artifact("broken", [], "owner", [],
                                 command="python -B missing-command.py")
    hits = validator.command_hits({"broken": artifact}, cell)
    assert any("missing-command.py" in hit for hit in hits)


def copy_replay_case_into(cell: Path, mapping: Path, case: str,
                          tmp_root: Path) -> None:
    """Copy one replay case into a combined temp mapping and rewrite its root."""
    source = MAP_ROOT / "replay" / case
    target = mapping / "replay" / case
    shutil.copytree(source, target, symlinks=True)
    ensure_clone_tree_has_no_symlinks(target, "copied replay case")
    document = contained_clone_file(tmp_root, target / "replay.json", target,
                                    "copied replay document")
    data = json.loads(document.read_text(encoding="utf-8"))
    old_root = clone_absolute_path(data.get("isolated_root"), "copied isolated_root")
    new_root = mapping / "replay" / case / "bundle"
    rewritten = rewrite_replay_paths(data, old_root, new_root)
    assert_clone_runtime_contained(tmp_root, rewritten, new_root)
    document.write_text(json.dumps(rewritten, indent=2), encoding="utf-8")


def clone_all_machine_tree(tmp_path: Path) -> tuple[Path, Path]:
    """Clone every mapping input needed by the eight machine documents."""
    cell, mapping = clone_pilot_tree(tmp_path)
    shutil.copy2(MAP_ROOT / "audit-preflight.json", mapping / "audit-preflight.json")
    for case in ("valid", "removed-input"):
        copy_replay_case_into(cell, mapping, case, tmp_path)
    return cell, mapping


def test_replay_commands_reject_missing_and_empty_arrays(tmp_path: Path) -> None:
    """Missing commands, empty valid commands and nonempty error commands fail."""
    cell, mapping, document = clone_replay_case(tmp_path, "valid")
    checker = machine_checker(cell, mapping)
    doc = "../mapeamento/v2/replay/valid/replay.json"
    original = json.loads(document.read_text(encoding="utf-8"))
    missing = copy.deepcopy(original)
    del missing["commands"]
    notes = structured_reference_notes(checker, doc, json.dumps(missing))
    assert any("replay: required field 'commands' is missing" in note for note in notes), notes
    assert structured_reference_row(checker, doc).passed is False
    empty = copy.deepcopy(original)
    empty["commands"] = []
    notes = structured_reference_notes(checker, doc, json.dumps(empty))
    assert any("replay: valid status requires a nonempty commands array" in note
               for note in notes), notes
    assert structured_reference_row(checker, doc).passed is False
    err_cell, err_mapping, err_doc_path = clone_replay_case(tmp_path / "error", "removed-input")
    err_checker = machine_checker(err_cell, err_mapping)
    err_doc = "../mapeamento/v2/replay/removed-input/replay.json"
    err_text = json.loads(err_doc_path.read_text(encoding="utf-8"))
    err_text["commands"] = [{}]
    notes = structured_reference_notes(err_checker, err_doc, json.dumps(err_text))
    assert any("replay: error status requires an empty commands array" in note
               for note in notes), notes
    assert structured_reference_row(err_checker, err_doc).passed is False


def test_replay_command_cwd_rejects_bad_paths_types_and_symlinks(tmp_path: Path) -> None:
    """cwd must stay inside the bundle as an existing non-symlink directory."""
    cell, mapping, document = clone_replay_case(tmp_path, "valid")
    checker = machine_checker(cell, mapping)
    doc = "../mapeamento/v2/replay/valid/replay.json"
    original = json.loads(document.read_text(encoding="utf-8"))
    root = Path(original["isolated_root"])
    outside_dir = tmp_path / "outside-cwd"
    outside_dir.mkdir()
    link = contained_tmp_target(tmp_path, root / "cwd-link", root, "cwd symlink")
    link.symlink_to(outside_dir)
    assert structured_reference_notes(checker, doc, json.dumps(original)) == []
    mutations = (
        ("/etc", "replay command 0: cwd escapes the bundle: /etc"),
        (123, "replay command 0: cwd is not an absolute normalized path"),
        (str(root / "audit-manifest.json"), "replay command 0: cwd is not a directory:"),
        (str(root / "missing-dir"), "replay command 0: cwd is not a directory:"),
        (str(root / ".." / "bundle"), "replay command 0: cwd is not an absolute normalized path"),
        (str(link), "replay command 0: cwd escapes the bundle:"),
    )
    for value, expected in mutations:
        data = copy.deepcopy(original)
        data["commands"][0]["cwd"] = value
        notes = structured_reference_notes(checker, doc, json.dumps(data))
        assert any(expected in note for note in notes), (value, notes)
        assert structured_reference_row(checker, doc).passed is False


def test_replay_expected_missing_rejects_symlink_directory_and_executable(
        tmp_path: Path) -> None:
    """Only reason 'is missing' satisfies the expected missing bundle payload."""
    scenarios = ("symlink", "directory", "executable")
    for name in scenarios:
        case_root = tmp_path / name
        cell, mapping, document = clone_replay_case(case_root, "removed-input")
        checker = machine_checker(cell, mapping)
        doc = "../mapeamento/v2/replay/removed-input/replay.json"
        text = document.read_text(encoding="utf-8")
        data = json.loads(text)
        bundle = Path(data["isolated_root"])
        target = contained_tmp_target(case_root, bundle / "sources" / "tupi" / "Include" / "api.h",
                                      bundle, "expected-missing target")
        if name == "symlink":
            external = contained_tmp_target(case_root, case_root / "external.txt", case_root,
                                            "external target")
            external.write_text("external bytes", encoding="utf-8")
            signature = file_signature(external)
            target.symlink_to(external)
            notes = structured_reference_notes(checker, doc, text)
            assert any("replay bundle payload sources/tupi/Include/api.h is behind a symlink"
                       in note for note in notes), notes
            assert file_signature(external) == signature
        elif name == "directory":
            target.mkdir()
            notes = structured_reference_notes(checker, doc, text)
            assert any("replay bundle payload sources/tupi/Include/api.h is not a regular file"
                       in note for note in notes), notes
        else:
            target.write_text("#!/bin/sh\n", encoding="utf-8")
            target.chmod(0o755)
            notes = structured_reference_notes(checker, doc, text)
            assert any("replay bundle payload sources/tupi/Include/api.h should be missing"
                       in note for note in notes), notes
        assert structured_reference_row(checker, doc).passed is False


def prediction_assignment_replaced(text: str, expression: str) -> str:
    """Replace evaluate.py's top-level PREDICTION assignment text."""
    prefix, rest = text.split("PREDICTION = ", 1)
    _old, suffix = rest.split("\nEVAL_METADATA", 1)
    return prefix + "PREDICTION = " + expression + "\nEVAL_METADATA" + suffix


def test_evaluate_prediction_binding_rejects_wrong_literals_and_expressions(
        tmp_path: Path) -> None:
    """PREDICTION accepts only the block literal or documented docstring derivation."""
    cell, mapping = clone_evaluation_tree(tmp_path)
    checker = machine_checker(cell, mapping)
    doc = "../mapeamento/v2/evaluation/evaluate.py"
    path = mapping / "evaluation" / "evaluate.py"
    text = path.read_text(encoding="utf-8")
    tree = validator.parse_python_source(text, "evaluate.py")
    block, block_hits = validator.evaluate_prediction_block(tree)
    assert block is not None and block_hits == []
    cases = (
        (prediction_assignment_replaced(text, '"wrong"'),
         "evaluate.py: PREDICTION literal differs from the module docstring block plus newline"),
        (prediction_assignment_replaced(text, "str(__doc__)[:10]"),
         "evaluate.py: PREDICTION binding is not a string literal or the documented"),
        (text.replace('removeprefix("PREDICTION BEGIN\\n")',
                      'removeprefix("PREDICTION BEGIN")', 1),
         "evaluate.py: PREDICTION binding is not a string literal or the documented"),
        (prediction_assignment_replaced(text, repr(block)),
         "evaluate.py: PREDICTION literal differs from the module docstring block plus newline"),
    )
    for mutated, expected in cases:
        notes = structured_reference_notes(checker, doc, mutated)
        assert any(expected in note for note in notes), (expected, notes)
        assert structured_reference_row(checker, doc).passed is False
    valid_literal = prediction_assignment_replaced(text, repr(block + "\n"))
    assert structured_reference_notes(checker, doc, valid_literal) == []


def test_evaluate_prediction_block_and_first_line_reject_delimiter_and_id_drift(
        tmp_path: Path) -> None:
    """Missing delimiters or a block first line not naming prediction_id fails."""
    cell, mapping = clone_evaluation_tree(tmp_path)
    checker = machine_checker(cell, mapping)
    doc = "../mapeamento/v2/evaluation/evaluate.py"
    path = mapping / "evaluation" / "evaluate.py"
    text = path.read_text(encoding="utf-8")
    malformed = text.replace('"""PREDICTION BEGIN\n', '"""PREDICTION BEGINX\n', 1)
    notes = structured_reference_notes(checker, doc, malformed)
    assert any("evaluate.py: PREDICTION block delimiter is missing or malformed" in note
               for note in notes), notes
    wrong_id = text.replace("PREDICTION integrity-pack-v2-2026-11-28",
                            "PREDICTION other-id", 1)
    notes = structured_reference_notes(checker, doc, wrong_id)
    assert any("evaluate.py: PREDICTION block first line 'PREDICTION other-id' differs from "
               "'PREDICTION integrity-pack-v2-2026-11-28'" in note for note in notes), notes
    assert structured_reference_row(checker, doc).passed is False


def test_objective_summary_rejects_missing_referenced_schema(tmp_path: Path) -> None:
    """A missing objective-summary.schema.json is an exact p-references finding."""
    cell, mapping = clone_pilot_tree(tmp_path)
    checker = machine_checker(cell, mapping)
    doc = "../mapeamento/v2/evaluation/pilot/objective-summary.json"
    path = mapping / "evaluation" / "pilot" / "objective-summary.json"
    schema = contained_clone_file(tmp_path, mapping / "evaluation" / "objective-summary.schema.json",
                                  mapping / "evaluation", "cloned objective schema")
    schema.unlink()
    notes = structured_reference_notes(checker, doc, path.read_text(encoding="utf-8"))
    assert any("objective-summary: referenced schema objective-summary.schema.json is missing"
               in note for note in notes), notes
    assert structured_reference_row(checker, doc).passed is False


def test_nonpath_scalars_are_never_resolved_as_filesystem_paths(tmp_path: Path) -> None:
    """measurement_order and valid_control are scalar values, not filesystem paths."""
    cell, mapping = clone_evaluation_tree(tmp_path)
    checker = machine_checker(cell, mapping)
    shutil.copy2(MAP_ROOT / "audit-preflight.json", mapping / "audit-preflight.json")
    pre_path = mapping / "audit-preflight.json"
    preflight = json.loads(pre_path.read_text(encoding="utf-8"))
    preflight["measurement_order"] = "/nonexistent/absolute/path/order"
    notes = structured_reference_notes(checker, "../mapeamento/v2/audit-preflight.json",
                                       json.dumps(preflight))
    assert notes == [], notes
    key_path = mapping / "evaluation" / "answer-key.json"
    key = json.loads(key_path.read_text(encoding="utf-8"))
    key["valid_control"] = "/nonexistent/valid/control"
    notes = structured_reference_notes(checker, "../mapeamento/v2/evaluation/answer-key.json",
                                       json.dumps(key))
    assert notes == [], notes


def test_no_layout_derives_mapping_roots_for_all_eight_documents(tmp_path: Path) -> None:
    """With no declared external roots, the real document path derives the roots."""
    cell, mapping = clone_all_machine_tree(tmp_path)
    checker = bare_checker(cell)
    assert checker.external_roots is None
    watched = [MAP_ROOT / "evaluation" / "answer-key.json",
               MAP_ROOT / "evaluation" / "pilot" / "log-manifest.json",
               MAP_ROOT / "replay" / "valid" / "replay.json"]
    before = {path: file_signature(path) for path in watched}
    for doc in MACHINE_DOCUMENTS:
        relative = doc.removeprefix("../mapeamento/v2/")
        text = (mapping / relative).read_text(encoding="utf-8")
        notes = structured_reference_notes(checker, doc, text)
        assert notes == [], (doc, notes)
    for path, signature in before.items():
        assert file_signature(path) == signature, path


def test_no_layout_unrecognized_path_fails_without_live_fallback(tmp_path: Path) -> None:
    """An unrecognized document path fails explicitly and never touches MAP_ROOT."""
    cell, _mapping = clone_all_machine_tree(tmp_path)
    checker = bare_checker(cell)
    watched = [MAP_ROOT / "evaluation" / "answer-key.json",
               MAP_ROOT / "evaluation" / "pilot" / "log-manifest.json"]
    before = {path: file_signature(path) for path in watched}
    doc = "../mapeamento/v2/evaluation/unknown.json"
    notes = structured_reference_notes(checker, doc, "{}")
    assert any("does not identify a recognized mapping root" in note for note in notes), notes
    assert structured_reference_row(checker, doc).passed is False
    for path, signature in before.items():
        assert file_signature(path) == signature, path


def test_pilot_manifest_all_forty_documents_deleted_fails_aggregate_and_rows(
        tmp_path: Path) -> None:
    """Deleting all 40 pilot documents yields 40 failing synthetic rows and aggregate failure."""
    cell, mapping = clone_pilot_tree(tmp_path)
    runs = mapping / "evaluation" / "pilot" / "runs"
    for path in sorted(runs.glob("*/*.json")):
        target = contained_clone_file(tmp_path, path, mapping / "evaluation" / "pilot",
                                      "cloned deleted pilot document")
        target.unlink()
    checker = pilot_machine_checker(cell, mapping)
    validator.check_pilot_manifest_aggregate(checker)
    aggregate = pilot_aggregate_row(checker)
    assert aggregate.passed is False
    assert aggregate.magnitude.startswith("0/40 docs")
    rows = pilot_document_rows(checker)
    assert len(rows) == 40
    assert all(row.passed is False for row in rows)
    assert len({row.document for row in rows}) == 40
    assert any("pilot manifest: declared file" in note.text for note in checker.notes)


def test_pilot_manifest_aggregate_requires_pilot_runs_assignment_and_gate(
        tmp_path: Path) -> None:
    """Removing the pilot-runs artifact or its p-references gate fails explicitly."""
    cell, mapping = clone_pilot_tree(tmp_path)
    message = ("pilot-runs artifact assignment is missing from 03-artifacts.json "
               "or does not carry p-references")
    checkers = (
        pilot_machine_checker(cell, mapping, gates=[]),
        machine_checker(cell, mapping, {}),
    )
    for checker in checkers:
        validator.check_pilot_manifest_aggregate(checker)
        aggregate = pilot_aggregate_row(checker)
        assert aggregate.passed is False
        assert any(message in note.text for note in checker.notes), checker.notes


def test_symlinked_pilot_runs_root_or_leaf_is_rejected_without_hashing_outside(
        tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """A symlinked runs root or leaf fails and no external target is hashed."""
    for name in ("root", "leaf"):
        case_root = tmp_path / name
        cell, mapping = clone_pilot_tree(case_root)
        runs = mapping / "evaluation" / "pilot" / "runs"
        if name == "root":
            outside_root = case_root / "outside-runs"
            shutil.move(str(runs), str(outside_root))
            link = contained_tmp_target(case_root, runs, mapping / "evaluation" / "pilot",
                                        "symlinked runs root")
            link.symlink_to(outside_root)
        else:
            run_file = contained_clone_file(
                case_root, runs / "s1-r01-new" / "run.json", runs, "cloned run.json")
            outside_root = case_root / "outside-run.json"
            shutil.move(str(run_file), str(outside_root))
            link = contained_tmp_target(case_root, run_file, runs, "symlinked run leaf")
            link.symlink_to(outside_root)
        checker = pilot_machine_checker(cell, mapping)
        hashed: list[Path] = []
        original = validator.actual_content_digest
        with monkeypatch.context() as patch:
            def spy(path: Path) -> str | None:
                hashed.append(Path(path).resolve())
                return original(path)
            patch.setattr(validator, "actual_content_digest", spy)
            validator.check_pilot_manifest_aggregate(checker)
        aggregate = pilot_aggregate_row(checker)
        assert aggregate.passed is False
        assert any("symlink" in note.text for note in checker.notes), checker.notes
        resolved_outside = outside_root.resolve()
        for path in hashed:
            if name == "root":
                assert not path.is_relative_to(resolved_outside), path
            else:
                assert path != resolved_outside, path


def pilot_cache_context(cell: Path, mapping: Path) -> tuple[validator.Checker,
                                                             validator.MachineDocument]:
    """Build one checker and its manifest MachineDocument context."""
    checker = pilot_machine_checker(cell, mapping)
    context = validator.MachineDocument(
        checker, "../mapeamento/v2/evaluation/pilot/log-manifest.json",
        "evaluation/pilot/log-manifest.json", mapping, mapping / "evaluation")
    return checker, context


def test_pilot_manifest_analysis_cache_is_per_checker_and_digest_keyed(
        tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """Cache reuses one analysis per checker/digest and invalidates on content drift."""
    cell, mapping = clone_pilot_tree(tmp_path)
    checker, context = pilot_cache_context(cell, mapping)
    manifest_path = contained_clone_file(tmp_path,
                                         mapping / "evaluation" / "pilot" / "log-manifest.json",
                                         mapping / "evaluation" / "pilot", "cloned log-manifest.json")
    monkeypatch.setenv("VALIDATOR_PILOT_PROBE", "1")
    monkeypatch.setenv("VALIDATOR_PILOT_ANALYSIS_MODE", "shared")
    validator.reset_pilot_probe()
    first = validator.cached_pilot_manifest_analysis(context)
    second = validator.cached_pilot_manifest_analysis(context)
    counters = validator.pilot_probe_snapshot()["counters"]
    assert counters["analysis_requests"] == 2
    assert counters["analysis_computations"] == 1
    assert counters["analysis_cache_misses"] == 1
    assert counters["analysis_cache_hits"] == 1
    assert first[0] == second[0]
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    manifest["runs"][0]["run_record"]["sha256"] = "0" * 64
    manifest_path.write_text(json.dumps(manifest), encoding="utf-8")
    third = validator.cached_pilot_manifest_analysis(context)
    assert validator.pilot_probe_snapshot()["counters"]["analysis_computations"] == 2
    assert third[0] != first[0]
    checker_two, context_two = pilot_cache_context(cell, mapping)
    validator.cached_pilot_manifest_analysis(context_two)
    assert validator.pilot_probe_snapshot()["counters"]["analysis_computations"] == 3
    assert checker is not checker_two and context.checker is checker
    validator.reset_pilot_probe()


def test_pilot_manifest_analysis_legacy_mode_recomputes_every_call(
        tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """Legacy mode retains the per-call recomputation path for A/B diagnosis."""
    cell, mapping = clone_pilot_tree(tmp_path)
    _checker, context = pilot_cache_context(cell, mapping)
    monkeypatch.setenv("VALIDATOR_PILOT_PROBE", "1")
    monkeypatch.setenv("VALIDATOR_PILOT_ANALYSIS_MODE", "legacy")
    validator.reset_pilot_probe()
    first = validator.cached_pilot_manifest_analysis(context)
    second = validator.cached_pilot_manifest_analysis(context)
    counters = validator.pilot_probe_snapshot()["counters"]
    assert counters["analysis_requests"] == 2
    assert counters["legacy_analysis_requests"] == 2
    assert counters["analysis_computations"] == 2
    assert first[0] == second[0]
    validator.reset_pilot_probe()
