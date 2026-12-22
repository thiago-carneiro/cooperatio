#!/usr/bin/env python3
"""Sensitivity test of the validator (a gate on the gates).

Copies the production folder to a scratch directory, injects one known defect
at a time, runs the validator, and records whether the expected gate failed on
the expected document. A gate that never fails proves nothing.

A perturbation whose gate needs an input that was not provided (the prior
method documents, the frozen rubric hash, the note ledger) is reported as
not measured, never as caught. The registry is copied into the scratch
directory next to the copy of the folder, so a perturbation can edit it
without touching the real one.

The set of perturbations is data (v0.5.0): this corpus keeps it in the
PERTURBATIONS tuple below; a cell names a JSON file with the layout key
artifacts.perturbations (a list of objects with the fields of Perturbation:
name, document, old, new, gate, and optionally expect, delete and the
needs_* flags). --layout reads a cell's layout, as in the validator.

Since v0.6.0 the copy is the whole material the folder belongs to (the
folder and everything its artifact table and registry reach above it), so a
perturbation reaches the root documents and the baseline and the perturbed
runs read the same object; each perturbed report is compared with the
baseline row by row (specificity: a perturbation that changes the result of
another row is noisy), and the coverage is also reported by (document, gate)
pair. A perturbation whose gate the validator does not implement is a tool
failure, never a miss.

Exit codes: 0 every measured perturbation caught and none noisy; 1 at least
one missed or noisy; 2 invalid input or tool failure.
"""

from __future__ import annotations

import argparse
import copy
import dataclasses
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from dataclasses import dataclass
from pathlib import Path

# No bytecode cache in the material (v0.4.2): the switch is set here, and
# every validator run this script starts gets -B explicitly, since a child
# process inherits neither the switch nor the caller's -B.
sys.dont_write_bytecode = True
NO_BYTECODE_FLAG = "-B"

# The validator is the one place that reads a layout and computes the
# provenance digests; it sits next to this script (corpus and cell alike)
# and is imported after the switch above, so it leaves no cache.
import validator  # noqa: E402
# The perturbation data (v0.6.0): its own module, read by the validator too.
import perturbation_set as perturbation_set_module  # noqa: E402
from perturbation_set import (  # noqa: E402,F401
    AVOID_TABLE_ROWS, EXPECTED_RESULTS, LESSONS_V050_HEADING, NAMED_DATE_SAMPLE,
    PERTURBATION_FIELDS, PERTURBATIONS, PRIOR_004, RECIPE_GATE_ROW, REQUIRED_FIELDS,
    SIZE_PADDING, SIZE_PADDING_WORDS, Perturbation, PerturbationDataError,
    load_perturbations, perturbation_from,
)

VALIDATOR = Path(__file__).with_name("validator.py")
OUTPUT_HEADING = "# Validator sensitivity"
SENSITIVITY_DEFAULT = "80-validator/sensitivity.md"
EXIT_OK, EXIT_MISSED, EXIT_TOOL_FAILURE = 0, 1, 2
EXIT_EMPTY = 4  # an empty set (v0.6.0), the code of a pending in the validator
# A measurement row of a validator report: document, gate, result.
REPORT_ROW = re.compile(r"^\| `([^`]+)` \| `([^`]+)` \| .* \| (pass|fail|pending) \|$")


class ToolFailure(Exception):
    """Raised when the validator cannot run or a perturbation locator is missing."""


class ClonePathError(ToolFailure):
    """Raised when a replay clone path cannot be proven safe to relocate."""


SYSTEM_PATH_ENTRIES = frozenset(("/usr/bin", "/bin"))


def perturbation_set(folder: Path, layout: dict) -> tuple[Perturbation, ...]:
    """The perturbations of a production: the cell's data file, or this
    corpus's set (read at call time, so a test may swap PERTURBATIONS)."""
    return perturbation_set_module.select(folder, layout, PERTURBATIONS)


def check_gates(perts: tuple[Perturbation, ...]) -> None:
    """Every expected gate is one the validator implements (v0.6.0): a gate of
    the domain, or a typo, used to come out MISSED (exit 1) for a gate this
    script never ran; it is a tool failure. A domain gate's sensitivity is the
    cell's own (its mutants), not a perturbation of a document."""
    known = (*validator.BUILTIN_GATES, *validator.GLOBAL_GATES)
    unknown = sorted({pert.gate for pert in perts if pert.gate not in known})
    if unknown:
        raise ToolFailure(f"perturbations name gates the validator does not implement: "
                          f"{', '.join(unknown)}; the sensitivity test perturbs documents, and "
                          "a domain gate's sensitivity is measured by the cell's own code")


@dataclass(frozen=True)
class Inputs:
    """The validator inputs every run forwards (absolute paths). --case is
    repeatable, as in the validator; --rubric-hash and --notes are optional
    there too, and the perturbation of their gate is not measured without
    them."""
    cases: tuple[Path, ...] = ()
    forbidden: Path | None = None
    registry: Path | None = None
    rubric_hash: Path | None = None
    notes: Path | None = None
    layout: Path | None = None
    # The registered priors the --case documents are identified as (v0.6.0).
    case_priors: tuple[str, ...] = ()
    # Replacements applied to every copy (path relative to the material, old,
    # new): the pin and the section commitments of a synthetic prior.
    patches: tuple[tuple[str, str, str], ...] = ()
    synthetic: tuple[tuple[str, str], ...] = ()  # (prior id, sha256 of its synthetic document)


def validator_command(folder: Path, inputs: Inputs) -> list[str]:
    command = [sys.executable, NO_BYTECODE_FLAG, str(VALIDATOR), "--folder", str(folder)]
    for case in inputs.cases:
        command += ["--case", str(case)]
    for flag, value in (("--forbidden", inputs.forbidden), ("--registry", inputs.registry),
                        ("--rubric-hash", inputs.rubric_hash), ("--notes", inputs.notes),
                        ("--layout", inputs.layout)):
        if value is not None:
            command += [flag, str(value)]
    return command


def run_validator(folder: Path, inputs: Inputs) -> str:
    """The report of one validator run, read as UTF-8 whatever the console
    (v0.6.0: the child inherited a cp1252 console and died on '≥')."""
    env = dict(os.environ, PYTHONIOENCODING=validator.CHILD_ENCODING)
    proc = subprocess.run(validator_command(folder, inputs), capture_output=True, text=True,
                          encoding=validator.CHILD_ENCODING, env=env, check=False)
    if proc.returncode == EXIT_TOOL_FAILURE:
        raise ToolFailure("tool failure: " + proc.stderr.strip()[-300:])
    return proc.stdout


