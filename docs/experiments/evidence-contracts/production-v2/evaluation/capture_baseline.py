"""Capture and verify the frozen evidence-contract baselines."""

from __future__ import annotations

import argparse
import hashlib
import importlib.util
import json
import os
import platform
import shutil
import subprocess
import sys
from pathlib import Path

EXPECTED_BASELINE = {"verified": 118, "cell": 78, "map": 40}
BASELINE_METADATA_FILES = frozenset({"metrics.json", "snapshot-sha256.txt"})
CORE_PRECHANGE_FILES = (
    "02-reflexive-application/80-validator/validator.py",
    "02-reflexive-application/80-validator/test_validator.py",
    "skills/cooperatio-teamwork/scripts/scaffold.py",
    "skills/cooperatio-teamwork/scripts/test_scaffold.py",
    "02-reflexive-application/05-contracts/domain-result.schema.json",
)
EVALUATION_ROOT = Path(__file__).resolve().parent
ANSWER_KEY_PATH = EVALUATION_ROOT / "answer-key.json"
T01_REVIEW_PATH = EVALUATION_ROOT / "task-reviews/A0-T01-review.json"
VERIFY_ROUND2_PATH = Path(
    "/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/verify-r2/verify_round2.py"
)
ROUND2_RESULTS_PATH = VERIFY_ROUND2_PATH.with_name("results.json")
OLD_SUITE_EXCLUSION = {
    "test": "test_the_validator_of_the_cell_004_runs_only_as_a_record",
    "reason": "external-fixture-not-in-old-skill",
}


class BaselineError(RuntimeError):
    """A frozen input, identity, or control observation is invalid."""


def parse_sha256_manifest(text: str) -> dict[str, str]:
    """Parse and validate SHA-256 manifest rows without merging duplicates."""
    records = {}
    for line in text.splitlines():
        try:
            sha, relative = line.split("  ", 1)
        except ValueError as exc:
            raise BaselineError(f"invalid manifest row: {line!r}") from exc
        if len(sha) != 64 or any(char not in "0123456789abcdef" for char in sha):
            raise BaselineError(f"invalid SHA-256 for manifest path: {relative}")
        path = Path(relative)
        if path.is_absolute() or ".." in path.parts or relative in records:
            raise BaselineError(f"duplicate or unsafe manifest path: {relative}")
        records[relative] = sha
    return records


def snapshot_tree(root: Path) -> dict:
    """Record every regular file beneath root and reject symbolic links."""
    files = []
    for path in sorted(root.rglob("*")):
        if path.is_symlink():
            raise BaselineError(f"symlink is not frozen regular content: {path}")
        if path.is_file():
            data = path.read_bytes()
            files.append(
                {
                    "path": path.relative_to(root).as_posix(),
                    "bytes": len(data),
                    "sha256": hashlib.sha256(data).hexdigest(),
                }
            )
    return {"root": str(root.resolve()), "file_total": len(files), "files": files}


def verify_baseline(root: Path, manifest: Path) -> dict:
    """Verify all manifest rows and reject missing, changed, or extra files."""
    expected = parse_sha256_manifest(manifest.read_text(encoding="utf-8"))
    snapshot = snapshot_tree(root)
    actual_files = {row["path"]: row["sha256"] for row in snapshot["files"]}
    for relative, sha in expected.items():
        observed = actual_files.get(relative)
        if observed is None:
            raise BaselineError(f"missing: {relative}")
        if observed != sha:
            raise BaselineError(f"digest mismatch: {relative}")
    try:
        manifest_relative = manifest.resolve().relative_to(root.resolve()).as_posix()
    except ValueError:
        manifest_relative = ""
    excluded = BASELINE_METADATA_FILES | {manifest_relative}
    extra = sorted(set(actual_files) - set(expected) - excluded)
    if extra:
        raise BaselineError(f"unexpected baseline files: {extra}")
    return {
        "verified": len(expected),
        "cell": sum(path.startswith("cell/") for path in expected),
        "map": sum(path.startswith("map/") for path in expected),
    }


def file_sha256(path: Path) -> str:
    """Return the byte identity of one file."""
    return hashlib.sha256(path.read_bytes()).hexdigest()


def write_json(path: Path, payload: dict) -> None:
    """Write deterministic UTF-8 JSON below the caller's selected root."""
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(
        json.dumps(payload, ensure_ascii=False, indent=2, sort_keys=True) + "\n",
        encoding="utf-8",
    )


