"""Behavior tests for discriminated dependency identities and static imports."""

from __future__ import annotations

from copy import deepcopy
import json
from pathlib import Path

import pytest

import check_inventory
import dependency_contracts as dependencies
import domain_results as dr

CELL_ROOT = Path(__file__).resolve().parents[1]
CONTRACTS_ROOT = CELL_ROOT / "05-contracts"
ROOT_COMMIT = "d69dc55f3a55eb38c02ea7c54b1d0b349744ce01"
BASE_REVISION = "306c1e7bed9851f319a0b9cf348a6791d6e54cc6"
SUPPORTED_SOURCE = b"""import os
import numpy as np
import itp as _itp
from numpy.linalg import norm
from itp.bindings import open_data
value = __import__("numpy")
import numpy_extra
import itp_bindings
"""


def source_set() -> dict[str, bytes]:
    """Return one source containing both mappings and explicit non-matches."""
    return {"pyitp.py": SUPPORTED_SOURCE}


def project_identity() -> dict:
    """Return the real pyitp project identity without replacing its Git root."""
    return {
        "kind": "project",
        "project_id": "pyitp",
        "library_id": "pyitp",
        "root_commit": ROOT_COMMIT,
    }


def external_identity(package_id: str) -> dict:
    """Return an external package whose exact installed version is unproven."""
    return {
        "kind": "external_package",
        "package_id": package_id,
        "package_version": "unknown",
        "version_evidence": "unknown",
    }


def analysis_scope() -> dict:
    """Declare the static-import boundary without claiming dynamic coverage."""
    return {
        "roots": ["pyitp"],
        "artifacts": ["pyitp.py"],
        "import_classes": ["import", "import-from"],
        "dynamic_complete": False,
        "consumer_census": "not-run",
    }


def graph_and_handoffs() -> tuple[dict, list[dict]]:
    """Build the minimal complete graph and matching import evidence handoff."""
    edges, records = dependencies.build_python_import_edges(source_set(), BASE_REVISION)
    graph = {
        "contract_version": "2",
        "version": "v2",
        "analysis_scope": analysis_scope(),
        "nodes": [
            {
                "node_id": "pyitp", "identity": project_identity(),
                "fan_in": 0, "fan_out": 2, "evidence_refs": [],
            },
            {
                "node_id": "external:itp-bindings", "identity": external_identity("itp-bindings"),
                "fan_in": 1, "fan_out": 0, "evidence_refs": [],
            },
            {
                "node_id": "external:numpy", "identity": external_identity("numpy"),
                "fan_in": 1, "fan_out": 0, "evidence_refs": [],
            },
        ],
        "edges": edges,
        "layers": [["pyitp"], ["external:itp-bindings", "external:numpy"]],
        "cycles": [],
    }
    handoffs = [{
        "contract_version": "2",
        "version": "v2",
        "handoff_id": "pyitp-dependency-evidence",
        "producer": "dependency-analyst",
        "owner": "dependency-analyst",
        "library_id": "pyitp",
        "mapper_catalog": "evidencias/catalogs/pyitp.mapper-evidence-catalog.json",
        "origin": {
            "kind": "checkout", "library_id": "pyitp", "checkout": "pyitp",
            "root_commit": BASE_REVISION,
        },
        "records": records,
    }]
    return graph, handoffs


def schema_errors(schema_name: str, payload: dict) -> list[str]:
    """Validate one payload through the cell's closed mini-schema validator."""
    schema = json.loads((CONTRACTS_ROOT / schema_name).read_text(encoding="utf-8"))
    return check_inventory.load_cell_validator().validate_data_text(
        json.dumps(payload), schema, schema_name,
    )


def measurements(result: dict) -> dict[str, int]:
    """Index result values by their semantic measurement names."""
    return {row["name"]: row["value"] for row in result["measurements"]}


