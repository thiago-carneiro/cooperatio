#!/usr/bin/env python3
"""Assemble the versioned mapping projections without crossing owner boundaries."""

from __future__ import annotations

import argparse
from collections import Counter
from copy import deepcopy
import fcntl
import html
import json
import os
from pathlib import Path
import re
import subprocess
import sys

CELL_ROOT = Path(__file__).resolve().parents[1]
VALIDATOR_ROOT = CELL_ROOT / "08-validator"
if str(VALIDATOR_ROOT) not in sys.path:
    sys.path.insert(0, str(VALIDATOR_ROOT))

import api_provenance
import check_diagrams
import check_mapper
from check_mapper import REQUIRED_GUIDE_SECTIONS
from check_mapping import WORKING_EVIDENCE_IDS
from content_identity import CONTENT_IDENTITY_POLICY, content_digest

DEFAULT_MAPPING_ROOT = (CELL_ROOT / "../mapeamento/v2").resolve()
CANON_PATH = CELL_ROOT / "02-canon.json"
MANDATORY_GUIDE_SECTIONS = REQUIRED_GUIDE_SECTIONS
PRODUCTION_ORDER = (
    "owner-decisions",
    "library-inventory",
    "inventory-report",
    "library-maps",
    "library-map-guides",
    "mapper-evidence-catalogs",
    "mapper-completions",
    "public-api-catalog",
    "state-ownership-analysis",
    "dependency-evidence-handoffs",
    "dependency-graph",
    "architecture-diagrams",
    "consolidated-map",
    "evidence-report",
    "evidence-guide",
    "evidence-results",
    "assembly-manifest",
    "independent-review",
    "open-notes",
    "notes-status",
    "review-result",
    "acceptance-record",
)
CHECK_BY_GATE = {
    "d-citation-resolution": "citation-resolution.json",
    "d-coverage": "coverage.json",
    "d-dependency-evidence": "dependency-evidence.json",
    "d-schema-validation": "schema-validation.json",
    "d-diagram-consistency": "diagram-consistency.json",
    "d-review-findings": "review-findings.json",
}
GLOBAL_PROJECTION_OWNERS = {
    "public-api-catalog": "integrator",
    "state-ownership-analysis": "integrator",
    "dependency-graph": "integrator",
    "architecture-diagrams": "integrator",
    "consolidated-map": "integrator",
    "assembly-manifest": "integrator",
}
MAPPER_ARTIFACTS = {
    "library-maps", "library-map-guides", "mapper-evidence-catalogs", "mapper-completions",
}
DEPENDENCY_ANALYSIS_ARTIFACTS = {"dependency-analysis", "dependency-evidence-handoffs"}
MAPPING_OUTPUT_PREFIX = "../mapeamento/{version}/"
FINAL_SUMMARY_DEFINITION = {
    "name": "final-summary", "owner": "integrator",
    "paths": [MAPPING_OUTPUT_PREFIX + "checks/final-summary.json"],
    "proposed": True, "gates": [],
}


class AssemblyError(ValueError):
    """The input set cannot be assembled without inventing a relationship."""


class OwnershipError(AssemblyError):
    """A producer attempted an undeclared or competing artifact write."""


def normalized_text(data: bytes) -> str:
    """Apply LF normalization and the evidence verifier's legacy source fallback."""
    try:
        text = data.decode("utf-8-sig")
    except UnicodeDecodeError:
        text = data.decode("latin-1")
    return text.replace("\r\n", "\n").replace("\r", "\n")


def file_sha256(path: Path) -> str:
    """Return the canonical content identity of one measured file."""
    return content_digest(path)


def json_text(payload: object) -> str:
    """Serialize output deterministically with a final newline."""
    return json.dumps(payload, ensure_ascii=False, indent=2) + "\n"


def compact_json(payload: object) -> str:
    """Serialize fingerprints and ledgers without insignificant whitespace."""
    return json.dumps(payload, ensure_ascii=False, sort_keys=True, separators=(",", ":"))


def mapping_pattern(declared: str) -> str | None:
    """Return the mapping-relative part of one declared output pattern."""
    if not declared.startswith(MAPPING_OUTPUT_PREFIX):
        return None
    return declared.removeprefix(MAPPING_OUTPUT_PREFIX)


def path_matches_declaration(path: Path, declared: str, mapping_root: Path) -> bool:
    """Match exact paths and contracted globs after resolving traversal segments."""
    pattern = mapping_pattern(declared)
    if pattern is None:
        return path.resolve() == (CELL_ROOT / declared).resolve()
    try:
        relative = path.resolve().relative_to(mapping_root.resolve()).as_posix()
    except ValueError:
        return False
    return Path(relative).match(pattern)


def validate_write_contract(path: Path, owner: str, artifact: str, mapping_root: Path) -> None:
    """Reject competing owners and paths before opening an artifact for writing."""
    definitions = contracted_artifacts()
    if artifact not in definitions:
        raise OwnershipError(f"unknown artifact owner/write contract: {artifact}")
    expected_owner = definitions[artifact]["owner"]
    if owner != expected_owner:
        raise OwnershipError(f"{artifact} owner is {expected_owner}, not {owner}")
    declarations = definitions[artifact]["paths"]
    if not any(path_matches_declaration(path, item, mapping_root) for item in declarations):
        raise OwnershipError(f"path is outside the {artifact} contract: {path}")


def write_if_changed(
    path: Path, content: str, *, owner: str, artifact: str, mapping_root: Path,
) -> bool:
    """Serialize authorized compare-and-write operations with an exclusive lock."""
    validate_write_contract(path, owner, artifact, mapping_root)
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("a+b") as stream:
        fcntl.flock(stream.fileno(), fcntl.LOCK_EX)
        stream.seek(0)
        current = stream.read()
        if normalized_text(current) == content:
            return False
        stream.seek(0)
        stream.truncate()
        stream.write(content.encode("utf-8"))
        stream.flush()
        os.fsync(stream.fileno())
    return True


def load_json(path: Path) -> dict:
    """Fail loudly when a required structured input is malformed."""
    try:
        payload = json.loads(normalized_text(path.read_bytes()))
    except (OSError, UnicodeError, json.JSONDecodeError) as exc:
        raise AssemblyError(f"cannot read JSON input {path}: {exc}") from exc
    if not isinstance(payload, dict):
        raise AssemblyError(f"JSON input is not an object: {path}")
    return payload


