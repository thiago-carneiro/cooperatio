"""Bidirectional mapper, JSON handoff and dependency-graph reconciliation tests."""

from __future__ import annotations

from copy import deepcopy
import json
from pathlib import Path
import sys

import pytest

import check_inventory
from content_identity import CONTENT_IDENTITY_POLICY, content_digest_bytes
import evidence_handoff

CELL_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(CELL_ROOT / "09-engine"))
import assembly

ROOT_COMMIT = "a" * 40
EVIDENCE_ID = "evidence:dependency:lib:item-1"
EDGE_ID = "lib->external:grid:include"
MAPPER_CATALOG = "evidencias/catalogs/lib.mapper-evidence-catalog.json"


def mapper_record() -> dict:
    """Return one complete mapper declaration with measured source identity."""
    return {
        "evidence_id": EVIDENCE_ID,
        "library_id": "lib",
        "checkout": "lib",
        "root_commit": ROOT_COMMIT,
        "citation": "Include/api.h:12",
        "symbol": "run",
        "source_kind": "code-header",
        "revision": ROOT_COMMIT,
        "mode": "head",
        "sha256": content_digest_bytes(b"void run(void);\n"),
        "digest_policy": CONTENT_IDENTITY_POLICY,
        "scope": "declared-static-mapping",
        "consumers": [EDGE_ID],
    }


def handoff_record() -> dict:
    """Return the same evidence with explicit graph direction and provenance."""
    record = {
        key: value for key, value in mapper_record().items()
        if key not in {"library_id", "checkout", "root_commit"}
    }
    record.update({
        "consumer": "lib",
        "provider": "external:grid",
        "kind": "include",
        "classification": "mapper",
        "classification_reason": None,
        "unused_reason": None,
    })
    return record


def valid_catalog() -> dict:
    """Return a mapper-local catalog containing the actual declared set."""
    return {
        "contract_version": "1",
        "version": "v2",
        "library_id": "lib",
        "root_commit": ROOT_COMMIT,
        "evidence": [mapper_record()],
    }


def checkout_origin() -> dict:
    """Identify the source checkout independently of graph node identities."""
    return {
        "kind": "checkout",
        "library_id": "lib",
        "checkout": "lib",
        "root_commit": ROOT_COMMIT,
    }


def valid_handoff(records: list[dict] | None = None) -> dict:
    """Return a closed v2 JSON handoff referencing its original mapper catalog."""
    return {
        "contract_version": "2",
        "version": "v2",
        "handoff_id": "lib-dependency-evidence",
        "producer": "dependency-analyst",
        "owner": "dependency-analyst",
        "library_id": "lib",
        "mapper_catalog": MAPPER_CATALOG,
        "origin": checkout_origin(),
        "records": [handoff_record()] if records is None else records,
    }


def valid_edge() -> dict:
    """Return the graph counterpart consuming the shared evidence id."""
    return {
        "edge_id": EDGE_ID,
        "consumer": "lib",
        "provider": "external:grid",
        "kind": "include",
        "scope": "external",
        "evidence_refs": [EVIDENCE_ID],
    }


def valid_graph() -> dict:
    """Return the graph view needed for directional attribution checks."""
    return {"nodes": [], "edges": [valid_edge()]}


def external_import_record() -> dict:
    """Return an extra static-import record absent from the mapper by design."""
    record = handoff_record()
    record.update({
        "evidence_id": "evidence:dependency:lib:py.py:1:numpy",
        "citation": "py.py:1",
        "symbol": "import numpy as np",
        "source_kind": "code-source",
        "sha256": content_digest_bytes(b"import numpy as np\n"),
        "scope": "external",
        "consumer": "lib",
        "provider": "external:numpy",
        "kind": "import",
        "classification": "extra",
        "classification_reason": "Measured static import outside the mapper declarations.",
        "consumers": ["lib->external:numpy:import"],
    })
    return record


def schema_errors(payload: dict) -> list[str]:
    """Validate a handoff through the cell's closed mini-schema validator."""
    schema_path = CELL_ROOT / "05-contracts" / "evidence-handoff.schema.json"
    schema = json.loads(schema_path.read_text(encoding="utf-8"))
    return check_inventory.load_cell_validator().validate_data_text(
        json.dumps(payload), schema, schema_path.name,
    )


def test_valid_declarations_reconcile_in_both_directions() -> None:
    """The valid control has neither missing nor unexplained records on either side."""
    catalog = valid_catalog()
    handoff = valid_handoff()
    graph = valid_graph()

    assert evidence_handoff.reconcile_mapper_handoff(catalog, handoff) == []
    assert evidence_handoff.reconcile_handoff_graph([handoff], graph) == []
    assert schema_errors(handoff) == []


def test_missing_handoff_id_is_named_by_mapper_reconciliation() -> None:
    """Removing one catalog id cannot silently shrink the handoff's declared set."""
    handoff = valid_handoff([])

    errors = evidence_handoff.reconcile_mapper_handoff(valid_catalog(), handoff)

    assert any("mapper-only" in error and EVIDENCE_ID in error for error in errors)


