#!/usr/bin/env python3
"""Measure Mermaid/SVG consistency against the structured dependency graph."""

from __future__ import annotations

import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import sys
import xml.etree.ElementTree as ET

CELL_ROOT = Path(__file__).resolve().parents[1]
VALIDATOR_ROOT = CELL_ROOT / "08-validator"
if str(VALIDATOR_ROOT) not in sys.path:
    sys.path.insert(0, str(VALIDATOR_ROOT))

import check_inventory
import domain_results as dr

DEFAULT_MAPPING_ROOT = (CELL_ROOT / "../mapeamento/v2").resolve()
GATE = "d-diagram-consistency"
DIAGRAM_NAMES = ("camadas", "dependencias")


class DiagramInputError(ValueError):
    """A diagram or graph cannot be measured as structured input."""


def normalized_text(data: bytes) -> str:
    """Apply the shared UTF-8 without BOM and LF hash policy."""
    return data.decode("utf-8-sig").replace("\r\n", "\n").replace("\r", "\n")


def file_sha256(path: Path) -> str:
    """Return the contracted digest of one measured input."""
    return hashlib.sha256(normalized_text(path.read_bytes()).encode("utf-8")).hexdigest()


def load_json(path: Path) -> dict:
    """Read one required JSON object with a visible input failure."""
    try:
        payload = json.loads(normalized_text(path.read_bytes()))
    except (OSError, UnicodeError, json.JSONDecodeError) as exc:
        raise DiagramInputError(f"cannot read {path}: {exc}") from exc
    if not isinstance(payload, dict):
        raise DiagramInputError(f"expected JSON object: {path}")
    return payload


def graph_edges(graph: dict) -> list[dict[str, str]]:
    """Return only the directed identity measured by the consistency gate."""
    return [{"edge_id": edge["edge_id"], "consumer": edge["consumer"], "provider": edge["provider"]}
            for edge in sorted(graph["edges"], key=lambda item: item["edge_id"])]


def parse_mermaid(path: Path) -> tuple[list[str], list[dict[str, str]]]:
    """Parse the deterministic node and labelled-edge subset emitted by assembly."""
    nodes: list[str] = []
    edges: list[dict[str, str]] = []
    node_pattern = re.compile(r'^\s+([a-z0-9][^\s\[]*)\[".*"\]$')
    edge_pattern = re.compile(r'^\s+(\S+) -->\|([^|]+)\| (\S+)$')
    for line in normalized_text(path.read_bytes()).splitlines():
        node = node_pattern.match(line)
        edge = edge_pattern.match(line)
        if node:
            nodes.append(node.group(1))
        elif edge:
            edges.append({"consumer": edge.group(1), "edge_id": edge.group(2), "provider": edge.group(3)})
    if not nodes:
        raise DiagramInputError(f"no nodes parsed from {path}")
    return nodes, edges


def svg_metadata(path: Path) -> dict:
    """Extract assembly provenance embedded in the generated SVG."""
    try:
        root = ET.fromstring(normalized_text(path.read_bytes()))
        metadata = next(element for element in root.iter()
                        if element.tag.endswith("metadata") and element.get("id") == "assembly-consistency")
        payload = json.loads(metadata.text or "")
    except (OSError, UnicodeError, ET.ParseError, StopIteration, json.JSONDecodeError) as exc:
        raise DiagramInputError(f"missing or malformed SVG metadata in {path}: {exc}") from exc
    if not isinstance(payload, dict):
        raise DiagramInputError(f"SVG metadata is not an object: {path}")
    return payload


def svg_stale(svg_path: Path, mmd_path: Path, graph: dict, mapping_root: Path) -> bool:
    """Detect graph/source drift or identity drift without using timestamps."""
    try:
        metadata = svg_metadata(svg_path)
    except DiagramInputError:
        return True
    graph_path = mapping_root / "dependencias" / "dependency-graph.json"
    expected = {
        "graph_sha256": file_sha256(graph_path),
        "source_sha256": file_sha256(mmd_path),
        "nodes": sorted(node["node_id"] for node in graph["nodes"]),
        "edges": graph_edges(graph),
    }
    return any(metadata.get(key) != value for key, value in expected.items())


def compare_mermaid(name: str, mmd_path: Path, graph: dict) -> list[str]:
    """Compare exact node sets and directed edge ids with the graph."""
    nodes, edges = parse_mermaid(mmd_path)
    expected_nodes = sorted(node["node_id"] for node in graph["nodes"])
    expected_edges = graph_edges(graph)
    errors = []
    if len(nodes) != len(set(nodes)):
        errors.append(f"{name}: duplicate Mermaid node ids")
    if sorted(nodes) != expected_nodes:
        errors.append(f"{name}: Mermaid nodes diverge from graph")
    if len(edges) != len({edge["edge_id"] for edge in edges}):
        errors.append(f"{name}: duplicate Mermaid edge ids")
    if sorted(edges, key=lambda item: item["edge_id"]) != expected_edges:
        errors.append(f"{name}: Mermaid edges diverge from graph")
    return errors