def caught(report: str, document: str, gate: str, expect: str = "fail") -> bool:
    return any(line.startswith(f"| `{document}` | `{gate}` |")
               and line.rstrip().endswith(f"| {expect} |")
               for line in report.splitlines())


def missing_input(pert: Perturbation, inputs: Inputs) -> bool:
    """True when the gate of the perturbation cannot run without an input
    that was not provided: the row is not measured, never caught."""
    return ((pert.needs_case and (not inputs.cases or inputs.registry is None))
            or (pert.prior and pert.prior not in inputs.case_priors)
            or (pert.needs_registry and inputs.registry is None)
            or (pert.needs_rubric_hash and inputs.rubric_hash is None)
            or (pert.needs_notes and inputs.notes is None))


def into_copy(path: Path | None, folder: Path, copy: Path) -> Path | None:
    """A path inside the folder, mapped to the same place in its copy (so a
    perturbation of that file reaches the run); any other path unchanged."""
    if path is None:
        return None
    try:
        return copy / path.relative_to(folder)
    except ValueError:
        return path


def copy_inputs(root: Path, copy_root: Path, inputs: Inputs) -> Inputs:
    """The inputs of a run on the copy of the material: the registry, the
    rubric hash, the note ledger and the layout map into the copy when they
    live in the material (so the registry is measured, and perturbable, in
    the copy); the --case documents stay the originals, never perturbed."""
    return dataclasses.replace(inputs, registry=into_copy(inputs.registry, root, copy_root),
                               rubric_hash=into_copy(inputs.rubric_hash, root, copy_root),
                               notes=into_copy(inputs.notes, root, copy_root),
                               layout=into_copy(inputs.layout, root, copy_root))


def external_domain_inputs(folder: Path, layout: dict, material: Path) -> list[tuple[str, Path]]:
    """List declared result inputs outside the copied material, by relative name."""
    external: list[tuple[str, Path]] = []
    for relative in layout.get("domain-results", []):
        result_path = folder / relative
        if not result_path.is_file():
            continue
        result = json.loads(result_path.read_text(encoding="utf-8"))
        for item in result.get("inputs", []):
            source = (folder / item["path"]).resolve()
            if source.is_file() and not source.is_relative_to(material):
                external.append((item["path"], source))
    return external


def copy_external_domain_inputs(
    folder: Path,
    layout: dict,
    material: Path,
    copy_root: Path,
    copy: Path,
) -> None:
    """Mirror external inputs inside the copy and rebase only copied results."""
    mirrors: dict[str, str] = {}
    for _, source in external_domain_inputs(folder, layout, material):
        key = validator.sha256_text(str(source))
        target = copy_root / "_domain-inputs" / key / source.name
        target.parent.mkdir(parents=True, exist_ok=True)
        if not target.exists():
            shutil.copy2(source, target)
        mirrors[str(source)] = os.path.relpath(target, copy)
    for relative in layout.get("domain-results", []):
        if not (folder / relative).is_file():
            continue
        result_path = copy / relative
        result = json.loads(result_path.read_text(encoding="utf-8"))
        for item in result.get("inputs", []):
            source = str((folder / item["path"]).resolve())
            if source in mirrors:
                item["path"] = mirrors[source]
        result_path.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")


def material_root(folder: Path, layout: dict, registry: Path | None) -> Path:
    """The material a folder belongs to (v0.6.0): the deepest folder that
    contains the production folder, every literal '../' path of its artifact
    table and its registry. The copy used to be the folder alone, so every
    perturbed run lost the documents above it while the baseline had them."""
    _, artifacts = validator.load_control_documents(folder, layout)
    reached = [folder] + [(folder / p).resolve() for art in artifacts.values()
                          for p in art.files if p.startswith("../")]
    if registry is not None:
        reached.append(registry.resolve())
    return Path(os.path.commonpath([str(p) for p in reached]))


def untracked_note_state(text: str, notes_path: Path) -> str:
    """Inject a genuinely untracked note with a valid append-only hash chain."""
    notes = json.loads(notes_path.read_text(encoding="utf-8"))
    lines = [line for line in text.splitlines() if line.strip()]
    entry = {
        "ref": f"notes:{len(notes) + 1}",
        "status": "open",
        "summary": "State without a corresponding note.",
        "opened_in": "v1",
        "prev": validator.chain_prev(lines, len(lines)),
    }
    return "\n".join(lines + [json.dumps(entry, ensure_ascii=False)]) + "\n"


def _relative_under(candidate: Path, root: Path) -> Path | None:
    """Return the component-wise relative path when candidate is under root."""
    try:
        return candidate.relative_to(root)
    except ValueError:
        return None


def _validate_roots(old_root: Path, new_root: Path, source_material: Path) -> tuple[Path, Path, Path]:
    """Resolve the three clone classification roots in one place."""
    if source_material is None:
        raise ClonePathError("source_material is required for clone relocation")
    return (Path(old_root).resolve(), Path(new_root).resolve(),
            Path(source_material).resolve())


def clone_absolute_path(raw: object, label: str) -> Path:
    """Validate one absolute normalized path string for clone relocation."""
    if not isinstance(raw, str) or not raw or "\\" in raw or "\x00" in raw:
        raise ClonePathError(f"{label}: unsafe path {raw!r}")
    if not raw.startswith("/") or raw.endswith("/") or "//" in raw:
        raise ClonePathError(f"{label}: path is not absolute normalized: {raw!r}")
    if any(segment in ("", ".", "..") for segment in raw.split("/")[1:]):
        raise ClonePathError(f"{label}: path contains traversal segments: {raw!r}")
    if os.path.normpath(raw) != raw:
        raise ClonePathError(f"{label}: path is not absolute normalized: {raw!r}")
    return Path(raw)


def map_clone_path(raw: object, old_root: Path, new_root: Path, label: str,
                   *, source_material: Path) -> str:
    """Map one path component-wise under old_root; reject leaks and clone-root aliases."""
    candidate = clone_absolute_path(raw, label)
    old, new, material = _validate_roots(old_root, new_root, source_material)
    if candidate == old:
        return str(new)
    relative = _relative_under(candidate, old)
    if relative is not None:
        return str(new / relative)
    if _relative_under(candidate, new) is not None:
        raise ClonePathError(f"{label}: path already lies under the clone root: {candidate}")
    if _relative_under(candidate, material) is not None:
        raise ClonePathError(
            f"{label}: path lies under source material outside the replay bundle: {candidate}")
    return str(candidate)


