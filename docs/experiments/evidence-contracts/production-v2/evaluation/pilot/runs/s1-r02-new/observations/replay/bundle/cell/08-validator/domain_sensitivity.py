"""Execute domain mutants only after their valid, immediately prior baseline."""

from __future__ import annotations

import argparse
import json
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

from content_identity import content_digest, content_digest_bytes
from domain_results import DomainResultError, strict_json_loads

EXIT_CAUGHT = 0
EXIT_ESCAPED = 1
EXIT_INSTRUMENT_FAILURE = 2
EXPECTED_FIELDS = frozenset(("exit_code", "result", "defect"))
MANIFEST_FIELDS = frozenset(("contract_version", "declared_gates", "mutants"))
MUTANT_FIELDS = frozenset((
    "id", "gate", "fixture", "alteration", "baseline_argv", "mutation_argv",
    "checker_argv", "baseline_expected", "expected", "outputs",
))
MUTANT_ID = re.compile(r"[A-Za-z0-9][A-Za-z0-9._-]*")
GATE_ID = re.compile(r"d-[a-z0-9][a-z0-9-]*")


class SensitivityError(ValueError):
    """Raised for an invalid manifest or unsafe runner destination."""


def exact_fields(row: object, fields: frozenset, label: str) -> dict:
    """Require one closed object before any command can execute."""
    if not isinstance(row, dict) or set(row) != fields:
        raise SensitivityError(f"{label} has incomplete or unknown fields")
    return row


def validate_expectation(value: object, label: str, baseline: bool = False) -> None:
    """Require a concrete exit, domain result and specific defect identity."""
    row = exact_fields(value, EXPECTED_FIELDS, label)
    exit_code = row["exit_code"]
    if isinstance(exit_code, bool) or not isinstance(exit_code, int):
        raise SensitivityError(f"{label} exit_code must be an integer")
    if not all(isinstance(row[field], str) and row[field] for field in ("result", "defect")):
        raise SensitivityError(f"{label} requires nonempty result and defect")
    if baseline and (exit_code != 0 or row["result"] != "pass"):
        raise SensitivityError("baseline expectation must be exit 0 with result pass")


def validate_argv(value: object, label: str) -> None:
    """Accept only a nonempty explicit argument vector."""
    if (not isinstance(value, list) or not value
            or not all(isinstance(part, str) and part for part in value)):
        raise SensitivityError(f"{label} must be a nonempty string array")


def validate_outputs(value: object, label: str) -> None:
    """Require unique, relative checker outputs that cannot escape the copy."""
    if not isinstance(value, list) or not value:
        raise SensitivityError(f"{label} must declare at least one checker output")
    seen = set()
    for name in value:
        path = Path(name) if isinstance(name, str) else Path()
        if not isinstance(name, str) or not name or path.is_absolute() or ".." in path.parts:
            raise SensitivityError(f"{label} contains an unsafe output path")
        normalized = path.as_posix()
        if normalized in seen:
            raise SensitivityError(f"duplicate output path: {name}")
        seen.add(normalized)


def validate_mutant(value: object, declared_gates: set[str]) -> dict:
    """Validate one mutant independently of every other manifest entry."""
    row = exact_fields(value, MUTANT_FIELDS, "domain mutant")
    if not isinstance(row["id"], str) or not MUTANT_ID.fullmatch(row["id"]) or row["id"] in (".", ".."):
        raise SensitivityError(f"invalid mutant id: {row['id']!r}")
    if row["gate"] not in declared_gates:
        raise SensitivityError(f"mutant gate is not declared: {row['gate']!r}")
    if not isinstance(row["fixture"], str) or not Path(row["fixture"]).is_absolute():
        raise SensitivityError("mutant fixture must be an absolute path")
    if not isinstance(row["alteration"], str) or not row["alteration"]:
        raise SensitivityError("mutant alteration must be nonempty")
    for field in ("baseline_argv", "mutation_argv", "checker_argv"):
        validate_argv(row[field], field)
    validate_expectation(row["baseline_expected"], "baseline_expected", baseline=True)
    validate_expectation(row["expected"], "expected")
    validate_outputs(row["outputs"], "outputs")
    return row


