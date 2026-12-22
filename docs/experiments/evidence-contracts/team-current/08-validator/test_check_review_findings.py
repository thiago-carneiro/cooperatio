"""Behavioral tests for the structured independent-review finding gate."""

from __future__ import annotations

import json
from pathlib import Path
import shutil

import pytest

import check_review_findings as review
import domain_results as dr
import validator

CELL_ROOT = Path(__file__).resolve().parents[1]
GATE = "d-review-findings"
INPUTS = [
    {"path": "open-notes.json", "sha256": "0" * 64},
    {"path": "state/notes-status.jsonl", "sha256": "1" * 64},
    {"path": "state/owner-decisions.jsonl", "sha256": "2" * 64},
    {"path": "05-contracts/domain-assertions.json", "sha256": "3" * 64},
]


def note(severity: str = "high") -> dict:
    """Create one complete note with the requested severity."""
    return {
        "target_artifact": "independent-review", "severity": severity,
        "text": "repair the finding", "origin": "test", "evidence": "one failure", "round": "v2",
    }


def status(ref: str = "notes:1", state: str = "open") -> dict:
    """Create one ledger state; the last row for a ref is the effective one."""
    return {"ref": ref, "status": state, "summary": state}


def decision(name: str = "review-acceptance", state: str = "decided", covers=None) -> dict:
    """Create one owner decision with exact note references."""
    return {"name": name, "status": state, "covers": list(covers or [])}


def measurement_value(result: dict) -> int:
    """Read the only required review measurement by name and scope."""
    row = next(item for item in result["measurements"]
               if (item["name"], item["scope"]) == ("uncovered_open_high_blocking",
                                                   "declared-static-mapping"))
    return row["value"]


def test_empty_note_ledger_is_a_measured_pass(tmp_path: Path) -> None:
    """Three present, empty ledgers support zero rather than a fabricated absence."""
    result = review.review_result([], [], [], INPUTS)
    path = tmp_path / "review.json"
    path.write_text(json.dumps(result), encoding="utf-8")

    assert validator.load_domain_result(path, path.name)["result"] == "pass"
    assert result["format_version"] == "2"
    assert "contract_version" not in result
    assert measurement_value(result) == 0
    assert result["magnitude"] == "uncovered_open_high_blocking=0 note"
    assert result["limit"] == "uncovered_open_high_blocking lte 0 note"


def test_uncovered_open_high_note_fails_and_preserves_count() -> None:
    """An open high note without an exact owner cover is one measured failure."""
    result = review.review_result([note()], [status()], [], INPUTS)

    assert result["result"] == "fail"
    assert measurement_value(result) == 1
    row = result["measurements"][0]
    assert row["unit"] == "note"
    assert row["comparison"] == {"operator": "lte", "value": 0}


def test_latest_note_state_and_latest_decision_control_the_result() -> None:
    """Append-only later closures and reopened decisions replace their older states."""
    notes = [note("blocking")]
    statuses = [status(state="open"), status(state="fixed")]
    decisions = [decision(state="open"), decision(state="decided", covers=["notes:1"])]

    closed = review.review_result(notes, statuses, [], INPUTS)
    reopened = review.review_result(notes, [status()], decisions + [decision(state="open")], INPUTS)
    decided = review.review_result(notes, [status()], decisions, INPUTS)

    assert closed["result"] == "pass"
    assert reopened["result"] == "fail"
    assert decided["result"] == "pass"


def test_cover_is_exact_and_low_notes_do_not_inflate_the_gate() -> None:
    """A prefix or unrelated note never supplies human acceptance by accident."""
    notes = [note(), note("low"), note("medium")]
    statuses = [status("notes:1"), status("notes:2"), status("notes:3")]

    result = review.review_result(
        notes, statuses, [decision(covers=["notes:10", "notes:2", "notes:3"])], INPUTS,
    )

    assert result["result"] == "fail"
    assert measurement_value(result) == 1


