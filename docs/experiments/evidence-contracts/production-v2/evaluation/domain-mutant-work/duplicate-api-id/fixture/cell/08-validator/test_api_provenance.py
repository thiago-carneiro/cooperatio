"""Behavioral tests for evidence-backed HEAD and working API counts."""

from __future__ import annotations

from copy import deepcopy
import json
from pathlib import Path

import pytest

import api_provenance
import check_inventory

CELL_ROOT = Path(__file__).resolve().parents[1]
MAPPING_ROOT = (CELL_ROOT / "../mapeamento").resolve()
REFERENCE_PATH = MAPPING_ROOT / "v2/evaluation/baseline/api-provenance-reference.json"
REVISION = "a" * 40
OTHER_REVISION = "b" * 40
WORKING_ID = "evidence:lib:working"


def api(api_id: str, refs: list[str], library_id: str = "lib") -> dict:
    """Create one API row with an explicit library and evidence identity."""
    return {
        "api_id": api_id,
        "api_key": f"{library_id}:{api_id}",
        "library_id": library_id,
        "evidence_refs": refs,
    }


def evidence_record(evidence_id: str, mode: str = "head", revision: str | None = REVISION) -> tuple[str, dict]:
    """Create one explicit evidence record for the provenance index."""
    record = {"mode": mode, "citation": "Include/api.h:1"}
    if revision is not None:
        record["revision"] = revision
    return evidence_id, record


def evidence_index(rows: list[tuple[str, dict]]) -> dict[str, dict]:
    """Materialize evidence fixtures as the shared id-to-record index."""
    return dict(rows)


def test_separate_counts_include_working_only_in_the_delta() -> None:
    """Two HEAD-backed APIs and one working API yield three independently reconciled fields."""
    apis = [api("head-one", ["evidence:lib:one"]), api("head-two", ["evidence:lib:two"]),
            api("working", [WORKING_ID, "evidence:lib:one"])]
    evidence = evidence_index([
        evidence_record("evidence:lib:one"), evidence_record("evidence:lib:two"),
        evidence_record(WORKING_ID, "working"),
    ])

    result = api_provenance.measure_api_provenance(apis, evidence, {WORKING_ID})

    assert result.head == 2
    assert result.working_delta == 1
    assert result.errors == []
    assert result.as_json() == {"head": 2, "working_delta": 1, "total": 3}


def test_zero_working_delta_remains_an_explicit_zero() -> None:
    """A HEAD-only catalog has a measured zero delta, not an unknown value."""
    apis = [api("head-one", ["evidence:lib:one"])]
    evidence = evidence_index([evidence_record("evidence:lib:one")])

    result = api_provenance.measure_api_provenance(apis, evidence, set())

    assert result.as_json() == {"head": 1, "working_delta": 0, "total": 1}


def test_unknown_head_is_not_normalized_to_zero() -> None:
    """Unresolved API evidence makes every dependent count explicitly unknown."""
    apis = [api("known", ["evidence:lib:one"]), api("unknown", ["evidence:lib:absent"])]
    evidence = evidence_index([evidence_record("evidence:lib:one")])

    result = api_provenance.measure_api_provenance(apis, evidence, set())

    assert result.head == "unknown"
    assert result.working_delta == "unknown"
    assert result.as_json()["total"] == "unknown"
    assert any("unknown evidence" in error for error in result.errors)


def test_working_evidence_outside_the_allowlist_is_rejected() -> None:
    """A working mode declaration never authorizes its own inclusion."""
    apis = [api("working", [WORKING_ID])]
    evidence = evidence_index([evidence_record(WORKING_ID, "working")])

    result = api_provenance.measure_api_provenance(apis, evidence, set())

    assert result.head == "unknown"
    assert any("not allowlisted" in error for error in result.errors)


@pytest.mark.parametrize("field", ["mode", "revision"])
def test_explicit_mode_and_base_revision_are_mandatory(field: str) -> None:
    """Mixed provenance cannot be inferred when mode or its base revision is absent."""
    record = evidence_record(WORKING_ID, "working")[1]
    del record[field]
    apis = [api("working", [WORKING_ID])]

    result = api_provenance.measure_api_provenance(apis, {WORKING_ID: record}, {WORKING_ID})

    assert result.head == "unknown"
    assert any(field in error for error in result.errors)


