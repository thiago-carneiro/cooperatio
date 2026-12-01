"""Behavior and closed-contract tests for live domain sensitivity."""

from __future__ import annotations

import copy
import json
import subprocess
import sys
from pathlib import Path
from textwrap import dedent

import jsonschema
import pytest

import content_identity
import domain_sensitivity as ds
import validator

SCHEMA_PATH = Path(__file__).parents[1] / "05-contracts" / "domain-sensitivity.schema.json"
CHECKER_SOURCE = """\
import json
import sys
from pathlib import Path

work = Path(sys.argv[1])
mode = sys.argv[2]
bad = (work / "bad").exists()
output = work / "result.json"
if mode == "invalid-output":
    output.write_text("not-json")
    raise SystemExit(1)
if mode == "missing-output":
    raise SystemExit(1)
if mode == "false-accept":
    bad = False
if bad and mode == "quiet":
    output.write_text(json.dumps({"result": "pending", "defect": "not-measured"}))
    raise SystemExit(4)
defect = "bad-present" if bad else "none"
if bad and mode == "wrong-defect":
    defect = "other-defect"
result = "fail" if bad else "pass"
output.write_text(json.dumps({"result": result, "defect": defect}))
raise SystemExit(1 if bad else 0)
"""
MUTATION_SOURCE = """\
import sys
from pathlib import Path

work = Path(sys.argv[1])
if sys.argv[2] == "fail":
    raise SystemExit(9)
(work / "bad").write_text("defect\\n")
"""


def write_instruments(root: Path) -> tuple[Path, Path]:
    """Create the tiny live checker and mutation used by every fixture."""
    checker = root / "tiny_checker.py"
    mutation = root / "apply_mutation.py"
    checker.write_text(dedent(CHECKER_SOURCE), encoding="utf-8")
    mutation.write_text(dedent(MUTATION_SOURCE), encoding="utf-8")
    return checker, mutation


def make_manifest(root: Path, gate: str = "d-example", checker_mode: str = "normal",
                  mutation_mode: str = "normal", declared_gates: list[str] | None = None,
                  start_bad: bool = False) -> dict:
    """Build one immutable-fixture manifest with explicit expected evidence."""
    fixture = root / "source-fixture"
    fixture.mkdir()
    if start_bad:
        (fixture / "bad").write_text("defect\n", encoding="utf-8")
    checker, mutation = write_instruments(root)
    checker_argv = [sys.executable, str(checker), "{work}", checker_mode]
    return {
        "contract_version": "1",
        "declared_gates": declared_gates or [gate],
        "mutants": [{
            "id": "inject-bad",
            "gate": gate,
            "fixture": str(fixture),
            "alteration": "create the bad marker",
            "baseline_argv": checker_argv,
            "mutation_argv": [sys.executable, str(mutation), "{work}", mutation_mode],
            "checker_argv": checker_argv,
            "baseline_expected": {"exit_code": 0, "result": "pass", "defect": "none"},
            "expected": {"exit_code": 1, "result": "fail", "defect": "bad-present"},
            "outputs": ["result.json"],
        }],
    }


def run_one(manifest: dict, work: Path, runner=subprocess.run) -> dict:
    """Run the public interface with a fresh work directory."""
    return ds.run_domain_sensitivity(manifest, work, runner=runner)


def validation_hits(report: dict) -> tuple[list, list]:
    """Validate through both Draft-07 and the validator's supported subset."""
    schema = json.loads(SCHEMA_PATH.read_text(encoding="utf-8"))
    draft_hits = list(jsonschema.Draft7Validator(schema).iter_errors(report))
    subset_hits = validator.check_against_schema(report, schema, "$domain-sensitivity")
    assert validator.unsupported_keywords(schema) == []
    return draft_hits, subset_hits


def test_one_mutant_is_caught_only_after_a_valid_baseline(tmp_path: Path) -> None:
    manifest = make_manifest(tmp_path)
    calls = []

    def tracking_runner(argv, **kwargs):
        calls.append(Path(argv[1]).stem)
        return subprocess.run(argv, **kwargs)

    report = run_one(manifest, tmp_path / "work", tracking_runner)
    mutant = report["mutants"][0]
    assert calls == ["tiny_checker", "apply_mutation", "tiny_checker"]
    assert report["summary"]["baseline_failed"] == 0
    assert mutant["observed"]["result"] == "caught"
    assert mutant["observed"]["reason"] == "specific-defect-observed"
    assert mutant["baseline"]["exit_code"] == 0
    assert mutant["source_sha256"] != mutant["mutated_sha256"]
    assert mutant["observed"]["defect"] == "bad-present"
    assert not (tmp_path / "source-fixture" / "bad").exists()