def validate_manifest(manifest: dict, work_root: Path) -> list[dict]:
    """Reject duplicate identities and every reused destination before execution."""
    exact_fields(manifest, MANIFEST_FIELDS, "domain sensitivity manifest")
    if manifest["contract_version"] != "1":
        raise SensitivityError("unsupported domain sensitivity contract")
    gates = manifest["declared_gates"]
    if (not isinstance(gates, list) or not gates
            or not all(isinstance(gate, str) and GATE_ID.fullmatch(gate) for gate in gates)):
        raise SensitivityError("declared_gates must be a nonempty domain-gate array")
    if len(set(gates)) != len(gates) or not isinstance(manifest["mutants"], list):
        raise SensitivityError("duplicate declared gate or invalid mutants array")
    rows = [validate_mutant(row, set(gates)) for row in manifest["mutants"]]
    ids = [row["id"] for row in rows]
    if len(set(ids)) != len(ids):
        raise SensitivityError("duplicate mutant id")
    for mutant_id in ids:
        if (work_root / mutant_id).exists():
            raise SensitivityError(f"refusing to reuse {work_root / mutant_id}")
    return rows


def manifest_digest(manifest: dict) -> str:
    """Identify manifest content independently of JSON whitespace."""
    encoded = json.dumps(manifest, sort_keys=True, separators=(",", ":"),
                         ensure_ascii=False).encode("utf-8")
    return content_digest_bytes(encoded)


def resolved_argv(template: list[str], work: Path) -> list[str]:
    """Substitute each argv element independently; never construct a shell line."""
    return [part.replace("{work}", str(work)) for part in template]


def evidence_row(path: Path) -> dict:
    """Record one real path and its canonical content identity."""
    return {"path": str(path.resolve()), "sha256": content_digest(path)}


def execute_command(argv: list[str], work: Path, runner, log_path: Path) -> dict:
    """Run one explicit command in C locale and preserve its combined log."""
    try:
        process = runner(argv, cwd=str(work), env={**os.environ, "LC_ALL": "C"},
                         stdout=subprocess.PIPE, stderr=subprocess.STDOUT, check=False)
        output = process.stdout or b""
        exit_code = process.returncode
    except OSError as exc:
        output = f"{type(exc).__name__}: {exc}\n".encode("utf-8")
        exit_code = None
    log_path.parent.mkdir(parents=True, exist_ok=True)
    log_path.write_bytes(output)
    return {"argv": argv, "exit_code": exit_code, "log": evidence_row(log_path)}


def checker_measurement(work: Path, output_name: str) -> dict:
    """Read the checker's specific result/defect pair, never infer it from exit alone."""
    path = work / output_name
    if not path.is_file() or path.is_symlink():
        raise SensitivityError("checker-output-missing")
    try:
        row = strict_json_loads(path.read_text(encoding="utf-8"))
    except (DomainResultError, OSError, UnicodeDecodeError) as exc:
        raise SensitivityError("checker-output-invalid") from exc
    if (not isinstance(row, dict) or set(row) != {"result", "defect"}
            or not all(isinstance(row[field], str) and row[field] for field in ("result", "defect"))):
        raise SensitivityError("checker-output-invalid")
    return row


def collect_outputs(work: Path, names: list[str], destination: Path,
                    preserve_and_remove: bool) -> tuple[list[dict], str | None]:
    """Hash every available output, even when a sibling output is absent."""
    rows = []
    error = None
    destination.mkdir(parents=True, exist_ok=True)
    for index, name in enumerate(names):
        path = work / name
        if not path.is_file() or path.is_symlink():
            error = error or "checker-output-missing"
            continue
        evidence_path = path
        if preserve_and_remove:
            evidence_path = destination / f"{index:02d}-{path.name}"
            shutil.copyfile(path, evidence_path)
        rows.append(evidence_row(evidence_path))
        if preserve_and_remove:
            path.unlink()
    return rows, error


def measure_command(argv: list[str], work: Path, outputs: list[str], runner,
                    evidence_dir: Path, preserve: bool) -> tuple[dict, dict | None, list, str | None]:
    """Execute one checker phase and capture its result and all required evidence."""
    execution = execute_command(argv, work, runner, evidence_dir / "command.log")
    try:
        measured = checker_measurement(work, outputs[0])
        error = None
    except SensitivityError as exc:
        measured, error = None, str(exc)
    rows, collection_error = collect_outputs(work, outputs, evidence_dir / "outputs", preserve)
    return execution, measured, rows, error or collection_error


