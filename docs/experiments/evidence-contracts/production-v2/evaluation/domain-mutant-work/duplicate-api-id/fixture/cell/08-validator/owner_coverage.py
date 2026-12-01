"""Semantic owner decisions and early mapper completion for coverage."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Iterable


DECISION_NAME = "production-exclusions"


class OwnerCoverageError(ValueError):
    """Owner or completion state is too malformed to measure honestly."""


def latest_owner_decisions(lines: Iterable[str]) -> dict[str, dict]:
    """Parse an append-only ledger and retain the last object for each name."""
    latest = {}
    for line_number, line in enumerate(lines, start=1):
        if not line.strip():
            continue
        try:
            row = json.loads(line)
        except json.JSONDecodeError as exc:
            raise OwnerCoverageError(f"invalid owner decision at line {line_number}: {exc}") from exc
        if not isinstance(row, dict) or not isinstance(row.get("name"), str) or not row["name"]:
            raise OwnerCoverageError(f"owner decision at line {line_number} has no valid name")
        latest[row["name"]] = row
    return latest


def owner_exclusion_errors(projects: list[dict], decisions: dict[str, dict]) -> dict[str, str]:
    """Require a decided exact library cover for each real owner exclusion."""
    errors = {}
    for project in projects:
        if project.get("eligibility") != "eligible":
            continue
        if project.get("coverage_status") != "excluded-by-owner":
            continue
        library_id = project["library_id"]
        if project.get("owner_decision") != DECISION_NAME:
            errors[library_id] = f"owner exclusion does not name {DECISION_NAME}"
            continue
        if not _decision_covers(decisions.get(DECISION_NAME), library_id):
            errors[library_id] = "owner exclusion lacks a decided exact library_id cover"
    return errors


def _decision_covers(decision: dict | None, library_id: str) -> bool:
    """Accept only an exact string in the covers array of a decided decision."""
    if decision is None or decision.get("status") != "decided":
        return False
    covers = decision.get("covers")
    return isinstance(covers, list) and library_id in covers


def completed_library_ids(mapping_root: Path) -> set[str]:
    """Return libraries whose real early handoff records a complete package."""
    completed = set()
    paths = sorted((mapping_root / "handoffs").glob("*.completion.json"))
    for path in paths:
        payload = _read_completion(path)
        if _completion_is_done(payload):
            completed.add(payload["library_id"])
    return completed


def _read_completion(path: Path) -> dict:
    """Read one completion object without treating malformed state as pending."""
    try:
        payload = json.loads(path.read_text(encoding="utf-8-sig"))
    except (OSError, UnicodeError, json.JSONDecodeError) as exc:
        raise OwnerCoverageError(f"cannot read mapper completion {path}: {exc}") from exc
    if not isinstance(payload, dict) or not isinstance(payload.get("library_id"), str):
        raise OwnerCoverageError(f"mapper completion {path} has no valid library_id")
    if not payload["library_id"] or not isinstance(payload.get("measured"), dict):
        raise OwnerCoverageError(f"mapper completion {path} has incomplete measurements")
    return payload


def _completion_is_done(payload: dict) -> bool:
    """Require done status, no errors and no measured missing package output."""
    measured = payload["measured"]
    return (payload.get("status") == "done" and payload.get("errors") == []
            and measured.get("missing") == [])
