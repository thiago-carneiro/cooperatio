"""Dedicated unit tests for the typed perturbation data API (onda-26)."""

from __future__ import annotations

import dataclasses
import json
from pathlib import Path

import perturbation_set
import pytest
import sensitivity


def _valid_entry() -> dict:
    """Return a perturbation entry carrying both typed extension fields."""
    return {
        "name": "valid mutation",
        "document": "doc.md",
        "old": "old text",
        "new": "new text",
        "gate": "p-references",
        "expected_finding": "exact finding",
        "expected_cross_row": {
            "document": "other.md",
            "gate": "p-other",
            "reason": "exact reason",
        },
    }


def _with_field(**changes: object) -> dict:
    """Return one base entry with the given fields replaced."""
    entry = _valid_entry()
    entry.update(changes)
    return entry


def _cross_row(**fields: object) -> dict:
    """Return one cross-row object with the given fields replaced."""
    cross = {"document": "other.md", "gate": "p-other", "reason": "exact reason"}
    cross.update(fields)
    return cross


def _malformed_entries(kind: str) -> list:
    """Return one malformed perturbation payload for the named case."""
    if kind == "finding_int":
        return [_with_field(expected_finding=1)]
    if kind == "finding_empty":
        return [_with_field(expected_finding="")]
    if kind == "cross_none":
        return [_with_field(expected_cross_row=None)]
    if kind == "cross_string":
        return [_with_field(expected_cross_row="nope")]
    if kind == "cross_missing":
        return [_with_field(expected_cross_row={"document": "other.md", "gate": "p-other"})]
    if kind == "cross_wrong_type":
        return [_with_field(expected_cross_row=_cross_row(gate=True))]
    if kind == "cross_empty_reason":
        return [_with_field(expected_cross_row=_cross_row(reason=""))]
    if kind == "also_combined":
        return [_with_field(also="p-other")]
    if kind == "duplicate_names":
        return [_valid_entry(), _valid_entry()]
    return ["not an object"]


def _build_report(rows: list[tuple[str, str, str]],
                  notes: list[tuple[str, str, str, str]] | None = None) -> str:
    """Build a minimal validator report with optional Notes rows."""
    lines = ["# Validator report", "", "## Measurements", "",
             "| Document | Gate | Magnitude | Limit | Result |",
             "| --- | --- | --- | --- | --- |"]
    for document, gate, result in rows:
        lines.append(f"| `{document}` | `{gate}` | 1 | 0 | {result} |")
    lines += ["", "## Notes", "", "| Target | Severity | Text | Evidence |",
              "| --- | --- | --- | --- |"]
    for target, severity, text, evidence in notes or []:
        lines.append(f"| `{target}` | {severity} | {text} | `{evidence}` |")
    return "\n".join(lines) + "\n"


def test_expected_cross_row_accepts_valid_fields_and_is_frozen() -> None:
    """A valid cross-row serializes and cannot be mutated after construction."""
    cross = perturbation_set.ExpectedCrossRow("other.md", "p-other", "exact reason")

    assert dataclasses.asdict(cross) == {
        "document": "other.md", "gate": "p-other", "reason": "exact reason"}
    assert cross == perturbation_set.ExpectedCrossRow("other.md", "p-other", "exact reason")
    with pytest.raises(dataclasses.FrozenInstanceError):
        cross.document = "changed.md"


@pytest.mark.parametrize(
    ("value", "fragment"),
    [
        ("not an object", "has to be an object"),
        (["document"], "has to be an object"),
        ({"document": "a.md", "gate": "p-x"}, "missing keys"),
        ({"document": "a.md", "gate": "p-x", "reason": "r", "extra": 1}, "unknown keys"),
        (_cross_row(document=""), "expected_cross_row.document"),
        (_cross_row(document=7), "expected_cross_row.document"),
        (_cross_row(gate=""), "expected_cross_row.gate"),
        (_cross_row(gate=True), "expected_cross_row.gate"),
        (_cross_row(reason="  "), "expected_cross_row.reason"),
        (_cross_row(reason=3), "expected_cross_row.reason"),
    ],
)
def test_validate_cross_row_rejects_malformed_values(value: object, fragment: str) -> None:
    """Malformed cross-row values raise a typed data error naming the field."""
    with pytest.raises(perturbation_set.PerturbationDataError, match=fragment):
        perturbation_set.validate_cross_row(value, "entry")


def test_load_perturbations_reads_valid_typed_entry(tmp_path: Path) -> None:
    """A valid typed entry decodes to the ExpectedCrossRow value object."""
    path = tmp_path / "perturbations.json"
    path.write_text(json.dumps([_valid_entry()]), encoding="utf-8")

    perturbations = perturbation_set.load_perturbations(path)

    assert len(perturbations) == 1
    assert perturbations[0].expected_finding == "exact finding"
    assert perturbations[0].expected_cross_row == perturbation_set.ExpectedCrossRow(
        "other.md", "p-other", "exact reason")


