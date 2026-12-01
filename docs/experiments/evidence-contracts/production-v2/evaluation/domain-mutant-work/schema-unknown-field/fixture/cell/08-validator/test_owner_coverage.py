"""Behavioral tests for owner-exclusion and mapper-completion coverage."""

from __future__ import annotations

import json
from pathlib import Path

import pytest

import check_mapping
import owner_coverage as coverage


ROOT_COMMIT = "a" * 40
OTHER_ROOT_COMMIT = "b" * 40
DECISION_NAME = "production-exclusions"


def project_fixture(status: str = "mapped") -> dict:
    """Build one eligible inventory identity in the requested coverage state."""
    return {
        "library_id": "lib",
        "root_commit": ROOT_COMMIT,
        "eligibility": "eligible",
        "coverage_status": status,
        "owner_decision": DECISION_NAME if status == "excluded-by-owner" else None,
    }


def decision_fixture(status: str = "open", covers: list[str] | None = None) -> dict:
    """Build an owner-decision ledger row with only the relevant semantics."""
    row = {"name": DECISION_NAME, "status": status, "summary": "owner choice"}
    if covers is not None:
        row["covers"] = covers
    return row


def latest_decisions(rows: list[dict]) -> dict[str, dict]:
    """Parse ledger lines through the same semantic entry point as production."""
    return coverage.latest_owner_decisions(json.dumps(row) for row in rows)


@pytest.mark.parametrize("decision,expected_errors", [
    (None, True),
    (decision_fixture("open", []), True),
    (decision_fixture("decided", []), True),
    (decision_fixture("decided", ["other"]), True),
    (decision_fixture("decided", ["library"]), True),
    (decision_fixture("decided", ["other-lib"]), True),
    (decision_fixture("decided", ["lib"]), False),
])
def test_real_exclusion_requires_decided_exact_cover(
    decision: dict | None,
    expected_errors: bool,
) -> None:
    """Only an exact library id in a decided owner decision covers an exclusion."""
    rows = [] if decision is None else [decision]

    errors = coverage.owner_exclusion_errors(
        [project_fixture("excluded-by-owner")], latest_decisions(rows),
    )

    assert bool(errors) is expected_errors


def test_zero_exclusions_with_open_decision_still_passes() -> None:
    """An open exclusion decision does not block targets that remain mapped."""
    decisions = latest_decisions([decision_fixture("open", [])])

    errors = coverage.owner_exclusion_errors([project_fixture()], decisions)

    assert errors == {}


def test_not_library_exclusion_does_not_depend_on_owner_decision() -> None:
    """Automatic not-library classification stays outside owner coverage."""
    project = project_fixture("excluded-by-not-library")
    project["eligibility"] = "not-library"
    project["owner_decision"] = None
    decisions = latest_decisions([decision_fixture("open", [])])

    assert coverage.owner_exclusion_errors([project], decisions) == {}


@pytest.mark.parametrize("rows,expected_errors", [
    ([decision_fixture("decided", ["lib"]), decision_fixture("open")], True),
    ([decision_fixture("open"), decision_fixture("decided", ["lib"])], False),
])
def test_latest_named_decision_alone_controls_exclusion(
    rows: list[dict],
    expected_errors: bool,
) -> None:
    """Append-only history cannot resurrect an earlier status or cover list."""
    errors = coverage.owner_exclusion_errors(
        [project_fixture("excluded-by-owner")], latest_decisions(rows),
    )

    assert bool(errors) is expected_errors


def coverage_result(
    tmp_path: Path,
    project: dict,
    completed_ids: set[str],
    decisions: dict[str, dict],
    root_commit: str = ROOT_COMMIT,
) -> tuple[check_mapping.MappingReport, dict]:
    """Measure one identity and rebuild its v2 coverage result structurally."""
    report = check_mapping.MappingReport()
    maps = {"lib": {"root_commit": root_commit}} if project["coverage_status"] == "mapped" else {}
    check_mapping.measure_coverage(
        report, {"projects": [project]}, maps, tmp_path, completed_ids, decisions,
    )
    result = check_mapping.domain_result("d-coverage", report, [])
    return report, result


def test_declared_map_without_real_completion_is_unaccounted(tmp_path: Path) -> None:
    """An inventory map path alone cannot satisfy mapper package completeness."""
    report, result = coverage_result(tmp_path, project_fixture(), set(), {})

    assert report.coverage["mapped_total"] == 0
    assert report.coverage["accounted_total"] == 0
    assert report.coverage["incomplete_package_total"] == 1
    assert result["result"] == "fail"


