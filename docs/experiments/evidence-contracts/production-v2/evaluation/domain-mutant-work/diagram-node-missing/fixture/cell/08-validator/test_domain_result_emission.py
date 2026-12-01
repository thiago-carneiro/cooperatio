"""Emission tests for the mapping, inventory and diagram domain-result v2 family."""

from __future__ import annotations

from copy import deepcopy
import json
from pathlib import Path
import sys
from types import SimpleNamespace

import pytest

ENGINE_ROOT = Path(__file__).resolve().parents[1] / "09-engine"
if str(ENGINE_ROOT) not in sys.path:
    sys.path.insert(0, str(ENGINE_ROOT))

import check_diagrams
import check_inventory
import check_mapping
import domain_results as dr
import validator

CELL_ROOT = Path(__file__).resolve().parents[1]
ASSERTIONS_PATH = CELL_ROOT / "05-contracts" / "domain-assertions.json"
SCOPE = "declared-static-mapping"
REQUIRED = {
    "d-citation-resolution": {
        "unresolved_citations": "citation", "failed_claims": "claim", "missing_guides": "guide",
    },
    "d-schema-validation": {"invalid_documents": "document", "unknown_fields": "field"},
    "d-coverage": {
        "unexplained_eligible": "identity", "incomplete_packages": "package",
        "invalid_owner_exclusions": "exclusion",
    },
    "d-diagram-consistency": {
        "divergent_ids": "id", "divergent_edges": "edge", "stale_images": "image",
    },
}


def assertions_for(gate: str) -> tuple[dr.GateAssertion, ...]:
    """Load the real cell-owned assertions without duplicating their bounds."""
    payload = json.loads(ASSERTIONS_PATH.read_text(encoding="utf-8"))
    return dr.load_assertion_config(payload)[gate]


def measurement_rows(result: dict) -> dict[tuple[str, str], dict]:
    """Index emitted measurements by their semantic identity."""
    return {(row["name"], row["scope"]): row for row in result["measurements"]}


def mapping_report(gate: str, *, failing: bool = False) -> check_mapping.MappingReport:
    """Create one measured report per mapping-owned domain."""
    report = check_mapping.MappingReport()
    if gate == "d-citation-resolution" and failing:
        record = check_mapping.EvidenceRecord(
            "evidence:itp:broken", "itp", "itp", "a" * 40,
            "Fontes/missing.c:1", None, "code-source", resolution="failed",
        )
        report.evidence[record.evidence_id] = record
        report.claims = [{"claim_id": "claim:itp:one", "resolution": "failed"}]
        report.fail(gate, "library-map-guides", "itp", "missing contracted guide")
    elif gate == "d-schema-validation":
        report.schema_documents = 2
        report.schema_invalid_documents = 2 if failing else 0
        report.relation_errors = 1 if failing else 0
        report.schema_unknown_fields = 1 if failing else 0
    elif gate == "d-coverage":
        report.coverage = coverage_payload(failing=failing)
    return report


def coverage_payload(*, failing: bool = False) -> dict:
    """Return the complete coverage measurement set, including zero denominators."""
    factor = 1 if failing else 0
    return {
        "eligible_total": 4, "accounted_total": 3 if failing else 4,
        "unexplained_total": factor, "incomplete_package_total": 2 * factor,
        "invalid_owner_excluded_total": 3 * factor,
        "mapped_total": 3, "owner_excluded_total": 1,
        "not_library_total": 0, "pending_total": 0,
    }


def diagram_inputs(tmp_path: Path) -> tuple[Path, dict]:
    """Create the graph and four measured artifacts required by diagram emission."""
    graph = {"nodes": [{"node_id": "one"}, {"node_id": "two"}], "edges": [{
        "edge_id": "one->two:include:1", "consumer": "one", "provider": "two",
    }]}
    graph_path = tmp_path / "dependencias" / "dependency-graph.json"
    graph_path.parent.mkdir(parents=True)
    graph_path.write_text(json.dumps(graph), encoding="utf-8")
    for name in check_diagrams.DIAGRAM_NAMES:
        for extension in ("mmd", "svg"):
            path = tmp_path / "diagramas" / f"{name}.{extension}"
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(f"{name}.{extension}\n", encoding="utf-8")
    return tmp_path, graph


def emission_cases(tmp_path: Path) -> dict[str, dict]:
    """Generate passing results through every pre-existing emitter public interface."""
    inputs = [{"path": "measured.json", "sha256": "0" * 64}]
    results = {
        gate: check_mapping.domain_result(gate, mapping_report(gate), inputs)
        for gate in ("d-citation-resolution", "d-schema-validation", "d-coverage")
    }
    mapping_root, graph = diagram_inputs(tmp_path)
    results["d-diagram-consistency"] = check_diagrams.domain_result(mapping_root, graph, [])
    return results


def inventory_result(*, failing: bool = False) -> dict:
    """Emit the inventory-local schema result from its named measurements."""
    report = SimpleNamespace(
        schema_invalid_documents=1 if failing else 0,
        schema_unknown_fields=2 if failing else 0,
    )
    inputs = [{"path": "inventory.json", "sha256": "1" * 64}]
    return check_inventory.domain_result("d-schema-validation", report, inputs)


