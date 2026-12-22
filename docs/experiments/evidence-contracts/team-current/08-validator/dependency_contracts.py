"""Discriminated dependency identities and static Python import evidence."""

from __future__ import annotations

import ast
from collections.abc import Iterable, Mapping
from pathlib import PurePosixPath
import re

import check_inventory
from content_identity import CONTENT_IDENTITY_POLICY, content_digest_bytes
import domain_results as dr
import evidence_handoff

DEPENDENCY_GATE = "d-dependency-evidence"
DEPENDENCY_SCOPE = "declared-static-dependencies"
IMPORT_PROVIDERS = {"itp": "external:itp-bindings", "numpy": "external:numpy"}
HEX_REVISION = re.compile(r"^[0-9a-f]{40}$")
ZERO_REVISION = "0" * 40
SCOPE_FIELDS = {"roots", "artifacts", "import_classes", "dynamic_complete", "consumer_census"}
PROJECT_FIELDS = {"kind", "project_id", "library_id", "root_commit"}
EXTERNAL_FIELDS = {"kind", "package_id", "package_version", "version_evidence"}
RECORD_FIELDS = {
    "evidence_id", "consumer", "provider", "revision", "mode", "citation", "line",
    "symbol", "source_kind", "imported_module", "import_root", "kind", "scope", "sha256",
    "digest_policy", "classification", "classification_reason", "consumers", "unused_reason",
}
IMPORT_ONLY_FIELDS = {"line", "imported_module", "import_root"}


class DependencyInputError(ValueError):
    """Static evidence cannot be derived from an invalid source or revision."""


def _validate_revision(revision: str) -> None:
    if not HEX_REVISION.fullmatch(revision) or revision == ZERO_REVISION:
        raise DependencyInputError("consumer base revision must be a nonzero 40-digit Git commit")


def _validate_source_path(path: str) -> None:
    candidate = PurePosixPath(path)
    if not path or candidate.is_absolute() or ".." in candidate.parts or "\\" in path:
        raise DependencyInputError(f"unsafe Python source path: {path!r}")


def _decode_source(path: str, data: bytes) -> str:
    if not isinstance(data, bytes):
        raise DependencyInputError(f"Python source must be bytes: {path}")
    try:
        return data.decode("utf-8-sig")
    except UnicodeDecodeError as exc:
        raise DependencyInputError(f"Python source is not UTF-8: {path}") from exc


def _import_statements(tree: ast.AST) -> Iterable[tuple[int, str]]:
    if not isinstance(tree, ast.Module):
        raise DependencyInputError("parsed Python source is not a module")
    for statement in ast.walk(tree):
        if isinstance(statement, ast.Import):
            for alias in statement.names:
                yield statement.lineno, alias.name
        elif isinstance(statement, ast.ImportFrom) and statement.module:
            yield statement.lineno, statement.module


def _source_symbol(lines: list[str], line: int) -> str:
    try:
        return lines[line - 1].strip()
    except IndexError as exc:
        raise DependencyInputError(f"AST line is outside its source: {line}") from exc


def _import_record(
    checkout: str, path: str, data: bytes, lines: list[str], line: int,
    imported_module: str, root_commit: str,
) -> dict:
    import_root = imported_module.split(".", 1)[0]
    evidence_id = f"evidence:dependency:{checkout}:{path}:{line}:{import_root}"
    return {
        "evidence_id": evidence_id,
        "consumer": checkout,
        "provider": IMPORT_PROVIDERS[import_root],
        "revision": root_commit,
        "mode": "head",
        "citation": f"{path}:{line}",
        "line": line,
        "symbol": _source_symbol(lines, line),
        "source_kind": "code-source",
        "imported_module": imported_module,
        "import_root": import_root,
        "kind": "import",
        "scope": "external",
        "sha256": content_digest_bytes(data),
        "digest_policy": CONTENT_IDENTITY_POLICY,
        "classification": "extra",
        "classification_reason": "Measured static import outside the mapper declarations.",
        "consumers": [],
        "unused_reason": None,
    }


def _scan_source(
    sources: Mapping[str, bytes], root_commit: str, checkout: str, path: str,
) -> list[dict]:
    _validate_source_path(path)
    data = sources[path]
    text = _decode_source(path, data)
    try:
        tree = ast.parse(text, filename=path)
    except SyntaxError as exc:
        raise DependencyInputError(f"cannot parse Python source {path}: {exc}") from exc
    lines = text.splitlines()
    records = []
    for line, imported_module in _import_statements(tree):
        if imported_module.split(".", 1)[0] in IMPORT_PROVIDERS:
            records.append(_import_record(
                checkout, path, data, lines, line, imported_module, root_commit,
            ))
    return records