def test_open_and_fixed_states_do_not_change_numeric_evaluation_when_prose_changes() -> None:
    """The review verdict cannot be changed through its generated human text."""
    result = review.review_result([note()], [status()], [], INPUTS)
    result["measurements"].reverse()
    result["magnitude"] = "uncovered_open_high_blocking=0 note"
    result["limit"] = "anything the old prose parser would prefer"
    assertions = review.assertions_for(GATE)

    assert dr.structured_result_hits(result, assertions) == []
    result["measurements"] = []
    with pytest.raises(dr.DomainResultError, match="missing required measurement"):
        dr.structured_result_hits(result, assertions)


def test_high_note_without_state_is_an_input_error_not_zero() -> None:
    """A missing required state cannot be treated as a closed note or a zero count."""
    with pytest.raises(review.ReviewInputError, match="notes:1.*status"):
        review.review_result([note()], [], [], INPUTS)


def write_ledger_fixture(root: Path, notes=None, statuses=None, decisions=None) -> tuple[Path, Path]:
    """Create one complete cell/mapping ledger package for CLI tests."""
    cell = root / "cell"
    mapping = root / "mapping"
    (cell / "state").mkdir(parents=True)
    (cell / "05-contracts").mkdir()
    mapping.mkdir()
    shutil.copyfile(CELL_ROOT / "05-contracts" / "domain-assertions.json",
                    cell / "05-contracts" / "domain-assertions.json")
    (cell / "open-notes.json").write_text(json.dumps(notes if notes is not None else []),
                                          encoding="utf-8")
    (mapping / "revisao").mkdir()
    (mapping / "revisao" / "independente.md").write_text("# independent review\n",
                                                         encoding="utf-8")
    for name, rows in (("notes-status.jsonl", statuses or []),
                       ("owner-decisions.jsonl", decisions or [])):
        text = "".join(json.dumps(row) + "\n" for row in rows)
        (cell / "state" / name).write_text(text, encoding="utf-8")
    return cell, mapping


def test_cli_emits_fresh_v2_result_with_all_required_measured_inputs(tmp_path: Path) -> None:
    """The checker output remains schema-valid and includes its external assertion file."""
    cell, mapping = write_ledger_fixture(tmp_path)

    exit_code = review.main([
        "--cell-root", str(cell), "--mapping-root", str(mapping), "--emit-results",
    ])
    output = mapping / "checks" / "review-findings.json"
    result = json.loads(output.read_text(encoding="utf-8"))

    assert exit_code == 0
    assert result["format_version"] == "2"
    assert {row["path"] for row in result["inputs"]} == {
        "open-notes.json", "../mapping/revisao/independente.md", "state/notes-status.jsonl",
        "state/owner-decisions.jsonl", "05-contracts/domain-assertions.json",
    }
    for item in result["inputs"]:
        assert (cell / item["path"]).is_file()


@pytest.mark.parametrize("missing", ["notes", "statuses", "decisions"])
def test_cli_missing_required_ledger_is_exit_two(tmp_path: Path, missing: str) -> None:
    """No missing source file becomes an empty ledger and therefore a fake pass."""
    cell, mapping = write_ledger_fixture(tmp_path, [note()], [status()], [])
    targets = {
        "notes": cell / "open-notes.json",
        "statuses": cell / "state" / "notes-status.jsonl",
        "decisions": cell / "state" / "owner-decisions.jsonl",
    }
    targets[missing].unlink()

    exit_code = review.main(["--cell-root", str(cell), "--mapping-root", str(mapping)])

    assert exit_code == 2
    assert not (mapping / "checks" / "review-findings.json").exists()


def test_cli_failing_result_still_emits_measurements_and_exits_one(tmp_path: Path) -> None:
    """A domain failure is not confused with a checker tool failure."""
    cell, mapping = write_ledger_fixture(tmp_path, [note()], [status()], [])

    exit_code = review.main([
        "--cell-root", str(cell), "--mapping-root", str(mapping), "--emit-results",
    ])
    result = json.loads((mapping / "checks" / "review-findings.json").read_text(encoding="utf-8"))

    assert exit_code == 1
    assert result["result"] == "fail"
    assert measurement_value(result) == 1
