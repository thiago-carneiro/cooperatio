#!/usr/bin/env python3
"""Grade actual old/new run records and the frozen structural pilot gate."""

from __future__ import annotations

import argparse
import json
import math
from pathlib import Path
import statistics
import sys

import evaluate


SUMMARY_FIELDS = frozenset({
    "contract_version", "scheduled_run_count", "record_count", "replacement_count",
    "scenario_arm", "prediction_flags", "divergent_cases", "full_domain_regression_hashes",
    "runs", "history",
})
REQUIRED_PREDICTIONS = {
    1: ("P1", "P2", "P3", "P4", "P5", "P6"),
    2: ("P4", "P7", "P8"),
}
MANUAL_FIELDS = frozenset({"blind_id", "flags", "finding", "evidence_path", "confidence"})
UNKNOWN = "unknown"


class AggregateError(ValueError):
    """Raised when run evidence cannot support an objective aggregate."""


class ManualInspectionError(ValueError):
    """Raised when blind manual records are malformed or non-blind."""


def write_json(path: Path, payload: dict) -> None:
    """Write deterministic aggregate evidence without replacing another result."""
    if path.exists():
        raise AggregateError(f"refusing to reuse {path}")
    path.parent.mkdir(parents=True, exist_ok=True)
    text = json.dumps(payload, ensure_ascii=False, indent=2, sort_keys=True) + "\n"
    path.write_text(text, encoding="utf-8")


def schedule_index() -> dict[str, evaluate.RunRequest]:
    """Return the frozen original run matrix keyed by its unique run id."""
    return {request.run_id: request for request in evaluate.build_schedule()}


def record_key(record: dict) -> tuple[int, int, str, str]:
    """Provide a stable order independent of input record ordering."""
    return (record.get("scenario", 0), record.get("repetition", 0),
            record.get("arm", ""), record.get("run_id", ""))


def check_record_identity(record: dict, request: evaluate.RunRequest | None) -> None:
    """Require complete provenance and exact scenario/arm/order schedule identity."""
    missing = evaluate.validate_run_record(record)
    if missing:
        raise AggregateError(f"invalid-run-record:{record.get('run_id')}:{','.join(missing)}")
    if request is None:
        raise AggregateError(f"unscheduled original run:{record.get('run_id')}")
    expected = (request.scenario, request.arm, request.repetition, list(request.order))
    actual = (record["scenario"], record["arm"], record["repetition"], record["order"])
    if actual != expected:
        raise AggregateError(f"schedule-mismatch:{record['run_id']}")
    validate_telemetry(record)


def validate_telemetry(record: dict) -> None:
    """Accept finite numeric measurements or the string unknown, never zero fill."""
    tokens = record.get("tokens")
    if not isinstance(tokens, dict) or set(tokens) != {"input", "output", "reasoning"}:
        raise AggregateError(f"invalid-token-telemetry:{record['run_id']}")
    for name, value in tokens.items():
        if value != UNKNOWN and not numeric(value):
            raise AggregateError(f"invalid-token-telemetry:{record['run_id']}:{name}")


def numeric(value: object) -> bool:
    """Exclude booleans and non-finite numbers from descriptive statistics."""
    return isinstance(value, (int, float)) and not isinstance(value, bool) and math.isfinite(value)


def select_records(run_records: list[dict]) -> tuple[list[dict], list[dict]]:
    """Validate originals and replacements while retaining the complete history."""
    if not isinstance(run_records, list):
        raise AggregateError("run records must be an array")
    ordered = sorted(run_records, key=record_key)
    ids = [record.get("run_id") for record in ordered]
    if len(set(ids)) != len(ids):
        raise AggregateError("duplicate-run-id")
    expected = schedule_index()
    originals = {}
    replacements = []
    for record in ordered:
        if "replacement_of" in record:
            replacements.append(record)
            continue
        check_record_identity(record, expected.get(record.get("run_id")))
        originals[record["run_id"]] = record
    if set(originals) != set(expected) or len(originals) != len(expected):
        raise AggregateError("incomplete-run-matrix")
    selected = choose_replacements(originals, replacements)
    return sorted(selected, key=record_key), ordered


