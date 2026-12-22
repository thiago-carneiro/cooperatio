#!/usr/bin/env python3
"""Measure open high/blocking review notes without exact decided owner coverage."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

import check_inventory
import domain_results as dr

CELL_ROOT = Path(__file__).resolve().parents[1]
DEFAULT_MAPPING_ROOT = (CELL_ROOT / "../mapeamento/v2").resolve()
GATE = "d-review-findings"
HIGH_SEVERITIES = frozenset(("high", "blocking"))
NOTE_STATES = frozenset(("open", "fixed", "disputed", "out of scope"))
DECISION_STATES = frozenset(("open", "decided"))


class ReviewInputError(ValueError):
    """A review ledger cannot support an honest numeric measurement."""


def assertions_for(gate: str) -> tuple[dr.GateAssertion, ...]:
    """Resolve the same external assertions used by the cell validator."""
    return check_inventory.assertions_for(gate)


def object_rows(rows: object, label: str) -> list[dict]:
    """Require a JSON array of objects instead of treating malformed data as empty."""
    if not isinstance(rows, list) or any(not isinstance(row, dict) for row in rows):
        raise ReviewInputError(f"{label} must be a list of objects")
    return rows


def latest_by(rows: list[dict], key: str, label: str) -> dict[str, dict]:
    """Index append-only entries by identity; the last entry is effective."""
    latest = {}
    for row in rows:
        identity = row.get(key)
        if not isinstance(identity, str) or not identity:
            raise ReviewInputError(f"{label} entry has no non-empty {key}")
        latest[identity] = row
    return latest


def decided_covers(decisions: list[dict]) -> set[str]:
    """Collect exact refs only from the latest state of decided owner decisions."""
    covers = set()
    for entry in latest_by(decisions, "name", "owner decision").values():
        state = entry.get("status")
        if state not in DECISION_STATES:
            raise ReviewInputError(f"owner decision has invalid status {state!r}")
        refs = entry.get("covers", [])
        if not isinstance(refs, list) or any(not isinstance(ref, str) for ref in refs):
            raise ReviewInputError("owner decision covers must be a list of strings")
        if state == "decided":
            covers.update(refs)
    return covers


def uncovered_count(notes: list[dict], statuses: list[dict], decisions: list[dict]) -> int:
    """Count high notes still open and lacking an exact decided notes:<n> cover."""
    latest_status = latest_by(statuses, "ref", "note status")
    covers = decided_covers(decisions)
    count = 0
    for index, note in enumerate(notes, start=1):
        severity = note.get("severity")
        if severity not in ("low", "medium", *HIGH_SEVERITIES):
            raise ReviewInputError(f"notes:{index} has invalid severity {severity!r}")
        if severity not in HIGH_SEVERITIES:
            continue
        ref = f"notes:{index}"
        if ref not in latest_status:
            raise ReviewInputError(f"{ref} has no status ledger entry")
        state = latest_status[ref].get("status")
        if state not in NOTE_STATES:
            raise ReviewInputError(f"{ref} has invalid status {state!r}")
        if state == "open" and ref not in covers:
            count += 1
    return count


def review_result(notes: list[dict], statuses: list[dict], decisions: list[dict],
                  inputs: list[dict[str, str]]) -> dict:
    """Build a v2 result from latest note/status/decision entries and measured inputs."""
    if not inputs:
        raise ReviewInputError("review result requires measured input records")
    notes = object_rows(notes, "open notes")
    statuses = object_rows(statuses, "note statuses")
    decisions = object_rows(decisions, "owner decisions")
    observed = {"uncovered_open_high_blocking": uncovered_count(notes, statuses, decisions)}
    measurements = check_inventory.domain_measurements(GATE, observed)
    return dr.build_domain_result(GATE, measurements, assertions_for(GATE), inputs)


def load_notes(path: Path) -> list[dict]:
    """Read the required open-note JSON array without defaulting absence to empty."""
    try:
        return json.loads(path.read_text(encoding="utf-8-sig"))
    except (OSError, UnicodeError, json.JSONDecodeError) as exc:
        raise ReviewInputError(f"cannot read open notes {path}: {exc}") from exc


def load_ledger(path: Path) -> list[dict]:
    """Read every required JSONL entry; malformed lines are tool failures."""
    try:
        lines = path.read_text(encoding="utf-8-sig").splitlines()
        return [json.loads(line) for line in lines if line.strip()]
    except (OSError, UnicodeError, json.JSONDecodeError) as exc:
        raise ReviewInputError(f"cannot read ledger {path}: {exc}") from exc


def result_from_files(cell_root: Path, mapping_root: Path) -> dict:
    """Read all ledgers before hashing the complete measured input set."""
    notes_path = cell_root / "open-notes.json"
    status_path = cell_root / "state" / "notes-status.jsonl"
    decision_path = cell_root / "state" / "owner-decisions.jsonl"
    notes = load_notes(notes_path)
    statuses = load_ledger(status_path)
    decisions = load_ledger(decision_path)
    validator = check_inventory.load_cell_validator()
    assertions_path = cell_root / "05-contracts" / "domain-assertions.json"
    paths = [notes_path, status_path, decision_path, assertions_path]
    review_path = mapping_root / "revisao" / "independente.md"
    if review_path.is_file():
        paths.append(review_path)
    inputs = [check_inventory.input_record(cell_root, path, validator) for path in paths]
    return review_result(notes, statuses, decisions, inputs)


def main(argv: list[str] | None = None) -> int:
    """Return zero/pass, one/domain failure, or two/missing or malformed input."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cell-root", type=Path, default=CELL_ROOT)
    parser.add_argument("--mapping-root", type=Path, default=DEFAULT_MAPPING_ROOT)
    parser.add_argument("--emit-results", action="store_true")
    args = parser.parse_args(argv)
    try:
        result = result_from_files(args.cell_root.resolve(), args.mapping_root.resolve())
        if args.emit_results:
            output = args.mapping_root.resolve() / "checks" / "review-findings.json"
            output.parent.mkdir(parents=True, exist_ok=True)
            output.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    except (ReviewInputError, check_inventory.InventoryInputError, OSError, ValueError) as exc:
        print(f"tool-failure: {exc}")
        return 2
    print(result["magnitude"])
    print(f"{GATE}: {result['result']}")
    return 0 if result["result"] == "pass" else 1


if __name__ == "__main__":
    raise SystemExit(main())