def catalog_payload() -> tuple[list[dict], dict[str, dict], dict]:
    """Create a valid two-target catalog whose global fields are derived sums."""
    apis = [api("head", ["evidence:lib:head"]), api("working", [WORKING_ID], "tupi")]
    evidence = evidence_index([
        evidence_record("evidence:lib:head"), evidence_record(WORKING_ID, "working"),
    ])
    payload = {
        "contract_version": "2",
        "version": "v2",
        "apis": deepcopy(apis),
        "provenance": {"head": 1, "working_delta": 1, "total": 2},
        "targets": [
            {"library_id": "lib", "provenance": {"head": 1, "working_delta": 0, "total": 1}},
            {"library_id": "tupi", "provenance": {"head": 0, "working_delta": 1, "total": 1}},
        ],
    }
    return apis, evidence, payload


def test_validation_recomputes_target_and_global_counts() -> None:
    """The valid combined projection reconciles every target and the global sum."""
    _, evidence, payload = catalog_payload()

    errors = api_provenance.validate_api_provenance(payload, evidence, {WORKING_ID})

    assert errors == []


@pytest.mark.parametrize(
    "location,field,value",
    [
        ("global", "head", -1),
        ("global", "total", 3),
        ("target", "working_delta", 2),
        ("target", "head", "unknown"),
    ],
)
def test_validation_rejects_negative_unknown_or_divergent_fields(
    location: str, field: str, value: object,
) -> None:
    """Altered counts, negative values and false unknowns fail closed."""
    _, evidence, payload = catalog_payload()
    target = payload["provenance"] if location == "global" else payload["targets"][1]["provenance"]
    target[field] = value

    errors = api_provenance.validate_api_provenance(payload, evidence, {WORKING_ID})

    assert errors
    assert any(field in error for error in errors)


def test_old_combined_total_without_structured_provenance_fails() -> None:
    """The historical 260/1755 headline cannot impersonate a v2 evidence contract."""
    _, evidence, payload = catalog_payload()
    del payload["provenance"]
    payload["total"] = 1755

    errors = api_provenance.validate_api_provenance(payload, evidence, {WORKING_ID})

    assert any("provenance" in error for error in errors)


def test_map_contract_requires_its_own_target_summary() -> None:
    """A v2 library map is checked independently from the consolidated catalog."""
    payload = {
        "contract_version": "2", "version": "v2", "library_id": "lib",
        "public_apis": [api("head", ["evidence:lib:head"])],
        "provenance": {"head": 1, "working_delta": 0, "total": 1},
    }
    evidence = evidence_index([evidence_record("evidence:lib:head")])

    assert api_provenance.validate_api_provenance(payload, evidence, set()) == []
    payload["provenance"]["head"] = 0
    assert api_provenance.validate_api_provenance(payload, evidence, set())


def test_v2_schemas_require_closed_three_field_summaries() -> None:
    """Both schemas reject missing or negative provenance rather than accepting a mixed total."""
    validator = check_inventory.load_cell_validator()
    contracts = CELL_ROOT / "05-contracts"
    map_schema = json.loads((contracts / "library-map.schema.json").read_text(encoding="utf-8"))
    catalog_schema = json.loads((contracts / "public-api-catalog.schema.json").read_text(encoding="utf-8"))
    map_payload = {
        "contract_version": "2", "version": "v2", "library_id": "lib", "root_commit": REVISION,
        "layers": [], "modules": [], "public_apis": [], "states": [], "coupling": [],
        "limitations": [], "evidence_refs": [],
        "provenance": {"head": 0, "working_delta": 0, "total": 0},
    }
    catalog_payload = {
        "contract_version": "2", "version": "v2", "apis": [],
        "provenance": {"head": 0, "working_delta": 0, "total": 0}, "targets": [],
    }

    assert validator.validate_data_text(json.dumps(map_payload), map_schema, "map.json") == []
    assert validator.validate_data_text(json.dumps(catalog_payload), catalog_schema, "apis.json") == []
    map_payload["provenance"]["head"] = -1
    assert validator.validate_data_text(json.dumps(map_payload), map_schema, "map.json")


def test_frozen_tupi_reference_preserves_counts_identities_and_input_hashes() -> None:
    """The historical reference is derived evidence, not a target imposed on current v2 revisions."""
    reference = json.loads(REFERENCE_PATH.read_text(encoding="utf-8"))

    assert reference["label"] == "baseline-frozen-reference"
    assert reference["targets"]["tupi"]["provenance"] == {
        "head": 258, "working_delta": 2, "total": 260,
    }
    assert reference["global"]["provenance"] == {
        "head": 1753, "working_delta": 2, "total": 1755,
    }
    assert reference["current_v2_totals_required"] is False
    assert len(reference["targets"]["tupi"]["working_api_keys"]) == 2
    assert all(row["sha256"] for row in reference["inputs"])
    assert all(row["base_revision"] == reference["targets"]["tupi"]["base_revision"]
               for row in reference["working_records"])
    assert {row["mode"] for row in reference["working_records"]} == {"working"}