def test_false_accept_is_an_escaped_mutant_and_blocks_success(tmp_path: Path) -> None:
    manifest = make_manifest(tmp_path, checker_mode="false-accept")
    report = run_one(manifest, tmp_path / "work")
    observed = report["mutants"][0]["observed"]
    assert report["summary"]["escaped"] == 1
    assert observed["result"] == "escaped"
    assert observed["reason"] == "false-accept"
    assert ds.report_exit_code(report) == 1


def test_quiet_pending_is_not_caught_or_not_measured_success(tmp_path: Path) -> None:
    manifest = make_manifest(tmp_path, checker_mode="quiet")
    report = run_one(manifest, tmp_path / "work")
    observed = report["mutants"][0]["observed"]
    assert observed["checker_result"] == "pending"
    assert observed["result"] == "escaped"
    assert observed["reason"] == "pending-not-caught"
    assert report["summary"]["escaped"] == 1


def test_failure_with_the_wrong_specific_defect_does_not_count(tmp_path: Path) -> None:
    manifest = make_manifest(tmp_path, checker_mode="wrong-defect")
    report = run_one(manifest, tmp_path / "work")
    observed = report["mutants"][0]["observed"]
    assert observed["exit_code"] == 1
    assert observed["checker_result"] == "fail"
    assert observed["defect"] == "other-defect"
    assert observed["result"] == "escaped"
    assert observed["reason"] == "wrong-defect"


def test_uncovered_gate_is_named_even_when_another_gate_is_caught(tmp_path: Path) -> None:
    manifest = make_manifest(tmp_path, declared_gates=["d-example", "d-other"])
    report = run_one(manifest, tmp_path / "work")
    assert report["summary"]["uncovered_gates"] == ["d-other"]
    assert report["summary"]["declared_gates"] == 2
    assert report["gate_coverage"][0]["caught"] == 1
    assert report["gate_coverage"][1]["declared_mutants"] == 0
    assert ds.report_exit_code(report) == 1


def test_invalid_baseline_is_an_instrument_failure_before_mutation(tmp_path: Path) -> None:
    manifest = make_manifest(tmp_path, start_bad=True)
    calls = []

    def tracking_runner(argv, **kwargs):
        calls.append(Path(argv[1]).stem)
        return subprocess.run(argv, **kwargs)

    report = run_one(manifest, tmp_path / "work", tracking_runner)
    assert calls == ["tiny_checker"]
    assert report["summary"]["instrument_failure"] == 1
    assert report["summary"]["baseline_failed"] == 1
    assert report["summary"]["executed"] == 0
    assert report["mutants"][0]["observed"]["reason"] == "baseline-mismatch"
    assert ds.report_exit_code(report) == 2


def test_failed_mutation_is_not_a_caught_defect(tmp_path: Path) -> None:
    manifest = make_manifest(tmp_path, mutation_mode="fail")
    report = run_one(manifest, tmp_path / "work")
    observed = report["mutants"][0]["observed"]
    assert report["summary"]["instrument_failure"] == 1
    assert report["summary"]["executed"] == 0
    assert observed["result"] == "instrument-failure"
    assert observed["reason"] == "mutation-failed"
    assert observed["exit_code"] is None


def test_missing_checker_output_is_an_instrument_failure(tmp_path: Path) -> None:
    manifest = make_manifest(tmp_path)
    broken_checker = list(manifest["mutants"][0]["checker_argv"])
    broken_checker[-1] = "missing-output"
    manifest["mutants"][0]["checker_argv"] = broken_checker
    report = run_one(manifest, tmp_path / "work")
    observed = report["mutants"][0]["observed"]
    assert observed["result"] == "instrument-failure"
    assert observed["reason"] == "checker-output-missing"
    assert observed["checker_result"] is None
    assert ds.report_exit_code(report) == 2


def test_duplicate_mutant_ids_fail_before_any_execution(tmp_path: Path) -> None:
    manifest = make_manifest(tmp_path)
    manifest["mutants"].append(copy.deepcopy(manifest["mutants"][0]))
    calls = []

    def forbidden_runner(argv, **kwargs):
        calls.append(argv)
        raise AssertionError("runner must not execute")

    with pytest.raises(ds.SensitivityError, match="duplicate mutant id"):
        run_one(manifest, tmp_path / "work", forbidden_runner)
    assert calls == []
    assert not (tmp_path / "work").exists()