def copy_core_prechange(core_root: Path, output_root: Path) -> dict:
    """Byte-copy the five A1 restoration inputs into the prechange snapshot."""
    snapshot_root = output_root / "new-core-prechange"
    records = []
    for relative in CORE_PRECHANGE_FILES:
        source = core_root / relative
        if not source.is_file():
            raise BaselineError(f"missing required new-core source: {source}")
        destination = snapshot_root / relative
        destination.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(source, destination)
        if file_sha256(source) != file_sha256(destination):
            raise BaselineError(f"prechange copy digest mismatch: {relative}")
        records.append(
            {
                "path": relative,
                "source": str(source.resolve()),
                "snapshot": str(destination.resolve()),
                "bytes": destination.stat().st_size,
                "sha256": file_sha256(destination),
            }
        )
    return {
        "root": str(core_root.resolve()),
        "snapshot_root": str(snapshot_root.resolve()),
        "file_total": len(records),
        "files": records,
    }


def git_checkout_identity(root: Path) -> dict:
    """Read current checkout identity without changing repository state."""
    base_command = ["git", "-C", str(root)]
    checkout_root = subprocess.run(
        base_command + ["rev-parse", "--show-toplevel"],
        check=True,
        capture_output=True,
        text=True,
    ).stdout.strip()
    base_command = ["git", "-C", checkout_root]
    head = subprocess.run(
        base_command + ["rev-parse", "HEAD"], check=True, capture_output=True, text=True
    ).stdout.strip()
    root_commit = subprocess.run(
        base_command + ["rev-list", "--max-parents=0", "HEAD"],
        check=True,
        capture_output=True,
        text=True,
    ).stdout.strip()
    status = subprocess.run(
        base_command + ["status", "--short", "--untracked-files=all"],
        check=True,
        capture_output=True,
        text=True,
    ).stdout.splitlines()
    if len(head) != 40 or len(root_commit) != 40:
        raise BaselineError(f"required HEAD unavailable: {root}")
    return {
        "root": str(Path(checkout_root).resolve()),
        "head": head,
        "root_commit": root_commit,
        "dirty": bool(status),
        "dirty_delta": status,
    }


def approved_t01_identity() -> dict:
    """Bind this preflight to the approved A0-T01 answer key and review."""
    review = json.loads(T01_REVIEW_PATH.read_text(encoding="utf-8"))
    if review.get("task") != "A0-T01" or review.get("verdict") != "approved":
        raise BaselineError("A0-T01 independent review is not approved")
    return {
        "answer_key": {"path": str(ANSWER_KEY_PATH), "sha256": file_sha256(ANSWER_KEY_PATH)},
        "review": {
            "path": str(T01_REVIEW_PATH),
            "sha256": file_sha256(T01_REVIEW_PATH),
            "verdict": review["verdict"],
            "reviewer_family": review.get("reviewer_family"),
            "effort": review.get("effort"),
        },
    }


def build_preflight(
    baseline: dict,
    old_manifest_path: Path,
    new_manifest_path: Path,
    core_root: Path,
    workspace_root: Path,
) -> dict:
    """Assemble the A1 entry gate from measured identities and environment."""
    if os.environ.get("LC_ALL") != "C":
        raise BaselineError("LC_ALL must be exactly C")
    return {
        "task": "A0-T02",
        "entry_gate_for": "A1",
        "baseline_file_total": baseline["verified"],
        "baseline": baseline,
        "old_skill_manifest": {
            "path": str(old_manifest_path),
            "sha256": file_sha256(old_manifest_path),
        },
        "new_core_manifest": {
            "path": str(new_manifest_path),
            "sha256": file_sha256(new_manifest_path),
        },
        "checkout_identities": {
            "cooperatio": git_checkout_identity(core_root),
            "workspace": git_checkout_identity(workspace_root),
        },
        "python": {"version": sys.version, "executable": sys.executable},
        "platform": platform.platform(),
        "locale": "LC_ALL=C",
        "a0_t01": approved_t01_identity(),
        "old_suite_exclusions": [OLD_SUITE_EXCLUSION],
    }


def require_checkout_revision(identity: dict, expected: str | None, label: str) -> None:
    """Enforce an explicitly declared revision when one was supplied."""
    if expected is not None and identity["head"] != expected:
        raise BaselineError(
            f"declared {label} revision differs: expected {expected}, observed {identity['head']}"
        )