def _map_into_clone(raw: object, old_root: Path, new_root: Path, source_material: Path,
                    label: str) -> str:
    """Map a path-bearing field and require the result to stay under new_root."""
    mapped = map_clone_path(raw, old_root, new_root, label, source_material=source_material)
    mapped_path = clone_absolute_path(mapped, label)
    if _relative_under(mapped_path, Path(new_root).resolve()) is None:
        raise ClonePathError(f"{label}: path is outside the clone root: {mapped_path}")
    return mapped


def _rewrite_argument(item: str, old_root: Path, new_root: Path, source_material: Path,
                      label: str) -> str:
    """Validate one command argument, mapping only proven clone paths."""
    if item.startswith("/"):
        return _map_into_clone(item, old_root, new_root, source_material, label)
    if item.startswith("--") and "=" in item:
        name, value = item.split("=", 1)
        if any(segment in (".", "..") for segment in value.split("/")):
            raise ClonePathError(f"{label}: attached value contains traversal: {item!r}")
        if value.startswith("/"):
            mapped = _map_into_clone(value, old_root, new_root, source_material,
                                     f"{label} {name}")
            return f"{name}={mapped}"
        return item
    if "/" in item or item in (".", ".."):
        raise ClonePathError(f"{label}: relative path-like argument is not allowed: {item!r}")
    return item


def rewrite_clone_paths(items: object, old_root: Path, new_root: Path, label: str,
                        *, source_material: Path) -> list[str]:
    """Map absolute path arguments/templates under the relocated bundle root."""
    if not isinstance(items, list):
        raise ClonePathError(f"{label}: expected a list of arguments")
    rewritten = []
    for index, item in enumerate(items):
        if not isinstance(item, str):
            raise ClonePathError(f"{label}[{index}]: expected a string argument")
        rewritten.append(_rewrite_argument(item, old_root, new_root, source_material,
                                           f"{label}[{index}]"))
    return rewritten


def _rewrite_path_list(value: str, old_root: Path, new_root: Path, source_material: Path,
                       label: str, *, allow_system: bool) -> str:
    """Rewrite one colon-separated PATH-like list with explicit system entries."""
    entries = value.split(":")
    if any(not entry for entry in entries):
        raise ClonePathError(f"{label}: path list contains an empty entry")
    rewritten = []
    for entry in entries:
        if allow_system and entry in SYSTEM_PATH_ENTRIES:
            rewritten.append(entry)
        elif not entry.startswith("/"):
            raise ClonePathError(f"{label}: path entry is not absolute: {entry!r}")
        else:
            rewritten.append(_map_into_clone(entry, old_root, new_root, source_material, label))
    return ":".join(rewritten)


def rewrite_clone_environment(environment: object, old_root: Path, new_root: Path,
                              label: str, *, source_material: Path) -> dict:
    """Validate environment shape and map only PATH and PYTHONPATH entries."""
    if not isinstance(environment, dict):
        raise ClonePathError(f"{label}: environment has to be a string mapping")
    for key, value in environment.items():
        if not isinstance(key, str) or not isinstance(value, str):
            raise ClonePathError(f"{label}: environment has to be a string-to-string mapping")
    rewritten = dict(environment)
    if "PATH" in rewritten:
        rewritten["PATH"] = _rewrite_path_list(rewritten["PATH"], old_root, new_root,
                                               source_material, f"{label}.PATH", allow_system=True)
    if "PYTHONPATH" in rewritten:
        rewritten["PYTHONPATH"] = _rewrite_path_list(
            rewritten["PYTHONPATH"], old_root, new_root, source_material,
            f"{label}.PYTHONPATH", allow_system=False)
    return rewritten


def rewrite_clone_outputs(outputs: object, old_root: Path, new_root: Path,
                          label: str, *, source_material: Path) -> list:
    """Map recorded output paths and preserve every other field deep-copied."""
    if not isinstance(outputs, list):
        raise ClonePathError(f"{label}: outputs has to be a list")
    rewritten = []
    for index, output in enumerate(outputs):
        if not isinstance(output, dict) or "path" not in output:
            raise ClonePathError(f"{label}[{index}]: output needs an object with 'path'")
        item = copy.deepcopy(output)
        item["path"] = _map_into_clone(output["path"], old_root, new_root, source_material,
                                       f"{label}[{index}].path")
        rewritten.append(item)
    return rewritten


def _external_executable(program: Path, label: str) -> None:
    """Allow an external argv0 only when it is an existing executable file."""
    if not program.is_file() or not os.access(program, os.X_OK):
        raise ClonePathError(
            f"{label}: external executable is not an existing executable file: {program}")


def _rewrite_argv0(raw: object, old_root: Path, new_root: Path, source_material: Path,
                   label: str) -> str:
    """Validate argv[0] as a mapped bundle path or a real system executable."""
    candidate = clone_absolute_path(raw, label)
    old, new, material = _validate_roots(old_root, new_root, source_material)
    if candidate == old or _relative_under(candidate, old) is not None:
        return _map_into_clone(raw, old, new, material, label)
    if _relative_under(candidate, new) is not None:
        raise ClonePathError(f"{label}: path already lies under the clone root: {candidate}")
    if _relative_under(candidate, material) is not None:
        raise ClonePathError(
            f"{label}: path lies under source material outside the replay bundle: {candidate}")
    _external_executable(candidate, label)
    return str(candidate)


def _validate_template(template: object, argv: list[str], new_root: Path, label: str) -> None:
    """Validate template_argv expansion against the rewritten argv."""
    if not isinstance(template, list) or len(template) != len(argv):
        raise ClonePathError(f"{label}: template_argv has to match argv length")
    for index, item in enumerate(template):
        if not isinstance(item, str):
            raise ClonePathError(f"{label}[{index}]: template entry has to be a string")
        expanded = item.replace("{bundle}", str(new_root))
        if "{" in expanded or "}" in expanded:
            raise ClonePathError(f"{label}[{index}]: template entry has an unresolved placeholder")
        if expanded != argv[index]:
            raise ClonePathError(f"{label}[{index}]: template entry does not match rewritten argv")


