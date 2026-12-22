"""Live baseline-first mutation tests for every declared v2 domain gate."""

from __future__ import annotations

import copy
import json
from pathlib import Path
import shutil
import subprocess
import sys

import pytest

import domain_mutations as mutations
import domain_sensitivity as sensitivity
import validator


CELL_ROOT = Path(__file__).resolve().parents[1]
VALIDATOR_ROOT = CELL_ROOT / "08-validator"
MANIFEST_PATH = VALIDATOR_ROOT / "domain-mutants.json"
FIXTURE_PATH = VALIDATOR_ROOT / "domain-fixtures" / "valid"
REPORT_SCHEMA = CELL_ROOT / "05-contracts" / "domain-sensitivity.schema.json"
GATES_PATH = CELL_ROOT / "06-gates.md"
EXPECTED_COUNTS = {
    "d-citation-resolution": 2,
    "d-coverage": 4,
    "d-dependency-evidence": 5,
    "d-diagram-consistency": 1,
    "d-review-findings": 1,
    "d-schema-validation": 3,
}
DOMAIN_RESULT_NAMES = (
    "citation-resolution.json", "coverage.json", "dependency-evidence.json",
    "diagram-consistency.json", "review-findings.json", "schema-validation.json",
)
MANDATORY_CASES = {
    "diagram-node-missing",
    "duplicate-api-id",
    "generated-reference-outside-head",
    "guide-missing",
    "handoff-graph-invented",
    "handoff-orphan",
    "nonutf8-digest-divergence",
    "owner-exclusion-no-cover",
    "owner-exclusion-open",
    "pyitp-local-false-edge",
    "review-high-open",
    "reversed-edge",
    "schema-unknown-field",
    "unitary-magnitude",
    "unsupported-edge",
    "working-outside-allowlist",
}


def load_manifest() -> dict:
    """Read the exact live matrix rather than generating a different test set."""
    return json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))


def copy_valid_fixture(destination: Path) -> Path:
    """Copy immutable inputs into a per-test writable work directory."""
    shutil.copytree(FIXTURE_PATH, destination)
    return destination


def run_matrix(work: Path) -> dict:
    """Execute the production runner with the shipped manifest."""
    return sensitivity.run_domain_sensitivity(load_manifest(), work)


def schema_hits(report: dict) -> list:
    """Check the closed report through the shipped Python 3.9 subset."""
    schema = json.loads(REPORT_SCHEMA.read_text(encoding="utf-8"))
    subset_hits = validator.check_against_schema(report, schema, "$domain-sensitivity")
    assert validator.unsupported_keywords(schema) == []
    return subset_hits


@pytest.fixture(scope="module")
def live_report(tmp_path_factory: pytest.TempPathFactory) -> dict:
    """Run the expensive real matrix once and share only its JSON result."""
    work = tmp_path_factory.mktemp("domain-live-matrix")
    report = run_matrix(work)
    assert report["summary"]["caught"] == len(MANDATORY_CASES)
    return report


def test_manifest_covers_every_declared_domain_gate_and_mandatory_case() -> None:
    manifest = load_manifest()
    gate_text = GATES_PATH.read_text(encoding="utf-8")
    declared = sorted(set(EXPECTED_COUNTS))
    rows = manifest["mutants"]
    schema = json.loads(REPORT_SCHEMA.read_text(encoding="utf-8"))
    assert {row["id"] for row in rows} == MANDATORY_CASES
    assert len(rows) == len(MANDATORY_CASES)
    assert manifest["declared_gates"] == declared
    assert all(f"`{gate}`" in gate_text for gate in declared)
    counts = {gate: sum(row["gate"] == gate for row in rows) for gate in declared}
    assert counts == EXPECTED_COUNTS
    assert "gate" in schema["properties"]["mutants"]["items"]["properties"]
    assert all(Path(row["fixture"]) == FIXTURE_PATH for row in rows)


