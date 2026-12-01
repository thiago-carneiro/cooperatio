"""Behavioral tests for deterministic projection, diagram and stale assembly."""

from __future__ import annotations

from copy import deepcopy
import hashlib
import json
from pathlib import Path

import pytest

import assembly
import check_diagrams

ROOT_COMMIT = "a" * 40


def api_entry(api_id: str = "function-run", symbol: str = "run", signature: str = "void run(void)") -> dict:
    """Create one map-local public declaration."""
    return {
        "api_id": api_id,
        "symbol": symbol,
        "kind": "function" if api_id.startswith("function") else "type",
        "signature": signature,
        "binding": "C",
        "evidence_refs": [f"evidence:lib:{api_id}"],
    }


def map_entry(library_id: str = "lib") -> dict:
    """Create a small complete map with one public module and one state."""
    return {
        "contract_version": "1",
        "version": "v1",
        "library_id": library_id,
        "root_commit": ROOT_COMMIT,
        "layers": [],
        "modules": [{
            "module_id": "public-core",
            "name": "Public core",
            "responsibility": "Export the public run contract",
            "visibility": "public",
            "source_files": ["Includes/api.h"],
            "evidence_refs": ["evidence:lib:module"],
        }],
        "public_apis": [api_entry()],
        "states": [{
            "object_name": "run_state",
            "mutable_fields": ["count"],
            "owner": "caller",
            "create_operation": "run",
            "destroy_operation": None,
            "lifetime": "Until the caller releases the value",
            "evidence_refs": ["evidence:lib:state"],
        }],
        "coupling": [],
        "limitations": [],
        "evidence_refs": [],
    }


def projected_external() -> dict:
    """Create a preserved external row whose key differs from the new format."""
    api = api_entry()
    return {
        "api_key": "itp-external:core:c-function-run",
        "library_id": "itp-external",
        "module_id": "snapshot-core",
        "symbol": api["symbol"],
        "kind": api["kind"],
        "signature": api["signature"],
        "export_surface": "build-export",
        "bindings": ["C"],
        "evidence_refs": api["evidence_refs"],
    }


def write_mapping(root: Path, maps: dict[str, dict], existing: list[dict] | None = None) -> None:
    """Arrange versioned maps and the evidence index used by projections."""
    for library_id, payload in maps.items():
        path = root / "bibliotecas" / f"{library_id}.map.json"
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(assembly.json_text(payload), encoding="utf-8")
        (path.parent / f"{library_id}.md").write_text("", encoding="utf-8")
    rows = []
    for payload in maps.values():
        for api in payload["public_apis"]:
            for ref in api["evidence_refs"]:
                rows.append({"evidence_id": ref, "citation": "Includes/api.h:10"})
    evidence = root / "evidencias" / "evidence-report.json"
    evidence.parent.mkdir(parents=True, exist_ok=True)
    evidence.write_text(assembly.json_text({"evidence": rows}), encoding="utf-8")
    if existing is not None:
        catalog = root / "apis" / "public-apis.json"
        catalog.parent.mkdir(parents=True, exist_ok=True)
        catalog.write_text(assembly.json_text({"apis": existing}), encoding="utf-8")


def test_catalog_consolidates_each_project_without_merging_external_snapshot(tmp_path: Path) -> None:
    """Equal C symbols stay separated by project and preserve snapshot provenance."""
    maps = {"lib": map_entry(), "itp-external": map_entry("itp-external")}
    write_mapping(tmp_path, maps, [projected_external()])

    result = assembly.build_api_catalog(tmp_path, maps)

    assert len(result["apis"]) == 2
    external = next(row for row in result["apis"] if row["library_id"] == "itp-external")
    assert external["api_key"] == "itp-external:core:c-function-run"
    assert external["module_id"] == "snapshot-core"
    assert external["export_surface"] == "build-export"
    assert {row["library_id"] for row in result["apis"]} == {"lib", "itp-external"}