def test_completed_matching_map_is_accounted(tmp_path: Path) -> None:
    """An early-completed map at the inventory root satisfies the mapper arm."""
    report, result = coverage_result(tmp_path, project_fixture(), {"lib"}, {})

    assert report.coverage["mapped_total"] == 1
    assert report.coverage["accounted_total"] == 1
    assert report.coverage["incomplete_package_total"] == 0
    assert result["result"] == "pass"


def test_completed_map_with_wrong_root_is_incomplete(tmp_path: Path) -> None:
    """Completion cannot make a map from another project revision eligible."""
    report, result = coverage_result(
        tmp_path, project_fixture(), {"lib"}, {}, root_commit=OTHER_ROOT_COMMIT,
    )

    assert report.coverage["accounted_total"] == 0
    assert report.coverage["incomplete_package_total"] == 1
    assert result["result"] == "fail"


def test_open_decision_cannot_cover_real_exclusion_or_emit_pass(tmp_path: Path) -> None:
    """A real exclusion fails numerically while its production decision is open."""
    decisions = latest_decisions([decision_fixture("open", [])])

    report, result = coverage_result(
        tmp_path, project_fixture("excluded-by-owner"), set(), decisions,
    )

    assert report.coverage["valid_owner_excluded_total"] == 0
    assert report.coverage["invalid_owner_excluded_total"] == 1
    assert report.coverage["accounted_total"] == 0
    assert result["result"] == "fail"
    assert measurement(result, "invalid_owner_exclusions")["value"] == 1
    assert measurement(result, "unexplained_eligible")["value"] == 1


def test_decided_exact_cover_emits_valid_owner_exclusion(tmp_path: Path) -> None:
    """A semantically covered exclusion is distinct from an automatic exclusion."""
    decisions = latest_decisions([decision_fixture("decided", ["lib"])])

    report, result = coverage_result(
        tmp_path, project_fixture("excluded-by-owner"), set(), decisions,
    )

    assert report.coverage["valid_owner_excluded_total"] == 1
    assert report.coverage["invalid_owner_excluded_total"] == 0
    assert report.coverage["not_library_total"] == 0
    assert result["result"] == "pass"


def test_open_zero_exclusion_keeps_structured_coverage_green(tmp_path: Path) -> None:
    """The no-exclusions arm passes with measurements, not magnitude parsing."""
    decisions = latest_decisions([decision_fixture("open", [])])

    report, result = coverage_result(tmp_path, project_fixture(), {"lib"}, decisions)

    assert report.coverage["invalid_owner_excluded_total"] == 0
    assert result["format_version"] == "2"
    assert result["result"] == "pass"
    assert measurement(result, "incomplete_packages")["comparison"] == {
        "operator": "lte", "value": 0,
    }
    assert "comparison" not in measurement(result, "accounted_identities")
    assert measurement(result, "eligible_identities")["value"] == 1


def test_unexplained_identity_is_counted_not_fake_zero(tmp_path: Path) -> None:
    """A pending eligible target remains visible in structured coverage counts."""
    report, result = coverage_result(tmp_path, project_fixture("pending"), set(), {})

    assert report.coverage["unexplained_total"] == 1
    assert measurement(result, "unexplained_eligible")["value"] == 1
    assert measurement(result, "accounted_identities")["value"] == 0
    assert result["result"] == "fail"


def measurement(result: dict, name: str) -> dict:
    """Return one structured measurement by its external assertion name."""
    return next(row for row in result["measurements"] if row["name"] == name)


def test_completion_loader_accepts_only_done_complete_handoffs(tmp_path: Path) -> None:
    """Missing, pending, failed and incomplete handoffs never confer completion."""
    handoffs = tmp_path / "handoffs"
    handoffs.mkdir()
    write_completion(handoffs / "done.completion.json", "done", [])
    write_completion(handoffs / "pending.completion.json", "pending", [])
    write_completion(handoffs / "failed.completion.json", "failed", [])
    write_completion(handoffs / "missing.completion.json", "done", ["library-map-guides"])

    assert coverage.completed_library_ids(tmp_path) == {"done"}


def write_completion(path: Path, status: str, missing: list[str]) -> None:
    """Write the minimal real handoff fields consumed by the coverage gate."""
    library_id = path.name.removesuffix(".completion.json")
    payload = {
        "library_id": library_id,
        "status": status,
        "errors": [] if status == "done" else ["not complete"],
        "measured": {"missing": missing},
    }
    path.write_text(json.dumps(payload), encoding="utf-8")
