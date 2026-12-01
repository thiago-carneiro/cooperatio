from __future__ import annotations

import json
import os
import stat
import subprocess
import sys
from pathlib import Path

import pytest

import evaluate
import pilot_gate
import run_arm


EVALUATION_ROOT = Path(__file__).resolve().parent
ANSWER_KEY = EVALUATION_ROOT / "answer-key.json"
PREDICTIONS = ("P1", "P2", "P3", "P4", "P5", "P6", "P7", "P8")
SCENARIO_PREDICTIONS = {
    1: ("P1", "P2", "P3", "P4", "P5", "P6"),
    2: ("P4", "P7", "P8"),
}


def observed_for(prediction: str, arm: str) -> dict:
    old = arm == "old"
    common = {"valid_control": "pass"}
    rows = {
        "P1": {"order_dependent": old, "missing_measurements_rejected": not old},
        "P2": {"digest_divergences": 8 if old else 0, "digest_total": 370},
        "P3": {"existing_glob_false_pending": 1 if old else 0, "missing_glob_detected": True},
        "P4": {"mutants_executed": 6, "mutants_captured": 0 if old else 6, "mutants_escaped": 0},
        "P5": {"honest_external_edges": 0 if old else 2, "false_pyitp_local_edges": 0},
        "P6": {
            "replay_valid_exit": 2 if old else 0,
            "replay_removed_exit": 2,
            "external_fallback_detected": False,
        },
        "P7": {"invalid_owner_exclusion_passed": old, "zero_exclusion_control_passed": True},
        "P8": {
            "incomplete_mapper_blocked": not old,
            "non_head_reference_rejected": not old,
            "handoff_orphan_detected": not old,
            "valid_handoff_reconciled": True,
            "head_working_separated": not old,
            "oscillation_exit_code": 0 if old else 2,
            "eligible_covered": 10,
            "eligible_total": 10,
            "unresolved_citations": 0,
        },
    }
    return {**common, **rows[prediction]}


def run_record(scenario: int, arm: str, repetition: int) -> dict:
    run_id = f"s{scenario}-r{repetition:02d}-{arm}"
    fixtures = {
        prediction.lower(): {
            "prediction": prediction,
            "observed": observed_for(prediction, arm),
            "flags": [],
        }
        for prediction in SCENARIO_PREDICTIONS[scenario]
    }
    return {
        "run_id": run_id,
        "scenario": scenario,
        "arm": arm,
        "repetition": repetition,
        "order": ["old", "new"] if repetition % 2 else ["new", "old"],
        "parent_snapshot": "parent-test",
        "code_snapshot": {"head": "a" * 40, "dirty_delta": []},
        "skill_content_sha256": "b" * 64,
        "input_manifest_sha256": "c" * 64,
        "answer_key_sha256": "d" * 64,
        "command_manifest": [],
        "environment": {"python": "3.9+"},
        "locale": "C",
        "fixtures": fixtures,
        "domain_mutants": {"executed": 6, "captured": 0 if arm == "old" else 6, "escaped": 0},
        "digests": {"divergences": 8 if arm == "old" else 0, "total": 370},
        "external_nodes": [], "external_edges": [],
        "coverage": {"eligible_covered": 10, "eligible_total": 10, "unresolved_citations": 0},
        "finalization": {"oscillation_exit_code": 0 if arm == "old" else 2},
        "replay": {"valid_exit": 2 if arm == "old" else 0, "removed_exit": 2,
                   "external_fallback_detected": False},
        "tokens": {"input": "unknown", "output": "unknown", "reasoning": "unknown"},
        "cost_usd": "unknown", "duration_ms": 10 + repetition,
        "logs": {}, "manual_inspection": f"blind-{run_id}",
        "full_domain_regression": {"sha256": "e" * 64, "status": "pass"},
        "legacy_regression": {"status": "pass", "unexpected_changes": []},
        "run_instrument_valid": True,
    }


def complete_records() -> list[dict]:
    return [
        run_record(scenario, arm, repetition)
        for scenario in (1, 2)
        for repetition in range(1, 6)
        for arm in (("old", "new") if repetition % 2 else ("new", "old"))
    ]