def test_schema_accepts_project_and_external_identities_without_fake_commits() -> None:
    """The complete v2 graph uses both node variants and honest unknown versions."""
    graph, handoffs = graph_and_handoffs()

    assert schema_errors("dependency-graph.schema.json", graph) == []
    assert schema_errors("evidence-handoff.schema.json", handoffs[0]) == []
    assert dependencies.validate_graph(graph, handoffs) == []
    assert graph["nodes"][0]["fan_out"] == 2
    for node in graph["nodes"][1:]:
        assert "root_commit" not in node["identity"]
        assert node["identity"]["package_version"] == "unknown"


@pytest.mark.parametrize("fake_commit", ["0" * 40, "a" * 40])
def test_external_package_rejects_every_root_commit(fake_commit: str) -> None:
    """An external package cannot borrow even a syntactically valid Git identity."""
    graph, _ = graph_and_handoffs()
    graph["nodes"][1]["identity"]["root_commit"] = fake_commit

    assert schema_errors("dependency-graph.schema.json", graph) != []


@pytest.mark.parametrize("bad_commit", ["0" * 40, "abc123"])
def test_project_requires_a_real_nonzero_git_identity(bad_commit: str) -> None:
    """Project nodes reject fabricated zero and truncated root commits."""
    graph, _ = graph_and_handoffs()
    graph["nodes"][0]["identity"]["root_commit"] = bad_commit

    assert schema_errors("dependency-graph.schema.json", graph) != []


def test_project_rejects_external_package_fields_and_guessed_versions() -> None:
    """Discriminated identities and versions cannot be made up to pass the schema."""
    graph, _ = graph_and_handoffs()
    graph["nodes"][0]["identity"]["package_id"] = "pyitp"
    graph["nodes"][1]["identity"]["package_version"] = "1.2.3"

    assert schema_errors("dependency-graph.schema.json", graph) != []
    assert any("external" in error or "identity" in error
               for error in dependencies.validate_graph(graph, []))


def test_analysis_scope_is_required_and_never_claims_dynamic_completeness() -> None:
    """The graph cannot omit or broaden its declared analysis boundary."""
    graph, handoffs = graph_and_handoffs()
    del graph["analysis_scope"]

    assert schema_errors("dependency-graph.schema.json", graph) != []
    assert any(error.startswith("scope:") for error in dependencies.validate_graph(graph, handoffs))


def test_ast_scanner_emits_exact_external_consumer_provider_edges() -> None:
    """Only real static imports produce the two canonical external providers."""
    edges, records = dependencies.build_python_import_edges(source_set(), BASE_REVISION)

    assert [(row["consumer"], row["provider"], row["kind"], row["scope"]) for row in edges] == [
        ("pyitp", "external:itp-bindings", "import", "external"),
        ("pyitp", "external:numpy", "import", "external"),
    ]
    assert [row["edge_id"] for row in edges] == [
        "pyitp->external:itp-bindings:import",
        "pyitp->external:numpy:import",
    ]
    assert len(records) == 4
    assert [row["citation"] for row in records] == [
        "pyitp.py:2", "pyitp.py:3", "pyitp.py:4", "pyitp.py:5",
    ]
    assert not any(row["imported_module"] in {"numpy_extra", "itp_bindings"} for row in records)
    assert not any(row["provider"] == "itp" for row in edges)
    assert all(row["sha256"] == dependencies.content_digest_bytes(SUPPORTED_SOURCE) for row in records)
    assert all(row["revision"] == BASE_REVISION for row in records)
    assert all(row["source_kind"] == "code-source" for row in records)
    assert all(row["classification"] == "extra" and row["classification_reason"] for row in records)
    numpy_edge = next(row for row in edges if row["provider"] == "external:numpy")
    numpy_records = [row for row in records if row["provider"] == "external:numpy"]
    assert all(row["consumers"] == [numpy_edge["edge_id"]] for row in numpy_records)