def test_valid_control_is_green_for_all_underlying_domain_checkers(tmp_path: Path) -> None:
    work = copy_valid_fixture(tmp_path / "valid-control")

    exit_code = mutations.run_case(work, "owner-exclusion-open")
    measurement = json.loads((work / "domain-measurement.json").read_text(encoding="utf-8"))

    assert exit_code == 0
    assert measurement == {"result": "pass", "defect": "none"}
    for name in DOMAIN_RESULT_NAMES:
        result = json.loads((work / "mapping" / "checks" / name).read_text(encoding="utf-8"))
        assert result["result"] == "pass"


def test_review_high_mutation_targets_the_contracted_cell_notes(tmp_path: Path) -> None:
    """The live review defect mutates the same cell artifact the checker reads."""
    work = copy_valid_fixture(tmp_path / "review-high-cell-contract")
    mapping_notes = work / "mapping" / "open-notes.json"
    original_mapping_notes = mapping_notes.read_bytes()

    exit_code = run_mutation(work, "review-high-open")

    assert exit_code == 0
    notes = json.loads((work / "cell" / "open-notes.json").read_text(encoding="utf-8"))
    assert [row["severity"] for row in notes] == ["high"]
    assert mapping_notes.read_bytes() == original_mapping_notes


def test_review_high_mutation_is_caught_from_cell_notes_provenance(tmp_path: Path) -> None:
    """The copied checker measures the same cell notes the live mutation changes."""
    work = copy_valid_fixture(tmp_path / "review-high-cell-detection")
    assert run_mutation(work, "review-high-open") == 0

    exit_code = mutations.run_case(work, "review-high-open")
    measurement = json.loads((work / "domain-measurement.json").read_text(encoding="utf-8"))

    assert (exit_code, measurement) == (1, {"result": "fail", "defect": "review-high-open"})


def test_missing_guide_measures_coverage_failure_not_instrument_failure(tmp_path: Path) -> None:
    work = copy_valid_fixture(tmp_path / "guide-missing")
    assert mutations.run_case(work, "guide-missing") == 0

    assert run_mutation(work, "guide-missing") == 0
    exit_code = mutations.run_case(work, "guide-missing")
    measurement = json.loads((work / "domain-measurement.json").read_text(encoding="utf-8"))

    assert exit_code == 1
    assert measurement == {"result": "fail", "defect": "guide-missing"}


def test_pyitp_local_self_edge_is_the_specific_false_dependency(tmp_path: Path) -> None:
    work = copy_valid_fixture(tmp_path / "pyitp-local")
    assert mutations.run_case(work, "pyitp-local-false-edge") == 0

    assert run_mutation(work, "pyitp-local-false-edge") == 0
    exit_code = mutations.run_case(work, "pyitp-local-false-edge")
    measurement = json.loads((work / "domain-measurement.json").read_text(encoding="utf-8"))

    assert exit_code == 1
    assert measurement == {"result": "fail", "defect": "pyitp-local-false-edge"}


def test_unitary_magnitude_reports_two_missing_assertions(tmp_path: Path) -> None:
    work = copy_valid_fixture(tmp_path / "unitary")
    assert mutations.run_case(work, "unitary-magnitude") == 0

    assert run_mutation(work, "unitary-magnitude") == 0
    exit_code = mutations.run_case(work, "unitary-magnitude")
    measurement = json.loads((work / "domain-measurement.json").read_text(encoding="utf-8"))

    assert exit_code == 2
    assert measurement["result"] == "tool-failure"
    assert measurement["defect"] == "two-missing-required-measurements"


def run_mutation(work: Path, case: str) -> int:
    """Apply one shipped mutation through its public CLI."""
    return mutations.main(["mutate", "--work", str(work), "--kind", case])


def test_escaped_control_blocks_report(tmp_path: Path) -> None:
    manifest = load_manifest()
    manifest["declared_gates"] = ["d-coverage"]
    manifest["mutants"] = [copy.deepcopy(next(
        row for row in manifest["mutants"] if row["id"] == "guide-missing"
    ))]
    manifest["mutants"][0]["mutation_argv"] = [sys.executable, "-c", "pass"]

    report = sensitivity.run_domain_sensitivity(manifest, tmp_path / "escaped")
    observed = report["mutants"][0]["observed"]

    assert observed["reason"] == "false-accept"
    assert observed["result"] == "escaped"
    assert sensitivity.report_exit_code(report) == 1