def rewrite_clone_command(command: object, old_root: Path, new_root: Path, index: int,
                          *, source_material: Path) -> dict:
    """Validate and relocate every path-bearing field of one replay command."""
    if not isinstance(command, dict):
        raise ClonePathError(f"replay command {index} has to be an object")
    label = f"replay command {index}"
    new = Path(new_root).resolve()
    rewritten = copy.deepcopy(command)
    if "cwd" not in rewritten:
        raise ClonePathError(f"{label}: missing required cwd")
    rewritten["cwd"] = _map_into_clone(rewritten["cwd"], old_root, new, source_material,
                                       f"{label} cwd")
    raw_argv = command.get("argv")
    if not isinstance(raw_argv, list) or not raw_argv:
        raise ClonePathError(f"{label}: argv has to be a non-empty list")
    program = _rewrite_argv0(raw_argv[0], old_root, new, source_material, f"{label} argv[0]")
    rest = rewrite_clone_paths(raw_argv[1:], old_root, new, f"{label} argv",
                               source_material=source_material)
    rewritten["argv"] = [program, *rest]
    if "template_argv" in rewritten:
        _validate_template(rewritten["template_argv"], rewritten["argv"], new,
                           f"{label} template_argv")
    if "environment" in rewritten:
        rewritten["environment"] = rewrite_clone_environment(
            rewritten["environment"], old_root, new, f"{label} environment",
            source_material=source_material)
    if "outputs" in rewritten:
        rewritten["outputs"] = rewrite_clone_outputs(
            rewritten["outputs"], old_root, new, f"{label} outputs",
            source_material=source_material)
    return rewritten


def rewrite_clone_record(data: dict, old_root: Path, new_root: Path, label: str,
                         *, source_material: Path) -> dict:
    """Relocate one replay record to the copied bundle without changing payloads."""
    if not isinstance(data, dict):
        raise ClonePathError(f"{label}: replay record has to be an object")
    old = Path(old_root).resolve()
    new = Path(new_root).resolve()
    existing = clone_absolute_path(data.get("isolated_root"), f"{label} isolated_root")
    if existing != old:
        raise ClonePathError(f"{label} isolated_root {existing} differs from source root {old}")
    rewritten = copy.deepcopy(data)
    rewritten["isolated_root"] = str(new)
    if "commands" in rewritten:
        if not isinstance(rewritten["commands"], list):
            raise ClonePathError(f"{label}: commands has to be a list")
        rewritten["commands"] = [
            rewrite_clone_command(command, old, new, index, source_material=source_material)
            for index, command in enumerate(rewritten["commands"])]
    return rewritten


def _expanded_replay_pattern(layout: object) -> str:
    """Validate layout and expand the declared audit-replay relative pattern."""
    if not isinstance(layout, dict):
        raise ClonePathError("layout has to be a JSON object")
    artifacts = layout.get("artifacts")
    if not isinstance(artifacts, dict):
        raise ClonePathError("layout.artifacts has to be an object")
    pattern = artifacts.get("audit-replay")
    if not isinstance(pattern, str) or not pattern.strip():
        raise ClonePathError("layout.artifacts.audit-replay has to be a nonempty string")
    if "\\" in pattern or "\x00" in pattern or pattern.startswith("/"):
        raise ClonePathError(f"layout replay pattern is unsafe: {pattern!r}")
    expanded = pattern
    if "{version}" in pattern:
        version = layout.get("version-label")
        if not isinstance(version, str) or not version.strip():
            raise ClonePathError("layout version-label is required for the {version} placeholder")
        if "/" in version or "\\" in version or "\x00" in version:
            raise ClonePathError(f"layout version-label is unsafe: {version!r}")
        expanded = pattern.replace("{version}", version)
    if "{" in expanded or "}" in expanded:
        raise ClonePathError(f"layout replay pattern has unknown placeholder: {expanded!r}")
    if "\\" in expanded or "\x00" in expanded or expanded.startswith("/"):
        raise ClonePathError(f"layout replay pattern is unsafe: {expanded!r}")
    return expanded


def _check_no_symlink_components(base: Path, target: Path, label: str) -> None:
    """Reject a target outside base or reached through an existing symlink component."""
    relative = _relative_under(target, base)
    if relative is None:
        raise ClonePathError(f"{label} is outside the allowed root: {target}")
    current = base
    for part in relative.parts:
        current = current / part
        if current.is_symlink():
            raise ClonePathError(f"{label} is reached through a symlink: {current}")


def _rewritten_destination_paths(record: dict) -> list[str]:
    """Collect the absolute destination paths of one validated clone record."""
    paths = [record["isolated_root"]]
    for command in record.get("commands", []):
        paths.append(command["cwd"])
        for item in command["argv"][1:]:
            if item.startswith("/"):
                paths.append(item)
            elif item.startswith("--") and "=" in item:
                value = item.split("=", 1)[1]
                if value.startswith("/"):
                    paths.append(value)
        environment = command.get("environment", {})
        for key in ("PATH", "PYTHONPATH"):
            if key in environment:
                paths.extend(entry for entry in environment[key].split(":") if entry.startswith("/"))
        paths.extend(output["path"] for output in command.get("outputs", []))
    return paths


def _check_destination_paths(record: dict, copy_root: Path, label: str) -> None:
    """Reject mapped destinations reached through any symlink under the copy root."""
    for value in _rewritten_destination_paths(record):
        candidate = Path(value)
        if _relative_under(candidate, copy_root) is not None:
            _check_no_symlink_components(copy_root, candidate, f"{label} destination")