def load_maps(mapping_root: Path) -> dict[str, dict]:
    """Load all ten real maps and reject duplicate library identities."""
    maps: dict[str, dict] = {}
    for path in sorted((mapping_root / "bibliotecas").glob("*.map.json")):
        payload = load_json(path)
        library_id = payload["library_id"]
        if library_id in maps:
            raise AssemblyError(f"duplicate library map: {library_id}")
        maps[library_id] = payload
    if len(maps) != 10:
        raise AssemblyError(f"expected 10 library maps, found {len(maps)}")
    return maps


def validate_inventory_and_guides(mapping_root: Path, maps: dict[str, dict]) -> dict:
    """Require complete maps, guides and matching inventory identities."""
    inventory = load_json(mapping_root / "inventario" / "bibliotecas.json")
    eligible = {p["library_id"] for p in inventory["projects"] if p["eligibility"] == "eligible"}
    if eligible != set(maps):
        raise AssemblyError(f"inventory/map mismatch: {sorted(eligible ^ set(maps))}")
    for library_id, payload in maps.items():
        project = next(p for p in inventory["projects"] if p["library_id"] == library_id)
        if project["root_commit"] != payload["root_commit"]:
            raise AssemblyError(f"root_commit mismatch for {library_id}")
        guide = mapping_root / "bibliotecas" / f"{library_id}.md"
        validate_guide(guide)
    return inventory


def validate_guide(path: Path) -> None:
    """Check the nine contracted guide sections without editing the guide."""
    text = normalized_text(path.read_bytes()) if path.is_file() else ""
    missing = [name for name in MANDATORY_GUIDE_SECTIONS if f"## {name}\n" not in text]
    if missing:
        raise AssemblyError(f"guide {path.name} misses sections: {missing}")


def guide_evidence_index(mapping_root: Path, maps: dict[str, dict]) -> dict[str, str]:
    """Read evidence citations directly from each map's immutable guide."""
    index: dict[str, str] = {}
    for library_id in maps:
        guide = mapping_root / "bibliotecas" / f"{library_id}.md"
        for line in normalized_text(guide.read_bytes()).splitlines():
            match = re.search(r"`(evidence:[a-z0-9][a-z0-9_.:-]*)`.*`(?!`)([^`|]+:[1-9][0-9]*)`", line)
            if match:
                index[match.group(1)] = match.group(2).rsplit(":", 1)[0]
    return index


def report_evidence_index(mapping_root: Path) -> dict[str, str]:
    """Use existing evidence rows as an additional projection index."""
    path = mapping_root / "evidencias" / "evidence-report.json"
    if not path.is_file():
        return {}
    payload = load_json(path)
    return {row["evidence_id"]: row["citation"].rsplit(":", 1)[0] for row in payload["evidence"]}


def existing_catalog(path: Path, collection: str) -> list[dict]:
    """Preserve existing projection rows, especially the external snapshots."""
    if not path.is_file():
        return []
    payload = load_json(path)
    return deepcopy(payload[collection])


def api_key(api: dict) -> tuple[str, str, str, str]:
    """Build the stable map-local comparison identity in either schema."""
    binding = api["binding"] if "binding" in api else api["bindings"][0]
    return api["symbol"], api["kind"], api["signature"], binding


def existing_api_index(entries: list[dict]) -> dict[str, dict]:
    """Index rows by their full project-qualified API key."""
    result = {}
    for entry in entries:
        identity = entry["api_key"]
        if identity in result:
            raise AssemblyError(f"duplicate existing API projection: {identity}")
        result[identity] = entry
    return result


def api_projection_matches(api: dict, entry: dict) -> bool:
    """Reuse a row only when every map-origin field remains identical."""
    return api_key(api) == api_key(entry) and api["evidence_refs"] == entry["evidence_refs"]


def api_source_files(api: dict, evidence: dict[str, str]) -> set[str]:
    """Resolve source paths from the evidence already declared by the map."""
    return {evidence[ref] for ref in api["evidence_refs"] if ref in evidence}


def candidate_modules(api: dict, payload: dict, evidence: dict[str, str]) -> list[str]:
    """Find declaration modules, preferring public units for a public API."""
    files = api_source_files(api, evidence)
    matches = [m for m in payload["modules"] if files & set(m["source_files"])]
    public = [m["module_id"] for m in matches if m["visibility"] == "public"]
    return public or [m["module_id"] for m in matches]


def binding_module(library_id: str, api_id: str) -> str | None:
    """Resolve binding entry points and generated language interfaces."""
    explicit = {
        ("ent_geovation_sai_geovation", "ent-geovation-entry"): "ent-lifecycle",
        ("ent_geovation_sai_geovation", "sai-geovation-entry"): "sai-lifecycle",
        ("ent_itp", "binding-websintesi-entry"): "input-orchestration",
        ("sai_itp", "binding-websintesi-entry"): "websintesi-flow",
        ("sai_itp", "websintesi-entry"): "entry",
        ("sai_itp", "binding-promax-entry"): "promax-flow",
        ("tupi", "fortran-swig-modules"): "fortran-binding",
    }
    if (library_id, api_id) in explicit:
        return explicit[(library_id, api_id)]
    if library_id == "itp" and api_id.startswith("binding-"):
        return "fortran-binding"
    if library_id == "tupi" and api_id.startswith(("fortran-", "python-")):
        return "python-binding" if api_id.startswith("python-") else "fortran-binding"
    return None


def pyitp_module(api_id: str) -> str:
    """Assign current production APIs to their declared model or writer module."""
    if "partition-writer" in api_id:
        return "partition-writer"
    if api_id.startswith(("function-", "type-itp-error")):
        return "bindings"
    return "data-model"


def select_ambiguous_module(library_id: str, api: dict, candidates: list[str]) -> str | None:
    """Resolve only ambiguities made explicit by the corresponding guides."""
    if library_id == "pyitp":
        return pyitp_module(api["api_id"])
    if library_id == "sai_itp":
        return "entry" if api["api_id"] in {"layout-fill", "websintesi-entry"} else "indexed-writer"
    if library_id == "uitp_indexer" and set(candidates) == {"feed-indexer", "feed-openmp"}:
        return "feed-openmp" if "openmp" in api["api_id"] else "feed-indexer"
    return None


