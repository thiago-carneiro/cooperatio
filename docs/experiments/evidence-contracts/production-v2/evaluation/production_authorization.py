#!/usr/bin/env python3
"""Regenerate the scaffold and keep objective authorization separate from calibration."""

from __future__ import annotations

import argparse
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys

EVALUATION_ROOT = Path(__file__).resolve().parent
ITP_DOCS = EVALUATION_ROOT.parents[2]
FINAL_CELL = ITP_DOCS / "production-cell-mapeamento-v2"
V1_CELL = ITP_DOCS / "production-cell-mapeamento"
BASELINE_ROOT = EVALUATION_ROOT / "baseline"
SCAFFOLD_SCRIPT = Path(
    "/tgdesenv/src/proj0/u4w7/src/cooperatio/skills/cooperatio-teamwork/scripts/scaffold.py"
)
COMMON_INSTRUMENTS = (
    "08-validator/content_identity.py",
    "08-validator/domain_results.py",
    "08-validator/path_resolution.py",
    "08-validator/finalization.py",
    "08-validator/domain_sensitivity.py",
    "05-contracts/domain-result.schema.json",
)
CALIBRATION_OUTPUTS = (
    "mapeamento/v2/checks/coverage.json",
    "mapeamento/v2/checks/citation-resolution.json",
)
CANDIDATE_STAGES = (
    "inventory", "library-maps-guides-catalogs", "dependency-analysis",
    "integration", "domain-results", "finalization",
)
EXPECTED_RUN_COUNT = 20
MINIMUM_LEGACY_TESTS = 309
PASS = "pass"
BLOCKED = "blocked"
EXIT_BLOCKED = 2
CACHE_DIRECTORIES = {"__pycache__", ".pytest_cache"}


class AuthorizationError(ValueError):
    """Raised when an input cannot establish the requested authorization."""


def sha256_bytes(data: bytes) -> str:
    """Return raw-byte evidence identity, never a normalized source digest."""
    return hashlib.sha256(data).hexdigest()


def sha256_file(path: Path) -> str:
    """Hash one existing file and fail loudly on filesystem errors."""
    try:
        return sha256_bytes(path.read_bytes())
    except OSError as exc:
        raise AuthorizationError(f"unreadable evidence: {path}: {exc}") from exc


def load_object(path: Path) -> dict:
    """Read one JSON object used as gate evidence."""
    try:
        value = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise AuthorizationError(f"unreadable JSON evidence: {path}: {exc}") from exc
    if not isinstance(value, dict):
        raise AuthorizationError(f"evidence must be a JSON object: {path}")
    return value


def input_record(path: Path) -> dict:
    """Bind every authorization decision to the exact input bytes."""
    resolved = path.resolve()
    return {"path": str(resolved), "sha256": sha256_file(resolved)}


def write_json_new(path: Path, payload: dict) -> None:
    """Write one fresh deterministic JSON artifact without overwriting."""
    path.parent.mkdir(parents=True, exist_ok=True)
    text = json.dumps(payload, ensure_ascii=False, indent=2, sort_keys=True) + "\n"
    try:
        with path.open("x", encoding="utf-8") as handle:
            handle.write(text)
    except OSError as exc:
        raise AuthorizationError(f"cannot create fresh output {path}: {exc}") from exc


def pilot_reasons(verdict: dict) -> list[str]:
    """Recompute the hard preconditions of objective pilot success."""
    reasons = []
    if verdict.get("status") != PASS or verdict.get("A4_allowed") is not True:
        reasons.append("pilot-not-objective-pass")
    if verdict.get("failures") or verdict.get("manual_disagreements"):
        reasons.append("pilot-structural-failure-present")
    summary = verdict.get("objective_summary", {})
    if summary.get("scheduled_run_count") != EXPECTED_RUN_COUNT:
        reasons.append("pilot-run-matrix-incomplete")
    if summary.get("divergent_cases"):
        reasons.append("pilot-divergent-cases-present")
    reasons.extend(prediction_reasons(verdict, summary))
    return reasons