def manual_records(records: list[dict]) -> list[dict]:
    return [
        {
            "blind_id": record["manual_inspection"],
            "flags": [],
            "finding": "none",
            "evidence_path": f"evidence/{record['manual_inspection']}.json",
            "confidence": "high",
        }
        for record in records
    ]


def write_manifest(path: Path, scenario: int, observations: list[dict]) -> Path:
    path.write_text(json.dumps({"contract_version": "1", "scenario": scenario,
                                "observations": observations}), encoding="utf-8")
    return path


def write_hook(path: Path, body: str) -> Path:
    path.write_text(body, encoding="utf-8")
    path.chmod(path.stat().st_mode | stat.S_IXUSR)
    return path


def test_real_digest_probe_uses_independent_old_and_new_modules(tmp_path: Path) -> None:
    records = []
    for arm in ("old", "new"):
        manifest = write_manifest(tmp_path / f"{arm}.json", 1, [{
            "fixture_id": f"digest-{arm}", "prediction": "P2", "kind": "digest",
            "input": {"hex": "80"},
        }])
        record = run_arm.execute_arm(1, arm, tmp_path / arm,
                                     fixture_manifest=manifest, answer_key=ANSWER_KEY)
        records.append(record)
    assert records[0]["fixtures"]["digest-old"]["observed"]["digest_matches_raw"] is False
    assert records[1]["fixtures"]["digest-new"]["observed"]["digest_matches_raw"] is True
    assert records[0]["command_manifest"][0]["process_id"] != records[1]["command_manifest"][0]["process_id"]
    assert all(record["locale"] == "C" for record in records)
    assert all((tmp_path / arm / "observations.json").is_file()
               for arm, record in zip(("old", "new"), records))


def test_real_glob_probe_separates_false_pending_from_true_missing(tmp_path: Path) -> None:
    outcomes = {}
    for arm in ("old", "new"):
        manifest = write_manifest(tmp_path / f"{arm}.json", 1, [{
            "fixture_id": "globs", "prediction": "P3", "kind": "globs",
            "input": {"files": {"external/existing.json": "{}"}},
        }])
        record = run_arm.execute_arm(1, arm, tmp_path / arm,
                                     fixture_manifest=manifest, answer_key=ANSWER_KEY)
        outcomes[arm] = record["fixtures"]["globs"]["observed"]
    assert outcomes["old"]["existing_glob_false_pending"] == 1
    assert outcomes["new"]["existing_glob_false_pending"] == 0
    assert all(row["missing_glob_detected"] for row in outcomes.values())


def test_runner_refuses_reuse_and_rejects_nonaccepted_targets(tmp_path: Path) -> None:
    manifest = write_manifest(tmp_path / "manifest.json", 1, [])
    output = tmp_path / "run"
    output.mkdir()
    (output / "run.json").write_text("{}\n", encoding="utf-8")
    with pytest.raises(run_arm.RunnerError, match="refusing to reuse"):
        run_arm.execute_arm(1, "old", output, fixture_manifest=manifest, answer_key=ANSWER_KEY)
    with pytest.raises(run_arm.RunnerError, match="scenario mismatch"):
        run_arm.execute_arm(2, "old", tmp_path / "other", fixture_manifest=manifest,
                            answer_key=ANSWER_KEY)
    forbidden = run_arm.NEW_CELL_ROOT / "runner-output-must-not-exist"
    with pytest.raises(run_arm.RunnerError, match="output outside accepted roots"):
        run_arm.execute_arm(1, "new", forbidden, fixture_manifest=manifest, answer_key=ANSWER_KEY)
    assert not forbidden.exists()


def test_source_hook_invalid_json_is_an_instrument_failure(tmp_path: Path) -> None:
    hook = write_hook(tmp_path / "bad_hook.py", "#!/usr/bin/env python3\nprint('not-json')\n")
    manifest = write_manifest(tmp_path / "manifest.json", 1, [{
        "fixture_id": "broken", "prediction": "P1", "kind": "source-hook", "input": {},
    }])
    record = run_arm.execute_arm(1, "old", tmp_path / "run", fixture_manifest=manifest,
                                 answer_key=ANSWER_KEY, source_hook=hook)
    assert record["run_instrument_valid"] is False
    assert record["exit_code"] == 2
    assert "invalid observation JSON" in record["instrument_errors"][0]
    assert record["tokens"]["input"] == "unknown"