def test_missing_graph_counterpart_is_named_even_with_a_declared_consumer() -> None:
    """A consumer id is not evidence that its graph artifact actually exists."""
    handoff = valid_handoff()
    handoff["records"][0]["consumers"] = ["lib->external:absent:include"]

    errors = evidence_handoff.reconcile_handoff_graph([handoff], valid_graph())

    assert any("unknown graph consumer" in error for error in errors)
    assert any(EDGE_ID in error and "not declared" in error for error in errors)


def test_justified_external_extra_is_valid_without_mapper_root_duplication() -> None:
    """Dependency-only evidence is allowed with provenance and a real graph consumer."""
    extra = external_import_record()
    handoff = valid_handoff([handoff_record(), extra])
    graph = valid_graph()
    graph["edges"].append({
        "edge_id": "lib->external:numpy:import",
        "consumer": "lib",
        "provider": "external:numpy",
        "kind": "import",
        "scope": "external",
        "evidence_refs": [extra["evidence_id"]],
    })

    assert evidence_handoff.reconcile_mapper_handoff(valid_catalog(), handoff) == []
    assert evidence_handoff.reconcile_handoff_graph([handoff], graph) == []


def test_mapper_local_records_do_not_require_phantom_graph_consumers() -> None:
    """Map/guide consumers are outside the graph, unlike dependency evidence ids."""
    local = handoff_record()
    local.update({
        "evidence_id": "evidence:lib:local-declaration",
        "consumer": "lib",
        "provider": "lib",
        "kind": "symbol",
        "consumers": ["guide", "map"],
    })
    extra = external_import_record()
    handoff = valid_handoff([local, extra])
    graph = {"nodes": [], "edges": [{
        "edge_id": "lib->external:numpy:import",
        "consumer": "lib",
        "provider": "external:numpy",
        "kind": "import",
        "scope": "external",
        "evidence_refs": [extra["evidence_id"]],
    }]}

    assert evidence_handoff.reconcile_handoff_graph([handoff], graph) == []


def test_unexplained_handoff_extra_is_an_orphan() -> None:
    """An unclassified handoff-only id cannot invent mapper provenance."""
    extra = external_import_record()
    extra["classification"] = "mapper"
    extra["classification_reason"] = None
    extra["consumers"] = []
    extra["unused_reason"] = "Retained for later dependency review."
    handoff = valid_handoff([handoff_record(), extra])

    errors = evidence_handoff.reconcile_mapper_handoff(valid_catalog(), handoff)

    assert any("handoff-only" in error and extra["evidence_id"] in error for error in errors)


@pytest.mark.parametrize("classification", ["extra", "offscope"])
def test_extra_and_offscope_require_a_nonempty_explanation(classification: str) -> None:
    """Classification explains symmetric differences instead of failing all extras."""
    extra = external_import_record()
    extra["classification"] = classification
    extra["classification_reason"] = None
    handoff = valid_handoff([handoff_record(), extra])

    assert schema_errors(handoff) != []
    assert any("classification_reason" in error
               for error in evidence_handoff.reconcile_mapper_handoff(valid_catalog(), handoff))


@pytest.mark.parametrize(
    "field,value",
    [
        ("sha256", "f" * 64),
        ("citation", "Include/other.h:99"),
        ("revision", "b" * 40),
        ("mode", "working"),
        ("source_kind", "build"),
        ("digest_policy", "legacy-sha256"),
        ("scope", "external"),
        ("consumers", ["other-edge"]),
    ],
)
def test_amended_handoff_attributes_fail_against_mapper(field: str, value: object) -> None:
    """Every shared semantic attribute is compared, not only id and digest."""
    handoff = valid_handoff()
    handoff["records"][0][field] = value

    errors = evidence_handoff.reconcile_mapper_handoff(valid_catalog(), handoff)

    assert any(field in error and EVIDENCE_ID in error for error in errors)


def test_cross_root_mismatch_is_named_and_never_overwritten() -> None:
    """Handoff, record and mapper root identities must remain consistent."""
    handoff = valid_handoff()
    handoff["origin"]["root_commit"] = "b" * 40

    errors = evidence_handoff.reconcile_mapper_handoff(valid_catalog(), handoff)

    assert any("root_commit" in error for error in errors)


def test_graph_invented_custom_reference_fails() -> None:
    """The graph cannot cite an id absent from every JSON handoff."""
    graph = valid_graph()
    graph["edges"][0]["evidence_refs"].append("evidence:dependency:lib:invented:1")

    errors = evidence_handoff.reconcile_handoff_graph([valid_handoff()], graph)

    assert any("unknown handoff reference" in error and "invented" in error for error in errors)


def test_removed_graph_attribution_without_unused_reason_fails() -> None:
    """A still-used handoff record must name every graph object that consumes it."""
    graph = valid_graph()
    graph["edges"][0]["evidence_refs"] = []

    errors = evidence_handoff.reconcile_handoff_graph([valid_handoff()], graph)

    assert any("not consumed by graph" in error and EVIDENCE_ID in error for error in errors)