def test_catalog_preserves_forward_declaration_and_definition_as_distinct_types(tmp_path: Path) -> None:
    """The two XTP_Word source declarations never collapse by symbol name."""
    forward = api_entry("type-word-forward", "XTP_Word", "typedef struct XTP_Word XTP_Word;")
    definition = api_entry("type-word-definition", "XTP_Word", "struct XTP_Word { int value; };")
    payload = map_entry("xtplib_c")
    payload["public_apis"] = [forward, definition]
    write_mapping(tmp_path, {"xtplib_c": payload})

    result = assembly.build_api_catalog(tmp_path, {"xtplib_c": payload})

    assert [row["api_key"] for row in result["apis"]] == [
        "xtplib_c:type-word-forward", "xtplib_c:type-word-definition",
    ]
    assert result["apis"][0]["signature"] != result["apis"][1]["signature"]


def test_projection_fails_when_no_declared_module_can_be_proven(tmp_path: Path) -> None:
    """An API with evidence outside every module fails instead of guessing ownership."""
    payload = map_entry()
    payload["modules"][0]["source_files"] = ["Includes/other.h"]
    write_mapping(tmp_path, {"lib": payload})

    with pytest.raises(assembly.AssemblyError, match="cannot resolve module"):
        assembly.build_api_catalog(tmp_path, {"lib": payload})


def test_state_projection_covers_all_objects_and_conservatively_marks_concurrency(tmp_path: Path) -> None:
    """Every state is projected with not-established thread safety and exact ownership."""
    payload = map_entry()
    write_mapping(tmp_path, {"lib": payload})

    result = assembly.build_state_catalog(tmp_path, {"lib": payload})

    assert len(result["objects"]) == 1
    state = result["objects"][0]
    assert state["object_key"] == "lib:run_state"
    assert state["owner"] == "caller"
    assert state["thread_safety"] == "not-established"
    assert state["evidence_refs"] == ["evidence:lib:state"]


def graph_fixture() -> dict:
    """Create two nodes connected in the consumer-to-provider direction."""
    return {
        "nodes": [
            {"node_id": "consumer", "fan_in": 0, "fan_out": 1, "evidence_refs": []},
            {"node_id": "provider", "fan_in": 1, "fan_out": 0, "evidence_refs": []},
        ],
        "edges": [{"edge_id": "consumer->provider:include:1", "consumer": "consumer",
                   "provider": "provider", "kind": "include", "scope": "internal", "evidence_refs": []}],
        "layers": [["consumer"], ["provider"]],
        "cycles": [],
    }


def write_graph(root: Path, graph: dict) -> None:
    """Place a graph at its contracted mapping path."""
    path = root / "dependencias" / "dependency-graph.json"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(assembly.json_text(graph), encoding="utf-8")


def test_generated_diagrams_have_exact_graph_ids_and_fresh_images(tmp_path: Path) -> None:
    """Both source and SVG metadata match every graph identity."""
    graph = graph_fixture()
    write_graph(tmp_path, graph)

    changed = assembly.build_diagrams(tmp_path, graph)

    assert len(changed) == 4
    assert check_diagrams.measure(tmp_path, graph) == []
    result = check_diagrams.domain_result(tmp_path, graph, [])
    assert result["magnitude"].startswith("0 divergent IDs; 0 divergent edges; 0 stale images;")
    assert "scope: 2 nodes/1 edges" in result["magnitude"]
    nodes, edges = check_diagrams.parse_mermaid(tmp_path / "diagramas" / "dependencias.mmd")
    assert nodes == ["consumer", "provider"]
    assert edges[0]["edge_id"] == "consumer->provider:include:1"