def _validated_clone_record(record_path: Path, copy_root: Path, root: Path
                            ) -> tuple[Path, dict]:
    """Validate one copied replay record and return its fully rewritten object."""
    _check_no_symlink_components(copy_root, record_path, "replay clone record")
    if record_path.is_symlink():
        raise ClonePathError(f"replay clone record is a symlink: {record_path}")
    if not record_path.parent.is_dir() or not record_path.is_file():
        raise ClonePathError(f"replay clone record is not a regular file: {record_path}")
    relative = _relative_under(record_path, copy_root)
    if relative is None:
        raise ClonePathError(f"replay clone record is outside copy root: {record_path}")
    source_bundle = Path(os.path.normpath(str(root / relative.parent / "bundle")))
    if _relative_under(source_bundle, root) is None:
        raise ClonePathError(f"source replay bundle is outside source material: {source_bundle}")
    _check_no_symlink_components(root, source_bundle, "source replay bundle")
    if not source_bundle.is_dir():
        raise ClonePathError(f"source replay bundle is absent or not a directory: {source_bundle}")
    try:
        data = json.loads(record_path.read_text(encoding="utf-8"))
    except (OSError, UnicodeDecodeError, json.JSONDecodeError) as exc:
        raise ClonePathError(f"{relative}: could not read replay record: {exc}") from exc
    if not isinstance(data, dict):
        raise ClonePathError(f"{relative}: replay record has to be an object")
    old_path = clone_absolute_path(data.get("isolated_root"), f"{relative} isolated_root")
    if old_path != source_bundle:
        raise ClonePathError(f"{relative} isolated_root {old_path} differs from source "
                             f"root {source_bundle}")
    new_bundle = Path(os.path.normpath(str(copy_root / relative.parent / "bundle")))
    _check_no_symlink_components(copy_root, new_bundle, f"{relative} destination bundle")
    rewritten = rewrite_clone_record(data, old_path, new_bundle, relative.as_posix(),
                                     source_material=root)
    _check_destination_paths(rewritten, copy_root, relative.as_posix())
    return record_path, rewritten


def _write_clone_record(record_path: Path, rewritten: dict, copy_root: Path) -> None:
    """Write one already validated record, asserting containment immediately before."""
    if record_path.is_symlink() or _relative_under(record_path.resolve(), copy_root) is None:
        raise ClonePathError(f"refusing to write clone record outside copy root: {record_path}")
    _check_no_symlink_components(copy_root, record_path, "replay clone record")
    record_path.write_text(json.dumps(rewritten, ensure_ascii=False, indent=2) + "\n",
                           encoding="utf-8")


def rewrite_replay_copies(copy_root: Path, root: Path, copy: Path, layout: dict) -> None:
    """Relocate replay records inside a copied material tree before mutation."""
    pattern = _expanded_replay_pattern(layout)
    copy_root_resolved = Path(copy_root).resolve()
    root_resolved = Path(root).resolve()
    if not copy_root_resolved.is_dir():
        raise ClonePathError(f"copy root is not a directory: {copy_root_resolved}")
    if not root_resolved.is_dir():
        raise ClonePathError(f"source material root is not a directory: {root_resolved}")
    copy_resolved = Path(copy).resolve()
    if _relative_under(copy_resolved, copy_root_resolved) is None:
        raise ClonePathError(f"copy folder is outside copy root: {copy_resolved}")
    replay_root = Path(os.path.normpath(str(copy_resolved / pattern)))
    if _relative_under(replay_root, copy_root_resolved) is None:
        raise ClonePathError(f"replay root escapes copied material: {replay_root}")
    _check_no_symlink_components(copy_root_resolved, replay_root, "replay root")
    if not replay_root.is_dir():
        raise ClonePathError(f"replay root is absent or not a directory: {replay_root}")
    pending = [_validated_clone_record(record_path, copy_root_resolved, root_resolved)
               for record_path in sorted(replay_root.rglob("replay.json"))]
    for record_path, rewritten in pending:
        _write_clone_record(record_path, rewritten, copy_root_resolved)


def apply(target: Path, pert: Perturbation) -> None:
    """Inject the defect into the copied document (replace once, or delete)."""
    if pert.delete:
        if not target.is_file():
            raise ToolFailure(f"the document of the perturbation '{pert.name}' does not exist: "
                              f"{pert.document}")
        target.unlink()
        return
    text = target.read_text(encoding="utf-8")
    if pert.name == "untracked-note-state inserted":
        rendered = untracked_note_state(text, target.parents[1] / "open-notes.json")
        target.write_text(rendered, encoding="utf-8")
        return
    if pert.old not in text:
        raise ToolFailure(f"locator of the perturbation '{pert.name}' not found in {pert.document}")
    target.write_text(text.replace(pert.old, pert.new, 1), encoding="utf-8")


COPY_IGNORED = (".git", "__pycache__", ".pytest_cache")


def inject(folder: Path, root: Path, work: Path, pert: Perturbation | None, inputs: Inputs) -> str:
    """Return the validator report on a copy of the material with one defect
    injected into its copy of the folder (the work folder, when it lies inside
    the material, is not copied into itself)."""
    def ignored(directory: str, names: list[str]) -> list[str]:
        return [n for n in names if n in COPY_IGNORED
                or (Path(directory) / n).resolve() == work.resolve()]
    with tempfile.TemporaryDirectory(dir=work) as tmp:
        copy_root = Path(tmp) / "copy"
        shutil.copytree(root, copy_root, ignore=ignored)
        copy = copy_root / folder.relative_to(root)
        for rel, old, new in inputs.patches:
            target = copy_root / rel
            target.write_text(target.read_text(encoding="utf-8").replace(old, new), encoding="utf-8")
        layout = json.loads(inputs.layout.read_text(encoding="utf-8")) if inputs.layout else validator.DEFAULT_LAYOUT
        rewrite_replay_copies(copy_root, root, copy, layout)
        if pert is not None:
            apply(copy / pert.document, pert)
        copy_external_domain_inputs(folder, layout, root, copy_root, copy)
        return run_validator(copy, copy_inputs(root, copy_root, inputs))


def provenance_header(folder: Path, layout: dict, perts: tuple[Perturbation, ...]) -> str:
    """The provenance of this report (since v0.3.0): the sha256 of
    the validator that ran it, of the gate section and of the canon it was
    made against (since v0.5.0: the inputs that define what is measured), and
    the ids and count of the perturbations, so the p-sensitivity gate can
    refuse a report this instrument cannot have produced."""
    sha = validator.content_digest(VALIDATOR.resolve())
    digests = validator.provenance_inputs(folder, layout)
    ids = ", ".join(pert.name for pert in perts)
    return (f"validator sha256: {sha}\ngates sha256: {digests['gates']}\n"
            f"canon sha256: {digests['canon']}\nmap sha256: {digests['map']}\n"
            f"perturbations: {len(perts)} ({ids})\n")