def test_real_source_lines_deduplicate_edges_but_retain_sorted_evidence() -> None:
    """Two numpy citations support one provider edge, and evidence ids are sorted."""
    sources = {
        "pyitp.py": b"import numpy as np\nimport itp as _itp  # modulo de extensao C via nanobind\n",
        "teste_pyitp.py": b"import numpy as np\n",
    }

    edges, records = dependencies.build_python_import_edges(sources, BASE_REVISION)

    assert len(edges) == 2
    numpy_edge = next(row for row in edges if row["provider"] == "external:numpy")
    assert len(numpy_edge["evidence_refs"]) == 2
    assert numpy_edge["evidence_refs"] == sorted(numpy_edge["evidence_refs"])
    assert [row["evidence_id"] for row in records] == sorted(row["evidence_id"] for row in records)
    assert {row["citation"] for row in records} == {
        "pyitp.py:1", "pyitp.py:2", "teste_pyitp.py:1",
    }


def test_injected_local_itp_and_wrong_provider_edges_are_unsupported() -> None:
    """Imported module itp cannot be reassigned to a local or arbitrary provider."""
    graph, handoffs = graph_and_handoffs()
    itp_edge = next(row for row in graph["edges"] if "itp-bindings" in row["provider"])
    itp_edge["provider"] = "itp"

    errors = dependencies.validate_graph(graph, handoffs)

    assert any("undeclared provider" in error for error in errors)
    assert any("provider" in error and "unsupported:" in error for error in errors)


def test_duplicate_ids_undeclared_provider_and_missing_references_fail() -> None:
    """Graph relations are closed; unknown and duplicate identities fail loudly."""
    graph, handoffs = graph_and_handoffs()
    graph["nodes"].append(deepcopy(graph["nodes"][0]))
    graph["edges"][0]["provider"] = "external:unlisted"
    graph["edges"][1]["evidence_refs"] = []
    graph["edges"].append(deepcopy(graph["edges"][1]))

    errors = dependencies.validate_graph(graph, handoffs)

    assert any("duplicate node_id" in error for error in errors)
    assert any("undeclared provider" in error for error in errors)
    assert any("no evidence_refs" in error for error in errors)
    assert any("duplicate edge_id" in error for error in errors)


def test_reversed_record_and_degree_drift_have_distinct_measurements() -> None:
    """Evidence direction and published fan counts fail independently and visibly."""
    graph, handoffs = graph_and_handoffs()
    handoffs[0]["records"][0]["consumer"] = "external:itp-bindings"
    handoffs[0]["records"][0]["provider"] = "pyitp"
    graph["nodes"][0]["fan_out"] = 0

    errors = dependencies.validate_graph(graph, handoffs)
    result = dependencies.domain_result(graph, handoffs, [])
    observed = measurements(result)

    assert any(error.startswith("reversed:") for error in errors)
    assert any(error.startswith("degree:") for error in errors)
    assert result["result"] == "fail"
    assert observed["reversed_edges"] >= 1
    assert observed["degree_mismatches"] == 1
    assert observed["graph_edges"] == 2
    assert observed["supported_edges"] == 1


def nonimport_record() -> dict:
    """Return a complete link record without Python-only import fields."""
    return {
        "evidence_id": "evidence:dependency:pyitp:threads-link",
        "consumer": "pyitp",
        "provider": "external:threads",
        "revision": BASE_REVISION,
        "mode": "head",
        "citation": "pyitp.py:1",
        "symbol": "os",
        "source_kind": "code-source",
        "kind": "link",
        "scope": "declared-static-dependencies",
        "sha256": dependencies.content_digest_bytes(SUPPORTED_SOURCE),
        "digest_policy": dependencies.CONTENT_IDENTITY_POLICY,
        "classification": "extra",
        "classification_reason": "Measured link dependency.",
        "consumers": ["pyitp", "external:threads", "pyitp->external:threads:link"],
        "unused_reason": None,
    }


def test_nonimport_custom_record_does_not_require_python_fields() -> None:
    """Include/link/symbol evidence is valid without imported_module metadata."""
    graph, handoffs = graph_and_handoffs()
    record = nonimport_record()
    handoffs[0]["records"].append(record)
    graph["nodes"].append({
        "node_id": "external:threads",
        "identity": external_identity("threads"),
        "fan_in": 1,
        "fan_out": 0,
        "evidence_refs": [record["evidence_id"]],
    })
    graph["edges"].append({
        "edge_id": "pyitp->external:threads:link",
        "consumer": "pyitp",
        "provider": "external:threads",
        "kind": "link",
        "scope": "external",
        "evidence_refs": [record["evidence_id"]],
    })
    graph["nodes"][0]["fan_out"] = 3
    graph["nodes"][0]["evidence_refs"].append(record["evidence_id"])
    graph["layers"].append(["external:threads"])

    assert dependencies.validate_graph(graph, handoffs) == []