def measure(mapping_root: Path, graph: dict) -> list[str]:
    """Measure both Mermaid sources and both generated SVG images."""
    errors = []
    for name in DIAGRAM_NAMES:
        mmd_path = mapping_root / "diagramas" / f"{name}.mmd"
        svg_path = mapping_root / "diagramas" / f"{name}.svg"
        try:
            errors.extend(compare_mermaid(name, mmd_path, graph))
            if svg_stale(svg_path, mmd_path, graph, mapping_root):
                errors.append(f"{name}: SVG is stale or has divergent graph metadata")
        except (DiagramInputError, OSError, UnicodeError) as exc:
            errors.append(f"{name}: {exc}")
    return errors


def relative_to_cell(path: Path) -> str:
    """Format a domain-result input path relative to the cell root."""
    return Path(os.path.relpath(path.resolve(), CELL_ROOT)).as_posix()


def measured_inputs(mapping_root: Path) -> list[dict[str, str]]:
    """Hash the graph and all four contracted diagram artifacts."""
    paths = [mapping_root / "dependencias" / "dependency-graph.json"]
    for name in DIAGRAM_NAMES:
        paths.extend(mapping_root / "diagramas" / f"{name}.{extension}" for extension in ("mmd", "svg"))
    paths.append(check_inventory.ASSERTIONS_PATH)
    return [{"path": relative_to_cell(path), "sha256": file_sha256(path)} for path in paths]


def failure_counts(errors: list[str]) -> tuple[int, int, int]:
    """Count failures in the three units declared by the diagram gate."""
    divergent_ids = 0
    divergent_edges = 0
    stale_images = 0
    for error in errors:
        if "SVG" in error:
            stale_images += 1
        elif "edge" in error.lower():
            divergent_edges += 1
        else:
            divergent_ids += 1
    return divergent_ids, divergent_edges, stale_images


def domain_result(mapping_root: Path, graph: dict, errors: list[str]) -> dict:
    """Build v2 without masking measured divergences or reading result prose."""
    ids, divergent_edges, stale = failure_counts(errors)
    observed = {"divergent_ids": ids, "divergent_edges": divergent_edges, "stale_images": stale}
    measurements = check_inventory.domain_measurements(GATE, observed)
    measurements += [
        check_inventory.informational_measurement("graph_nodes", len(graph["nodes"]), "node"),
        check_inventory.informational_measurement("graph_edges", len(graph["edges"]), "edge"),
    ]
    return dr.build_domain_result(
        GATE, measurements, check_inventory.assertions_for(GATE), measured_inputs(mapping_root),
    )


def write_pass_result(mapping_root: Path, graph: dict) -> list[str]:
    """Emit the integrator-owned official result exactly when it measures pass."""
    errors = measure(mapping_root, graph)
    if errors:
        raise DiagramInputError("cannot emit passing diagram result: " + " | ".join(errors))
    result = domain_result(mapping_root, graph, errors)
    path = mapping_root / "checks" / "diagram-consistency.json"
    content = json.dumps(result, ensure_ascii=False, indent=2) + "\n"
    if path.is_file() and normalized_text(path.read_bytes()) == content:
        return []
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="\n") as stream:
        stream.write(content)
    return [str(path)]


def main(argv: list[str] | None = None) -> int:
    """Run read-only measurement by default; official emission is explicit."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--mapping-root", type=Path, default=DEFAULT_MAPPING_ROOT)
    parser.add_argument("--emit-results", action="store_true")
    args = parser.parse_args(argv)
    mapping_root = args.mapping_root.resolve()
    try:
        graph = load_json(mapping_root / "dependencias" / "dependency-graph.json")
        errors = measure(mapping_root, graph)
        result = domain_result(mapping_root, graph, errors)
        if args.emit_results:
            path = mapping_root / "checks" / "diagram-consistency.json"
            path.parent.mkdir(parents=True, exist_ok=True)
            with path.open("w", encoding="utf-8", newline="\n") as stream:
                stream.write(json.dumps(result, ensure_ascii=False, indent=2) + "\n")
    except (DiagramInputError, OSError, KeyError, TypeError, ValueError) as exc:
        print(f"tool-failure: {exc}")
        return 2
    print(result["magnitude"])
    print(f"{GATE}: {result['result']}")
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