def load_verify_round2():
    """Import the frozen read-only probe module without running its main."""
    specification = importlib.util.spec_from_file_location(
        "capture_baseline_verify_round2", VERIFY_ROUND2_PATH
    )
    if specification is None or specification.loader is None:
        raise BaselineError(f"cannot import old controls: {VERIFY_ROUND2_PATH}")
    module = importlib.util.module_from_spec(specification)
    sys.modules[specification.name] = module
    specification.loader.exec_module(module)
    return module


def validate_old_controls(observed: dict) -> None:
    """Require the selected historical defects and valid control verbatim."""
    contradictions = observed["CR2"]["contradictions"]
    if not contradictions["scope_first_correct_facts"]:
        raise BaselineError("old scope-first textual contradiction was not reproduced")
    if contradictions["failure_first_correct_facts"]:
        raise BaselineError("old failure-first control unexpectedly failed")
    if contradictions["hidden_nonzero_second_metric"]:
        raise BaselineError("old reversed=7 miss was not reproduced")
    coverage = observed["IM1"]
    for name in ("excluded_open_decision", "excluded_decided_without_covers"):
        if coverage[name]["gate_result"] != "pass":
            raise BaselineError(f"old invalid owner-exclusion pass missing: {name}")
    if coverage["zero_exclusions_open"]["gate_result"] != "pass":
        raise BaselineError("old zero-open valid control did not pass")
    declared = observed["IM4"]
    if declared["external_map_files_on_disk"] != 10:
        raise BaselineError("old external map fixture count differs from ten")
    if declared["existing_external_glob"]["resolved"]:
        raise BaselineError("old external glob false pending was not reproduced")
    if observed["IM2"]["domain_gate_entries"]:
        raise BaselineError("old documentary d-gate perturbations are not zero")


def record_old_controls(output_root: Path) -> dict:
    """Run only the four read-only old probes and compare frozen results."""
    probes = load_verify_round2()
    observed = {
        "CR2": probes.run_magnitude_probes(),
        "IM1": probes.run_coverage_probes(),
        "IM4": probes.run_declared_probes(),
        "IM2": probes.run_sensitivity_probes(),
    }
    validate_old_controls(observed)
    frozen = json.loads(ROUND2_RESULTS_PATH.read_text(encoding="utf-8"))
    for section, payload in observed.items():
        if payload != frozen[section]:
            raise BaselineError(f"old control differs from frozen results: {section}")
    write_json(output_root / "old-controls.json", observed)
    return observed


def parse_args(argv: list[str] | None) -> argparse.Namespace:
    """Parse the real baseline-capture command line."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--baseline-root", required=True, type=Path)
    parser.add_argument("--old-skill-root", required=True, type=Path)
    parser.add_argument("--core-root", required=True, type=Path)
    parser.add_argument("--output-root", required=True, type=Path)
    parser.add_argument("--record-old-controls", action="store_true")
    parser.add_argument("--expected-core-head")
    parser.add_argument("--expected-workspace-head")
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    """Verify frozen content and emit the independent manifests and A1 gate."""
    args = parse_args(argv)
    try:
        baseline = verify_baseline(
            args.baseline_root, args.baseline_root / "snapshot-sha256.txt"
        )
        if baseline != EXPECTED_BASELINE:
            raise BaselineError(f"baseline totals differ from 118/78/40: {baseline}")
        output_root = args.output_root.resolve()
        old_path = output_root / "old-skill-manifest.json"
        new_path = output_root / "new-core-manifest.json"
        old_manifest = snapshot_tree(args.old_skill_root)
        if old_manifest["file_total"] == baseline["verified"]:
            raise BaselineError("old-skill identity is not independent of baseline total")
        write_json(old_path, old_manifest)
        write_json(new_path, copy_core_prechange(args.core_root, output_root))
        preflight = build_preflight(
            baseline, old_path, new_path, args.core_root, EVALUATION_ROOT
        )
        require_checkout_revision(
            preflight["checkout_identities"]["cooperatio"], args.expected_core_head, "core"
        )
        require_checkout_revision(
            preflight["checkout_identities"]["workspace"],
            args.expected_workspace_head,
            "workspace",
        )
        if args.record_old_controls:
            record_old_controls(output_root)
        write_json(output_root / "preflight.json", preflight)
    except (BaselineError, OSError, subprocess.SubprocessError, json.JSONDecodeError) as exc:
        print(f"capture_baseline: {exc}", file=sys.stderr)
        return 2
    print(
        f"baseline={baseline['verified']}; cell={baseline['cell']}; "
        f"map={baseline['map']}; old_skill_independent=true"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