def choose_replacements(originals: dict, replacements: list[dict]) -> list[dict]:
    """Use valid replacement evidence without deleting the invalid original."""
    expected = schedule_index()
    chosen = dict(originals)
    for record in replacements:
        parent_id = record["replacement_of"]
        if parent_id not in originals:
            raise AggregateError(f"invalid-replacement:{record.get('run_id')}")
        parent = originals[parent_id]
        identity = (record.get("scenario"), record.get("arm"), record.get("repetition"))
        if identity != (parent["scenario"], parent["arm"], parent["repetition"]):
            raise AggregateError(f"replacement-arm-mismatch:{record.get('run_id')}")
        missing = evaluate.validate_run_record(record)
        if missing:
            raise AggregateError(f"invalid-run-record:{record.get('run_id')}:{','.join(missing)}")
        if record["order"] != parent["order"]:
            raise AggregateError(f"schedule-mismatch:{record['run_id']}")
        validate_telemetry(record)
        chosen[parent_id] = record
    if len(chosen) != len(expected):
        raise AggregateError("incomplete-run-matrix")
    return list(chosen.values())


def prediction_observation(record: dict, prediction: str) -> dict:
    """Merge all raw fixture observations for one prediction, never self-pass flags."""
    observed = {}
    fixtures = record.get("fixtures")
    if not isinstance(fixtures, dict):
        raise AggregateError(f"missing-required-production-findings:{record['run_id']}")
    for fixture in fixtures.values():
        if fixture.get("prediction") == prediction:
            observed.update(fixture.get("observed", {}))
    if not observed:
        raise AggregateError(f"missing-required-production-findings:{record['run_id']}:{prediction}")
    if prediction == "P2" and "digest_total" not in observed:
        raise AggregateError(f"missing-required-production-findings:{record['run_id']}:digest_total")
    return observed


def classify_flag(flag: str) -> str:
    """Map frozen grader text to stable machine failure categories."""
    categories = (
        ("old defect absent", "old-defect-absent"),
        ("new mutant escaped", "new-mutant-escaped"),
        ("false pyitp local edge", "false-pyitp-local-edge"),
        ("coverage regression", "coverage-regression"),
        ("citation regression", "citation-regression"),
        ("handoff regression", "handoff-regression"),
        ("valid control false positive", "valid-control-false-positive"),
        ("replay", "replay-failure"),
        ("external fallback", "replay-failure"),
    )
    lowered = flag.lower()
    for text, code in categories:
        if text in lowered:
            return code
    return "new-defect-escaped"


def evaluate_record(record: dict) -> dict:
    """Recompute one run's production findings directly from its raw observations."""
    failures = []
    for prediction in REQUIRED_PREDICTIONS[record["scenario"]]:
        observed = prediction_observation(record, prediction)
        flags = evaluate.grade_observation(record["scenario"], record["arm"], observed, prediction)
        failures.extend({"run_id": record["run_id"], "prediction": prediction,
                         "code": classify_flag(flag), "finding": flag} for flag in flags)
    if record.get("run_instrument_valid") is not True:
        failures.append({"run_id": record["run_id"], "prediction": None,
                         "code": "instrument-failure", "finding": "observation process failed"})
    passes = not failures
    return {"run_id": record["run_id"], "scenario": record["scenario"],
            "arm": record["arm"], "repetition": record["repetition"],
            "passes": passes, "failures": failures,
            "replacement_of": record.get("replacement_of")}


def descriptive_stats(records: list[dict], values: list[object]) -> dict:
    """Summarize numeric values only when the whole selected series is numeric."""
    present = [value for value in values if numeric(value)]
    row = {"min": UNKNOWN, "median": UNKNOWN, "max": UNKNOWN,
           "sample_variance": UNKNOWN, "numeric_count": len(present)}
    if len(present) != len(records) or not present:
        return row
    row.update({"min": min(present), "median": statistics.median(present),
                "max": max(present)})
    if len(present) > 1:
        row["sample_variance"] = statistics.variance(present)
    return row


