from __future__ import annotations

import os
import re
import subprocess
import sys
from pathlib import Path

import pytest

import evaluate

SPEC = Path("/tgdesenv/src/proj0/u4w7/src/cooperatio/docs/specs/2026-11-28-evidence-contracts-design.md")
EVALUATION_ROOT = Path(__file__).resolve().parent


def test_prediction_is_verbatim_and_precedes_imports() -> None:
    blocks = re.findall(
        r"```text\n(PREDICTION integrity-pack-v2-2026-11-28\n.*?)```",
        SPEC.read_text(encoding="utf-8"),
        re.S,
    )
    assert evaluate.PREDICTION == blocks[0]
    assert evaluate.PREDICTION in evaluate.__doc__


def test_schedule_has_twenty_new_runs_and_alternates() -> None:
    runs = evaluate.build_schedule()
    assert len(runs) == 20
    assert len({run.run_id for run in runs}) == 20
    for run in runs:
        expected = ("old", "new") if run.repetition % 2 else ("new", "old")
        assert run.order == expected


def test_grading_keeps_old_defect_observation_distinct_from_new_capture() -> None:
    assert evaluate.grade_observation(1, "old", {"digest_divergences": 8}) == []
    assert "P2 old defect absent" in evaluate.grade_observation(
        1, "old", {"digest_divergences": 0}
    )
    assert evaluate.grade_observation(1, "new", {"digest_divergences": 0}) == []


def test_cost_policy_is_descriptive_only() -> None:
    eval_metadata = evaluate.EVAL_METADATA
    assert eval_metadata
    assert eval_metadata["tokens_unavailable"] == "unknown"
    assert eval_metadata["speed_claim"] is False
    assert evaluate.GRADER["manual_flags"] == [
        "false-import-match",
        "false-citation-match",
        "scope-misclassification",
    ]


def test_run_one_refuses_reuse_and_preserves_unknown_tokens(tmp_path: Path) -> None:
    request = evaluate.build_schedule()[0]

    def runner(req: evaluate.RunRequest, output: Path) -> dict:
        return {
            "fixtures": {},
            "tokens": {"input": None, "output": 11, "reasoning": None},
            "duration_ms": 12,
            "exit_code": 0,
        }

    record = evaluate.run_one(request, runner, tmp_path)
    assert record["tokens"] == {
        "input": "unknown",
        "output": 11,
        "reasoning": "unknown",
    }
    assert record["order"] == list(request.order)
    assert (tmp_path / request.run_id / "run.json").is_file()
    with pytest.raises(evaluate.RunError, match="refusing to reuse"):
        evaluate.run_one(request, runner, tmp_path)


def test_run_record_requires_provenance_and_hashes(tmp_path: Path) -> None:
    record = {"run_id": "x"}
    hits = evaluate.validate_run_record(record)
    for required in (
        "input_manifest_sha256",
        "answer_key_sha256",
        "command_manifest",
        "locale",
        "code_snapshot",
        "manual_inspection",
    ):
        assert required in hits


def test_execute_matrix_uses_frozen_protocol_and_unique_outputs(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    requests = evaluate.build_schedule()[:2]
    monkeypatch.setattr(evaluate, "build_schedule", lambda: requests)
    calls = []

    def executor(scenario, arm, output, **kwargs):
        calls.append((scenario, arm, output, kwargs))
        return {"duration_ms": 1, "tokens": {}, "fixtures": {}}

    records = evaluate.execute_matrix(EVALUATION_ROOT / "answer-key.json", tmp_path,
                                      executor=executor)
    assert len(records) == len(calls) == 2
    assert [call[2].name for call in calls] == [request.run_id for request in requests]
    assert all(call[3]["answer_key"] == EVALUATION_ROOT / "answer-key.json" for call in calls)
    assert all(call[3]["fixture_manifest"].name == f"scenario-{call[0]}.fixtures.json"
               for call in calls)
    assert all(Path(call[2] / "run.json").is_file() for call in calls)


def test_run_one_fake_runners_use_separate_processes(tmp_path: Path) -> None:
    def runner(req: evaluate.RunRequest, output: Path) -> dict:
        environment = dict(os.environ)
        environment["LC_ALL"] = "C"
        completed = subprocess.run(
            [sys.executable, "-B", "-c", "import os; print(os.getpid())"],
            cwd=output,
            env=environment,
            check=True,
            capture_output=True,
            text=True,
        )
        return {
            "fixtures": {},
            "tokens": {},
            "locale": environment["LC_ALL"],
            "duration_ms": 12,
            "exit_code": 0,
            "process_id": int(completed.stdout),
        }

    requests = evaluate.build_schedule()[:2]
    first = evaluate.run_one(requests[0], runner, tmp_path / "first")
    second = evaluate.run_one(requests[1], runner, tmp_path / "second")
    assert first["process_id"] != second["process_id"]
    assert first["locale"] == second["locale"] == "C"
    assert first["run_id"] != second["run_id"]
    assert (tmp_path / "first" / requests[0].run_id / "run.json").is_file()
    assert (tmp_path / "second" / requests[1].run_id / "run.json").is_file()