def resolve_api_module(library_id: str, api: dict, payload: dict, evidence: dict[str, str]) -> str:
    """Return one known module or stop instead of fabricating provenance."""
    candidates = candidate_modules(api, payload, evidence)
    module = candidates[0] if len(candidates) == 1 else binding_module(library_id, api["api_id"])
    if module is None and len(candidates) != 1:
        module = select_ambiguous_module(library_id, api, candidates)
    known = {item["module_id"] for item in payload["modules"]}
    if module not in known:
        raise AssemblyError(f"cannot resolve module for {library_id}:{api['api_id']} ({candidates})")
    return module


def export_surface(library_id: str, api: dict) -> str:
    """Classify installed headers, explicit bindings and generated SWIG output."""
    if api["kind"] != "binding" and api["binding"] in {"C", "C++"}:
        return "installed-header"
    if library_id in {"itp", "tupi"} and api["binding"] == "Fortran":
        return "generated-binding"
    return "binding-interface"


def project_api(library_id: str, api: dict, payload: dict, evidence: dict[str, str]) -> dict:
    """Project one map-local API while preserving all source evidence refs."""
    return {
        "api_key": f"{library_id}:{api['api_id']}",
        "library_id": library_id,
        "module_id": resolve_api_module(library_id, api, payload, evidence),
        "symbol": api["symbol"],
        "kind": api["kind"],
        "signature": api["signature"],
        "export_surface": export_surface(library_id, api),
        "bindings": [api["binding"]],
        "evidence_refs": deepcopy(api["evidence_refs"]),
    }


def matching_existing_api(library_id: str, api: dict, entries: list[dict]) -> dict | None:
    """Recover legacy namespace keys only for one unambiguous project-local match."""
    matches = [entry for entry in entries if entry["library_id"] == library_id
               and api_projection_matches(api, entry)]
    if len(matches) > 1:
        raise AssemblyError(f"ambiguous existing API rows for {library_id}:{api['api_id']}")
    return matches[0] if matches else None


def provenance_evidence_index(mapping_root: Path, maps: dict[str, dict]) -> dict[str, dict]:
    """Load the same measured declaration records used by the mapping checker."""
    index: dict[str, dict] = {}
    for library_id in sorted(maps):
        path = mapping_root / "bibliotecas" / f"{library_id}.md"
        records, errors = check_mapper.guide_declarations(normalized_text(path.read_bytes()))
        if errors:
            raise AssemblyError(f"cannot measure API provenance for {library_id}: {errors}")
        for record in records:
            evidence_id = record["evidence_id"]
            if evidence_id in index:
                raise AssemblyError(f"duplicate provenance evidence id: {evidence_id}")
            index[evidence_id] = record
    return index


def api_provenance_projection(
    entries: list[dict], evidence: dict[str, dict],
) -> tuple[dict, list[dict]]:
    """Recompute global and per-target fields from one shared evidence index."""
    targets, global_summary = api_provenance.project_api_provenance(
        entries, evidence, set(WORKING_EVIDENCE_IDS),
    )
    if global_summary.errors:
        raise AssemblyError(f"invalid API provenance: {global_summary.errors}")
    target_rows = [{"library_id": library_id, "provenance": summary.as_json()}
                   for library_id, summary in sorted(targets.items())]
    return global_summary.as_json(), target_rows


def build_api_catalog(mapping_root: Path, maps: dict[str, dict]) -> dict:
    """Consolidate every map API without unifying external/internal snapshots."""
    path = mapping_root / "apis" / "public-apis.json"
    existing_rows = existing_catalog(path, "apis")
    existing = existing_api_index(existing_rows)
    evidence = report_evidence_index(mapping_root) | guide_evidence_index(mapping_root, maps)
    entries = []
    for library_id, payload in sorted(maps.items()):
        for api in payload["public_apis"]:
            identity = f"{library_id}:{api['api_id']}"
            current = existing.get(identity) or matching_existing_api(library_id, api, existing_rows)
            projected = current if current else project_api(library_id, api, payload, evidence)
            entries.append(projected)
    keys = [entry["api_key"] for entry in entries]
    if len(keys) != len(set(keys)):
        raise AssemblyError("duplicate api_key in consolidated catalog")
    provenance, targets = api_provenance_projection(
        entries, provenance_evidence_index(mapping_root, maps),
    )
    return {"contract_version": "2", "version": "v2", "provenance": provenance,
            "targets": targets, "apis": entries}


def object_slug(value: str) -> str:
    """Normalize a state object name into its catalog key component."""
    slug = re.sub(r"[^a-z0-9_.:-]+", "-", value.lower()).strip("-")
    if not slug:
        raise AssemblyError(f"empty object key component: {value}")
    return slug


def opaque_state(api_types: dict[str, str], object_name: str, lifetime: str) -> bool:
    """Mark opaque only when the public declaration or map says so."""
    signature = api_types.get(object_name, "")
    forward = signature.startswith("typedef struct ") and "{" not in signature
    return forward or bool(re.search(r"\bopac", lifetime, re.IGNORECASE))


def project_state(library_id: str, state: dict, payload: dict) -> dict:
    """Project one state with conservative concurrency and borrowing claims."""
    api_types = {a["symbol"]: a["signature"] for a in payload["public_apis"] if a["kind"] == "type"}
    return {
        "object_key": f"{library_id}:{object_slug(state['object_name'])}",
        "library_id": library_id,
        "object_name": state["object_name"],
        "opaque": opaque_state(api_types, state["object_name"], state["lifetime"]),
        "mutable_fields": deepcopy(state["mutable_fields"]),
        "owner": state["owner"],
        "create_operation": state["create_operation"],
        "destroy_operation": state["destroy_operation"],
        "borrowed_references": [],
        "thread_safety": "not-established",
        "evidence_refs": deepcopy(state["evidence_refs"]),
    }


def state_projection_matches(state: dict, entry: dict) -> bool:
    """Reuse state rows only while their complete map-origin contract is unchanged."""
    fields = ("mutable_fields", "owner", "create_operation", "destroy_operation", "evidence_refs")
    return all(state[name] == entry[name] for name in fields)


