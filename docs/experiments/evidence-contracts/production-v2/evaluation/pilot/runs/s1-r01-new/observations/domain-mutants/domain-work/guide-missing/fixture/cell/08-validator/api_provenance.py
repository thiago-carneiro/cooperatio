"""Derive API counts from explicit HEAD and allowlisted-working evidence records."""

from __future__ import annotations

from dataclasses import dataclass
import re
from typing import Iterable

HEAD = "head"
WORKING = "working"
UNKNOWN = "unknown"
SUMMARY_FIELDS = ("head", "working_delta", "total")
REVISION = re.compile(r"^[0-9a-f]{40}$")


@dataclass(frozen=True)
class ProvenanceSummary:
    """One measured target/global count, retaining unresolved values as unknown."""

    head: int | str
    working_delta: int | str
    errors: list[str]

    @property
    def total(self) -> int | str:
        """Derive the combined count without ever folding working into HEAD."""
        if self.head == UNKNOWN or self.working_delta == UNKNOWN:
            return UNKNOWN
        return self.head + self.working_delta

    def as_json(self) -> dict:
        """Return the independently checked contract fields."""
        return {"head": self.head, "working_delta": self.working_delta, "total": self.total}


def _api_identity(item: dict, index: int) -> str:
    """Name an API in diagnostics without depending on a key naming convention."""
    return str(item.get("api_key") or item.get("api_id") or f"api[{index}]")


def _reference_errors(
    evidence_id: str, record: object, allowlisted_working: set[str], api_id: str,
) -> list[str]:
    """Validate one evidence record's explicit provenance and immutable base."""
    if not isinstance(record, dict):
        return [f"{api_id}: evidence {evidence_id} has no explicit record"]
    errors = []
    mode = record.get("mode")
    if mode not in {HEAD, WORKING}:
        errors.append(f"{api_id}: evidence {evidence_id} has invalid or missing mode {mode!r}")
    if not REVISION.fullmatch(str(record.get("revision", ""))):
        errors.append(f"{api_id}: evidence {evidence_id} has invalid or missing base revision")
    if mode == WORKING and evidence_id not in allowlisted_working:
        errors.append(f"{api_id}: working evidence {evidence_id} is not allowlisted")
    return errors


def _classify_api(
    item: dict, index: int, evidence: dict[str, dict], allowlisted_working: set[str],
) -> tuple[str, list[str]]:
    """Classify a whole API as HEAD or working from all its explicit references."""
    api_id = _api_identity(item, index)
    references = item.get("evidence_refs")
    if not isinstance(references, list) or not references:
        return UNKNOWN, [f"{api_id}: evidence_refs must be a nonempty explicit list"]
    errors = []
    modes = set()
    for evidence_id in references:
        record = evidence.get(evidence_id)
        if record is None:
            errors.append(f"{api_id}: unknown evidence {evidence_id}")
            continue
        errors.extend(_reference_errors(evidence_id, record, allowlisted_working, api_id))
        if isinstance(record, dict):
            modes.add(record.get("mode"))
    if errors:
        return UNKNOWN, errors
    return (WORKING if WORKING in modes else HEAD), errors


def measure_api_provenance(
    apis: list[dict], evidence: dict[str, dict], allowlisted_working: set[str],
) -> ProvenanceSummary:
    """Count APIs, with any unresolved item making its aggregate unknown."""
    counts = {HEAD: 0, WORKING: 0}
    errors = []
    for index, item in enumerate(apis):
        if not isinstance(item, dict):
            errors.append(f"api[{index}]: row is not an object")
            continue
        mode, item_errors = _classify_api(item, index, evidence, allowlisted_working)
        errors.extend(item_errors)
        if not item_errors:
            counts[mode] += 1
    if errors:
        return ProvenanceSummary(UNKNOWN, UNKNOWN, errors)
    return ProvenanceSummary(counts[HEAD], counts[WORKING], errors)


def _target_groups(apis: list[dict]) -> dict[str, list[dict]]:
    """Group catalog rows by their declared library, never by api_key spelling."""
    groups: dict[str, list[dict]] = {}
    for item in apis:
        library_id = str(item.get("library_id", "")) if isinstance(item, dict) else ""
        groups.setdefault(library_id, []).append(item)
    return groups


