"""Behavioral tests for deterministic projection, diagram and stale assembly."""

from __future__ import annotations

from copy import deepcopy
import hashlib
import json
from pathlib import Path

import pytest

import assembly
import check_diagrams
import check_inventory

ROOT_COMMIT = "a" * 40


def api_entry(
    api_id: str = "function-run", symbol: str = "run",
    signature: str = "void run(void)", library_id: str = "lib",
) -> dict:
    """Create one map-local public declaration."""
    return {
        "api_id": api_id,
        "symbol": symbol,
        "kind": "function" if api_id.startswith("function") else "type",
        "signature": signature,
        "binding": "C",
        "evidence_refs": [f"evidence:{library_id}:{api_id}"],
    }


def map_entry(library_id: str = "lib") -> dict:
    """Create a small complete map with one public module and one state."""
    return {
        "contract_version": "2",
        "version": "v2",
        "library_id": library_id,
        "root_commit": ROOT_COMMIT,
        "provenance": {"head": 1, "working_delta": 0, "total": 1},
        "layers": [],
        "modules": [{
            "module_id": "public-core",
            "name": "Public core",
            "responsibility": "Export the public run contract",
            "visibility": "public",
            "source_files": ["Includes/api.h"],
            "evidence_refs": ["evidence:lib:module"],
        }],
        "public_apis": [api_entry(library_id=library_id)],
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
    api = api_entry(library_id="itp-external")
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


def guide_declarations_text(payload: dict, working_refs: set[str]) -> str:
    """Render full measured declarations for the shared API provenance index."""
    columns = [
        "evidence_id", "library_id", "checkout", "root_commit", "citation", "symbol",
        "source_kind", "revision", "mode", "sha256", "digest_policy", "scope", "consumers",
    ]
    records = {}
    for api in payload["public_apis"]:
        for reference in api["evidence_refs"]:
            records[reference] = {
                "evidence_id": reference, "library_id": payload["library_id"],
                "checkout": payload["library_id"], "root_commit": payload["root_commit"],
                "citation": "Includes/api.h:10", "symbol": api["symbol"],
                "source_kind": "code-header", "revision": payload["root_commit"],
                "mode": "working" if reference in working_refs else "head", "sha256": "a" * 64,
                "digest_policy": assembly.CONTENT_IDENTITY_POLICY, "scope": "declared-static-mapping",
                "consumers": "library-maps",
            }
    lines = ["| " + " | ".join(columns) + " |", "| " + " | ".join(["---"] * len(columns)) + " |"]
    lines.extend("| " + " | ".join(f"`{record[column]}`" for column in columns) + " |"
                 for record in records.values())
    return "\n".join(lines) + "\n"


def write_mapping(
    root: Path, maps: dict[str, dict], existing: list[dict] | None = None,
    working_refs: set[str] | None = None,
) -> None:
    """Arrange versioned maps and the evidence index used by projections."""
    working_refs = working_refs or set()
    for library_id, payload in maps.items():
        path = root / "bibliotecas" / f"{library_id}.map.json"
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(assembly.json_text(payload), encoding="utf-8")
        guide = guide_declarations_text(payload, working_refs)
        (path.parent / f"{library_id}.md").write_text(guide, encoding="utf-8")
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


@pytest.mark.parametrize("api_id,expected", [
    ("trace-type", "data-model"),
    ("data-open-read", "data-model"),
    ("summary", "data-model"),
    ("partition-writer-close", "partition-writer"),
])
def test_pyitp_current_api_ids_resolve_to_real_modules(api_id: str, expected: str) -> None:
    """The production ids select only modules declared by the current map."""
    api = {"api_id": api_id}

    assert assembly.select_ambiguous_module("pyitp", api, ["data-model", "partition-writer"]) == expected


def test_sai_itp_current_entry_and_writer_ids_resolve_to_real_modules() -> None:
    """Websintesi integration and indexed-writing are not legacy placeholder modules."""
    candidates = ["entry", "indexed-writer"]

    assert assembly.binding_module("sai_itp", "websintesi-entry") == "entry"
    assert assembly.select_ambiguous_module("sai_itp", {"api_id": "layout-fill"}, candidates) == "entry"
    assert assembly.select_ambiguous_module("sai_itp", {"api_id": "trace-write"}, candidates) == "indexed-writer"


def test_manifest_schema_accepts_cell_relative_mapping_inputs_only() -> None:
    """Inputs use the engine's real cell-relative paths without open traversal."""
    schema = json.loads((assembly.CELL_ROOT / "05-contracts/assembly-manifest.schema.json").read_text())
    payload = {
        "contract_version": "2", "version": "v2", "digest_policy": assembly.CONTENT_IDENTITY_POLICY,
        "topological_order": ["library-inventory"],
        "entries": [{"artifact": "library-maps", "path": "bibliotecas/lib.map.json",
                     "position_key": "v2:lib:map",
                     "inputs": [{"path": "../mapeamento/v2/inventario/bibliotecas.json", "sha256": "a" * 64}],
                     "output_sha256": "b" * 64, "status": "current"}],
    }
    validator = check_inventory.load_cell_validator()

    assert validator.validate_data_text(json.dumps(payload), schema, "manifest") == []
    payload["entries"][0]["inputs"][0]["path"] = "../../outside.json"
    assert validator.validate_data_text(json.dumps(payload), schema, "manifest") != []


def test_inventory_report_accepts_current_wave_two_narrative(tmp_path: Path) -> None:
    """The real report is advanced without requiring an obsolete fixed prose template."""
    paragraph = ("Há 10 targets elegíveis e três projetos classificados como `not-library`. "
                 "Todos os targets elegíveis começam com `coverage_status=pending`; mapa salvo "
                 "não altera essa medida sem o pacote local validado. Não há exclusão de target "
                 "elegível pelo owner. A decisão `production-exclusions` permanece aberta e não "
                 "há exclusão pendente de autorização.")
    path = tmp_path / "inventario" / "README.md"
    path.parent.mkdir(parents=True)
    path.write_text(f"# Inventário\n\n{paragraph}\n", encoding="utf-8")

    assert assembly.update_inventory_report(tmp_path) is True
    updated = path.read_text(encoding="utf-8")
    assert "coverage_status=mapped" in updated
    assert "production-exclusions` permanece aberta" in updated
    assert "começam com `coverage_status=pending`" not in updated


def test_declaration_parser_ignores_markdown_separator_with_blank_lines() -> None:
    """Blank lines around a table separator cannot create a fake evidence id."""
    columns = list(assembly.check_mapper.GUIDE_DECLARATION_FIELDS)
    values = ["evidence:lib:run", "lib", "lib", ROOT_COMMIT, "api.h:1", "run",
              "code-header", ROOT_COMMIT, "head", "a" * 64,
              assembly.CONTENT_IDENTITY_POLICY, "declared-static-mapping", "guide,map"]
    text = ("| " + " | ".join(columns) + " |\n\n"
            + "| " + " | ".join(["---"] * len(columns)) + " |\n\n"
            + "| " + " | ".join(f"`{value}`" for value in values) + " |\n")

    records, errors = assembly.check_mapper.guide_declarations(text)

    assert errors == []
    assert [record["evidence_id"] for record in records] == ["evidence:lib:run"]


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
    assert result["contract_version"] == "2"
    assert result["provenance"] == {"head": 2, "working_delta": 0, "total": 2}
    assert len(result["targets"]) == 2


def test_catalog_preserves_forward_declaration_and_definition_as_distinct_types(tmp_path: Path) -> None:
    """The two XTP_Word source declarations never collapse by symbol name."""
    forward = api_entry("type-word-forward", "XTP_Word", "typedef struct XTP_Word XTP_Word;",
                        library_id="xtplib_c")
    definition = api_entry("type-word-definition", "XTP_Word", "struct XTP_Word { int value; };",
                           library_id="xtplib_c")
    payload = map_entry("xtplib_c")
    payload["public_apis"] = [forward, definition]
    payload["provenance"] = {"head": 2, "working_delta": 0, "total": 2}
    write_mapping(tmp_path, {"xtplib_c": payload})

    result = assembly.build_api_catalog(tmp_path, {"xtplib_c": payload})

    assert [row["api_key"] for row in result["apis"]] == [
        "xtplib_c:type-word-forward", "xtplib_c:type-word-definition",
    ]
    assert result["apis"][0]["signature"] != result["apis"][1]["signature"]


def test_catalog_projects_head_and_allowlisted_working_independently(tmp_path: Path) -> None:
    """Assembly computes both metrics from evidence modes rather than API naming."""
    working_id = "evidence:tupi:working-itpheader-minmax"
    head_api = api_entry("function-head", library_id="tupi")
    working_api = api_entry("function-working", symbol="header_minmax",
                            signature="def header_minmax(self):", library_id="tupi")
    working_api["evidence_refs"] = [working_id]
    payload = map_entry("tupi")
    payload["public_apis"] = [head_api, working_api]
    payload["provenance"] = {"head": 1, "working_delta": 1, "total": 2}
    write_mapping(tmp_path, {"tupi": payload}, working_refs={working_id})

    result = assembly.build_api_catalog(tmp_path, {"tupi": payload})

    assert result["provenance"] == {"head": 1, "working_delta": 1, "total": 2}
    assert result["targets"] == [
        {"library_id": "tupi", "provenance": {"head": 1, "working_delta": 1, "total": 2}},
    ]
    summary = assembly.catalog_summary(result, {"objects": []})
    assert "1 + 1 = 2" in summary[-1]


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
    """Create two project nodes connected in the consumer-to-provider direction."""
    return {
        "contract_version": "2",
        "version": "v2",
        "analysis_scope": {
            "roots": ["consumer"], "artifacts": ["dependency-graph.json"],
            "import_classes": ["import"], "dynamic_complete": False, "consumer_census": "not-run",
        },
        "nodes": [
            {"node_id": "consumer", "identity": {
                "kind": "project", "project_id": "consumer", "library_id": "consumer",
                "root_commit": "a" * 40,
            }, "fan_in": 0, "fan_out": 1, "evidence_refs": []},
            {"node_id": "provider", "identity": {
                "kind": "project", "project_id": "provider", "library_id": "provider",
                "root_commit": "b" * 40,
            }, "fan_in": 1, "fan_out": 0, "evidence_refs": []},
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


def test_external_display_label_uses_package_id_not_a_git_commit() -> None:
    """Projection labels model an external package without inventing provenance."""
    node = {
        "node_id": "external:numpy",
        "identity": {
            "kind": "external_package", "package_id": "numpy",
            "package_version": "unknown", "version_evidence": "unknown",
        },
    }

    assert assembly.graph_display_label(node) == "external:numpy (numpy)"
    assert "root_commit" not in assembly.mermaid_lines({**graph_fixture(), "nodes": [node]}, False)[1]


def test_generated_diagrams_have_exact_graph_ids_and_fresh_images(tmp_path: Path) -> None:
    """Both source and SVG metadata match every graph identity."""
    graph = graph_fixture()
    write_graph(tmp_path, graph)

    changed = assembly.build_diagrams(tmp_path, graph)

    assert len(changed) == 4
    assert check_diagrams.measure(tmp_path, graph) == []
    result = check_diagrams.domain_result(tmp_path, graph, [])
    assert result["format_version"] == "2"
    assert "divergent_ids=0 id" in result["magnitude"]
    assert "graph_edges=1 edge; graph_nodes=2 node" in result["magnitude"]
    assert any(item["path"].endswith("05-contracts/domain-assertions.json")
               for item in result["inputs"])
    nodes, edges = check_diagrams.parse_mermaid(tmp_path / "diagramas" / "dependencias.mmd")
    assert nodes == ["consumer", "provider"]
    assert edges[0]["edge_id"] == "consumer->provider:include:1"


def test_diagram_checker_rejects_node_removed_from_mermaid(tmp_path: Path) -> None:
    """A visually plausible but graph-divergent source is a measured failure."""
    graph = graph_fixture()
    write_graph(tmp_path, graph)
    assembly.build_diagrams(tmp_path, graph)
    path = tmp_path / "diagramas" / "dependencias.mmd"
    text = path.read_text(encoding="utf-8").replace('  provider["provider (provider)"]\n', "")
    path.write_text(text, encoding="utf-8")

    errors = check_diagrams.measure(tmp_path, graph)

    assert any("nodes diverge" in error for error in errors)
    result = check_diagrams.domain_result(tmp_path, graph, errors)
    assert result["result"] == "fail"
    assert result["magnitude"].startswith("divergent_edges=0 edge; divergent_ids=1 id")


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


def test_manifest_declares_canonical_identity_policy(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch,
) -> None:
    """The v2 manifest and its closed schema name the digest policy explicitly."""
    monkeypatch.setattr(assembly, "artifact_definitions", lambda: {})
    monkeypatch.setattr(assembly, "manifest_entries", lambda _root, _definitions: [])

    assert assembly.build_manifest(tmp_path)

    payload = json.loads((tmp_path / "assembly-manifest.json").read_text(encoding="utf-8"))
    schema = json.loads(
        (assembly.CELL_ROOT / "05-contracts/assembly-manifest.schema.json").read_text(encoding="utf-8")
    )
    assert payload["contract_version"] == "2"
    assert payload["digest_policy"] == "cooperatio-sha256-utf8-sig-lf-or-raw-v1"
    assert schema["contract_version"] == "2"
    assert "digest_policy" in schema["required"]
    assert schema["properties"]["digest_policy"]["enum"] == [payload["digest_policy"]]
