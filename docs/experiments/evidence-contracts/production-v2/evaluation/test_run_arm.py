from __future__ import annotations

import json
import stat
import subprocess
from pathlib import Path

import pytest

import run_arm


EVALUATION_ROOT = Path(__file__).resolve().parent
ANSWER_KEY = EVALUATION_ROOT / "answer-key.json"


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


def test_real_probes_execute_arm_behaviors_without_model_calls(tmp_path: Path) -> None:
    observations = [
        {"fixture_id": "structured", "prediction": "P1", "kind": "structured", "input": {}},
        {"fixture_id": "imports", "prediction": "P5", "kind": "imports", "input": {}},
        {"fixture_id": "owner", "prediction": "P7", "kind": "owner", "input": {}},
        {"fixture_id": "provenance", "prediction": "P8", "kind": "provenance", "input": {}},
        {"fixture_id": "finalization", "prediction": "P8", "kind": "finalization", "input": {}},
    ]
    manifest = write_manifest(tmp_path / "manifest.json", 2, observations)
    results = {arm: run_arm.execute_arm(2, arm, tmp_path / arm, fixture_manifest=manifest,
                                        answer_key=ANSWER_KEY)["fixtures"] for arm in ("old", "new")}
    assert results["old"]["structured"]["observed"]["order_dependent"] is True
    assert results["new"]["structured"]["observed"]["missing_measurements_rejected"] is True
    assert results["new"]["imports"]["observed"]["honest_external_edges"] == 2
    assert results["old"]["owner"]["observed"]["invalid_owner_exclusion_passed"] is True
    assert results["new"]["owner"]["observed"]["invalid_owner_exclusion_passed"] is False
    assert results["new"]["provenance"]["observed"]["head_working_separated"] is True
    assert results["new"]["finalization"]["observed"]["oscillation_exit_code"] == 2


def test_live_domain_and_replay_probes_execute_current_cell(tmp_path: Path) -> None:
    cell = run_arm.NEW_CELL_ROOT
    observations = [
        {"fixture_id": "domain", "prediction": "P4", "kind": "domain-mutants",
         "input": {"manifest": str(cell / "08-validator" / "domain-mutants.json")}},
        {"fixture_id": "replay", "prediction": "P6", "kind": "replay",
         "input": {"bundle": str(run_arm.EVALUATION_ROOT.parent / "replay" / "valid" / "bundle"),
                   "remove": "bin/git"}},
    ]
    manifest = write_manifest(tmp_path / "manifest.json", 1, observations)
    record = run_arm.execute_arm(1, "new", tmp_path / "run", fixture_manifest=manifest,
                                 answer_key=ANSWER_KEY, timeout_seconds=60.0)
    domain = record["fixtures"]["domain"]["observed"]
    replay = record["fixtures"]["replay"]["observed"]
    assert domain["mutants_executed"] == domain["mutants_captured"] > 0
    assert domain["mutants_escaped"] == 0
    assert replay["replay_valid_exit"] == 0
    assert replay["replay_removed_exit"] != 0
    assert replay["external_fallback_detected"] is False


def test_default_scenario_one_reproduces_expected_old_and_new_flags(tmp_path: Path) -> None:
    manifest = run_arm.default_fixture_manifest(ANSWER_KEY, 1)
    records = {arm: run_arm.execute_arm(1, arm, tmp_path / arm, fixture_manifest=manifest,
                                        answer_key=ANSWER_KEY, timeout_seconds=60.0)
               for arm in ("old", "new")}
    assert all(record["run_instrument_valid"] for record in records.values())
    assert all(record["run_pass"] for record in records.values())
    assert records["old"]["fixtures"]["digest"]["flags"] == []
    assert records["new"]["fixtures"]["digest"]["flags"] == []
    assert records["old"]["digests"]["digest_divergences"] == 8
    assert records["new"]["digests"]["digest_divergences"] == 0


def test_scenario_two_old_defects_are_reproduced_without_extra_failures(tmp_path: Path) -> None:
    record = run_arm.execute_arm(2, "old", tmp_path / "run",
                                 fixture_manifest=run_arm.default_fixture_manifest(ANSWER_KEY, 2),
                                 answer_key=ANSWER_KEY, timeout_seconds=60.0)
    assert record["run_instrument_valid"] is True
    assert record["run_pass"] is True
    assert record["fixtures"]["owner"]["observed"]["invalid_owner_exclusion_passed"] is True
    assert record["coverage"]["eligible_covered"] == 10
    assert record["coverage"]["unresolved_citations"] == 0


def test_scenario_two_current_probes_preserve_valid_controls(tmp_path: Path) -> None:
    record = run_arm.execute_arm(2, "new", tmp_path / "run",
                                 fixture_manifest=run_arm.default_fixture_manifest(ANSWER_KEY, 2),
                                 answer_key=ANSWER_KEY, timeout_seconds=60.0)
    fixtures = record["fixtures"]
    assert record["run_instrument_valid"] is True
    assert fixtures["mapper"]["observed"]["incomplete_mapper_blocked"] is True
    assert fixtures["mapper"]["observed"]["valid_control"] == "pass"
    assert fixtures["handoff"]["observed"]["handoff_orphan_detected"] is True
    assert fixtures["handoff"]["observed"]["valid_handoff_reconciled"] is True
    assert fixtures["nonhead"]["observed"]["non_head_reference_rejected"] is True
    assert fixtures["coverage"]["observed"]["eligible_covered"] == "unknown"
    assert record["run_pass"] is False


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


def test_input_mutation_during_hook_invalidates_run(tmp_path: Path) -> None:
    hook = write_hook(tmp_path / "mutating_hook.py", """#!/usr/bin/env python3
import json, os, pathlib
pathlib.Path(os.environ['COOPERATIO_INPUT_MANIFEST']).write_text('{}')
print(json.dumps({'order_dependent': True, 'missing_measurements_rejected': False}))
""")
    manifest = write_manifest(tmp_path / "manifest.json", 1, [{
        "fixture_id": "mutation", "prediction": "P1", "kind": "source-hook", "input": {},
    }])
    record = run_arm.execute_arm(1, "old", tmp_path / "run", fixture_manifest=manifest,
                                 answer_key=ANSWER_KEY, source_hook=hook)
    assert record["inputs_unchanged"] is False
    assert record["run_instrument_valid"] is False
    assert record["exit_code"] == 2
    assert "input or code identity changed" in record["instrument_errors"][-1]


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