def test_project_root_identity_is_not_the_source_head_revision() -> None:
    """The oldest-root identity may legitimately differ from immutable HEAD evidence."""
    graph, handoffs = graph_and_handoffs()
    handoffs[0]["origin"]["root_commit"] = ROOT_COMMIT

    assert dependencies.validate_graph(graph, handoffs) == []


def test_mapper_local_records_are_not_misread_as_import_edges() -> None:
    """Production handoffs carry local declarations beside custom import evidence."""
    graph, handoffs = graph_and_handoffs()
    local = {
        "evidence_id": "evidence:pyitp:local-declaration",
        "citation": "pyitp.py:6",
        "symbol": "value",
        "source_kind": "code-source",
        "revision": BASE_REVISION,
        "mode": "head",
        "sha256": dependencies.content_digest_bytes(SUPPORTED_SOURCE),
        "digest_policy": dependencies.CONTENT_IDENTITY_POLICY,
        "scope": "declared-static-mapping",
        "consumer": "pyitp",
        "provider": "pyitp",
        "kind": "symbol",
        "classification": "mapper",
        "classification_reason": None,
        "consumers": ["guide", "map"],
        "unused_reason": None,
    }
    handoffs[0]["records"].insert(0, local)

    assert dependencies.validate_graph(graph, handoffs) == []


def test_unreferenced_handoff_record_cannot_support_another_edge() -> None:
    """Resolution is bidirectional: every import record must belong to its edge."""
    graph, handoffs = graph_and_handoffs()
    graph["edges"][0]["evidence_refs"] = graph["edges"][0]["evidence_refs"][:1]

    errors = dependencies.validate_graph(graph, handoffs)

    assert any("unreferenced import evidence" in error for error in errors)


def test_dependency_result_is_v2_with_real_node_edge_counts_and_absences() -> None:
    """Unknown package versions never turn supported edges or fan-out into zero."""
    graph, handoffs = graph_and_handoffs()

    result = dependencies.domain_result(graph, handoffs, [])
    observed = measurements(result)

    assert result["format_version"] == "2"
    assert "contract_version" not in result
    assert result["result"] == "pass"
    assert observed == {
        "degree_mismatches": 0, "external_package_nodes": 2, "graph_edges": 2,
        "invalid_nodes": 0, "invalid_scopes": 0, "project_nodes": 1,
        "reversed_edges": 0, "supported_edges": 2, "unsupported_edges": 0,
    }
    assert dr.structured_result_hits(result, check_inventory.assertions_for(result["gate"])) == []


def test_dependency_result_text_edits_do_not_hide_measured_failures() -> None:
    """The validator recomputes the verdict from named measurements, not prose."""
    graph, handoffs = graph_and_handoffs()
    graph["edges"][0]["evidence_refs"] = ["evidence:dependency:pyitp:absent:1"]
    result = dependencies.domain_result(graph, handoffs, [])
    result["magnitude"] = "0 unsupported edges; prose now lies"
    result["measurements"].reverse()

    assert result["result"] == "fail"
    assert measurements(result)["unsupported_edges"] >= 1
    assert dr.structured_result_hits(result, check_inventory.assertions_for(result["gate"])) == []


def test_missing_required_dependency_measurement_is_a_tool_error() -> None:
    """Malformed v2 dependency output never falls back to legacy text."""
    graph, handoffs = graph_and_handoffs()
    result = dependencies.domain_result(graph, handoffs, [])
    result["measurements"] = [
        row for row in result["measurements"] if row["name"] != "reversed_edges"
    ]

    with pytest.raises(dr.DomainResultError, match="reversed_edges"):
        dr.structured_result_hits(result, check_inventory.assertions_for(result["gate"]))
