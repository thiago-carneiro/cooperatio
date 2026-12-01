"""Reconcile mapper declarations, JSON evidence handoffs and graph attribution."""

from __future__ import annotations

from collections import defaultdict
from collections.abc import Iterable

CUSTOM_EVIDENCE_PREFIX = "evidence:dependency:"
CHECKOUT_ORIGIN_FIELDS = {"kind", "library_id", "checkout", "root_commit"}
EXTERNAL_ORIGIN_FIELDS = {"kind", "package_id", "package_version", "version_evidence"}
MAPPED_RECORD_FIELDS = (
    "citation", "symbol", "source_kind", "revision", "mode", "sha256",
    "digest_policy", "scope", "consumers",
)


def _duplicate_values(values: list[str]) -> set[str]:
    """Return every id occurring more than once without choosing a winner."""
    return {value for value in values if values.count(value) > 1}


def _index_records(records: Iterable[dict], origin: str) -> tuple[dict[str, dict], list[str]]:
    """Index records while preserving duplicates as named reconciliation findings."""
    materialized = list(records)
    identifiers = [str(record.get("evidence_id", "")) for record in materialized]
    errors = [f"duplicate {origin} evidence id: {evidence_id}"
              for evidence_id in sorted(_duplicate_values(identifiers))]
    indexed = {}
    for record in materialized:
        indexed.setdefault(record.get("evidence_id"), record)
    return indexed, errors


def _classification_errors(record: dict) -> list[str]:
    """Require an explanation exactly for extra and offscope records."""
    evidence_id = record.get("evidence_id")
    classification = record.get("classification")
    reason = record.get("classification_reason")
    if classification in {"extra", "offscope"} and not reason:
        return [f"record {evidence_id}: classification_reason is required for {classification}"]
    if classification == "mapper" and reason is not None:
        return [f"record {evidence_id}: mapper classification_reason must be null"]
    if classification not in {"mapper", "extra", "offscope"}:
        return [f"record {evidence_id}: unknown classification {classification!r}"]
    return []


def _origin_errors(handoff: dict) -> list[str]:
    """Check handoff-level library identity and checkout/external discrimination."""
    origin = handoff.get("origin", {})
    kind = origin.get("kind")
    if kind == "checkout":
        if set(origin) != CHECKOUT_ORIGIN_FIELDS:
            return ["handoff origin: checkout identity has missing or external fields"]
        if origin.get("library_id") != handoff.get("library_id"):
            return ["handoff origin: library_id differs from the handoff library_id"]
        return []
    if kind == "external_package":
        if set(origin) != EXTERNAL_ORIGIN_FIELDS:
            return ["handoff origin: external package has checkout/root or missing fields"]
        if origin.get("package_id") != handoff.get("library_id"):
            return ["handoff origin: package_id differs from the handoff library_id"]
        return []
    return [f"handoff origin: unknown identity kind {kind!r}"]


def _origin_attribute_errors(
    evidence_id: str, mapper: dict, handoff: dict,
) -> list[str]:
    """Compare mapper identity fields with the handoff-level source origin."""
    origin = handoff.get("origin", {})
    expected = {
        "library_id": handoff.get("library_id"),
        "checkout": origin.get("checkout"),
        "root_commit": origin.get("root_commit"),
    }
    return [f"record {evidence_id}: {field} differs from handoff origin"
            for field, value in expected.items() if mapper.get(field) != value]


def _mapped_attribute_errors(evidence_id: str, mapper: dict, record: dict) -> list[str]:
    """Compare every shared semantic attribute rather than only id and hash."""
    return [f"record {evidence_id}: {field} differs from mapper declaration"
            for field in MAPPED_RECORD_FIELDS if mapper.get(field) != record.get(field)]


def reconcile_mapper_handoff(catalog: dict, handoff: dict) -> list[str]:
    """Compare mapper and handoff sets and attributes in both directions."""
    mapper_records, mapper_duplicates = _index_records(catalog.get("evidence", []), "mapper")
    handoff_records, handoff_duplicates = _index_records(handoff.get("records", []), "handoff")
    errors = mapper_duplicates + handoff_duplicates + _origin_errors(handoff)
    errors.extend(f"mapper-only evidence id: {evidence_id}"
                  for evidence_id in sorted(set(mapper_records) - set(handoff_records)))
    for evidence_id, record in sorted(handoff_records.items()):
        errors.extend(_classification_errors(record))
        if evidence_id not in mapper_records and record.get("classification") == "mapper":
            errors.append(f"handoff-only evidence id without mapper origin: {evidence_id}")
        mapper = mapper_records.get(evidence_id)
        if mapper is not None:
            errors.extend(_origin_attribute_errors(evidence_id, mapper, handoff))
            errors.extend(_mapped_attribute_errors(evidence_id, mapper, record))
    return errors