def expectation_matches(expected: dict, execution: dict, measured: dict | None) -> bool:
    """Require all three channels: exit, domain result and exact defect identity."""
    return bool(measured and execution["exit_code"] == expected["exit_code"]
                and measured["result"] == expected["result"]
                and measured["defect"] == expected["defect"])


def baseline_record(expected: dict, execution: dict, measured: dict | None,
                    outputs: list[dict]) -> dict:
    """Serialize both the declared valid control and what was actually observed."""
    return {"argv": execution["argv"], "expected_exit_code": expected["exit_code"],
            "expected_result": expected["result"], "expected_defect": expected["defect"],
            "exit_code": execution["exit_code"],
            "result": measured["result"] if measured else None,
            "defect": measured["defect"] if measured else None,
            "log": execution["log"], "outputs": outputs}


def blank_observed(argv: list[str]) -> dict:
    """Create an honest unexecuted observation rather than fabricated zero values."""
    return {"result": "instrument-failure", "reason": "not-executed", "exit_code": None,
            "checker_result": None, "defect": None, "argv": argv, "log": None, "outputs": []}


def tree_digest(root: Path) -> str:
    """Hash relative fixture identities using the canonical per-file policy."""
    rows = []
    for path in sorted(root.rglob("*")):
        if path.is_symlink():
            raise SensitivityError(f"fixture symlink is not immutable regular content: {path}")
        if path.is_file():
            rows.append({"path": path.relative_to(root).as_posix(), "sha256": content_digest(path)})
    encoded = json.dumps(rows, sort_keys=True, separators=(",", ":")).encode("utf-8")
    return content_digest_bytes(encoded)


def escaped_reason(expected: dict, execution: dict, measured: dict) -> str:
    """Name the sensitivity failure without calling a crash or pending a catch."""
    if execution["exit_code"] == 0 and measured["result"] == "pass":
        return "false-accept"
    if measured["result"] == "pending":
        return "pending-not-caught"
    if measured["defect"] != expected["defect"]:
        return "wrong-defect"
    return "checker-mismatch"


def classify_checker(expected: dict, execution: dict, measured: dict | None,
                     error: str | None) -> tuple[str, str, str]:
    """Classify exact evidence as caught, escaped or instrument failure."""
    if error:
        return "instrument-failure", error, "instrument-failure"
    if execution["exit_code"] == 2 and expected["exit_code"] != 2:
        return "instrument-failure", "checker-crashed", "instrument-failure"
    if expectation_matches(expected, execution, measured):
        return "caught", "specific-defect-observed", "executed"
    reason = escaped_reason(expected, execution, measured)
    return "escaped", reason, "executed"


def initial_record(mutant: dict, work: Path) -> dict:
    """Create the complete nullable record before the first command runs."""
    checker_argv = resolved_argv(mutant["checker_argv"], work / "fixture")
    expected = mutant["expected"]
    return {"id": mutant["id"], "gate": mutant["gate"], "source_fixture": mutant["fixture"],
            "source_sha256": tree_digest(Path(mutant["fixture"])), "alteration": mutant["alteration"],
            "checker_argv": checker_argv, "expected_exit_code": expected["exit_code"],
            "expected_result": expected["result"], "expected_defect": expected["defect"],
            "observed": blank_observed(checker_argv), "baseline": None,
            "mutation": {"argv": [], "exit_code": None, "log": None}, "mutated_sha256": None}


def observe_checker(record: dict, mutant: dict, execution: dict, measured: dict | None,
                    outputs: list[dict], error: str | None) -> None:
    """Attach checker evidence and its exact classification to a mutant record."""
    result, reason, _ = classify_checker(mutant["expected"], execution, measured, error)
    record["observed"] = {"result": result, "reason": reason, "exit_code": execution["exit_code"],
                          "checker_result": measured["result"] if measured else None,
                          "defect": measured["defect"] if measured else None,
                          "argv": execution["argv"], "log": execution["log"], "outputs": outputs}