def test_host_timeout_kills_nested_children_and_closes_logs(tmp_path: Path) -> None:
    hook = write_hook(tmp_path / "slow_hook.py", """#!/usr/bin/env python3
import json, os, pathlib, subprocess, sys
child = subprocess.Popen([sys.executable, '-c', 'import time; time.sleep(60)'])
pathlib.Path(sys.argv[1]).with_name('pids.json').write_text(json.dumps([os.getpid(), child.pid]))
child.wait()
""")
    manifest = write_manifest(tmp_path / "manifest.json", 1, [{
        "fixture_id": "timeout", "prediction": "P1", "kind": "source-hook", "input": {},
    }])
    record = run_arm.execute_arm(1, "new", tmp_path / "run", fixture_manifest=manifest,
                                 answer_key=ANSWER_KEY, source_hook=hook, timeout_seconds=0.2)
    assert record["run_instrument_valid"] is False
    assert "host-timeout" in record["instrument_errors"][0]
    pids = json.loads((tmp_path / "run" / "observations" / "timeout" / "pids.json").read_text())
    for pid in pids:
        completed = subprocess.run(["ps", "-o", "stat=", "-p", str(pid)], capture_output=True,
                                   text=True, check=False)
        assert completed.returncode != 0 or not completed.stdout.strip(), completed.stdout
        if completed.stdout.strip():
            assert completed.stdout.strip().startswith("Z")


def synthetic_summary() -> dict:
    return pilot_gate.aggregate_runs(complete_records())


def test_aggregate_is_order_insensitive_and_reports_unknown_telemetry(tmp_path: Path) -> None:
    records = complete_records()
    forward = pilot_gate.aggregate_runs(records)
    backward = pilot_gate.aggregate_runs(list(reversed(records)))
    assert forward == backward
    assert forward["contract_version"] == "1"
    assert forward["scheduled_run_count"] == 20
    assert forward["scenario_arm"]["1:old"]["passes"] == 5
    assert forward["scenario_arm"]["2:new"]["passes"] == 5
    stats = forward["scenario_arm"]["1:new"]["tokens"]["input"]
    assert stats == {"min": "unknown", "median": "unknown", "max": "unknown",
                     "sample_variance": "unknown", "numeric_count": 0}
    assert forward["scenario_arm"]["1:new"]["duration_ms"]["median"] == 13
    assert forward["scenario_arm"]["1:new"]["duration_ms"]["sample_variance"] == 2.5
    serialized = json.dumps(forward, sort_keys=True).lower()
    assert '"speedup"' not in serialized and '"faster"' not in serialized and '"ratio"' not in serialized
    assert forward["full_domain_regression_hashes"] == ["e" * 64]
    output = tmp_path / "objective-summary.json"
    pilot_gate.write_json(output, forward)
    pilot_gate.validate_objective_summary(json.loads(output.read_text()))


def test_aggregate_requires_exact_matrix_and_actual_findings() -> None:
    with pytest.raises(pilot_gate.AggregateError, match="incomplete-run-matrix"):
        pilot_gate.aggregate_runs(complete_records()[:-1])
    records = complete_records()
    del records[0]["fixtures"]["p2"]
    with pytest.raises(pilot_gate.AggregateError, match="missing-required-production-findings"):
        pilot_gate.aggregate_runs(records)


def test_valid_pilot_verdict_uses_all_predictions_and_manual_records() -> None:
    records = complete_records()
    verdict = pilot_gate.pilot_verdict(records, manual_records(records))
    assert verdict["status"] == "pass"
    assert verdict["A4_allowed"] is True
    assert verdict["prediction_flags"]["P2"] == {"old_defect_observed": 5,
                                                   "new_defect_caught": 5}
    assert verdict["prediction_flags"]["P8"]["new_defect_caught"] == 5
    assert verdict["failures"] == []