def build_state_catalog(mapping_root: Path, maps: dict[str, dict]) -> dict:
    """Consolidate all states, retaining previous snapshot-specific ownership."""
    path = mapping_root / "estado" / "state-ownership.json"
    existing = {(x["library_id"], x["object_name"]): x for x in existing_catalog(path, "objects")}
    objects = []
    for library_id, payload in sorted(maps.items()):
        for state in payload["states"]:
            identity = (library_id, state["object_name"])
            current = existing.get(identity)
            projected = current if current and state_projection_matches(state, current) else project_state(
                library_id, state, payload)
            objects.append(projected)
    keys = [entry["object_key"] for entry in objects]
    if len(keys) != len(set(keys)):
        raise AssemblyError("duplicate object_key in consolidated state catalog")
    return {"contract_version": "1", "version": "v2", "objects": objects}


def write_projections(mapping_root: Path, maps: dict[str, dict]) -> list[str]:
    """Write only stale API and ownership projections."""
    outputs = (
        ("public-api-catalog", mapping_root / "apis" / "public-apis.json",
         build_api_catalog(mapping_root, maps)),
        ("state-ownership-analysis", mapping_root / "estado" / "state-ownership.json",
         build_state_catalog(mapping_root, maps)),
    )
    return [str(path) for artifact, path, payload in outputs
            if write_if_changed(path, json_text(payload), owner="integrator",
                                artifact=artifact, mapping_root=mapping_root)]


def write_global_graph(mapping_root: Path, graph: dict) -> bool:
    """Publish the analyst-derived graph solely through the integrator boundary."""
    path = mapping_root / "dependencias" / "dependency-graph.json"
    return write_if_changed(path, json_text(graph), owner="integrator",
                            artifact="dependency-graph", mapping_root=mapping_root)


def write_diagram_measurement(mapping_root: Path, graph: dict) -> list[str]:
    """Emit pass or fail without converting a stable measurement into a repair."""
    errors = check_diagrams.measure(mapping_root, graph)
    result = check_diagrams.domain_result(mapping_root, graph, errors)
    path = mapping_root / "checks" / "diagram-consistency.json"
    changed = write_if_changed(path, json_text(result), owner="evidence-verifier",
                               artifact="evidence-results", mapping_root=mapping_root)
    return [str(path)] if changed else []


def mermaid_label(node_id: str) -> str:
    """Quote a node label without changing its identifier."""
    return node_id.replace("\\", "\\\\").replace('"', '\\"')


def graph_display_label(node: dict) -> str:
    """Label nodes by id and declared identity without displaying a fake commit."""
    identity = node["identity"]
    if identity["kind"] == "project":
        return f"{node['node_id']} ({identity['library_id']})"
    if identity["kind"] == "external_package":
        return f"{node['node_id']} ({identity['package_id']})"
    raise AssemblyError(f"unknown graph node identity: {identity['kind']}")


def mermaid_lines(graph: dict, layered: bool) -> list[str]:
    """Emit graph IDs and directed edge IDs in deterministic order."""
    lines = ["flowchart LR"]
    nodes = sorted(graph["nodes"], key=lambda node: node["node_id"])
    if layered:
        lines.extend(layered_mermaid_nodes(graph))
    else:
        lines.extend(f'  {node["node_id"]}["{mermaid_label(graph_display_label(node))}"]'
                     for node in nodes)
    for edge in sorted(graph["edges"], key=lambda item: item["edge_id"]):
        lines.append(f"  {edge['consumer']} -->|{edge['edge_id']}| {edge['provider']}")
    return lines


def layered_mermaid_nodes(graph: dict) -> list[str]:
    """Group real graph nodes by the graph's declared layer lists."""
    known = graph_nodes_by_id(graph)
    lines: list[str] = []
    assigned: set[str] = set()
    for index, layer in enumerate(graph["layers"], start=1):
        lines.append(f'  subgraph layer_{index}["layer {index}"]')
        for node in sorted(layer):
            if node not in known or node in assigned:
                raise AssemblyError(f"invalid or duplicate layer node: {node}")
            lines.append(f'    {node}["{mermaid_label(graph_display_label(known[node]))}"]')
            assigned.add(node)
        lines.append("  end")
    if assigned != set(known):
        raise AssemblyError(f"nodes absent from graph layers: {sorted(set(known) - assigned)}")
    return lines


def dot_lines(graph: dict, layered: bool) -> list[str]:
    """Render the same graph with deterministic Graphviz layout, not coordinates."""
    lines = ["digraph mapping {", "  rankdir=LR;", '  node [shape=box,fontsize=10];',
             '  edge [fontsize=8];']
    nodes = graph_nodes_by_id(graph)
    layers = graph["layers"] if layered else [sorted(nodes)]
    for index, layer in enumerate(layers, start=1):
        lines.append(f"  subgraph cluster_{index} {{")
        if layered:
            lines.append(f'    label="layer {index}";')
        for node in sorted(layer):
            lines.append(f'    "{node}" [label="{mermaid_label(graph_display_label(nodes[node]))}"];')
        lines.append("  }")
    for edge in sorted(graph["edges"], key=lambda item: item["edge_id"]):
        lines.append(f'  "{edge["consumer"]}" -> "{edge["provider"]}" [tooltip="{edge["edge_id"]}"];')
    lines.append("}")
    return lines


def render_svg(dot_source: str, output: Path) -> None:
    """Call the local Graphviz executable with an explicit argument vector."""
    output.parent.mkdir(parents=True, exist_ok=True)
    result = subprocess.run(["dot", "-Tsvg", "-o", str(output)], input=dot_source.encode(),
                            check=False, capture_output=True)
    if result.returncode:
        raise AssemblyError(f"Graphviz failed for {output.name}: {result.stderr.decode(errors='replace')}")


def inject_svg_metadata(mapping_root: Path, path: Path, graph: dict, source_sha: str) -> None:
    """Embed exact graph identities and source hashes in generated SVG."""
    graph_sha = file_sha256(mapping_root / "dependencias" / "dependency-graph.json")
    metadata = {
        "graph_sha256": graph_sha,
        "source_sha256": source_sha,
        "nodes": sorted(n["node_id"] for n in graph["nodes"]),
        "edges": [{"edge_id": e["edge_id"], "consumer": e["consumer"], "provider": e["provider"]}
                  for e in sorted(graph["edges"], key=lambda item: item["edge_id"])],
    }
    text = normalized_text(path.read_bytes())
    block = f'<metadata id="assembly-consistency">{compact_json(metadata)}</metadata>\n'
    if "</svg>" not in text:
        raise AssemblyError(f"invalid SVG output: {path}")
    with path.open("w", encoding="utf-8", newline="\n") as stream:
        stream.write(text.replace("</svg>", block + "</svg>"))


