#!/usr/bin/env python3
"""Test whether real small-fixture results remove P8 unknowns without fake counts."""

from __future__ import annotations

import copy
import json
from pathlib import Path
import shutil
import subprocess
import sys

DIAGNOSTIC_ROOT = Path(__file__).resolve().parent
PROBE_ROOT = DIAGNOSTIC_ROOT / "fase3"
VALID_FIXTURE = Path(
    "/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/production-cell-mapeamento-v2/"
    "08-validator/domain-fixtures/valid"
)
EVALUATION_ROOT = Path(
    "/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation"
)
MUTATION_CHECKER = (
    VALID_FIXTURE.parent.parent / "domain_mutations.py"
)
sys.path.insert(0, str(EVALUATION_ROOT))

import evaluate  # noqa: E402
import pilot_gate  # noqa: E402
import run_arm  # noqa: E402


def load_json(path: Path) -> dict:
    """Read one JSON object from the diagnostic or frozen input tree."""
    return json.loads(path.read_text(encoding="utf-8"))


def produce_real_results(work: Path) -> dict:
    """Run the declared valid baseline, writing only beneath the probe root."""
    shutil.copytree(VALID_FIXTURE, work)
    completed = subprocess.run(
        [
            sys.executable, "-B", str(MUTATION_CHECKER), "check",
            "--work", str(work), "--case", "guide-missing",
        ],
        check=False,
        capture_output=True,
        text=True,
        env={
            "LC_ALL": "C",
            "LANG": "C",
            "PATH": "/usr/bin:/bin",
            "PYTHONDONTWRITEBYTECODE": "1",
        },
    )
    process = {
        "argv": completed.args,
        "exit_code": completed.returncode,
        "stdout": completed.stdout,
        "stderr": completed.stderr,
    }
    if completed.returncode != 0:
        raise RuntimeError(f"valid baseline failed: {process}")
    return process


def main() -> None:
    """Compare original and real-result observations with the frozen graders."""
    work = PROBE_ROOT / "valid-work"
    process = produce_real_results(work)
    checks = work / "mapping" / "checks"
    coverage_path = checks / "coverage.json"
    citation_path = checks / "citation-resolution.json"
    coverage = load_json(coverage_path)
    citations = load_json(citation_path)
    assert coverage["result"] == "pass"
    assert citations["result"] == "pass"
    eligible = [
        row for row in coverage["inputs"]
        if row["path"].endswith(".map.json")
    ]
    eligible_total = len(eligible)
    assert eligible_total == 1
    observed = run_arm.probe_coverage_summary({
        "arm": "new",
        "input": {
            "coverage": str(coverage_path),
            "citations": str(citation_path),
            "eligible_total": eligible_total,
        },
    })
    assert observed == {
        "eligible_covered": 1,
        "eligible_total": 1,
        "unresolved_citations": 0,
    }
    original_record = load_json(DIAGNOSTIC_ROOT / "fase1" / "scenario2-new" / "run.json")
    original_p8 = pilot_gate.prediction_observation(original_record, "P8")
    original_flags = evaluate.grade_observation(2, "new", original_p8, "P8")
    injected_record = copy.deepcopy(original_record)
    injected_record["run_id"] = "scenario2-new-real-n1"
    injected_record["fixtures"]["coverage"]["observed"] = observed
    injected_p8 = pilot_gate.prediction_observation(injected_record, "P8")
    injected_flags = evaluate.grade_observation(2, "new", injected_p8, "P8")
    injected_evaluation = pilot_gate.evaluate_record(injected_record)
    assert original_flags == ["P8 coverage regression", "P8 citation regression"]
    assert injected_flags == ["P8 coverage regression"]
    result = {
        "hypothesis": (
            "The three unknown values originate only from missing selected v2 result files, "
            "not from a missing citation fixture key or a wrong input field."
        ),
        "probe_isolation": {
            "valid_fixture_source": str(VALID_FIXTURE),
            "copied_work": str(work),
            "production_inputs_modified": False,
            "valid_baseline_process": process,
        },
        "real_source_results": {
            "coverage_path": str(coverage_path),
            "citation_path": str(citation_path),
            "coverage_result": coverage["result"],
            "citation_result": citations["result"],
            "actual_eligible_map_count": eligible_total,
            "actual_citation_measurement": next(
                row["value"] for row in citations["measurements"]
                if row["name"] == "unresolved_citations"
            ),
        },
        "before": {
            "observed": {
                key: original_p8.get(key)
                for key in ("eligible_covered", "eligible_total", "unresolved_citations")
            },
            "p8_flags": original_flags,
            "p8_new_defect_caught": int(not original_flags),
        },
        "after_real_n1_inputs": {
            "observed": observed,
            "p8_flags": injected_flags,
            "p8_new_defect_caught": int(not injected_flags),
            "pilot_failure_codes": [
                row["code"] for row in injected_evaluation["failures"]
            ],
            "pilot_passes": injected_evaluation["passes"],
        },
        "interpretation": {
            "unknowns_removed_by_valid_inputs": True,
            "citation_condition_now_true": True,
            "frozen_ten_target_condition_now_true": False,
            "success_counts_fabricated": False,
            "green_measurement_produced": False,
        },
    }
    (DIAGNOSTIC_ROOT / "minimal-probe.json").write_text(
        json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8"
    )


if __name__ == "__main__":
    main()