def case_lines(inputs: Inputs, folder: Path, layout: dict) -> str:
    """The prior documents the report was made with (v0.6.0, rework): one
    line 'case sha256: <id> <sha256>' per --case document identified as a
    registered prior, synthetic ones included, computed, never declared;
    'case sha256: none' without any. The validator compares each sha256 with
    the pin of the registry, so a synthetic prior is told by its hash. Since
    the closing pass, one line 'case attestation: <id> <sha256>' per document
    too, over its text and the provenance, which only its holder computes."""
    pins = {}
    if inputs.registry is not None:
        pins = {i.get("sha256"): i["id"] for i in validator.load_registry(inputs.registry)["instances"]
                if i.get("status") == validator.EXECUTED}
    pins.update({sha: pid for pid, sha in inputs.synthetic})
    texts = {validator.sha256_text(t): t for t in (validator.read(c) for c in inputs.cases)}
    found = sorted((pins[d], d) for d in texts if d in pins)
    if not found:
        return "case sha256: none\n"
    digests = validator.provenance_inputs(folder, layout)
    sha = validator.content_digest(VALIDATOR.resolve())
    return ("".join(f"case sha256: {pid} {d}\n" for pid, d in found)
            + "".join(f"case attestation: {pid} "
                      f"{validator.case_attestation(texts[d], digests, sha)}\n" for pid, d in found))


def report_results(report: str) -> dict[tuple[str, str], frozenset[str]]:
    """The results of every (document, gate) row of a validator report."""
    results: dict[tuple[str, str], set[str]] = {}
    for line in report.splitlines():
        m = REPORT_ROW.match(line)
        if m:
            results.setdefault((m.group(1), m.group(2)), set()).add(m.group(3))
    return {key: frozenset(value) for key, value in results.items()}


@dataclass(frozen=True)
class ReportNote:
    """One parsed Notes-table row of a validator report."""
    target: str
    severity: str
    text: str
    evidence: str


REPORT_NOTE_ROW = re.compile(
    r"^\| `([^`]+)` \| (blocking|high|medium|low) \| (.+) \| `([^`]+)` \|$"
)


def report_notes(report: str) -> tuple[ReportNote, ...]:
    """Parse the validator report's Notes table, preserving its exact text."""
    notes: list[ReportNote] = []
    in_notes = False
    for line in report.splitlines():
        if line.strip() == "## Notes":
            in_notes = True
            continue
        if not in_notes:
            continue
        if line.startswith("## "):
            break
        match = REPORT_NOTE_ROW.match(line)
        if match:
            notes.append(ReportNote(match.group(1), match.group(2),
                                    match.group(3), match.group(4)))
    return tuple(notes)


def expected_finding_observed(notes: tuple[ReportNote, ...], document: str,
                              gate: str, finding: str) -> bool:
    """True only for the exact target document and finding identity."""
    expected_text = f"{gate}: {finding}"
    return any(note.evidence == document and note.text == expected_text for note in notes)


def expected_cross_row_observed(baseline: dict, perturbed: dict, pert: Perturbation,
                                notes: tuple[ReportNote, ...]) -> bool:
    """True only when the declared secondary row moves pass->fail with its note."""
    cross = pert.expected_cross_row
    if cross is None:
        return False
    key = (cross.document, cross.gate)
    if baseline.get(key) != frozenset({"pass"}):
        return False
    if perturbed.get(key) != frozenset({"fail"}):
        return False
    return expected_finding_observed(notes, cross.document, cross.gate, cross.reason)


def noisy_rows(baseline: dict, perturbed: dict, pert: Perturbation,
               notes: tuple[ReportNote, ...] = ()) -> list[str]:
    """The rows whose result the perturbation changed besides its own
    (v0.6.0, specificity). Not counted: the expected row; the p-sensitivity
    row, which reads the provenance an edit of an input pins on purpose, and
    its other name p-sensitivity-synthetic (rework of v0.6.0: a perturbed pin
    makes the recorded case read as synthetic); and the rows of a document
    that left the report (deleted or unmapped)."""
    present = {doc for doc, _ in perturbed}
    declared = {gate.strip() for gate in pert.also.split(",") if gate.strip()}
    cross = pert.expected_cross_row
    cross_key = (cross.document, cross.gate) if cross is not None else None
    cross_ok = (cross is not None
                and expected_cross_row_observed(baseline, perturbed, pert, notes))
    out = []
    for key in sorted(set(baseline) | set(perturbed)):
        doc, gate = key
        if key == (pert.document, pert.gate) or gate in declared \
                or gate in (validator.SENSITIVITY_GATE, validator.SYNTHETIC_GATE):
            continue
        if cross_ok and key == cross_key:
            continue
        if key not in perturbed and (doc not in present or (pert.delete and doc == pert.document)):
            continue
        if baseline.get(key) != perturbed.get(key):
            out.append(f"`{doc}` `{gate}`")
    return out


@dataclass
class Outcome:
    """What a sensitivity run measured (v0.6.0 adds the noise and the pairs)."""
    rows: list[str] = dataclasses.field(default_factory=list)
    caught: int = 0
    measured: int = 0
    not_measured: int = 0
    noisy: list[tuple[str, list[str]]] = dataclasses.field(default_factory=list)
    pairs_covered: int = 0
    pairs_total: int = 0
    declared: list[tuple[str, str]] = dataclasses.field(default_factory=list)
    cross_row_missing: list[tuple[str, str]] = dataclasses.field(default_factory=list)
    cross_row_declared: list[tuple[str, str]] = dataclasses.field(default_factory=list)


def render(header: str, outcome: Outcome) -> str:
    out = [OUTPUT_HEADING, "", *header.splitlines(), "",
           "Generated by `sensitivity.py`: each row injects one known defect into a copy of",
           "the material and checks that the expected gate fails on the expected document (or,",
           "for a defect that empties what the gate reads, is pending there), and did not",
           "before the injection. A row whose gate needs an input that was not provided is",
           "not measured. A perturbation is noisy when another row of the report changed its",
           "result; the pairs are the (document, gate) rows of the baseline report that at",
           "least one measured perturbation targets.", "",
           "| Perturbation | Document | Expected gate | Result |", "| --- | --- | --- | --- |",
           *outcome.rows, "", f"Caught {outcome.caught} of {outcome.measured}."]
    if outcome.not_measured:
        out.append(f"Not measured: {outcome.not_measured}.")
    out += [f"Noisy: {len(outcome.noisy)} of {outcome.measured}.",
            f"Pairs covered: {outcome.pairs_covered} of {outcome.pairs_total}."]
    for name, rows in outcome.noisy:
        out.append(f"- noisy: {name} also changed {', '.join(rows)}")
    for name, gates in outcome.declared:
        out.append(f"- declared: {name} also reaches {gates} by design")
    for name, row in outcome.cross_row_declared:
        out.append(f"- declared cross row: {name} expects {row}")
    for name, row in outcome.cross_row_missing:
        out.append(f"- missing cross row: {name} expected {row}")
    return "\n".join(out) + "\n"