def combine_provenance(summaries: Iterable[ProvenanceSummary]) -> ProvenanceSummary:
    """Compute a global projection strictly as the sum of target summaries."""
    materialized = list(summaries)
    errors = [error for summary in materialized for error in summary.errors]
    if any(summary.head == UNKNOWN or summary.working_delta == UNKNOWN for summary in materialized):
        return ProvenanceSummary(UNKNOWN, UNKNOWN, errors)
    return ProvenanceSummary(
        sum(summary.head for summary in materialized),
        sum(summary.working_delta for summary in materialized),
        errors,
    )


def project_api_provenance(
    apis: list[dict], evidence: dict[str, dict], allowlisted_working: set[str],
) -> tuple[dict[str, ProvenanceSummary], ProvenanceSummary]:
    """Recompute every target and its evidence-derived global projection."""
    groups = _target_groups(apis)
    targets = {
        library_id: measure_api_provenance(rows, evidence, allowlisted_working)
        for library_id, rows in sorted(groups.items())
    }
    global_summary = combine_provenance(targets.values())
    if "" in targets:
        global_summary.errors.append("catalog API has an empty or invalid library_id")
        return targets, ProvenanceSummary(UNKNOWN, UNKNOWN, global_summary.errors)
    return targets, global_summary


def _payload_apis(payload: dict) -> list[dict]:
    """Accept either the consolidated catalog or one target's map schema."""
    if "apis" in payload:
        return payload["apis"]
    library_id = payload.get("library_id", "")
    return [dict(item, library_id=library_id) for item in payload.get("public_apis", [])]


def _summary_errors(declared: object, expected: ProvenanceSummary, scope: str) -> list[str]:
    """Reject absent, divergent or falsely zero/unknown summary fields."""
    if not isinstance(declared, dict):
        return [f"{scope}: provenance is missing or is not an object"]
    errors = []
    for field in SUMMARY_FIELDS:
        if field not in declared:
            errors.append(f"{scope}: provenance.{field} is required")
        elif declared[field] != expected.as_json()[field] or isinstance(declared[field], bool):
            errors.append(
                f"{scope}: provenance.{field} diverges: declared {declared[field]!r}, "
                f"recomputed {expected.as_json()[field]!r}"
            )
    missing = sorted(set(declared) - set(SUMMARY_FIELDS))
    errors.extend(f"{scope}: unexpected provenance field {field}" for field in missing)
    return errors


def _target_payload_errors(
    declared: object, expected: dict[str, ProvenanceSummary],
) -> list[str]:
    """Reconcile the complete target set and each target's independent fields."""
    if not isinstance(declared, list):
        return ["catalog targets must be an explicit list"]
    rows = {}
    errors = []
    for row in declared:
        library_id = row.get("library_id") if isinstance(row, dict) else None
        if not library_id or library_id in rows:
            errors.append(f"catalog target has missing or duplicate library_id {library_id!r}")
            continue
        rows[library_id] = row
    errors.extend(f"catalog target {library_id} is missing" for library_id in sorted(set(expected) - set(rows)))
    errors.extend(f"catalog target {library_id} is undeclared by APIs" for library_id in sorted(set(rows) - set(expected)))
    for library_id, summary in expected.items():
        if library_id in rows:
            errors.extend(_summary_errors(rows[library_id].get("provenance"), summary,
                                          f"target {library_id}"))
    return errors


def validate_api_provenance(
    payload: dict, evidence: dict[str, dict], allowlisted_working: set[str],
) -> list[str]:
    """Recompute target/global metrics and reject every independent divergence."""
    errors = []
    if payload.get("contract_version") != "2":
        errors.append("API provenance requires contract_version '2'")
    apis = _payload_apis(payload)
    if not isinstance(apis, list):
        return errors + ["API collection is not a list"]
    targets, global_summary = project_api_provenance(apis, evidence, allowlisted_working)
    errors.extend(global_summary.errors)
    errors.extend(_summary_errors(payload.get("provenance"), global_summary, "global"))
    if "apis" in payload:
        errors.extend(_target_payload_errors(payload.get("targets"), targets))
    return errors