def build_one_diagram(mapping_root: Path, graph: dict, name: str, layered: bool) -> list[str]:
    """Rebuild one Mermaid/SVG pair only when their shared inputs changed."""
    directory = mapping_root / "diagramas"
    mmd_path = directory / f"{name}.mmd"
    svg_path = directory / f"{name}.svg"
    source = "\n".join(mermaid_lines(graph, layered)) + "\n"
    source_changed = write_if_changed(
        mmd_path, source, owner="integrator",
        artifact="architecture-diagrams", mapping_root=mapping_root,
    )
    stale = source_changed or not svg_path.is_file()
    if not stale:
        stale = check_diagrams.svg_stale(svg_path, mmd_path, graph, mapping_root)
    changed = [str(mmd_path)] if source_changed else []
    if stale:
        render_svg("\n".join(dot_lines(graph, layered)) + "\n", svg_path)
        inject_svg_metadata(mapping_root, svg_path, graph, file_sha256(mmd_path))
        changed.append(str(svg_path))
    return changed


def build_diagrams(mapping_root: Path, graph: dict) -> list[str]:
    """Generate both contracted diagram pairs from one structured input."""
    changed = []
    for name, layered in (("camadas", True), ("dependencias", False)):
        changed.extend(build_one_diagram(mapping_root, graph, name, layered))
    return changed


def graph_nodes_by_id(graph: dict) -> dict[str, dict]:
    """Index graph nodes without relying on their input order."""
    return {node["node_id"]: node for node in graph["nodes"]}


def inventory_counts(inventory: dict, maps: dict[str, dict]) -> str:
    """Summarize measured structural coverage, not domain-gate verdicts."""
    projects = inventory["projects"]
    checkouts = sum(len(p["checkouts"]) for p in projects)
    worktrees = sum(sum(c["worktree"] for c in p["checkouts"]) for p in projects)
    not_library = sum(p["eligibility"] == "not-library" for p in projects)
    return (f"{len(maps)} project identities elegíveis possuem mapa e guia; {not_library} exclusões "
            f"automáticas `not-library`; {checkouts} checkouts registrados, incluindo {worktrees} worktrees auxiliares.")


def topology_table(graph: dict) -> list[str]:
    """Describe each graph layer and its concrete consumer/provider nodes."""
    nodes = graph_nodes_by_id(graph)
    lines = ["| Layer | Node IDs (o grafo aponta consumer → provider) | Fan-in/fan-out |", "| --- | --- | --- |"]
    for index, layer in enumerate(graph["layers"], start=1):
        ids = ", ".join(f"`{node}`" for node in sorted(layer))
        degrees = ", ".join(f"{nodes[node]['fan_in']}/{nodes[node]['fan_out']}" for node in sorted(layer))
        lines.append(f"| {index} | {ids} | {degrees} |")
    return lines


def fan_table(graph: dict) -> list[str]:
    """Rank nodes by total degree and retain their graph evidence."""
    lines = ["| Node | fan-in | fan-out | Evidence |", "| --- | ---: | ---: | --- |"]
    ordered = sorted(graph["nodes"], key=lambda n: (-(n["fan_in"] + n["fan_out"]), n["node_id"]))
    for node in ordered:
        refs = ", ".join(f"`{ref}`" for ref in node["evidence_refs"])
        label = mermaid_label(graph_display_label(node))
        lines.append(f"| `{label}` | {node['fan_in']} | {node['fan_out']} | {refs} |")
    return lines


def markdown_text(value: str) -> str:
    """Preserve literal technical placeholders without emitting HTML tags."""
    return html.escape(value, quote=False)


def library_navigation(maps: dict[str, dict]) -> list[str]:
    """Link every exact project profile to its map, guide and local layers."""
    lines = ["| Project identity | Camadas locais e responsabilidades | APIs/states | Mapa e guia |", "| --- | --- | ---: | --- |"]
    for library_id, payload in sorted(maps.items()):
        layers = "; ".join(f"`{x['layer_id']}`: {markdown_text(x['responsibility'])}"
                           for x in payload["layers"])
        counts = f"{len(payload['public_apis'])}/{len(payload['states'])}"
        links = f"[JSON](../bibliotecas/{library_id}.map.json) · [guia](../bibliotecas/{library_id}.md)"
        lines.append(f"| `{library_id}` | {layers} | {counts} | {links} |")
    return lines


def catalog_summary(apis: dict, states: dict) -> list[str]:
    """Report HEAD and working counts separately, with totals explicitly derived."""
    state_counts = Counter(x["library_id"] for x in states["objects"])
    targets = {row["library_id"]: row["provenance"] for row in apis.get("targets", [])}
    lines = ["| Project identity | APIs (HEAD + working = total) | States |", "| --- | ---: | ---: |"]
    for library_id, metrics in sorted(targets.items()):
        counts = f"{metrics['head']} + {metrics['working_delta']} = {metrics['total']}"
        lines.append(f"| `{library_id}` | {counts} | {state_counts[library_id]} |")
    metrics = apis["provenance"]
    counts = f"{metrics['head']} + {metrics['working_delta']} = {metrics['total']}"
    lines.append(f"| **Total** | **{counts}** | **{len(states['objects'])}** |")
    return lines


def limitations_section(maps: dict[str, dict]) -> list[str]:
    """Retain each map's limitations and link the complete local evidence."""
    lines = []
    for library_id, payload in sorted(maps.items()):
        lines.append(f"### {library_id}")
        lines.append("")
        for limitation in payload["limitations"]:
            lines.append(f"- {markdown_text(limitation)}")
        lines.append(f"- Detalhes e evidências: [guia de {library_id}](../bibliotecas/{library_id}.md).")
        lines.append("")
    return lines