def clean_outcome(outcome: Outcome) -> bool:
    """A series is clean only without misses, noise or missing cross rows."""
    return (outcome.caught == outcome.measured and not outcome.noisy
            and not outcome.cross_row_missing)


def resolve_output(output: Path | None, folder: Path, layout: dict | None = None) -> Path:
    """The report's write path (v0.2.3): an explicit --output passes through
    unchanged; without one, the report goes where the layout key
    artifacts.sensitivity points, under the folder (v0.5.0; the corpus
    default is 80-validator/sensitivity.md), never to the caller's working
    directory."""
    if output is not None:
        return output
    return folder / (layout["artifacts"]["sensitivity"] if layout else SENSITIVITY_DEFAULT)


def parse_args(argv: list[str] | None) -> argparse.Namespace:
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0], allow_abbrev=False)
    p.add_argument("--folder", type=Path, default=Path("."),
                   help="production folder to copy and perturb (default: the current folder)")
    p.add_argument("--case", type=Path, action="append",
                   help="prior method document, repeatable as in the validator; without "
                        "any, the rows that need a prior are not measured")
    p.add_argument("--forbidden", type=Path, help="list of forbidden identifiers, one per line")
    p.add_argument("--registry", type=Path,
                   help="instance registry; default is ../instances/registry.json relative "
                        "to the folder, when present")
    p.add_argument("--rubric-hash", type=Path,
                   help="frozen sha256 of the rubric, forwarded to the validator; without "
                        "it, the p-frozen-rubric row is not measured")
    p.add_argument("--notes", type=Path,
                   help="note ledger, forwarded to the validator; without it, the p-notes "
                        "row is not measured")
    p.add_argument("--work", type=Path, default=None,
                   help="scratch folder for the copies (default: a temporary folder)")
    p.add_argument("--output", type=Path, default=None,
                   help="where the report is written (default: the layout key "
                        "artifacts.sensitivity relative to the folder)")
    p.add_argument("--synthetic-prior", action="append", default=[],
                   help="an executed prior whose method document you do not have: "
                        "a synthetic document is generated from the "
                        "canon's recorded facts and pinned in the copies only, so the rows "
                        "that need it are measured; the report says so (v0.6.0)")
    p.add_argument("--layout", type=Path,
                   help="the cell's layout.json, as in the validator; it also names the "
                        "cell's perturbation file (artifacts.perturbations)")
    return p.parse_args(argv)


def resolve_inputs(args: argparse.Namespace, folder: Path, layout: dict) -> Inputs:
    """Absolute paths of every input; the registry defaults to the one the
    layout names (next to the corpus folder, or a cell's own), when present."""
    def absolute(path: Path | None) -> Path | None:
        return None if path is None else path.resolve()
    registry = args.registry
    if registry is None:
        candidate = folder / layout["registry"]
        registry = candidate if candidate.exists() else None
    cases = tuple(path.resolve() for path in args.case or [])
    return Inputs(cases, absolute(args.forbidden), absolute(registry), absolute(args.rubric_hash),
                  absolute(args.notes), absolute(args.layout), case_priors(cases, registry))


def case_priors(cases: tuple[Path, ...], registry: Path | None) -> tuple[str, ...]:
    """The ids of the executed priors the --case documents are pinned as,
    by the validator's own reading of a document and of the registry."""
    if registry is None:
        return ()
    pins = {inst.get("sha256"): inst["id"] for inst in validator.load_registry(registry)["instances"]
            if inst.get("status") == validator.EXECUTED}
    digests = {validator.sha256_text(validator.read(case)) for case in cases}
    return tuple(sorted(pins[d] for d in digests if d in pins))


# The headings of a synthetic document when the registry declares no
# 'heading_style' for the prior: a numbered section and a numbered step.
DEFAULT_HEADINGS = {"section": "## {label}", "subsection": "### {label}", "step": "## {label}"}


def synthetic_document(folder: Path, layout: dict, prior_id: str, number_format: str,
                       headings: dict | None = None) -> str:
    """A method document for a prior whose real one is owner-held (v0.6.0):
    one numbered section per label the canon's recorded facts of that prior
    cite, or the marked units of the material reference, holding the numbers
    of its rows written in the prior's number format. Since the rework of
    v0.6.0 each heading is written in the style the registry declares for
    the real document ('heading_style': a section, a subsection, a step),
    so a reader that stops reading that style fails on the synthetic too.
    It lets the rows that need the prior be measured in a clone; it proves
    nothing about the real document, which only the owner can check."""
    canon, artifacts = validator.load_control_documents(folder, layout)
    sections: dict[str, list[str]] = {}
    for fact in validator.facts_of(prior_id, canon.recorded_facts):
        for label in fact.sections:
            sections.setdefault(label, []).extend(fact.numbers)
    steps = step_labels(validator.read(folder / layout["artifacts"]["canon"]))
    for gate, doc in validator.gate_map_pairs(folder, artifacts):
        if gate != "p-prior":
            continue
        text = validator.strip_fences_and_links(validator.read(folder / doc))
        for _, unit in validator.text_units(text):
            if prior_id in validator.prior_ids(validator.strip_code(unit)):
                opened = validator.open_code_spans(unit)
                steps |= step_labels(opened)
                for label in validator.section_references(opened)[0]:
                    sections.setdefault(label, [])
    comma = number_format == "comma-decimal"
    style = {**DEFAULT_HEADINGS, **(headings or {})}
    body = [heading_line(label, label in steps, style) + "\n\nNumbers: "
            + " ; ".join(n.replace(".", ",") if comma else n for n in nums) + "\n"
            for label, nums in sorted(sections.items())]
    return f"# Synthetic method document of {prior_id}\n\n" + "\n".join(body)


def step_labels(text: str) -> set[str]:
    """The labels a text cites as steps ('step 15', 'steps 13 and 14')."""
    return {label for m in validator.SECTION_REF.finditer(text)
            if m.group(0).lower().startswith("step")
            for label in validator.SECTION_TOKEN.findall(m.group(1))}