def test_malformed_checker_output_is_hashed_despite_instrument_failure(tmp_path: Path) -> None:
    manifest = make_manifest(tmp_path)
    broken_checker = list(manifest["mutants"][0]["checker_argv"])
    broken_checker[-1] = "invalid-output"
    manifest["mutants"][0]["checker_argv"] = broken_checker
    report = run_one(manifest, tmp_path / "work")
    observed = report["mutants"][0]["observed"]
    assert observed["reason"] == "checker-output-invalid"
    assert len(observed["outputs"]) == 1
    output = tmp_path / "work" / "inject-bad" / "fixture" / "result.json"
    assert observed["outputs"][0]["sha256"] == content_identity.content_digest(output)


def test_duplicate_output_paths_fail_before_any_execution(tmp_path: Path) -> None:
    manifest = make_manifest(tmp_path)
    manifest["mutants"][0]["outputs"] = ["result.json", "./result.json"]
    with pytest.raises(ds.SensitivityError, match="duplicate output path"):
        run_one(manifest, tmp_path / "work")
    assert not (tmp_path / "work").exists()


def test_existing_mutant_work_path_is_refused_before_execution(tmp_path: Path) -> None:
    manifest = make_manifest(tmp_path)
    (tmp_path / "work" / "inject-bad").mkdir(parents=True)
    with pytest.raises(ds.SensitivityError, match="refusing to reuse"):
        run_one(manifest, tmp_path / "work")
    assert not (tmp_path / "work" / "inject-bad" / "fixture").exists()


def test_every_log_and_checker_output_has_its_canonical_hash(tmp_path: Path) -> None:
    report = run_one(make_manifest(tmp_path), tmp_path / "work")
    mutant = report["mutants"][0]
    evidence = [mutant["baseline"]["log"], *mutant["baseline"]["outputs"],
                mutant["mutation"]["log"], mutant["observed"]["log"],
                *mutant["observed"]["outputs"]]
    assert len(evidence) == 5
    for row in evidence:
        path = Path(row["path"])
        assert path.is_file()
        assert row["sha256"] == content_identity.content_digest(path)


def test_schema_accepts_a_complete_closed_report(tmp_path: Path) -> None:
    report = run_one(make_manifest(tmp_path), tmp_path / "work")
    draft_hits, subset_hits = validation_hits(report)
    assert draft_hits == []
    assert subset_hits == []


def test_schema_rejects_an_unknown_report_field(tmp_path: Path) -> None:
    report = run_one(make_manifest(tmp_path), tmp_path / "work")
    report["accepted"] = True
    draft_hits, subset_hits = validation_hits(report)
    assert draft_hits
    assert subset_hits


def test_schema_rejects_a_missing_expected_defect(tmp_path: Path) -> None:
    report = run_one(make_manifest(tmp_path), tmp_path / "work")
    del report["mutants"][0]["expected_defect"]
    draft_hits, subset_hits = validation_hits(report)
    assert draft_hits
    assert subset_hits


def test_schema_rejects_caught_status_without_a_mutation_hash(tmp_path: Path) -> None:
    report = run_one(make_manifest(tmp_path), tmp_path / "work")
    report["mutants"][0]["mutated_sha256"] = None
    draft_hits, subset_hits = validation_hits(report)
    assert draft_hits
    assert subset_hits


@pytest.mark.parametrize("checker_mode,mutation_mode,start_bad,expected_exit", [
    ("normal", "normal", False, 0),
    ("false-accept", "normal", False, 1),
    ("normal", "normal", True, 2),
])
def test_cli_maps_caught_escape_and_instrument_failure_to_exit_codes(
        tmp_path: Path, checker_mode: str, mutation_mode: str,
        start_bad: bool, expected_exit: int) -> None:
    manifest = make_manifest(tmp_path, checker_mode=checker_mode,
                             mutation_mode=mutation_mode, start_bad=start_bad)
    manifest_path = tmp_path / "manifest.json"
    output_path = tmp_path / "report.json"
    manifest_path.write_text(json.dumps(manifest), encoding="utf-8")
    code = ds.main(["--manifest", str(manifest_path), "--work", str(tmp_path / "cli-work"),
                    "--output", str(output_path)])
    assert code == expected_exit
    assert output_path.is_file()
    assert json.loads(output_path.read_text(encoding="utf-8"))["contract_version"] == "1"