def prediction_reasons(verdict: dict, summary: dict) -> list[str]:
    """Require all eight predictions, not run counts or producer prose."""
    flags = verdict.get("prediction_flags", {})
    expected = {f"P{index}" for index in range(1, 9)}
    if set(flags) != expected or summary.get("prediction_flags") != flags:
        return ["pilot-predictions-incomplete"]
    insufficient = [name for name, row in sorted(flags.items())
                    if row.get("old_defect_observed", 0) <= 0
                    or row.get("new_defect_caught", 0) <= 0]
    return [f"pilot-prediction-unsupported:{name}" for name in insufficient]


def legacy_reasons(suite: dict) -> list[str]:
    """Require an executed legacy suite result with the contracted depth."""
    if suite.get("status") != PASS or suite.get("exit_code") != 0:
        return ["legacy-suite-not-green"]
    if suite.get("tests_passed", 0) < MINIMUM_LEGACY_TESTS:
        return ["legacy-suite-depth-insufficient"]
    return []


def regeneration_reasons(manifest: dict) -> list[str]:
    """Validate fresh no-overwrite, fidelity and protected-root evidence."""
    reasons = []
    if manifest.get("status") != PASS or manifest.get("version_label") != "v2":
        reasons.append("regeneration-not-successful-v2")
    second = manifest.get("second_run", {})
    if second.get("exit_code") != EXIT_BLOCKED or second.get("unchanged") is not True:
        reasons.append("regeneration-overwrite-proof-failed")
    common = manifest.get("common_instruments", [])
    paths = {row.get("path") for row in common}
    if paths != set(COMMON_INSTRUMENTS) or not all(
            row.get("byte_identical") is True for row in common):
        reasons.append("regeneration-common-instrument-divergence")
    protected = manifest.get("protected_roots", [])
    if not protected or not all(row.get("unchanged") is True for row in protected):
        reasons.append("regeneration-protected-root-changed")
    return reasons


def base_result(reasons: list[str], inputs: dict) -> dict:
    """Shape an object that can never imply acceptance while reasons remain."""
    return {"contract_version": "1", "status": PASS if not reasons else BLOCKED,
            "A4_allowed": not reasons, "reasons": reasons, "inputs": inputs}


def authorize_production(verdict_path: Path, legacy_suite_log: Path,
                         regeneration_manifest: Path) -> dict:
    """Authorize A4 only for objective pass, green legacy and fresh fidelity."""
    verdict = load_object(verdict_path)
    suite = load_object(legacy_suite_log)
    manifest = load_object(regeneration_manifest)
    reasons = pilot_reasons(verdict) + legacy_reasons(suite) + regeneration_reasons(manifest)
    inputs = {"verdict": input_record(verdict_path),
              "legacy_suite_log": input_record(legacy_suite_log),
              "regeneration_manifest": input_record(regeneration_manifest)}
    return base_result(reasons, inputs)


def file_record(path: Path, relative: str) -> dict:
    """Describe one raw file for byte-level regeneration comparison."""
    return {"path": relative, "bytes": path.stat().st_size, "sha256": sha256_file(path)}


def common_instrument_records(generated: Path, reference: Path,
                              relatives: tuple[str, ...] = COMMON_INSTRUMENTS) -> list[dict]:
    """Compare every common instrument byte-for-byte with the final v2 cell."""
    rows = []
    for relative in relatives:
        generated_file = generated / relative
        reference_file = reference / relative
        rows.append({"path": relative,
                     "generated": file_record(generated_file, relative),
                     "reference": file_record(reference_file, relative),
                     "byte_identical": generated_file.read_bytes() == reference_file.read_bytes()})
    return rows


def directory_records(root: Path) -> list[dict]:
    """Inventory all non-cache files below one root in stable order."""
    paths = sorted(path for path in root.rglob("*") if path.is_file()
                   and not CACHE_DIRECTORIES.intersection(path.relative_to(root).parts))
    return [file_record(path, path.relative_to(root).as_posix()) for path in paths]


def snapshot_tree(root: Path) -> dict:
    """Commit to an entire protected tree, including filenames and byte sizes."""
    records = directory_records(root)
    canonical = json.dumps(records, sort_keys=True, separators=(",", ":")).encode("utf-8")
    return {"path": str(root.resolve()), "file_count": len(records),
            "tree_sha256": sha256_bytes(canonical)}