def run_mutant(mutant: dict, work: Path, runner) -> dict:
    """Run baseline, then mutation, then the complete checker for one mutant."""
    fixture = work / "fixture"
    evidence = work / "evidence"
    record = initial_record(mutant, work)
    shutil.copytree(mutant["fixture"], fixture)
    baseline_argv = resolved_argv(mutant["baseline_argv"], fixture)
    execution, measured, outputs, error = measure_command(
        baseline_argv, fixture, mutant["outputs"], runner, evidence / "baseline", True)
    record["baseline"] = baseline_record(mutant["baseline_expected"], execution, measured, outputs)
    if error or not expectation_matches(mutant["baseline_expected"], execution, measured):
        record["observed"]["reason"] = "baseline-mismatch"
        return record
    mutation_argv = resolved_argv(mutant["mutation_argv"], fixture)
    mutation = execute_command(mutation_argv, fixture, runner, evidence / "mutation" / "command.log")
    record["mutation"] = mutation
    record["mutated_sha256"] = tree_digest(fixture)
    if mutation["exit_code"] != 0:
        record["observed"]["reason"] = "mutation-failed"
        return record
    execution, measured, outputs, error = measure_command(
        record["checker_argv"], fixture, mutant["outputs"], runner, evidence / "checker", False)
    observe_checker(record, mutant, execution, measured, outputs, error)
    return record


def gate_coverage(gates: list[str], records: list[dict]) -> list[dict]:
    """Report declared versus executed mutant totals independently for every gate."""
    coverage = []
    for gate in sorted(gates):
        rows = [row for row in records if row["gate"] == gate]
        caught = sum(row["observed"]["result"] == "caught" for row in rows)
        coverage.append({
            "gate": gate, "declared_mutants": len(rows), "caught": caught,
            "escaped": sum(row["observed"]["result"] == "escaped" for row in rows),
            "instrument_failure": sum(row["observed"]["result"] == "instrument-failure" for row in rows),
            "covered": caught > 0,
        })
    return coverage


def build_summary(gates: list[str], records: list[dict], coverage: list[dict]) -> dict:
    """Count only measured outcomes and name every gate without a caught mutant."""
    observed = [row["observed"]["result"] for row in records]
    return {"declared_gates": len(gates),
            "executed": sum(result in ("caught", "escaped") for result in observed),
            "caught": observed.count("caught"), "escaped": observed.count("escaped"),
            "instrument_failure": observed.count("instrument-failure"),
            "baseline_failed": sum(row["observed"]["reason"] == "baseline-mismatch" for row in records),
            "uncovered_gates": [row["gate"] for row in coverage if not row["covered"]]}


def run_domain_sensitivity(manifest: dict, work_root: Path, runner=subprocess.run) -> dict:
    """Run immutable-copy mutants and return their closed sensitivity report."""
    rows = validate_manifest(manifest, work_root)
    work_root.mkdir(parents=True, exist_ok=True)
    records = [run_mutant(row, work_root / row["id"], runner) for row in rows]
    gates = sorted(manifest["declared_gates"])
    coverage = gate_coverage(gates, records)
    return {"contract_version": "1", "manifest_sha256": manifest_digest(manifest),
            "declared_gates": gates, "gate_coverage": coverage, "mutants": records,
            "summary": build_summary(gates, records, coverage)}


def report_exit_code(report: dict) -> int:
    """Map instrument failures, escapes/uncovered gates and full capture to 2/1/0."""
    summary = report["summary"]
    if summary["instrument_failure"]:
        return EXIT_INSTRUMENT_FAILURE
    if summary["escaped"] or summary["uncovered_gates"]:
        return EXIT_ESCAPED
    return EXIT_CAUGHT if summary["executed"] == summary["caught"] else EXIT_ESCAPED


def write_report(report: dict, output: Path) -> None:
    """Persist the complete JSON record deterministically."""
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n", encoding="utf-8")


def main(argv: list[str] | None = None) -> int:
    """CLI entry point with explicit 0/1/2 sensitivity semantics."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--manifest", required=True, type=Path)
    parser.add_argument("--work", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args(argv)
    try:
        manifest = strict_json_loads(args.manifest.read_text(encoding="utf-8"))
        if not isinstance(manifest, dict):
            raise SensitivityError("manifest must be a JSON object")
        report = run_domain_sensitivity(manifest, args.work)
        write_report(report, args.output)
    except (SensitivityError, DomainResultError, OSError, UnicodeDecodeError) as exc:
        print(f"domain sensitivity: {exc}", file=sys.stderr)
        return EXIT_INSTRUMENT_FAILURE
    return report_exit_code(report)


if __name__ == "__main__":
    raise SystemExit(main())