def test_only_empty_consumers_with_unused_reason_is_accepted() -> None:
    """Unused evidence requires the one explicit, internally consistent representation."""
    handoff = valid_handoff()
    handoff["records"][0]["consumers"] = []
    handoff["records"][0]["unused_reason"] = None

    assert any("unused" in error for error in evidence_handoff.reconcile_handoff_graph(
        [handoff], {"nodes": [], "edges": []},
    ))

    handoff["records"][0]["classification"] = "offscope"
    handoff["records"][0]["classification_reason"] = "Outside this dependency analysis."
    handoff["records"][0]["unused_reason"] = "No graph artifact consumes this declaration."
    assert schema_errors(handoff) == []
    assert evidence_handoff.reconcile_handoff_graph(
        [handoff], {"nodes": [], "edges": []},
    ) == []


def test_duplicate_evidence_id_is_named_not_silently_overwritten() -> None:
    """Dictionaries cannot decide which of two declarations wins."""
    handoff = valid_handoff([handoff_record(), handoff_record()])

    mapper_errors = evidence_handoff.reconcile_mapper_handoff(valid_catalog(), handoff)
    graph_errors = evidence_handoff.reconcile_handoff_graph([handoff], valid_graph())

    assert any("duplicate" in error and EVIDENCE_ID in error for error in mapper_errors)
    assert any("duplicate" in error and EVIDENCE_ID in error for error in graph_errors)


def test_undeclared_artifact_consumer_and_direction_fail() -> None:
    """Consumer links must resolve and agree with the actual consumer/provider edge."""
    handoff = valid_handoff()
    handoff["records"][0]["consumers"] = ["artifact:not-in-graph"]
    handoff["records"][0]["provider"] = "external:numpy"

    errors = evidence_handoff.reconcile_handoff_graph([handoff], valid_graph())

    assert any("unknown graph consumer" in error for error in errors)
    assert any("direction" in error and EVIDENCE_ID in error for error in errors)


def test_v2_schema_discriminates_external_identity_without_fake_root() -> None:
    """External packages carry package identity and no checkout/root identity."""
    handoff = valid_handoff([])
    handoff["library_id"] = "numpy"
    handoff["origin"] = {
        "kind": "external_package",
        "package_id": "numpy",
        "package_version": "unknown",
        "version_evidence": "unknown",
    }
    assert schema_errors(handoff) == []

    handoff["origin"]["root_commit"] = ROOT_COMMIT
    handoff["origin"]["checkout"] = "numpy"
    assert schema_errors(handoff) != []


def test_old_contract_and_missing_original_reference_are_rejected() -> None:
    """The old v1/Python shape cannot pass as the new JSON role boundary."""
    handoff = valid_handoff()
    handoff["contract_version"] = "1"
    assert schema_errors(handoff) != []

    handoff = valid_handoff()
    del handoff["mapper_catalog"]
    assert schema_errors(handoff) != []


def test_same_source_has_one_canonical_digest_in_mapper_and_import_views() -> None:
    """Mapper and AST-derived dependency records share the canonical content hash."""
    import dependency_contracts as dependencies

    sources = {"py.py": b"import numpy as np\n"}
    _edges, records = dependencies.build_python_import_edges(sources, ROOT_COMMIT, checkout="lib")
    catalog = valid_catalog()
    catalog["evidence"][0]["citation"] = "py.py:1"
    catalog["evidence"][0]["symbol"] = "import numpy as np"
    catalog["evidence"][0]["source_kind"] = "code-source"
    catalog["evidence"][0]["sha256"] = records[0]["sha256"]

    assert records[0]["sha256"] == content_digest_bytes(sources["py.py"])
    assert records[0]["digest_policy"] == CONTENT_IDENTITY_POLICY
    assert records[0]["sha256"] == catalog["evidence"][0]["sha256"]


def test_artifact_layout_and_manifest_wire_the_json_handoff(tmp_path: Path) -> None:
    """The handoff is a declared domain input with a stable manifest position."""
    artifacts = json.loads((CELL_ROOT / "03-artifacts.json").read_text(encoding="utf-8"))
    by_name = {item["name"]: item for item in artifacts}
    layout = json.loads((CELL_ROOT / "layout.json").read_text(encoding="utf-8"))
    handoff_path = tmp_path / "lib.dependency-evidence.json"
    handoff_path.write_text("{}\n", encoding="utf-8")

    assert by_name["dependency-evidence-handoffs"]["schema"] == "05-contracts/evidence-handoff.schema.json"
    assert by_name["dependency-evidence-handoffs"]["resource"] == "code"
    assert "dependency-evidence-handoffs" in by_name["dependency-graph"]["depends_on"]
    definition = dict(by_name["dependency-evidence-handoffs"])
    definition["paths"] = [str(handoff_path)]
    by_name["dependency-evidence-handoffs"] = definition
    assert handoff_path in assembly.direct_dependency_paths(
        "dependency-graph", by_name,
    )
    assert assembly.position_key(
        "dependency-evidence-handoffs", handoff_path, CELL_ROOT / "../mapeamento/v2",
    ) == "v2:lib:dependency-evidence"
    assert layout["external-roots"]["handoffs"] == "../mapeamento/{version}/handoffs"