def consolidated_index(mapping_root: Path, inventory: dict, maps: dict[str, dict], graph: dict) -> str:
    """Build the stable v2 navigation and structural overview."""
    apis = load_json(mapping_root / "apis" / "public-apis.json")
    states = load_json(mapping_root / "estado" / "state-ownership.json")
    lines = [
        "# Mapa arquitetural consolidado v2", "",
        "Canon: [02-canon.json](../../../production-cell-mapeamento-v2/02-canon.json)", "",
        "Este índice liga os artefatos medidos; não substitui as evidências dos mapas nem declara aceite. "
        "A direção de toda dependency edge é **consumer → provider**.", "",
        "## Cobertura e inventário", "", inventory_counts(inventory, maps), "",
        "O [inventário estruturado](../inventario/bibliotecas.json) e seu [relatório](../inventario/README.md) "
        "deduplicam project identities. `itp-external` permanece separado de projetos internos homônimos: suas "
        "APIs e states usam o namespace `itp-external`, inclusive para `libitp`, `libtupi`, `libuitp_indexer` e `libxtplib_c`.", "",
        "## Navegação por biblioteca", "", *library_navigation(maps), "",
        "## Camadas do grafo", "", *topology_table(graph), "",
        "As camadas acima são as listas do [grafo estruturado](../dependencias/dependency-graph.json); "
        "as camadas locais de cada projeto estão na navegação por biblioteca. Não se fundem esses dois níveis.", "",
        "## Fan-in/fan-out e acoplamento", "", *fan_table(graph), "",
        f"A leitura de client↔provider e as {len(graph['edges'])} arestas evidenciadas estão em "
        "[acoplamento.md](acoplamento.md), junto aos claims dos mapas. O escopo declarado do grafo cobre "
        "imports estáticos identificados no código; `dynamic_complete=false` e `consumer_census=not-run` "
        "não permitem inferir completude dinâmica ou uma ausência global de consumidores.", "",
        "## Catálogos globais", "",
        "A consolidação reúne as [public APIs](../apis/public-apis.json) e o [state ownership](../estado/state-ownership.json) "
        "de todos os dez mapas, preservando os `evidence_refs`:", "", *catalog_summary(apis, states), "",
        "Em `xtplib_c`, `xtplib_c:type-xtp-word-forward-declaration` e `xtplib_c:type-xtp-word-definition` "
        "continuam entradas distintas do mesmo símbolo C `XTP_Word`, com assinaturas e evidências próprias.", "",
        "## Diagramas e resultados", "",
        "- [Camadas Mermaid](../diagramas/camadas.mmd) · [SVG](../diagramas/camadas.svg).",
        "- [Dependências Mermaid](../diagramas/dependencias.mmd) · [SVG](../diagramas/dependencias.svg).",
        "- [Diagram consistency](../checks/diagram-consistency.json) mede ids, arestas e hashes dos SVG.",
        "- [Manifest de montagem](../assembly-manifest.json) registra posição, inputs, hashes e estado dos artefatos.",
        "- Resultados de citação, schema e coverage são reemitidos pelo evidence-verifier; dependency-evidence "
        "permanece com o dependency-analyst. Um arquivo stale ou ausente não é tratado como gate verde.", "",
        "## Limitações por projeto", "", *limitations_section(maps),
    ]
    return "\n".join(lines) + "\n"


def coupling_sections(maps: dict[str, dict]) -> list[str]:
    """Reproduce every map coupling claim with its original evidence refs."""
    lines = []
    for library_id, payload in sorted(maps.items()):
        lines.extend([f"## {library_id}", ""])
        for item in sorted(payload["coupling"], key=lambda row: row["coupling_id"]):
            refs = ", ".join(f"`{ref}`" for ref in item["evidence_refs"])
            lines.append(f"- `{item['coupling_id']}` (`{item['topic']}`): "
                         f"{markdown_text(item['claim'])} Evidence: {refs}.")
        lines.append("")
    return lines


def dependency_edges(graph: dict) -> list[str]:
    """List every directed dependency with kind, scope and source evidence."""
    lines = ["| Edge ID | Consumer → provider | Kind/scope | Evidence |", "| --- | --- | --- | --- |"]
    for edge in sorted(graph["edges"], key=lambda item: item["edge_id"]):
        refs = ", ".join(f"`{ref}`" for ref in edge["evidence_refs"])
        relation = f"`{edge['consumer']}` → `{edge['provider']}`"
        lines.append(f"| `{edge['edge_id']}` | {relation} | `{edge['kind']}/{edge['scope']}` | {refs} |")
    return lines


def consolidated_coupling(maps: dict[str, dict], graph: dict) -> str:
    """Document concrete client/provider and library-local coupling contracts."""
    lines = [
        "# Acoplamento e client↔provider v2", "",
        "Canon: [02-canon.json](../../../production-cell-mapeamento-v2/02-canon.json)", "",
        "As dependências são transcritas do grafo sem criar arestas por nome de diretório. "
        "Scopes `internal` e `external` descrevem a relação declarada pelo analyst, não uma fusão de project identities.", "",
        "## Arestas consumer → provider", "", *dependency_edges(graph), "",
        "## Claims de acoplamento dos mapas", "", *coupling_sections(maps),
        "## Limites desta leitura", "",
        "Fan-in/fan-out não mede criticidade, desempenho ou legitimidade do acoplamento. Ciclos declarados no grafo "
        f"são dados estruturais; esta versão contém {len(graph['cycles'])} ciclos. As limitações específicas ficam "
        "nos guias ligados pelo [índice consolidado](index.md), e as gates pendentes não são convertidas em aceite.", "",
    ]
    return "\n".join(lines)


def build_consolidated(mapping_root: Path, inventory: dict, maps: dict[str, dict], graph: dict) -> list[str]:
    """Write the two contracted consolidated documents only when stale."""
    outputs = (
        (mapping_root / "consolidado" / "index.md", consolidated_index(mapping_root, inventory, maps, graph)),
        (mapping_root / "consolidado" / "acoplamento.md", consolidated_coupling(maps, graph)),
    )
    return [str(path) for path, text in outputs
            if write_if_changed(path, text, owner="integrator",
                                artifact="consolidated-map", mapping_root=mapping_root)]


def mark_inventory_mapped(mapping_root: Path, inventory: dict) -> bool:
    """Mark only eligible projects whose real maps and complete guides exist."""
    updated = deepcopy(inventory)
    for project in updated["projects"]:
        if project["eligibility"] == "eligible":
            project["coverage_status"] = "mapped"
    path = mapping_root / "inventario" / "bibliotecas.json"
    return write_if_changed(path, json_text(updated), owner="inventory-cartographer",
                            artifact="library-inventory", mapping_root=mapping_root)


def artifact_paths(cell_root: Path, artifact: dict) -> list[Path]:
    """Resolve declared production paths without interpreting external input."""
    version = "v2"
    paths: list[Path] = []
    for declared in artifact["paths"]:
        path = (cell_root / declared.replace("{version}", version)).resolve()
        if any(char in declared for char in "*?["):
            paths.extend(sorted(path.parent.glob(path.name)))
        else:
            paths.append(path)
    return paths