def build_python_import_edges(
    sources: Mapping[str, bytes], root_commit: str, checkout: str = "pyitp",
) -> tuple[list[dict], list[dict]]:
    """Derive only declared static imports; dynamic/runtime completeness is not claimed."""
    _validate_revision(root_commit)
    if not checkout or not isinstance(sources, Mapping):
        raise DependencyInputError("sources must be a mapping and checkout must be non-empty")
    records = [record for path in sorted(sources)
               for record in _scan_source(sources, root_commit, checkout, path)]
    records.sort(key=lambda row: row["evidence_id"])
    identities = [row["evidence_id"] for row in records]
    if len(identities) != len(set(identities)):
        raise DependencyInputError("two import statements produce the same evidence identity")
    by_provider: dict[str, list[str]] = {}
    for record in records:
        by_provider.setdefault(record["provider"], []).append(record["evidence_id"])
        record["consumers"] = [f"{checkout}->{record['provider']}:import"]
    edges = [{
        "edge_id": f"{checkout}->{provider}:import",
        "consumer": checkout,
        "provider": provider,
        "kind": "import",
        "scope": "external",
        "evidence_refs": sorted(references),
    } for provider, references in sorted(by_provider.items())]
    return edges, records


def _scope_errors(graph: dict) -> list[str]:
    scope = graph.get("analysis_scope")
    if not isinstance(scope, dict) or set(scope) != SCOPE_FIELDS:
        return ["scope: analysis_scope is absent or has unknown/missing fields"]
    errors = []
    for field in ("roots", "artifacts", "import_classes"):
        if not isinstance(scope[field], list) or not scope[field]:
            errors.append(f"scope: {field} must declare the measured static boundary")
    if scope["dynamic_complete"] is not False:
        errors.append("scope: dynamic_complete must remain false")
    if scope["consumer_census"] != "not-run":
        errors.append("scope: consumer_census must remain not-run")
    return errors


def _identity_errors(node: dict) -> list[str]:
    identity = node.get("identity")
    if not isinstance(identity, dict):
        return [f"node: {node.get('node_id')} has no discriminated identity"]
    kind = identity.get("kind")
    if kind == "project":
        return _project_errors(identity)
    if kind == "external_package":
        return _external_errors(identity)
    return [f"node: {node.get('node_id')} has unknown identity kind {kind!r}"]


def _project_errors(identity: dict) -> list[str]:
    if set(identity) != PROJECT_FIELDS:
        return ["node: project identity has package fields or missing project fields"]
    revision = identity["root_commit"]
    if not isinstance(revision, str) or not HEX_REVISION.fullmatch(revision) or revision == ZERO_REVISION:
        return ["node: project root_commit is zero, short or malformed"]
    return []


def _external_errors(identity: dict) -> list[str]:
    if set(identity) != EXTERNAL_FIELDS:
        return ["node: external_package has root_commit/project fields or missing package fields"]
    version = identity["package_version"]
    evidence = identity["version_evidence"]
    if (version == "unknown") != (evidence == "unknown"):
        return ["node: a known package_version requires measured version_evidence"]
    if version != "unknown" and not str(evidence).startswith("evidence:"):
        return ["node: package version evidence must be a concrete evidence id"]
    return []


def _node_errors(nodes: list[dict]) -> list[str]:
    errors = []
    seen = set()
    for node in nodes:
        node_id = node.get("node_id")
        if node_id in seen:
            errors.append(f"node: duplicate node_id {node_id}")
        seen.add(node_id)
        errors.extend(_identity_errors(node))
    return errors


def _evidence_index(handoffs: Iterable[dict]) -> tuple[dict[str, dict], list[str]]:
    records: dict[str, dict] = {}
    errors = []
    for handoff in handoffs:
        for record in handoff.get("records", []):
            evidence_id = record.get("evidence_id")
            if not str(evidence_id).startswith(evidence_handoff.CUSTOM_EVIDENCE_PREFIX):
                continue
            if evidence_id in records:
                errors.append(f"unsupported: duplicate import evidence {evidence_id}")
                continue
            expected_fields = RECORD_FIELDS if record.get("kind") == "import" else (
                RECORD_FIELDS - IMPORT_ONLY_FIELDS
            )
            if set(record) != expected_fields:
                errors.append(f"unsupported: incomplete dependency evidence {evidence_id}")
                continue
            records[evidence_id] = record
    return records, errors


def _edge_support_errors(edge: dict, known_nodes: set[str], records: dict[str, dict]) -> list[str]:
    errors = []
    edge_id = edge.get("edge_id")
    for endpoint in ("consumer", "provider"):
        if edge.get(endpoint) not in known_nodes:
            errors.append(f"unsupported: {edge_id} has undeclared {endpoint} {edge.get(endpoint)}")
    references = edge.get("evidence_refs", [])
    if not references:
        errors.append(f"unsupported: {edge_id} has no evidence_refs")
    for reference in references:
        record = records.get(reference)
        if record is None:
            errors.append(f"unsupported: {edge_id} references missing evidence {reference}")
        else:
            errors.extend(_record_edge_errors(edge, record))
    return errors