def protected_comparison(label: str, before: dict, after: dict) -> dict:
    """Expose both snapshots instead of merely asserting unchanged afterwards."""
    return {"label": label, "path": before["path"], "before": before, "after": after,
            "unchanged": before == after}


def scaffold_command(output: Path) -> list[str]:
    """Return the one-role v2 evaluation-only scaffold invocation."""
    return [sys.executable, "-B", str(SCAFFOLD_SCRIPT), "--target",
            "A3-T23 scaffold fidelity probe", "--roles", "evidence-verifier",
            "--version-label", "v2", "--out", str(output)]


def run_command(command: list[str]) -> subprocess.CompletedProcess[str]:
    """Run scaffold with an explicit argv and deterministic locale."""
    return subprocess.run(command, capture_output=True, text=True, check=False,
                          env={**os.environ, "LC_ALL": "C"}, timeout=60)


def regenerate_scaffold(manifest_path: Path, reference_cell: Path = FINAL_CELL) -> dict:
    """Generate evaluation-only evidence and prove every protected root unchanged."""
    output_root = manifest_path.parent
    generated = output_root / "cell"
    protected_roots = {"v1-cell": V1_CELL, "evaluation-baseline": BASELINE_ROOT,
                       "final-v2-cell": reference_cell}
    before = {name: snapshot_tree(root) for name, root in protected_roots.items()}
    first = run_command(scaffold_command(generated))
    if first.returncode != 0:
        raise AuthorizationError(f"first scaffold failed: {first.stdout}{first.stderr}")
    first_tree = directory_records(generated)
    second = run_command(scaffold_command(generated))
    second_tree = directory_records(generated)
    after = {name: snapshot_tree(root) for name, root in protected_roots.items()}
    return regeneration_payload(manifest_path, generated, reference_cell, before, after,
                                first, second, first_tree, second_tree)


def regeneration_payload(manifest_path: Path, generated: Path, reference_cell: Path,
                         before: dict, after: dict, first: subprocess.CompletedProcess,
                         second: subprocess.CompletedProcess, first_tree: list[dict],
                         second_tree: list[dict]) -> dict:
    """Assemble and validate the complete deterministic regeneration record."""
    overwrite_ok = second.returncode == EXIT_BLOCKED and first_tree == second_tree
    common = common_instrument_records(generated, reference_cell)
    protected = [protected_comparison(name, before[name], after[name])
                 for name in sorted(before)]
    payload = {"contract_version": "1", "status": PASS, "version_label": "v2",
               "generated_cell": str(generated.resolve()),
               "scaffold": input_record(SCAFFOLD_SCRIPT),
               "first_run": {"exit_code": first.returncode},
               "second_run": {"exit_code": second.returncode, "unchanged": overwrite_ok,
                              "stdout": second.stdout, "stderr": second.stderr},
               "generated_files": second_tree, "common_instruments": common,
               "protected_roots": protected, "manifest_path": str(manifest_path.resolve())}
    reasons = regeneration_reasons(payload)
    payload["status"] = PASS if not reasons else BLOCKED
    payload["reasons"] = reasons
    return payload


def latest_owner_decision(ledger_path: Path) -> tuple[int, dict, str]:
    """Read the scoped decision and verify prior links on every chained line."""
    try:
        lines = ledger_path.read_text(encoding="utf-8").splitlines()
    except OSError as exc:
        raise AuthorizationError(f"unreadable owner ledger: {exc}") from exc
    previous_bytes = b""
    selected = None
    for index, line in enumerate(lines, start=1):
        record = load_ledger_line(line, index)
        expected_prev = sha256_bytes(previous_bytes)
        if index > 1 and record.get("prev") != expected_prev:
            raise AuthorizationError(f"broken owner hash chain at line {index}")
        if record.get("name") == "calibration-production-for-p8":
            selected = (index, record, sha256_bytes((line + "\n").encode("utf-8")))
        previous_bytes += (line + "\n").encode("utf-8")
    if selected is None:
        raise AuthorizationError("calibration owner decision is absent")
    return selected


def load_ledger_line(line: str, index: int) -> dict:
    """Parse one nonblank append-only owner decision line."""
    try:
        record = json.loads(line)
    except json.JSONDecodeError as exc:
        raise AuthorizationError(f"invalid owner ledger line {index}") from exc
    if not isinstance(record, dict):
        raise AuthorizationError(f"owner ledger line {index} is not an object")
    return record