def position_key(artifact: str, path: Path, mapping_root: Path) -> str:
    """Compute the contracted stable position of every produced file."""
    if artifact in {"library-maps", "library-map-guides"}:
        return f"v2:{path.name.split('.')[0]}:{'map' if artifact == 'library-maps' else 'guide'}"
    suffixes = {
        "mapper-evidence-catalogs": "evidence-catalog",
        "mapper-completions": "completion",
        "dependency-evidence-handoffs": "dependency-evidence",
    }
    if artifact in suffixes:
        return f"v2:{path.name.split('.')[0]}:{suffixes[artifact]}"
    if artifact == "architecture-diagrams":
        return f"v2:{path.stem}:{path.suffix.removeprefix('.')}"
    if artifact == "consolidated-map":
        return f"v2:{path.stem}"
    if artifact in {"evidence-results", "review-result"}:
        return f"v2:checks:d-{path.stem}"
    fixed = {
        "owner-decisions": "v2:owner-decisions",
        "library-inventory": "v2:library-inventory",
        "inventory-report": "v2:inventory-report",
        "public-api-catalog": "v2:public-api-catalog",
        "state-ownership-analysis": "v2:state-ownership-analysis",
        "dependency-graph": "v2:dependency-graph",
        "evidence-report": "v2:evidence-report",
        "evidence-guide": "v2:evidence-guide",
        "assembly-manifest": "v2:assembly-manifest",
        "independent-review": "v2:independent-review",
        "open-notes": "v2:notes",
        "notes-status": "v2:notes",
        "acceptance-record": "v2:owner-acceptance",
    }
    if artifact not in fixed:
        raise AssemblyError(f"no position key rule for {artifact}")
    return fixed[artifact]


def relative_to_cell(path: Path) -> str:
    """Represent manifest and domain inputs relative to the production cell."""
    return Path(os.path.relpath(path.resolve(), CELL_ROOT)).as_posix()


def input_record(path: Path) -> dict[str, str]:
    """Hash one existing manifest input under the cell policy."""
    return {"path": relative_to_cell(path), "sha256": file_sha256(path)}


def manifest_output_path(path: Path, mapping_root: Path) -> str | None:
    """Return a v2-relative output path; owner ledgers stay outside this manifest."""
    try:
        return path.resolve().relative_to(mapping_root.resolve()).as_posix()
    except ValueError:
        return None


def validate_artifact_ownership(definitions: dict[str, dict]) -> None:
    """Make sole ownership a machine-checked contract, not role-card prose."""
    for name, owner in GLOBAL_PROJECTION_OWNERS.items():
        if definitions.get(name, {}).get("owner") != owner:
            raise OwnershipError(f"{name} must have exactly owner {owner}")
    mapper_outputs = {name for name, item in definitions.items()
                      if item["owner"] == "library-mapper"}
    if mapper_outputs != MAPPER_ARTIFACTS:
        raise OwnershipError(f"library-mapper outputs diverge: {sorted(mapper_outputs)}")
    analyst_outputs = {name for name, item in definitions.items()
                       if item["owner"] == "dependency-analyst"}
    if not analyst_outputs <= DEPENDENCY_ANALYSIS_ARTIFACTS:
        raise OwnershipError(f"dependency-analyst has a global output: {sorted(analyst_outputs)}")


def contracted_artifacts() -> dict[str, dict]:
    """Read and authorize every artifact before any pipeline write."""
    payload = json.loads(normalized_text((CELL_ROOT / "03-artifacts.json").read_bytes()))
    definitions = {item["name"]: item for item in payload}
    definitions["final-summary"] = deepcopy(FINAL_SUMMARY_DEFINITION)
    if len(definitions) != len(payload) + 1:
        raise OwnershipError("duplicate artifact name in ownership contract")
    validate_artifact_ownership(definitions)
    return definitions


def artifact_definitions() -> dict[str, dict]:
    """Read the authoritative production artifact graph once."""
    return {name: item for name, item in contracted_artifacts().items()
            if name in PRODUCTION_ORDER}


def direct_dependency_paths(name: str, definitions: dict[str, dict]) -> set[Path]:
    """Resolve direct artifact dependencies, schemas and canon for one entry."""
    paths = {CANON_PATH}
    definition = definitions[name]
    if definition["schema"]:
        paths.add((CELL_ROOT / definition["schema"]).resolve())
    for dependency in definition["depends_on"]:
        if dependency in definitions:
            paths.update(artifact_paths(CELL_ROOT, definitions[dependency]))
    return {path for path in paths if path.is_file()}


def domain_output_is_current(path: Path) -> bool:
    """Accept a result artifact only when it is passing and every input hash is fresh."""
    result = load_json(path)
    if result.get("result") != "pass":
        return False
    return all((CELL_ROOT / row["path"]).is_file()
               and file_sha256(CELL_ROOT / row["path"]) == row["sha256"] for row in result["inputs"])


def gate_status(name: str, mapping_root: Path, definitions: dict[str, dict]) -> str:
    """Keep outputs non-current when an assigned domain result is absent, stale or failing."""
    statuses = []
    for gate in definitions[name]["gates"]:
        if gate not in CHECK_BY_GATE:
            continue
        path = mapping_root / "checks" / CHECK_BY_GATE[gate]
        if not path.is_file():
            statuses.append("pending")
            continue
        statuses.append("current" if domain_output_is_current(path) else "stale")
    if "stale" in statuses:
        return "stale"
    return "pending" if "pending" in statuses else "current"


def manifest_entries(mapping_root: Path, definitions: dict[str, dict]) -> list[dict]:
    """Record all production positions, including missing and stale downstream work."""
    entries = []
    for name in PRODUCTION_ORDER:
        if name in {"assembly-manifest", "acceptance-record"}:
            continue
        definition = definitions[name]
        inputs = [input_record(path) for path in sorted(direct_dependency_paths(name, definitions))]
        for path in artifact_paths(CELL_ROOT, definition):
            output_path = manifest_output_path(path, mapping_root)
            if output_path is None:
                continue
            exists = path.is_file()
            if exists and name in {"evidence-results", "review-result"}:
                status = "current" if domain_output_is_current(path) else "stale"
            else:
                status = gate_status(name, mapping_root, definitions) if exists else "pending"
            entries.append({
                "artifact": name,
                "path": output_path,
                "position_key": position_key(name, path, mapping_root),
                "inputs": inputs,
                "output_sha256": file_sha256(path) if exists else None,
                "status": status,
            })
    keys = [entry["position_key"] for entry in entries]
    duplicates = [key for key, count in Counter(keys).items() if count > 1 and key != "v2:notes"]
    if duplicates:
        raise AssemblyError(f"duplicate manifest position keys: {duplicates}")
    return entries