@pytest.mark.parametrize("gate", sorted(REQUIRED))
def test_emitters_generate_complete_v2_results(gate: str, tmp_path: Path) -> None:
    """Fresh records have named measurements, generated text and no legacy discriminator."""
    result = emission_cases(tmp_path)[gate]
    path = tmp_path / f"{gate}.json"
    path.write_text(json.dumps(result), encoding="utf-8")

    loaded = validator.load_domain_result(path, path.name)
    rows = measurement_rows(loaded)

    assert loaded["format_version"] == "2"
    assert "contract_version" not in loaded
    assert loaded["magnitude"] and loaded["limit"]
    assert loaded["result"] == "pass"
    for name, unit in REQUIRED[gate].items():
        row = rows[(name, SCOPE)]
        assert row["value"] == 0
        assert row["unit"] == unit
        assert row["comparison"] == {"operator": "lte", "value": 0}
    assert dr.structured_result_hits(loaded, assertions_for(gate)) == []


def test_inventory_emits_the_same_structured_schema_co_family() -> None:
    """The inventory-only writer shares the closed schema measurements and v2 format."""
    result = inventory_result()
    rows = measurement_rows(result)

    assert result["format_version"] == "2"
    assert rows[("invalid_documents", SCOPE)]["value"] == 0
    assert rows[("unknown_fields", SCOPE)]["value"] == 0
    assert dr.structured_result_hits(result, assertions_for(result["gate"])) == []


@pytest.mark.parametrize("gate", sorted(REQUIRED))
def test_text_edits_and_measurement_reversal_do_not_change_verdict_or_freshness(
    gate: str,
    tmp_path: Path,
) -> None:
    """Only measured bytes and numeric comparisons affect a fresh result."""
    result = emission_cases(tmp_path)[gate]
    measured = tmp_path / "measured.json"
    measured.write_text("{}\n", encoding="utf-8")
    result["inputs"] = [{"path": measured.name, "sha256": validator.content_digest(measured)}]
    result["measurements"].reverse()
    result["magnitude"] = "999999 citations failed and prose now contradicts the pass"
    result["limit"] = "<= 0 but likewise unrelated prose"

    assert dr.structured_result_hits(result, assertions_for(gate)) == []
    assert validator.stale_input_hits(tmp_path, result) == []
    assert result["result"] == "pass"


@pytest.mark.parametrize("gate", sorted(REQUIRED))
def test_missing_two_required_measurements_is_a_tool_failure(
    gate: str,
    tmp_path: Path,
) -> None:
    """Malformed v2 never falls back to a permitted legacy textual result."""
    result = emission_cases(tmp_path)[gate]
    missing = set(list(REQUIRED[gate])[:2])
    result["measurements"] = [row for row in result["measurements"] if row["name"] not in missing]

    with pytest.raises(dr.DomainResultError, match="missing required measurement"):
        dr.structured_result_hits(result, assertions_for(gate))


@pytest.mark.parametrize("gate,expected", [
    ("d-citation-resolution", (1, 1, 1)),
    ("d-schema-validation", (3, 1)),
    ("d-coverage", (1, 2, 3)),
])
def test_mapping_failures_preserve_every_count(
    gate: str,
    expected: tuple[int, ...],
) -> None:
    """Negative observations fail numerically without being erased from the result."""
    inputs = [{"path": "measured.json", "sha256": "0" * 64}]
    result = check_mapping.domain_result(gate, mapping_report(gate, failing=True), inputs)

    values = [measurement_rows(result)[(name, SCOPE)]["value"] for name in REQUIRED[gate]]
    assert result["result"] == "fail"
    assert tuple(values) == expected
    assert dr.structured_result_hits(result, assertions_for(gate)) == []


def test_inventory_failure_preserves_document_and_unknown_field_counts() -> None:
    """The inventory schema co-family does not suppress a failing observation."""
    result = inventory_result(failing=True)
    rows = measurement_rows(result)

    assert result["result"] == "fail"
    assert rows[("invalid_documents", SCOPE)]["value"] == 1
    assert rows[("unknown_fields", SCOPE)]["value"] == 2


def test_diagram_failure_preserves_ids_edges_and_stale_image_counts(tmp_path: Path) -> None:
    """Each diagram error family remains visible in a failed v2 emission."""
    mapping_root, graph = diagram_inputs(tmp_path)
    errors = ["camadas: nodes diverge", "dependencias: edges diverge", "camadas: SVG is stale"]

    result = check_diagrams.domain_result(mapping_root, graph, errors)
    rows = measurement_rows(result)

    assert result["result"] == "fail"
    assert [rows[(name, SCOPE)]["value"] for name in REQUIRED[result["gate"]]] == [1, 1, 1]


@pytest.mark.parametrize("gate", sorted([*REQUIRED, "d-review-findings"]))
def test_legacy_v1_result_remains_accepted_without_structured_claims(gate: str) -> None:
    """Historical results stay on the original textual path, never relabeled as v2."""
    result = {
        "contract_version": "1", "gate": gate, "magnitude": "0 measured",
        "limit": "<= 0 measured", "result": "pass",
        "inputs": [{"path": "legacy.json", "sha256": "0" * 64}],
    }

    assert dr.domain_result_mode(result) == "legacy-textual"
    assert validator.contradiction_hits(result) == []
    assert "format_version" not in result
    assert "measurements" not in result


def test_builder_text_is_derived_from_measurements_not_legacy_prose(tmp_path: Path) -> None:
    """Magnitude order follows semantic keys rather than legacy sentence order."""
    result = check_mapping.domain_result(
        "d-citation-resolution", mapping_report("d-citation-resolution", failing=True),
        [{"path": "measured.json", "sha256": "0" * 64}],
    )
    regeneration = deepcopy(result)
    regeneration["measurements"].reverse()

    rebuilt = dr.build_domain_result(
        result["gate"], regeneration["measurements"], assertions_for(result["gate"]), result["inputs"],
    )

    assert rebuilt["magnitude"] == result["magnitude"]
    assert rebuilt["limit"] == result["limit"]
    assert "unresolved_citations=1 citation" in result["magnitude"]