def _record_edge_errors(edge: dict, record: dict) -> list[str]:
    edge_id = edge["edge_id"]
    if record["consumer"] != edge["consumer"] or record["provider"] != edge["provider"]:
        return [f"reversed: {edge_id} disagrees with evidence {record['evidence_id']}"]
    errors = []
    scopes_differ = record["scope"] not in {edge["scope"], "declared-static-dependencies"}
    if record["kind"] != edge["kind"] or scopes_differ:
        errors.append(f"unsupported: {edge_id} kind/scope differs from its evidence")
    if record["kind"] == "import":
        expected_provider = IMPORT_PROVIDERS.get(record["import_root"])
        if expected_provider != edge["provider"]:
            errors.append(f"unsupported: {edge_id} provider does not match imported module")
        if record["imported_module"].split(".", 1)[0] != record["import_root"]:
            errors.append(f"unsupported: {edge_id} imported root is inconsistent")
    revision = record["revision"]
    if not HEX_REVISION.fullmatch(revision) or revision == ZERO_REVISION:
        errors.append(f"unsupported: {edge_id} has a fake evidence base revision")
    return errors


def validate_graph(graph: dict, handoffs: Iterable[dict]) -> list[str]:
    """Check identities, static import evidence both ways and published degrees."""
    nodes = graph.get("nodes", [])
    edges = graph.get("edges", [])
    errors = _scope_errors(graph) + _node_errors(nodes)
    materialized = list(handoffs)
    records, handoff_errors = _evidence_index(materialized)
    errors.extend(handoff_errors)
    errors.extend(f"unsupported: {error}" for error in evidence_handoff.reconcile_handoff_graph(
        materialized, graph,
    ))
    known_nodes = {node.get("node_id") for node in nodes}
    seen_edges = set()
    referenced = set()
    for edge in edges:
        edge_id = edge.get("edge_id")
        if edge_id in seen_edges:
            errors.append(f"unsupported: duplicate edge_id {edge_id}")
        seen_edges.add(edge_id)
        errors.extend(_edge_support_errors(edge, known_nodes, records))
        referenced.update(edge.get("evidence_refs", []))
    errors.extend(f"unsupported: unreferenced import evidence {evidence_id}"
                  for evidence_id in sorted(set(records) - referenced))
    errors.extend(_degree_errors(nodes, edges))
    return errors


def _degree_errors(nodes: list[dict], edges: list[dict]) -> list[str]:
    errors = []
    for node in nodes:
        node_id = node.get("node_id")
        expected_in = sum(edge.get("provider") == node_id for edge in edges)
        expected_out = sum(edge.get("consumer") == node_id for edge in edges)
        if node.get("fan_in") != expected_in or node.get("fan_out") != expected_out:
            errors.append(
                f"degree: {node_id} declares {node.get('fan_in')}/{node.get('fan_out')}, "
                f"measured {expected_in}/{expected_out}",
            )
    return errors


def _supported_edges(graph: dict, handoffs: Iterable[dict]) -> int:
    records, _ = _evidence_index(handoffs)
    known_nodes = {node.get("node_id") for node in graph.get("nodes", [])}
    supported = 0
    for edge in graph.get("edges", []):
        if not _edge_support_errors(edge, known_nodes, records):
            supported += 1
    return supported


def _informational_measurements(graph: dict) -> list[dict]:
    nodes = graph.get("nodes", [])
    rows = (
        ("graph_edges", len(graph.get("edges", [])), "edge"),
        ("project_nodes", sum(n.get("identity", {}).get("kind") == "project" for n in nodes), "node"),
        ("external_package_nodes", sum(
            n.get("identity", {}).get("kind") == "external_package" for n in nodes), "node"),
    )
    return [{"name": name, "value": value, "unit": unit, "scope": DEPENDENCY_SCOPE}
            for name, value, unit in rows]


def domain_result(graph: dict, handoffs: Iterable[dict], inputs: list[dict]) -> dict:
    """Emit dependency measurements through the shared structured v2 builder."""
    materialized = list(handoffs)
    errors = validate_graph(graph, materialized)
    observed = {
        "supported_edges": _supported_edges(graph, materialized),
        "unsupported_edges": sum(error.startswith("unsupported:") for error in errors),
        "reversed_edges": sum(error.startswith("reversed:") for error in errors),
        "degree_mismatches": sum(error.startswith("degree:") for error in errors),
        "invalid_nodes": sum(error.startswith("node:") for error in errors),
        "invalid_scopes": sum(error.startswith("scope:") for error in errors),
    }
    measurements = check_inventory.domain_measurements(DEPENDENCY_GATE, observed)
    measurements += _informational_measurements(graph)
    return dr.build_domain_result(
        DEPENDENCY_GATE, measurements, check_inventory.assertions_for(DEPENDENCY_GATE), inputs,
    )