def build_manifest(mapping_root: Path) -> bool:
    """Write the deterministic manifest after all integration-owned outputs exist."""
    definitions = artifact_definitions()
    payload = {
        "contract_version": "2",
        "version": "v2",
        "digest_policy": CONTENT_IDENTITY_POLICY,
        "topological_order": list(PRODUCTION_ORDER),
        "entries": manifest_entries(mapping_root, definitions),
    }
    return write_if_changed(mapping_root / "assembly-manifest.json", json_text(payload),
                            owner="integrator", artifact="assembly-manifest",
                            mapping_root=mapping_root)


def update_inventory_report(mapping_root: Path) -> bool:
    """Keep inventory prose aligned with real maps and undecided owner scope."""
    path = mapping_root / "inventario" / "README.md"
    text = normalized_text(path.read_bytes())
    current_pending = (
        "Há 10 targets elegíveis e três projetos classificados como `not-library`. "
        "Todos os targets elegíveis começam com `coverage_status=pending`; mapa salvo "
        "não altera essa medida sem o pacote local validado. Não há exclusão de target "
        "elegível pelo owner. A decisão `production-exclusions` permanece aberta e não "
        "há exclusão pendente de autorização."
    )
    current_mapped = (
        "Há 10 targets elegíveis e três projetos classificados como `not-library`. "
        "Todos os dez targets elegíveis possuem mapa e guia reais e `coverage_status=mapped`. "
        "Não há exclusão de target elegível pelo owner. A decisão `production-exclusions` "
        "permanece aberta e não há exclusão pendente de autorização."
    )
    if current_pending in text or current_mapped in text:
        updated = text.replace(current_pending, current_mapped)
        return write_if_changed(path, updated, owner="inventory-cartographer", artifact="inventory-report", mapping_root=mapping_root)
    replacements = {
        "- 10 alvos são elegíveis e aguardam seus mapas; 3 projetos são excluídos estruturalmente por não serem bibliotecas.":
            "- Os 10 alvos elegíveis possuem mapa e guia reais; 3 projetos são excluídos estruturalmente por não serem bibliotecas.",
        "- Nenhum alvo elegível foi excluído pelo owner. `production-exclusions`, `final-round-budget` e `reviewer-family` permanecem abertas.":
            "- Nenhum alvo elegível foi excluído pelo owner. `production-exclusions` e `final-round-budget` permanecem abertas; `reviewer-family` foi decidida para revisor D/high independente, ainda não executado.",
        "- Não existe resultado de `d-coverage` nesta onda: ele depende dos mapas ainda não produzidos. Apenas `d-schema-validation` tem resultado de domínio emitido. O checker também resolve as 18 citações localmente, mas não grava `d-citation-resolution`: seus inputs incluem fontes fora da célula, ausentes nas cópias isoladas usadas pela sensibilidade do instrumento.":
            "- A cobertura estrutural local atinge os 10 alvos elegíveis. Os resultados oficiais `d-citation-resolution`, `d-schema-validation` e `d-coverage` serão reemitidos pelo evidence-verifier após a integração; os resultados anteriores permanecem stale até essa execução.",
        "## Pendências para a onda de mapas": "## Fechamento estrutural e pendências de verificação",
        "1. Produzir um mapa para cada um dos 10 `library_id` elegíveis no `map_path` declarado no JSON; `pending` não equivale a cobertura final.":
            "1. Os 10 `library_id` elegíveis têm `coverage_status: mapped`; isso registra a presença dos mapas, não o aceite final nem a revisão independente.",
        "5. Manter as três owner decisions abertas até deliberação humana. Este inventário não propõe nem pressupõe exclusões de escopo de bibliotecas elegíveis.":
            "5. Manter `production-exclusions` e `final-round-budget` abertas. A decisão `reviewer-family` não autoriza executar a revisão nem altera as exclusões de escopo.",
    }
    for old, new in replacements.items():
        if old in text:
            text = text.replace(old, new)
        elif new not in text:
            raise AssemblyError(f"inventory report expected text is absent: {old[:60]}")
    return write_if_changed(path, text, owner="inventory-cartographer",
                            artifact="inventory-report", mapping_root=mapping_root)


def assemble(mapping_root: Path) -> list[str]:
    """Run the integrator-owned portion of the hash-based topological assembly."""
    maps = load_maps(mapping_root)
    inventory = validate_inventory_and_guides(mapping_root, maps)
    graph = load_json(mapping_root / "dependencias" / "dependency-graph.json")
    changed = write_projections(mapping_root, maps)
    if write_global_graph(mapping_root, graph):
        changed.append(str(mapping_root / "dependencias" / "dependency-graph.json"))
    if mark_inventory_mapped(mapping_root, inventory):
        changed.append(str(mapping_root / "inventario" / "bibliotecas.json"))
        inventory = load_json(mapping_root / "inventario" / "bibliotecas.json")
    if update_inventory_report(mapping_root):
        changed.append(str(mapping_root / "inventario" / "README.md"))
    changed.extend(build_diagrams(mapping_root, graph))
    changed.extend(build_consolidated(mapping_root, inventory, maps, graph))
    changed.extend(write_diagram_measurement(mapping_root, graph))
    if build_manifest(mapping_root):
        changed.append(str(mapping_root / "assembly-manifest.json"))
    return changed


def main(argv: list[str] | None = None) -> int:
    """Assemble v2 and report every file actually rewritten."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--mapping-root", type=Path, default=DEFAULT_MAPPING_ROOT)
    args = parser.parse_args(argv)
    try:
        changed = assemble(args.mapping_root.resolve())
    except (AssemblyError, OSError, KeyError, TypeError, ValueError) as exc:
        print(f"tool-failure: {exc}")
        return 2
    print(f"rewritten: {len(changed)}")
    for path in changed:
        print(path)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