def heading_line(label: str, is_step: bool, style: dict) -> str:
    """The heading of one synthetic section in the real document's style."""
    kind = "step" if is_step else "subsection" if "." in label else "section"
    return style[kind].format(label=label) + " Section"


def with_synthetic_prior(folder: Path, root: Path, layout: dict, inputs: Inputs,
                         prior_id: str, work: Path) -> Inputs:
    """The inputs with a synthetic document standing for an owner-held prior:
    passed as --case, and its sha256 and section digests patched into every
    copy's registry and canon (never into the material itself)."""
    if inputs.registry is None:
        raise ToolFailure("--synthetic-prior needs the registry")
    entry = next((i for i in validator.load_registry(inputs.registry)["instances"]
                  if i.get("id") == prior_id and i.get("status") == validator.EXECUTED), None)
    if entry is None or not entry.get("sha256"):
        raise ToolFailure(f"--synthetic-prior: '{prior_id}' is no executed, pinned prior")
    text = synthetic_document(folder, layout, prior_id, entry.get("number_format", ""),
                              entry.get("heading_style"))
    path = work / f"synthetic-{prior_id}.md"
    path.write_text(text, encoding="utf-8")
    digests = validator.section_digests(text)
    canon_rel = (folder / layout["artifacts"]["canon"]).relative_to(root).as_posix()
    canon = validator.load_control_documents(folder, layout)[0]
    patches = [(inputs.registry.relative_to(root).as_posix(), entry["sha256"],
                validator.sha256_text(text))]
    patches += [(canon_rel, row.sha256, digests.get(row.section, "0" * 64))
                for row in canon.section_commitments if row.prior_id == prior_id]
    return dataclasses.replace(inputs, cases=inputs.cases + (path,),
                               case_priors=tuple(sorted({*inputs.case_priors, prior_id})),
                               patches=inputs.patches + tuple(patches),
                               synthetic=inputs.synthetic + ((prior_id, validator.sha256_text(text)),))


def target_caught(report: str, baseline_report: str, pert: Perturbation,
                  notes: tuple[ReportNote, ...]) -> bool:
    """The target row flips, with exact expected_finding when declared."""
    if not caught(report, pert.document, pert.gate, pert.expect):
        return False
    if caught(baseline_report, pert.document, pert.gate, pert.expect):
        return False
    if pert.expected_finding:
        return expected_finding_observed(notes, pert.document, pert.gate,
                                         pert.expected_finding)
    return True


def record_cross_row(outcome: Outcome, baseline: dict, perturbed: dict,
                     pert: Perturbation, notes: tuple[ReportNote, ...]) -> None:
    """Record a declared exact cross row and whether it was observed."""
    cross = pert.expected_cross_row
    if cross is None:
        return
    row = f"`{cross.document}` `{cross.gate}`"
    outcome.cross_row_declared.append((pert.name, row))
    if not expected_cross_row_observed(baseline, perturbed, pert, notes):
        outcome.cross_row_missing.append((pert.name, row))


def measure(folder: Path, root: Path, work: Path, inputs: Inputs,
            perts: tuple[Perturbation, ...]) -> Outcome:
    """Run the baseline and every perturbation on a copy of the material."""
    # With a synthetic prior the baseline runs on a patched copy too.
    baseline_report = (inject(folder, root, work, None, inputs) if inputs.patches
                       else run_validator(folder, inputs))
    baseline = report_results(baseline_report)
    outcome, targeted = Outcome(), set()
    for pert in perts:
        row = f"| {pert.name} | `{pert.document}` | `{pert.gate}` |"
        if missing_input(pert, inputs):
            outcome.not_measured += 1
            outcome.rows.append(f"{row} not measured |")
            continue
        report = inject(folder, root, work, pert, inputs)
        notes = report_notes(report)
        perturbed = report_results(report)
        ok = target_caught(report, baseline_report, pert, notes)
        noise = noisy_rows(baseline, perturbed, pert, notes)
        if noise:
            outcome.noisy.append((pert.name, noise))
        if pert.also:
            outcome.declared.append((pert.name, pert.also))
        record_cross_row(outcome, baseline, perturbed, pert, notes)
        outcome.measured += 1
        outcome.caught += 1 if ok else 0
        targeted.add((pert.document, pert.gate))
        outcome.rows.append(f"{row} {'caught' if ok else 'MISSED'} |")
    pairs = {key for key in baseline if key[1] != validator.SENSITIVITY_GATE
             and not key[0].startswith(validator.MEASUREMENT_PREFIX)}
    outcome.pairs_covered, outcome.pairs_total = len(pairs & targeted), len(pairs)
    return outcome


def main(argv: list[str] | None = None) -> int:
    if sys.version_info < validator.MIN_PYTHON:
        print("sensitivity: Python 3.9 or later is required", file=sys.stderr)
        return EXIT_TOOL_FAILURE
    validator.utf8_streams()
    args = parse_args(argv)
    folder = args.folder.resolve()
    try:
        layout = validator.load_layout(args)
        perts = perturbation_set(folder, layout)
        check_gates(perts)
        inputs = resolve_inputs(args, folder, layout)
        root = material_root(folder, layout, inputs.registry)
        work = args.work.resolve() if args.work is not None else Path(tempfile.mkdtemp())
        work.mkdir(parents=True, exist_ok=True)
        for prior_id in args.synthetic_prior:
            inputs = with_synthetic_prior(folder, root, layout, inputs, prior_id, work)
        outcome = measure(folder, root, work, inputs, perts)
        # Inside the try (v0.2.3 rework): a write OSError is a tool failure
        # (exit 2), not a traceback with exit 1 ("missed").
        header = provenance_header(folder, layout, perts) + case_lines(inputs, folder, layout)
        resolve_output(args.output, folder, layout).write_text(render(header, outcome),
                                                               encoding="utf-8")
    except (ToolFailure, PerturbationDataError, validator.InputError, OSError,
            UnicodeDecodeError) as exc:
        print(f"sensitivity: {exc}", file=sys.stderr)
        return EXIT_TOOL_FAILURE
    if not perts:
        # v0.6.0: an empty set measured nothing; like a pending, never 0.
        print("sensitivity: Caught 0 of 0; the set is empty, nothing was measured", file=sys.stderr)
        return EXIT_EMPTY
    return EXIT_OK if clean_outcome(outcome) else EXIT_MISSED


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