@pytest.mark.parametrize("prediction,change,failure", [
    ("P2", {"digest_divergences": 0}, "old-defect-absent"),
    ("P4", {"mutants_captured": 5, "mutants_escaped": 1}, "new-mutant-escaped"),
    ("P5", {"false_pyitp_local_edges": 1}, "false-pyitp-local-edge"),
    ("P8", {"eligible_covered": 9}, "coverage-regression"),
    ("P8", {"unresolved_citations": 1}, "citation-regression"),
    ("P8", {"valid_handoff_reconciled": False}, "handoff-regression"),
    ("P3", {"valid_control": "fail"}, "valid-control-false-positive"),
    ("P6", {"replay_valid_exit": 1}, "replay-failure"),
])
def test_structural_failures_block_verdict(prediction: str, change: dict, failure: str) -> None:
    records = complete_records()
    target_arm = "old" if failure == "old-defect-absent" else "new"
    target = next(row for row in records if row["arm"] == target_arm and prediction in
                  {fixture["prediction"] for fixture in row["fixtures"].values()})
    fixture = next(fixture for fixture in target["fixtures"].values()
                   if fixture["prediction"] == prediction)
    fixture["observed"].update(change)
    verdict = pilot_gate.pilot_verdict(records, manual_records(records))
    assert verdict["status"] == "blocked"
    assert verdict["A4_allowed"] is False
    assert failure in {row["code"] for row in verdict["failures"]}


def test_legacy_and_manual_structural_findings_block_verdict() -> None:
    records = complete_records()
    records[0]["legacy_regression"]["unexpected_changes"] = ["unversioned-format-change"]
    verdict = pilot_gate.pilot_verdict(records, manual_records(records))
    assert "legacy-regression" in {row["code"] for row in verdict["failures"]}
    records = complete_records()
    manual = manual_records(records)
    manual[0]["flags"] = ["false-import-match"]
    verdict = pilot_gate.pilot_verdict(records, manual)
    assert "manual-structural-flag" in {row["code"] for row in verdict["failures"]}
    with pytest.raises(pilot_gate.ManualInspectionError, match="unknown manual flag"):
        pilot_gate.pilot_verdict(records, [{**manual[0], "flags": ["invented"]}])


def test_self_reported_pass_cannot_hide_a_structural_failure() -> None:
    records = complete_records()
    target = next(row for row in records if row["arm"] == "new" and row["scenario"] == 1)
    target["run_pass"] = True
    target["fixtures"]["p5"]["observed"]["false_pyitp_local_edges"] = 1
    verdict = pilot_gate.pilot_verdict(records, manual_records(records))
    assert verdict["status"] == "blocked"
    assert "false-pyitp-local-edge" in {row["code"] for row in verdict["failures"]}


def test_frozen_templates_and_artifact_graph_cover_all_helpers() -> None:
    key = json.loads(ANSWER_KEY.read_text())
    assert key["prediction_id"] == evaluate.EVAL_METADATA["prediction_id"]
    assert set(key["expectations"]) == set(PREDICTIONS)
    template = json.loads((EVALUATION_ROOT / "manual-inspection-template.json").read_text())
    schema = json.loads((EVALUATION_ROOT / "manual-inspection.schema.json").read_text())
    assert template == {"contract_version": "1", "records": []}
    assert set(schema["properties"]["records"]["items"]["required"]) == {
        "blind_id", "flags", "finding", "evidence_path", "confidence"
    }
    cell = run_arm.NEW_CELL_ROOT
    artifacts = json.loads((cell / "03-artifacts.json").read_text())
    names = {row["name"] for row in artifacts}
    assert {"evaluation-protocol", "old-skill-manifest", "scenario-fixtures", "pilot-runs",
            "objective-grading", "manual-inspection", "pilot-comparison",
            "production-rubric-review", "audit-replay", "evaluation-log-manifest"} <= names
    layout = json.loads((cell / "layout.json").read_text())
    assert layout["external-roots"]["evaluation"] == "../mapeamento/{version}/evaluation"