def group_stats(records: list[dict], evaluations: dict) -> dict:
    """Aggregate pass counts and cost dispersion for one scenario/arm pair."""
    duration = descriptive_stats(records, [record["duration_ms"] for record in records])
    tokens = {
        name: descriptive_stats(records, [record["tokens"][name] for record in records])
        for name in ("input", "output", "reasoning")
    }
    divergent = sorted(record["run_id"] for record in records
                       if not evaluations[record["run_id"]]["passes"])
    return {"total": len(records), "passes": len(records) - len(divergent),
            "duration_ms": duration, "tokens": tokens, "divergent_run_ids": divergent,
            "cost_usd": descriptive_stats(records, [record["cost_usd"] for record in records])}


def aggregate_runs(run_records: list[dict]) -> dict:
    """Return the frozen, order-insensitive objective aggregate schema."""
    selected, history = select_records(run_records)
    evaluations = {record["run_id"]: evaluate_record(record) for record in selected}
    groups = {}
    for scenario in (1, 2):
        for arm in ("old", "new"):
            records = [record for record in selected
                       if record["scenario"] == scenario and record["arm"] == arm]
            if len(records) != 5:
                raise AggregateError("incomplete-run-matrix")
            groups[f"{scenario}:{arm}"] = group_stats(records, evaluations)
    prediction_flags = aggregate_prediction_flags(selected)
    return {
        "contract_version": "1", "scheduled_run_count": 20,
        "record_count": len(history), "replacement_count": len(history) - 20,
        "scenario_arm": groups, "prediction_flags": prediction_flags,
        "divergent_cases": sorted(record["run_id"] for record in selected
                                  if not evaluations[record["run_id"]]["passes"]),
        "full_domain_regression_hashes": sorted({record["full_domain_regression"]["sha256"]
                                                 for record in selected}),
        "runs": sorted(evaluations.values(), key=lambda row: (row["scenario"], row["repetition"], row["arm"])),
        "history": [{"run_id": record["run_id"], "replacement_of": record.get("replacement_of")}
                    for record in history],
    }


def aggregate_prediction_flags(records: list[dict]) -> dict:
    """Count old defects and new captures independently in every required scenario."""
    result = {
        prediction: {"old_defect_observed": 0, "new_defect_caught": 0}
        for prediction in ("P1", "P2", "P3", "P4", "P5", "P6", "P7", "P8")
    }
    for record in records:
        for prediction in REQUIRED_PREDICTIONS[record["scenario"]]:
            observed = prediction_observation(record, prediction)
            flags = evaluate.grade_observation(record["scenario"], record["arm"], observed, prediction)
            if flags:
                continue
            if record["arm"] == "old":
                result[prediction]["old_defect_observed"] += 1
            else:
                result[prediction]["new_defect_caught"] += 1
    return result


def validate_objective_summary(summary: dict) -> None:
    """Reject omissions or unknown top-level fields in the frozen aggregate shape."""
    if set(summary) != SUMMARY_FIELDS or summary.get("contract_version") != "1":
        raise AggregateError("objective summary does not match the frozen schema")
    if set(summary["scenario_arm"]) != {"1:old", "1:new", "2:old", "2:new"}:
        raise AggregateError("objective summary has incomplete scenario/arms")


