#!/usr/bin/env python3
"""Collect P8 boundary evidence without changing production records."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path
import sys

DIAGNOSTIC_ROOT = Path(__file__).resolve().parent
EVALUATION_ROOT = Path(
    "/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation"
)
RUN_ROOT = DIAGNOSTIC_ROOT / "fase1" / "scenario2-new"
sys.path.insert(0, str(EVALUATION_ROOT))

import evaluate  # noqa: E402
import pilot_gate  # noqa: E402


def load_json(path: Path) -> dict:
    """Read one diagnostic or frozen JSON object."""
    return json.loads(path.read_text(encoding="utf-8"))


def sha256(path: Path) -> str:
    """Return literal input identity for comparison with frozen metadata."""
    return hashlib.sha256(path.read_bytes()).hexdigest()


def selected_paths(request: dict, arm: str) -> dict:
    """Reproduce the two optional arm-specific input selections literally."""
    inputs = request["input"]
    coverage = inputs.get(f"coverage_{arm}") or inputs["coverage"]
    citations = inputs.get(f"citations_{arm}") or inputs["citations"]
    return {
        "coverage": {"path": coverage, "is_file": Path(coverage).is_file()},
        "citations": {"path": citations, "is_file": Path(citations).is_file()},
    }


def main() -> None:
    """Write compact input/output values at every P8 transformation boundary."""
    request = load_json(RUN_ROOT / "observations" / "coverage" / "request.json")
    observation = load_json(RUN_ROOT / "observations" / "coverage" / "observation.log")
    record = load_json(RUN_ROOT / "run.json")
    p8_observed = pilot_gate.prediction_observation(record, "P8")
    p8_flags = evaluate.grade_observation(2, "new", p8_observed, "P8")
    isolated = pilot_gate.evaluate_record(record)
    original_records = pilot_gate.read_runs(EVALUATION_ROOT / "pilot" / "runs")
    original_p8 = pilot_gate.aggregate_prediction_flags(original_records)["P8"]
    trace = {
        "reproduction": {
            "run_id": record["run_id"],
            "scenario": record["scenario"],
            "arm": record["arm"],
            "run_instrument_valid": record["run_instrument_valid"],
            "instrument_errors": record["instrument_errors"],
            "inputs_unchanged": record["inputs_unchanged"],
            "coverage_log_sha256_matches_original": (
                record["logs"]["observations/coverage/observation.log"]
                == "4763d41168e397182c74d1cc527c23569e80cf266768a5d4f242cdbab7e31b7a"
            ),
        },
        "frozen_metadata": {
            "answer_key": str(EVALUATION_ROOT / "answer-key.json"),
            "answer_key_sha256": sha256(EVALUATION_ROOT / "answer-key.json"),
            "manifest": str(EVALUATION_ROOT / "scenario-2.fixtures.json"),
            "manifest_sha256": sha256(EVALUATION_ROOT / "scenario-2.fixtures.json"),
            "prediction_id": evaluate.EVAL_METADATA["prediction_id"],
        },
        "input_boundary": {
            "fixture_keys": sorted(record["fixtures"]),
            "citation_fixture_key_present": "citation" in record["fixtures"],
            "coverage_fixture_input": request["input"],
            "new_selected_paths": selected_paths(request, "new"),
            "old_selected_paths": selected_paths(request, "old"),
        },
        "observation_boundary": observation,
        "projection_boundary": {
            key: record["coverage"][key]
            for key in ("eligible_covered", "eligible_total", "unresolved_citations")
        },
        "evaluate_boundary": {
            "merged_p8_fields": {
                key: p8_observed.get(key)
                for key in ("eligible_covered", "eligible_total", "unresolved_citations")
            },
            "p8_flags": p8_flags,
        },
        "pilot_gate_boundary": {
            "passes": isolated["passes"],
            "failure_codes": [row["code"] for row in isolated["failures"]],
            "isolated_p8_new_defect_caught": int(not p8_flags),
            "original_matrix_p8_counts": original_p8,
        },
        "source_locations": {
            "input_selection": str(EVALUATION_ROOT / "run_arm.py") + ":516-519",
            "unknown_emission": str(EVALUATION_ROOT / "run_arm.py") + ":520-522",
            "p8_comparison": str(EVALUATION_ROOT / "evaluate.py") + ":224-232",
            "new_capture_counting": str(EVALUATION_ROOT / "pilot_gate.py") + ":242-258",
        },
    }
    (DIAGNOSTIC_ROOT / "trace.json").write_text(
        json.dumps(trace, indent=2, sort_keys=True) + "\n", encoding="utf-8"
    )
    (DIAGNOSTIC_ROOT / "fase1" / "isolated-pilot-evaluation.json").write_text(
        json.dumps(isolated, indent=2, sort_keys=True) + "\n", encoding="utf-8"
    )


if __name__ == "__main__":
    main()