def test_wrong_defect_and_checker_mismatch_do_not_pass(tmp_path: Path) -> None:
    base = load_manifest()
    base["mutants"] = [copy.deepcopy(next(
        row for row in base["mutants"] if row["id"] == "schema-unknown-field"
    ))]
    base["declared_gates"] = ["d-schema-validation"]
    wrong_defect = copy.deepcopy(base)
    wrong_defect["mutants"][0]["expected"]["defect"] = "unrelated-defect"
    mismatch = copy.deepcopy(base)
    mismatch["mutants"][0]["expected"]["exit_code"] = 0

    wrong_report = sensitivity.run_domain_sensitivity(wrong_defect, tmp_path / "wrong")
    mismatch_report = sensitivity.run_domain_sensitivity(mismatch, tmp_path / "mismatch")

    assert wrong_report["mutants"][0]["observed"]["reason"] == "wrong-defect"
    assert mismatch_report["mutants"][0]["observed"]["reason"] == "checker-mismatch"
    assert sensitivity.report_exit_code(wrong_report) == 1
    assert sensitivity.report_exit_code(mismatch_report) == 1


def test_instrument_failure_is_not_a_caught_defect(tmp_path: Path) -> None:
    manifest = load_manifest()
    manifest["mutants"] = [copy.deepcopy(next(
        row for row in manifest["mutants"] if row["id"] == "duplicate-api-id"
    ))]
    manifest["declared_gates"] = ["d-schema-validation"]
    manifest["mutants"][0]["mutation_argv"][-1] = "unknown-mutation-kind"

    report = sensitivity.run_domain_sensitivity(manifest, tmp_path / "instrument")

    assert report["summary"]["instrument_failure"] == 1
    assert report["mutants"][0]["observed"]["reason"] == "mutation-failed"
    assert sensitivity.report_exit_code(report) == 2


def test_live_matrix_catches_each_mandatory_specific_defect(live_report: dict) -> None:
    summary = live_report["summary"]
    assert summary["baseline_failed"] == 0
    assert summary["instrument_failure"] == 0
    assert summary["escaped"] == 0
    assert summary["uncovered_gates"] == []
    assert {row["id"] for row in live_report["mutants"]} == MANDATORY_CASES
    for row in live_report["mutants"]:
        assert row["observed"]["result"] == "caught"
        assert row["observed"]["defect"] == row["expected_defect"]
        assert row["baseline"]["result"] == "pass"
        assert row["baseline"]["defect"] == "none"


def test_live_matrix_measures_baseline_identity_and_gate_counts(live_report: dict) -> None:
    source_digests = {row["source_sha256"] for row in live_report["mutants"]}
    assert len(source_digests) == 1
    assert all(row["source_sha256"] != row["mutated_sha256"] for row in live_report["mutants"])
    for coverage in live_report["gate_coverage"]:
        gate = coverage["gate"]
        assert coverage["declared_mutants"] == EXPECTED_COUNTS[gate]
        assert coverage["caught"] == EXPECTED_COUNTS[gate]
        assert coverage["escaped"] == 0
        assert coverage["instrument_failure"] == 0
        assert coverage["covered"] is True
    assert not (FIXTURE_PATH / "domain-measurement.json").exists()


def test_live_matrix_satisfies_the_closed_report_schema(live_report: dict) -> None:
    assert schema_hits(live_report) == []


def test_shipped_cli_executes_the_live_matrix_and_returns_zero(tmp_path: Path) -> None:
    output = tmp_path / "domain-sensitivity.json"
    argv = [
        sys.executable, "-B", str(VALIDATOR_ROOT / "domain_sensitivity.py"),
        "--manifest", str(MANIFEST_PATH), "--work", str(tmp_path / "work"),
        "--output", str(output),
    ]
    completed = subprocess.run(argv, check=False, capture_output=True)
    assert completed.returncode == 0, completed.stdout + completed.stderr
    report = json.loads(output.read_text(encoding="utf-8"))
    assert report["summary"]["caught"] == len(MANDATORY_CASES)
    assert report["summary"]["escaped"] == 0