def test_diagram_checker_rejects_node_removed_from_mermaid(tmp_path: Path) -> None:
    """A visually plausible but graph-divergent source is a measured failure."""
    graph = graph_fixture()
    write_graph(tmp_path, graph)
    assembly.build_diagrams(tmp_path, graph)
    path = tmp_path / "diagramas" / "dependencias.mmd"
    text = path.read_text(encoding="utf-8").replace('  provider["provider"]\n', "")
    path.write_text(text, encoding="utf-8")

    errors = check_diagrams.measure(tmp_path, graph)

    assert any("nodes diverge" in error for error in errors)
    result = check_diagrams.domain_result(tmp_path, graph, errors)
    assert result["result"] == "fail"
    assert result["magnitude"].startswith("1 divergent IDs;")


def test_stale_graph_rebuilds_only_image_and_second_run_is_noop(tmp_path: Path) -> None:
    """An unchanged assembly is a no-op; graph drift rebuilds the stale artifact only."""
    graph = graph_fixture()
    write_graph(tmp_path, graph)
    assembly.build_one_diagram(tmp_path, graph, "dependencias", False)

    assert assembly.build_one_diagram(tmp_path, graph, "dependencias", False) == []

    stale_graph = deepcopy(graph)
    stale_graph["nodes"][0]["evidence_refs"] = ["evidence:consumer:new"]
    write_graph(tmp_path, stale_graph)
    changed = assembly.build_one_diagram(tmp_path, stale_graph, "dependencias", False)

    assert changed == [str(tmp_path / "diagramas" / "dependencias.svg")]
    assert assembly.build_one_diagram(tmp_path, stale_graph, "dependencias", False) == []


def test_inventory_completion_preserves_not_library_exclusions(tmp_path: Path) -> None:
    """Mapped statuses are limited to eligible identities and never alter exclusions."""
    inventory = {"projects": [
        {"library_id": "lib", "eligibility": "eligible", "coverage_status": "pending"},
        {"library_id": "docs", "eligibility": "not-library", "coverage_status": "excluded-by-not-library"},
    ]}
    path = tmp_path / "inventario" / "bibliotecas.json"
    path.parent.mkdir(parents=True)
    path.write_text(json.dumps(inventory), encoding="utf-8")

    assert assembly.mark_inventory_mapped(tmp_path, inventory)

    updated = json.loads(path.read_text(encoding="utf-8"))
    assert updated["projects"][0]["coverage_status"] == "mapped"
    assert updated["projects"][1]["coverage_status"] == "excluded-by-not-library"
    assert assembly.mark_inventory_mapped(tmp_path, updated) is False


def test_manifest_output_paths_are_v1_relative_and_owner_ledgers_are_excluded(tmp_path: Path) -> None:
    """Output paths meet the closed schema instead of carrying parent traversal."""
    output = tmp_path / "consolidado" / "index.md"
    external = tmp_path.parent / "state" / "owner-decisions.jsonl"

    assert assembly.manifest_output_path(output, tmp_path) == "consolidado/index.md"
    assert assembly.manifest_output_path(external, tmp_path) is None


def test_domain_result_current_requires_pass_and_fresh_input_hashes(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """Existing result files are stale when their outcome or measured hashes diverge."""
    monkeypatch.setattr(assembly, "CELL_ROOT", tmp_path)
    source = tmp_path / "input.json"
    source.write_text("{}\n", encoding="utf-8")
    result = tmp_path / "result.json"
    payload = {"result": "pass", "inputs": [{"path": "input.json", "sha256": assembly.file_sha256(source)}]}
    result.write_text(json.dumps(payload), encoding="utf-8")

    assert assembly.domain_output_is_current(result)

    source.write_text('{"changed": true}\n', encoding="utf-8")
    assert not assembly.domain_output_is_current(result)
    payload["result"] = "fail"
    result.write_text(json.dumps(payload), encoding="utf-8")
    assert not assembly.domain_output_is_current(result)

    legacy = tmp_path / "legacy.c"
    legacy.write_bytes(b"// comentario \xe1\n")
    assert assembly.file_sha256(legacy) == hashlib.sha256(legacy.read_bytes()).hexdigest()