def _graph_objects(graph: dict) -> tuple[dict[str, dict], list[str]]:
    """Index graph nodes and edges in one consumer namespace."""
    objects = {}
    duplicate_names = []
    for collection, id_field in (("nodes", "node_id"), ("edges", "edge_id")):
        for item in graph.get(collection, []):
            identity = item.get(id_field)
            if identity in objects:
                duplicate_names.append(identity)
            objects.setdefault(identity, item)
    errors = [f"duplicate graph consumer id: {identity}" for identity in sorted(duplicate_names)]
    return objects, errors


def _custom_graph_references(graph: dict) -> list[tuple[str, str]]:
    """Return every graph object reference classified as custom dependency evidence."""
    references = []
    for collection, id_field in (("nodes", "node_id"), ("edges", "edge_id")):
        for item in graph.get(collection, []):
            for reference in item.get("evidence_refs", []):
                if reference.startswith(CUSTOM_EVIDENCE_PREFIX):
                    references.append((item.get(id_field), reference))
    return references


def _record_origin_errors(evidence_id: str, record: dict, origin: dict) -> list[str]:
    """Keep a checkout record on the same declared immutable source root."""
    if origin.get("kind") != "checkout":
        return []
    if record.get("mode") == "head" and record.get("revision") != origin.get("root_commit"):
        return [f"record {evidence_id}: revision differs from origin root_commit"]
    return []


def _direction_errors(evidence_id: str, edge: dict, record: dict) -> list[str]:
    """Require handoff and graph to agree on consumer, provider and relation kind."""
    mismatches = [field for field in ("consumer", "provider", "kind")
                  if edge.get(field) != record.get(field)]
    if mismatches:
        return [f"record {evidence_id}: direction/kind differs from edge {edge.get('edge_id')}: "
                f"{mismatches}"]
    return []


def _unused_errors(evidence_id: str, record: dict, actual: set[str]) -> list[str]:
    """Accept unused evidence only with no consumers and a nonempty reason."""
    declared = record.get("consumers", [])
    reason = record.get("unused_reason")
    if declared and reason is not None:
        return [f"record {evidence_id}: used consumers conflict with unused_reason"]
    if not declared and not reason:
        return [f"record {evidence_id}: unused evidence requires nonempty unused_reason"]
    if not declared and actual:
        return [f"record {evidence_id}: unused declaration is consumed by graph"]
    return []


def _consumer_errors(
    evidence_id: str, record: dict, objects: dict[str, dict], actual: set[str],
) -> list[str]:
    """Reconcile the declared and observed graph consumer sets exactly."""
    declared = set(record.get("consumers", []))
    errors = []
    for consumer in sorted(declared - actual):
        artifact = objects.get(consumer)
        if artifact is None:
            errors.append(f"record {evidence_id}: unknown graph consumer {consumer}")
        else:
            errors.append(f"record {evidence_id}: graph consumer {consumer} does not reference it")
    errors.extend(f"record {evidence_id}: graph consumer {consumer} is not declared in consumers"
                  for consumer in sorted(actual - declared))
    if not actual and declared:
        errors.append(f"record {evidence_id}: handoff evidence is not consumed by graph")
    return errors


def reconcile_handoff_graph(handoffs: Iterable[dict], graph: dict) -> list[str]:
    """Join all handoffs by id and reconcile every graph consumer/reference."""
    records: dict[str, dict] = {}
    origins: dict[str, dict] = {}
    errors: list[str] = []
    for handoff in handoffs:
        errors.extend(_origin_errors(handoff))
        current, duplicates = _index_records(handoff.get("records", []), "handoff")
        errors.extend(duplicates)
        for evidence_id, record in current.items():
            if evidence_id in records:
                errors.append(f"duplicate handoff evidence id: {evidence_id}")
                continue
            records[evidence_id] = record
            origins[evidence_id] = handoff.get("origin", {})
    objects, object_errors = _graph_objects(graph)
    errors.extend(object_errors)
    actual_by_id = _actual_graph_consumers(graph, records, errors)
    for evidence_id, record in sorted(records.items()):
        actual = actual_by_id[evidence_id]
        errors.extend(_record_origin_errors(evidence_id, record, origins[evidence_id]))
        errors.extend(_unused_errors(evidence_id, record, actual))
        errors.extend(_consumer_errors(evidence_id, record, objects, actual))
    return errors


def _actual_graph_consumers(
    graph: dict, records: dict[str, dict], errors: list[str],
) -> dict[str, set[str]]:
    """Collect observed consumers and diagnose unknown or reversed references."""
    actual = defaultdict(set)
    objects, _ = _graph_objects(graph)
    for consumer, reference in _custom_graph_references(graph):
        if reference not in records:
            errors.append(f"unknown handoff reference {reference} on {consumer}")
    for collection, id_field in (("nodes", "node_id"), ("edges", "edge_id")):
        for item in graph.get(collection, []):
            for reference in item.get("evidence_refs", []):
                if reference in records:
                    actual[reference].add(item.get(id_field))
                    if collection == "edges":
                        errors.extend(_direction_errors(reference, item, records[reference]))
    return actual