def calibration_reasons(verdict: dict, decision: dict, manifest: dict,
                        suite: dict) -> list[str]:
    """Require preserved NO-GO plus an exact two-output owner authorization."""
    reasons = legacy_reasons(suite) + regeneration_reasons(manifest)
    if verdict.get("status") != BLOCKED or verdict.get("A4_allowed") is not False:
        reasons.append("pilot-no-go-not-preserved")
    if decision.get("status") != "decided":
        reasons.append("owner-decision-not-decided")
    if decision.get("covers") != list(CALIBRATION_OUTPUTS):
        reasons.append("owner-decision-scope-mismatch")
    return reasons


def authorize_calibration(verdict_path: Path, legacy_suite_log: Path,
                          regeneration_manifest: Path, owner_ledger: Path) -> dict:
    """Permit only a candidate experiment, never A4, improvement or acceptance."""
    verdict = load_object(verdict_path)
    suite = load_object(legacy_suite_log)
    manifest = load_object(regeneration_manifest)
    line, decision, decision_hash = latest_owner_decision(owner_ledger)
    reasons = calibration_reasons(verdict, decision, manifest, suite)
    inputs = {"verdict": input_record(verdict_path),
              "legacy_suite_log": input_record(legacy_suite_log),
              "regeneration_manifest": input_record(regeneration_manifest),
              "owner_decision": input_record(owner_ledger) | {"line": line,
                                                               "record_sha256": decision_hash}}
    return {"contract_version": "1", "kind": "p8-calibration-candidate",
            "status": "authorized" if not reasons else BLOCKED,
            "candidate_production_allowed": not reasons, "calibration_only": True,
            "A4_allowed": False, "acceptance_allowed": False,
            "improvement_proven": False, "independent_review_complete": False,
            "authorized_outputs": list(CALIBRATION_OUTPUTS), "reasons": reasons,
            "coverage_summary": {"kind": "coverage-summary",
                "upstream_stages_required": list(CANDIDATE_STAGES),
                "full_stage_candidate_required": True, "measured_in_this_task": False,
                "inputs": list(CALIBRATION_OUTPUTS)},
            "advance_condition": "Measure new v2 coverage/citations and obtain independent D/high review; the blocked pilot remains an antecedent NO-GO.",
            "inputs": inputs}


def build_parser() -> argparse.ArgumentParser:
    """Declare explicit regeneration, objective and calibration subcommands."""
    parser = argparse.ArgumentParser(description=__doc__)
    subparsers = parser.add_subparsers(dest="command", required=True)
    regenerate = subparsers.add_parser("regenerate")
    regenerate.add_argument("--manifest", required=True, type=Path)
    for name in ("authorize", "calibrate"):
        command = subparsers.add_parser(name)
        command.add_argument("--verdict", required=True, type=Path)
        command.add_argument("--legacy-suite-log", required=True, type=Path)
        command.add_argument("--regeneration-manifest", required=True, type=Path)
        command.add_argument("--output", required=True, type=Path)
        if name == "calibrate":
            command.add_argument("--owner-ledger", required=True, type=Path)
    return parser


def main(argv: list[str] | None = None) -> int:
    """Create fresh evidence; a blocked objective decision returns exit two."""
    args = build_parser().parse_args(argv)
    try:
        if args.command == "regenerate":
            result = regenerate_scaffold(args.manifest)
            write_json_new(args.manifest, result)
        elif args.command == "authorize":
            result = authorize_production(args.verdict, args.legacy_suite_log,
                                          args.regeneration_manifest)
            write_json_new(args.output, result)
        else:
            result = authorize_calibration(args.verdict, args.legacy_suite_log,
                                           args.regeneration_manifest, args.owner_ledger)
            write_json_new(args.output, result)
    except (AuthorizationError, OSError) as exc:
        print(json.dumps({"status": BLOCKED, "reason": str(exc)}, sort_keys=True))
        return EXIT_BLOCKED
    print(json.dumps({"status": result["status"],
                      "A4_allowed": result.get("A4_allowed", False)}, sort_keys=True))
    return 0 if result["status"] in (PASS, "authorized") else EXIT_BLOCKED


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