def validate_manual_records(manual_records: list[dict], selected: list[dict]) -> list[dict]:
    """Check complete blind coverage and restrict flags to the frozen taxonomy."""
    if not isinstance(manual_records, list):
        raise ManualInspectionError("manual records must be an array")
    indexed = {}
    for row in manual_records:
        if not isinstance(row, dict) or set(row) != MANUAL_FIELDS:
            raise ManualInspectionError("manual record fields do not match the frozen schema")
        flags = row["flags"]
        if not isinstance(flags, list) or any(flag not in evaluate.GRADER["manual_flags"]
                                             for flag in flags):
            raise ManualInspectionError("unknown manual flag")
        if not all(isinstance(row[field], str) and row[field]
                   for field in ("blind_id", "finding", "evidence_path", "confidence")):
            raise ManualInspectionError("manual evidence and finding must be nonempty")
        if row["blind_id"] in indexed:
            raise ManualInspectionError("duplicate blind id")
        indexed[row["blind_id"]] = row
    expected = {record["manual_inspection"] for record in selected}
    if set(indexed) != expected:
        raise ManualInspectionError("manual-inspection-incomplete")
    return list(indexed.values())


def legacy_failures(records: list[dict]) -> list[dict]:
    """Block every unexpected legacy change; versioned digest changes stay explicit."""
    failures = []
    for record in records:
        legacy = record.get("legacy_regression", {})
        if legacy.get("status") != "pass" or legacy.get("unexpected_changes"):
            failures.append({"run_id": record["run_id"], "code": "legacy-regression",
                             "finding": legacy.get("unexpected_changes", "missing legacy proof")})
    return failures


def pilot_verdict(run_records: list[dict], manual_records: list[dict]) -> dict:
    """Combine mechanical runs and blind flags without price or speed compensation."""
    summary = aggregate_runs(run_records)
    selected, _ = select_records(run_records)
    failures = [failure for run in summary["runs"] for failure in run["failures"]]
    failures.extend(legacy_failures(selected))
    try:
        manual = validate_manual_records(manual_records, selected)
    except ManualInspectionError as exc:
        if str(exc) != "manual-inspection-incomplete":
            raise
        manual = []
        failures.append({"code": "manual-inspection-incomplete", "finding": str(exc)})
    for row in manual:
        for flag in row["flags"]:
            failures.append({"run_id": row["blind_id"], "code": "manual-structural-flag",
                             "finding": f"{flag}: {row['finding']}"})
    failures.sort(key=lambda row: (row["code"], row.get("run_id", ""), row["finding"]
                                   if isinstance(row["finding"], str) else str(row["finding"])))
    return {
        "contract_version": "1", "status": "blocked" if failures else "pass",
        "A4_allowed": not failures, "prediction_flags": summary["prediction_flags"],
        "objective_summary": summary, "manual_disagreements": [
            {"blind_id": row["blind_id"], "flags": row["flags"], "finding": row["finding"]}
            for row in manual if row["flags"]
        ], "failures": failures,
    }


def read_runs(root: Path) -> list[dict]:
    """Load all preserved original and replacement records in stable path order."""
    records = []
    for path in sorted(root.glob("*/run.json")):
        value = json.loads(path.read_text(encoding="utf-8"))
        if not isinstance(value, dict):
            raise AggregateError(f"invalid run record: {path}")
        records.append(value)
    return records


def main(argv: list[str] | None = None) -> int:
    """Grade an existing matrix; never create pilot runs or authorize A4 implicitly."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--runs-root", type=Path, required=True)
    parser.add_argument("--manual-inspection", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args(argv)
    try:
        records = read_runs(args.runs_root)
        manual_payload = json.loads(args.manual_inspection.read_text(encoding="utf-8"))
        verdict = pilot_verdict(records, manual_payload["records"])
    except (OSError, json.JSONDecodeError, AggregateError, ManualInspectionError) as exc:
        verdict = {"contract_version": "1", "status": "blocked", "A4_allowed": False,
                   "reason": "incomplete-run-matrix", "failures": [
                       {"code": "incomplete-run-matrix", "finding": str(exc)}]}
    write_json(args.output, verdict)
    print(json.dumps({"status": verdict["status"], "A4_allowed": verdict["A4_allowed"]},
                     sort_keys=True))
    return 0 if verdict["A4_allowed"] else 2


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