@pytest.mark.parametrize(
    ("kind", "fragment"),
    [
        ("finding_int", "expected_finding"),
        ("finding_empty", "expected_finding"),
        ("cross_none", "expected_cross_row"),
        ("cross_string", "expected_cross_row"),
        ("cross_missing", "expected_cross_row"),
        ("cross_wrong_type", "expected_cross_row.gate"),
        ("cross_empty_reason", "expected_cross_row.reason"),
        ("also_combined", "cannot be combined"),
        ("duplicate_names", "share a name"),
        ("non_object", "is not an object"),
    ],
)
def test_load_perturbations_rejects_malformed_typed_entries(
        tmp_path: Path, kind: str, fragment: str) -> None:
    """Malformed typed metadata and duplicate names are refused."""
    path = tmp_path / "perturbations.json"
    path.write_text(json.dumps(_malformed_entries(kind)), encoding="utf-8")

    with pytest.raises(perturbation_set.PerturbationDataError, match=fragment):
        perturbation_set.load_perturbations(path)


def test_exact_cross_row_observation_noise_and_missing_failure() -> None:
    """Exact cross-row suppression never absorbs wrong or extra rows."""
    cross = perturbation_set.ExpectedCrossRow("other.md", "p-other", "exact reason")
    pert = perturbation_set.Perturbation("cross", "doc.md", "old", "new", "p-ref",
                                         expected_cross_row=cross)
    baseline = {
        ("doc.md", "p-ref"): frozenset({"pass"}),
        ("other.md", "p-other"): frozenset({"pass"}),
        ("extra.md", "p-extra"): frozenset({"pass"}),
    }
    perturbed = {key: frozenset({"fail"}) for key in baseline}
    exact = (sensitivity.ReportNote("cell", "high", "p-other: exact reason", "other.md"),)
    wrong_reason = (sensitivity.ReportNote("cell", "high", "p-other: wrong", "other.md"),)
    wrong_document = (sensitivity.ReportNote("cell", "high", "p-other: exact reason",
                                             "elsewhere.md"),)
    wrong_gate = perturbation_set.Perturbation(
        "cross", "doc.md", "old", "new", "p-ref",
        expected_cross_row=perturbation_set.ExpectedCrossRow("other.md", "p-other-2",
                                                             "exact reason"))

    assert sensitivity.expected_cross_row_observed(baseline, perturbed, pert, exact)
    assert not sensitivity.expected_cross_row_observed(baseline, perturbed, pert, wrong_reason)
    assert not sensitivity.expected_cross_row_observed(baseline, perturbed, pert, wrong_document)
    assert not sensitivity.expected_cross_row_observed(baseline, perturbed, pert, ())
    assert not sensitivity.expected_cross_row_observed(baseline, perturbed, wrong_gate, exact)
    assert not sensitivity.expected_finding_observed(exact, "other.md", "p-other", "other reason")
    assert sensitivity.noisy_rows(baseline, perturbed, pert, exact) == ["`extra.md` `p-extra`"]
    assert "`other.md` `p-other`" in sensitivity.noisy_rows(
        baseline, perturbed, pert, wrong_reason)
    unchanged = {**perturbed, ("other.md", "p-other"): frozenset({"pass"})}
    outcome = sensitivity.Outcome()
    sensitivity.record_cross_row(outcome, baseline, unchanged, pert, exact)
    assert outcome.cross_row_declared == [("cross", "`other.md` `p-other`")]
    assert outcome.cross_row_missing == [("cross", "`other.md` `p-other`")]
    assert not sensitivity.clean_outcome(outcome)


def test_target_caught_requires_exact_finding_and_passing_baseline() -> None:
    """A generic failure or red baseline never counts as target caught."""
    pert = perturbation_set.Perturbation("new", "doc.md", "old", "new", "p-ref",
                                         expected_finding="exact finding")
    baseline = _build_report([("doc.md", "p-ref", "pass")])
    exact = _build_report([("doc.md", "p-ref", "fail")],
                          [("cell", "high", "p-ref: exact finding", "doc.md")])
    generic = _build_report([("doc.md", "p-ref", "fail")],
                            [("cell", "high", "p-ref: other finding", "doc.md")])
    red_baseline = _build_report([("doc.md", "p-ref", "fail")])

    assert sensitivity.target_caught(exact, baseline, pert, sensitivity.report_notes(exact))
    assert not sensitivity.target_caught(generic, baseline, pert,
                                         sensitivity.report_notes(generic))
    assert not sensitivity.target_caught(exact, red_baseline, pert,
                                         sensitivity.report_notes(exact))
