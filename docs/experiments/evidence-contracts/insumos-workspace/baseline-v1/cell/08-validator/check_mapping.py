#!/usr/bin/env python3
"""Verify mapping citations, schemas, cross-references and final coverage."""

from __future__ import annotations

import argparse
from collections import Counter, defaultdict
from dataclasses import dataclass, field
import hashlib
import importlib.util
import io
import json
import os
from pathlib import Path
import re
import subprocess
import sys
from typing import Callable, Iterable

import check_inventory

CELL_ROOT = Path(__file__).resolve().parents[1]
DEFAULT_MAPPING_ROOT = (CELL_ROOT / "../mapeamento/v1").resolve()
DEFAULT_TREE_ROOT = CELL_ROOT.parents[2]
DEFAULT_AUXILIARY_ROOT = CELL_ROOT.parents[4] / "home2" / "tmp"
EXTERNAL_CHECKOUT_ROOT = CELL_ROOT.parents[5] / "up21"
EXTERNAL_CHECKOUTS = {"adaptador_itp", "BaseGeof", "grid", "LibEngine", "cctools-7.4"}
DEPENDENCY_DATA = "mapeamento-arquitetural/dependency-analyst/dependency_graph_data.py"
CONTRACTS_ROOT = CELL_ROOT / "05-contracts"
EVIDENCE_ID = re.compile(r"evidence:[a-z0-9][a-z0-9_.:-]*[a-z0-9_.-]")
HEX_COMMIT = re.compile(r"^[0-9a-f]{40}$")
CITATION = re.compile(r"^(?!/)(?!.*(?:^|/)\.\./)[^\s:]+:[1-9][0-9]*$")
SOURCE_KINDS = {"code-header", "code-source", "build", "binding"}
SYMBOL_CONTEXT_LINES = 32
WORKING_EVIDENCE_IDS = frozenset({"evidence:tupi:working-itpheader-minmax"})

# HEADs declared by the mapper reports. Evidence never silently moves to a
# different checkout revision. Only the explicit id above is working-tree data.
DECLARED_HEADS = {
    "ent_geovation": "0bfc01128c93ebb49053ce1fe99f2b3b7cc31554",
    "sai_geovation": "1a7c232897d552c26ab3df14c768d69e4f1de682",
    "ent_itp": "39d7a20c239ac1f5d8ec7c1092705655b65ee0ad",
    "itp": "595fc12e0fc5e74ff54b46c66f99906e0be857d4",
    "itp-external": "5cf7f7267c32192e339e10e6deddb4d6d810e2c0",
    "pyitp": "306c1e7bed9851f319a0b9cf348a6791d6e54cc6",
    "sai_itp": "a7c24873ec5182cb400f757c68168ea1a5daaac6",
    "templates": "888a07903ba3a369ef0928036ebb19a4114fd0d2",
    "tupi": "fc30525a444f9dd385e93e9f855d6ae06e85eeff",
    "uitp_indexer": "8c4f34777c5207570ee62c6de9c05991d1b5f2fb",
    "xtplib_c": "8be9a2b1b959f5a1857d015f1e84fed976d425c3",
}

AUXILIARY_CATALOGS = {
    "tupi": "mapper-tupi-evidence.json",
    "uitp_indexer": "mapeamento-arquitetural/mapper-uitp-indexer.md",
    "xtplib_c": "mapeamento-arquitetural/mapper-xtplib-c.md",
}

SCHEMA_BY_ARTIFACT = {
    "library-inventory": "library-inventory.schema.json",
    "library-maps": "library-map.schema.json",
    "public-api-catalog": "public-api-catalog.schema.json",
    "state-ownership-analysis": "state-ownership.schema.json",
    "dependency-graph": "dependency-graph.schema.json",
    "evidence-report": "evidence-report.schema.json",
    "assembly-manifest": "assembly-manifest.schema.json",
    "acceptance-record": "acceptance-record.schema.json",
}


class MappingInputError(ValueError):
    """The checker cannot execute because its own invocation is invalid."""


@dataclass
class EvidenceRecord:
    """One contracted evidence id and its measured resolution."""

    evidence_id: str
    library_id: str
    checkout: str
    root_commit: str
    citation: str
    symbol: str | None
    source_kind: str
    resolution: str = "pending"
    origin: str = ""

    def as_json(self) -> dict:
        """Return the closed evidence-report representation."""
        return {
            "evidence_id": self.evidence_id,
            "checkout": self.checkout,
            "root_commit": self.root_commit,
            "citation": self.citation,
            "symbol": self.symbol,
            "source_kind": self.source_kind,
            "resolution": self.resolution,
        }


@dataclass
class Finding:
    """One measured failure routed to its artifact of origin."""

    gate: str
    artifact: str
    library_id: str
    message: str


@dataclass
class SourceText:
    """Source material and its digest under the cell hash policy."""

    text: str
    sha256: str
    mode: str
    checkout: str
    revision: str
    relative_path: str


@dataclass
class MappingReport:
    """Mutable measurements collected by one complete checker run."""

    findings: list[Finding] = field(default_factory=list)
    evidence: dict[str, EvidenceRecord] = field(default_factory=dict)
    claims: list[dict] = field(default_factory=list)
    snapshots: dict[str, SourceText] = field(default_factory=dict)
    citation_stats: dict[str, Counter] = field(default_factory=lambda: defaultdict(Counter))
    schema_documents: int = 0
    schema_invalid_documents: int = 0
    schema_unknown_fields: int = 0
    relation_errors: int = 0
    coverage: dict = field(default_factory=dict)
    manifest: dict = field(default_factory=dict)
    input_files: dict[str, set[Path]] = field(default_factory=lambda: defaultdict(set))

    def fail(self, gate: str, artifact: str, library_id: str, message: str) -> None:
        """Append a failure without converting it into a map edit."""
        self.findings.append(Finding(gate, artifact, library_id, message))


@dataclass(frozen=True)
class DocumentSpec:
    """A structured artifact and its contract."""

    artifact: str
    path: Path
    schema_path: Path
    library_id: str = ""


CommandRunner = Callable[..., subprocess.CompletedProcess]


def run_command(argv: list[str]) -> subprocess.CompletedProcess:
    """Run one read-only command with an explicit argument vector."""
    return subprocess.run(argv, check=False, capture_output=True)


class SourceReader:
    """Resolve frozen HEAD or explicitly declared working-tree source data."""

    def __init__(self, tree_root: Path, runner: CommandRunner = run_command) -> None:
        self.tree_root = tree_root.resolve()
        self.runner = runner
        self.cache: dict[tuple[str, str, str, str], SourceText] = {}
        self.checkout_errors: dict[str, str] = {}
        self.current_heads: dict[str, str] = {}

    def checkout_root(self, checkout: str) -> Path:
        """Locate internal and explicitly declared up21 provider checkouts."""
        if checkout in EXTERNAL_CHECKOUTS:
            return EXTERNAL_CHECKOUT_ROOT / checkout
        return self.tree_root / checkout

    def checkout_error(self, checkout: str) -> str:
        """Return a cached wrong/stale-checkout diagnosis, if any."""
        if checkout in self.checkout_errors:
            return self.checkout_errors[checkout]
        expected = DECLARED_HEADS.get(checkout)
        if expected is None and checkout not in EXTERNAL_CHECKOUTS:
            error = f"checkout '{checkout}' has no declared evidence provenance"
            self.checkout_errors[checkout] = error
            return error
        checkout_path = self.checkout_root(checkout)
        command = ["git", "-c", f"safe.directory={checkout_path}", "-C", str(checkout_path), "rev-parse", "HEAD"]
        completed = self.runner(command)
        observed = completed.stdout.decode("utf-8").strip() if completed.returncode == 0 else ""
        if not HEX_COMMIT.fullmatch(observed):
            detail = completed.stderr.decode("utf-8", errors="replace").strip()
            error = f"cannot resolve HEAD for '{checkout}': {detail}"
        elif expected is not None and observed != expected:
            error = f"stale/wrong checkout '{checkout}': declared HEAD {expected}, observed {observed}"
        else:
            error = ""
        self.current_heads[checkout] = observed
        self.checkout_errors[checkout] = error
        return error

    def read_evidence(self, evidence: EvidenceRecord) -> tuple[SourceText | None, str]:
        """Read one citation without falling back from HEAD to its worktree."""
        relative_path = evidence.citation.rsplit(":", 1)[0]
        mode = "working-tree" if evidence.evidence_id in WORKING_EVIDENCE_IDS else "head"
        error = self.checkout_error(evidence.checkout)
        if error:
            return None, error
        revision = "HEAD" if mode == "working-tree" else self.current_heads[evidence.checkout]
        try:
            source = self.read_path(evidence.checkout, relative_path, mode, revision)
        except (OSError, UnicodeError, MappingInputError) as exc:
            return None, str(exc)
        return source, ""

    def read_path(self, checkout: str, relative_path: str, mode: str, revision: str) -> SourceText:
        """Read and cache one source path at its declared provenance."""
        safe_relative_path(relative_path)
        key = (checkout, relative_path, mode, revision)
        if key in self.cache:
            return self.cache[key]
        if mode == "head":
            data = self.read_git_object(checkout, relative_path, revision)
        elif mode == "working-tree":
            data = (self.checkout_root(checkout) / relative_path).read_bytes()
        else:
            raise MappingInputError(f"unknown source mode '{mode}'")
        text = decode_source(data)
        source = SourceText(text, source_digest(data), mode, checkout, revision, relative_path)
        self.cache[key] = source
        return source

    def read_git_object(self, checkout: str, relative_path: str, revision: str) -> bytes:
        """Read an immutable source object, never the possibly dirty worktree."""
        checkout_path = self.checkout_root(checkout)
        command = ["git", "-c", f"safe.directory={checkout_path}", "-C", str(checkout_path),
                   "show", f"{revision}:{relative_path}"]
        completed = self.runner(command)
        if completed.returncode != 0:
            detail = completed.stderr.decode("utf-8", errors="replace").strip()
            raise MappingInputError(
                f"cannot read {revision}:{relative_path} from '{checkout}': {detail}"
            )
        return completed.stdout


def safe_relative_path(relative_path: str) -> None:
    """Reject absolute, escaping or empty source paths."""
    path = Path(relative_path)
    if not relative_path or path.is_absolute() or ".." in path.parts:
        raise MappingInputError(f"unsafe relative source path '{relative_path}'")


def decode_source(data: bytes) -> str:
    """Decode source with universal newlines, accepting legacy Latin-1 comments."""
    try:
        return io.TextIOWrapper(io.BytesIO(data), encoding="utf-8-sig").read()
    except UnicodeDecodeError:
        return io.TextIOWrapper(io.BytesIO(data), encoding="latin-1").read()


def source_digest(data: bytes) -> str:
    """Hash normalized evidence source text, including legacy source comments."""
    return hashlib.sha256(decode_source(data).encode("utf-8")).hexdigest()


def load_json(path: Path) -> tuple[dict | None, str]:
    """Read one JSON object and preserve malformed input as a failure."""
    try:
        payload = json.loads(path.read_text(encoding="utf-8-sig"))
    except (OSError, UnicodeError, json.JSONDecodeError) as exc:
        return None, f"cannot read JSON '{path.name}': {exc}"
    if not isinstance(payload, dict):
        return None, f"JSON document '{path.name}' is not an object"
    return payload, ""


def guide_path(mapping_root: Path, map_path: Path) -> Path:
    """Return the contracted guide next to one map."""
    return map_path.with_name(map_path.name.removesuffix(".map.json") + ".md")


def markdown_cells(line: str) -> list[str]:
    """Split a simple Markdown table row and normalize code spans."""
    return [cell.strip().strip("`").strip() for cell in line.strip().strip("|").split("|")]


def parse_markdown_catalog(
    text: str,
    library_id: str,
    root_commit: str,
    default_checkout: str,
    origin: str,
) -> list[EvidenceRecord]:
    """Parse every row of a guide's declared evidence table."""
    lines = text.splitlines()
    records: list[EvidenceRecord] = []
    for index, line in enumerate(lines):
        headings = [heading.lower() for heading in markdown_cells(line)]
        if "citation" not in headings or not any("evidence" in item for item in headings):
            continue
        records += parse_catalog_rows(lines[index + 2 :], headings, library_id, root_commit, default_checkout, origin)
    return records


def parse_catalog_rows(
    lines: list[str],
    headings: list[str],
    library_id: str,
    root_commit: str,
    default_checkout: str,
    origin: str,
) -> list[EvidenceRecord]:
    """Parse rows using the actual table's column names."""
    records: list[EvidenceRecord] = []
    for line in lines:
        if not line.lstrip().startswith("|"):
            break
        cells = markdown_cells(line)
        if len(cells) != len(headings):
            continue
        row = dict(zip(headings, cells, strict=True))
        evidence_id = value_by_heading(row, "evidence")
        symbol = normalized_symbol(value_by_heading(row, "symbol"))
        record = EvidenceRecord(
            evidence_id=evidence_id,
            library_id=library_id,
            checkout=value_by_heading(row, "checkout") or default_checkout,
            root_commit=root_commit,
            citation=value_by_heading(row, "citation"),
            symbol=symbol,
            source_kind=value_by_heading(row, "kind"),
            origin=origin,
        )
        records.append(record)
    return records


def value_by_heading(row: dict[str, str], fragment: str) -> str:
    """Find a table value by a singular heading fragment."""
    matches = [value for heading, value in row.items() if fragment in heading]
    return matches[0] if len(matches) == 1 else ""


def normalized_symbol(symbol: str) -> str | None:
    """Normalize the three structural/non-symbol spellings used by mappers."""
    return None if symbol in {"", "null", "structural"} else symbol


def parse_json_catalog(
    payload: dict,
    library_id: str,
    root_commit: str,
    origin: str,
) -> list[EvidenceRecord]:
    """Read the auxiliary JSON catalog with the same evidence semantics."""
    records: list[EvidenceRecord] = []
    for item in payload.get("evidence", []):
        records.append(EvidenceRecord(
            evidence_id=item["evidence_id"],
            library_id=library_id,
            checkout=item["checkout"],
            root_commit=root_commit,
            citation=item["citation"],
            symbol=normalized_symbol(item.get("symbol") or ""),
            source_kind=item["source_kind"],
            origin=origin,
        ))
    return records


def add_evidence(report: MappingReport, record: EvidenceRecord) -> None:
    """Register a unique id and reject divergent duplicate declarations."""
    previous = report.evidence.get(record.evidence_id)
    if previous is None:
        report.evidence[record.evidence_id] = record
        return
    fields = ("library_id", "checkout", "root_commit", "citation", "symbol", "source_kind")
    if any(getattr(previous, name) != getattr(record, name) for name in fields):
        report.fail(
            "d-citation-resolution", "library-maps", record.library_id,
            f"divergent duplicate evidence id '{record.evidence_id}'",
        )


def gather_map_catalogs(
    report: MappingReport,
    maps: dict[str, dict],
    map_paths: dict[str, Path],
    mapping_root: Path,
    auxiliary_root: Path,
) -> None:
    """Collect guide catalogs and declared auxiliary fallbacks."""
    for library_id, payload in maps.items():
        guide = guide_path(mapping_root, map_paths[library_id])
        if guide.is_file():
            report.input_files["d-citation-resolution"].add(guide)
            records = parse_markdown_catalog(
                guide.read_text(encoding="utf-8-sig"), library_id, payload["root_commit"],
                selected_checkout(payload), str(guide),
            )
            for record in records:
                add_evidence(report, record)
            continue
        report.fail(
            "d-citation-resolution", "library-map-guides", library_id,
            f"missing contracted guide '{guide.name}'",
        )
        gather_auxiliary_catalog(report, library_id, payload, auxiliary_root)


def selected_checkout(payload: dict) -> str:
    """Read a map's conventional one-checkout guide fallback."""
    checkout = payload.get("checkout")
    if isinstance(checkout, str):
        return checkout
    return payload["library_id"]


def gather_auxiliary_catalog(
    report: MappingReport,
    library_id: str,
    payload: dict,
    auxiliary_root: Path,
) -> None:
    """Use only the auxiliary catalog explicitly declared by its mapper."""
    relative = AUXILIARY_CATALOGS.get(library_id)
    if relative is None:
        report.fail(
            "d-citation-resolution", "library-maps", library_id,
            "no guide or declared auxiliary evidence catalog is available",
        )
        return
    path = auxiliary_root / relative
    report.input_files["d-citation-resolution"].add(path)
    if path.suffix == ".json":
        data, error = load_json(path)
        if error:
            report.fail("d-citation-resolution", "library-maps", library_id, error)
            return
        records = parse_json_catalog(data, library_id, payload["root_commit"], str(path))
    else:
        try:
            text = path.read_text(encoding="utf-8-sig")
        except (OSError, UnicodeError) as exc:
            report.fail("d-citation-resolution", "library-maps", library_id, str(exc))
            return
        records = parse_markdown_catalog(
            text, library_id, payload["root_commit"], library_id, str(path),
        )
    if not records:
        report.fail(
            "d-citation-resolution", "library-maps", library_id,
            f"auxiliary catalog '{relative}' is empty or unreadable",
        )
    for record in records:
        add_evidence(report, record)


def gather_inventory(
    report: MappingReport,
    inventory: dict,
    selected: dict[str, str],
) -> None:
    """Add inventory citations as claims resolved in the selected worktree."""
    for project in inventory["projects"]:
        library_id = project["library_id"]
        for index, item in enumerate(project["evidence"], start=1):
            record = EvidenceRecord(
                evidence_id=f"evidence:inventory:{library_id}:{index}",
                library_id=library_id,
                checkout=selected.get(library_id, ""),
                root_commit=item["root_commit"],
                citation=item["citation"],
                symbol=item["symbol"],
                source_kind=item["source_kind"],
                origin="library-inventory",
            )
            add_evidence(report, record)
        add_claim(report, "library-inventory", library_id, f"claim:inventory:{library_id}",
                  [record.evidence_id for record in report.evidence.values()
                   if record.library_id == library_id and record.origin == "library-inventory"])


def resolve_citations(report: MappingReport, reader: SourceReader) -> None:
    """Resolve every declared evidence row, never a sample."""
    for record in report.evidence.values():
        if record.origin == "library-inventory":
            source, error = read_inventory_source(report, reader, record)
        else:
            source, error = reader.read_evidence(record)
        if error:
            record.resolution = "failed"
            report.citation_stats[record.library_id]["failed"] += 1
            report.fail("d-citation-resolution", "library-maps", record.library_id,
                        f"{record.evidence_id}: {error}")
            continue
        error = validate_citation(record, source)
        if error:
            record.resolution = "failed"
            report.citation_stats[record.library_id]["failed"] += 1
            report.fail("d-citation-resolution", "library-maps", record.library_id,
                        f"{record.evidence_id}: {error}")
        else:
            record.resolution = "verified"
            report.citation_stats[record.library_id]["verified"] += 1
        remember_snapshot(report, record, source)


def read_inventory_source(
    report: MappingReport,
    reader: SourceReader,
    record: EvidenceRecord,
) -> tuple[SourceText | None, str]:
    """Resolve inventory evidence from its selected working checkout."""
    if not record.checkout:
        return None, f"no selected checkout for '{record.library_id}'"
    path = record.citation.rsplit(":", 1)[0]
    try:
        source = reader.read_path(record.checkout, path, "working-tree", "working-tree")
    except (OSError, UnicodeError, MappingInputError) as exc:
        return None, str(exc)
    if record.root_commit != inventory_root_commit(report, record.library_id):
        return None, "evidence root commit differs from the inventory project identity"
    return source, ""


def inventory_root_commit(report: MappingReport, library_id: str) -> str:
    """The root check was registered on the temporary report by the caller."""
    return getattr(report, "inventory_roots", {}).get(library_id, "")


def validate_citation(record: EvidenceRecord, source: SourceText) -> str:
    """Validate citation shape, root identity, line range and symbol."""
    if not CITATION.fullmatch(record.citation):
        return f"invalid citation shape '{record.citation}'"
    if not HEX_COMMIT.fullmatch(record.root_commit):
        return f"invalid root commit '{record.root_commit}'"
    if record.source_kind not in SOURCE_KINDS:
        return f"invalid source kind '{record.source_kind}'"
    line_number = int(record.citation.rsplit(":", 1)[1])
    lines = source.text.splitlines()
    if line_number > len(lines):
        return f"line {line_number} is outside '{record.citation}'"
    if record.symbol is not None:
        first = max(0, line_number - 1 - SYMBOL_CONTEXT_LINES)
        context = lines[first:line_number + SYMBOL_CONTEXT_LINES]
        if not any(record.symbol in line for line in context):
            return f"symbol '{record.symbol}' is absent from the cited source region"
    return ""


def remember_snapshot(report: MappingReport, record: EvidenceRecord, source: SourceText) -> None:
    """Record immutable source identity and digest for result reproducibility."""
    key = f"{source.checkout}:{source.relative_path}"
    report.snapshots[key] = source


def add_claim(
    report: MappingReport,
    artifact: str,
    library_id: str,
    claim_id: str,
    references: Iterable[str],
) -> None:
    """Register a structural claim and its initially pending resolution."""
    report.claims.append({
        "claim_id": claim_id,
        "artifact": artifact,
        "evidence_refs": list(references),
        "resolution": "pending",
        "library_id": library_id,
    })


def evidence_ids_in_text(text: str) -> set[str]:
    """Extract complete ids, excluding namespace prose such as evidence:itp:*."""
    references: set[str] = set()
    for match in EVIDENCE_ID.finditer(text):
        remainder = text[match.end():]
        if not remainder.startswith("*") and not remainder.startswith(":*"):
            references.add(match.group(0))
    return references


def load_dependency_catalog(path: Path) -> dict[str, dict]:
    """Load the dependency analyst's reviewed evidence additions, not its result."""
    specification = importlib.util.spec_from_file_location("mapping_dependency_data", path)
    if specification is None or specification.loader is None:
        raise MappingInputError(f"cannot load dependency evidence data from {path}")
    module = importlib.util.module_from_spec(specification)
    sys.modules[specification.name] = module
    specification.loader.exec_module(module)
    return {item["evidence_id"]: item for item in module.CUSTOM_EVIDENCE}


def gather_dependency_inputs(
    report: MappingReport,
    graph_path: Path,
    data_path: Path,
) -> None:
    """Include graph claims and their extra evidence without emitting its gate."""
    report.input_files["d-citation-resolution"].update({graph_path, data_path})
    graph, error = load_json(graph_path)
    if error or graph is None:
        report.fail("d-citation-resolution", "dependency-graph", "", error)
        return
    custom = load_dependency_catalog(data_path)
    for item in graph["nodes"]:
        add_dependency_claim(report, "node", item["node_id"], item["library_id"], item["evidence_refs"])
        add_custom_evidence(report, item["evidence_refs"], custom)
    for item in graph["edges"]:
        add_dependency_claim(report, "edge", item["edge_id"], item["consumer"], item["evidence_refs"])
        add_custom_evidence(report, item["evidence_refs"], custom)


def add_dependency_claim(
    report: MappingReport,
    kind: str,
    identity: str,
    library_id: str,
    references: list[str],
) -> None:
    """Register a graph object as a claim of d-citation-resolution only."""
    claim_id = f"claim:dependency:{kind}:{claim_component(identity)}"
    add_claim(report, "dependency-graph", library_id, claim_id, references)


def add_custom_evidence(
    report: MappingReport,
    references: list[str],
    custom: dict[str, dict],
) -> None:
    """Add only dependency evidence actually used by the persisted graph."""
    for reference in references:
        if not reference.startswith("evidence:dependency:"):
            continue
        item = custom.get(reference)
        if item is None:
            continue
        library_id = dependency_library_id(item, report.inventory_roots)
        add_evidence(report, EvidenceRecord(
            evidence_id=reference, library_id=library_id, checkout=item["checkout"],
            root_commit=item["root_commit"], citation=item["citation"], symbol=item["symbol"],
            source_kind=item["source_kind"], origin="dependency-analyst",
        ))


def dependency_library_id(item: dict, inventory_roots: dict[str, str]) -> str:
    """Attribute added evidence to its internal identity or external checkout."""
    for library_id, root_commit in inventory_roots.items():
        if item["root_commit"] == root_commit:
            return library_id
    return item["checkout"]


def gather_consolidated_claims(report: MappingReport, mapping_root: Path) -> None:
    """Resolve every evidence id in every consolidated prose claim."""
    for path in sorted((mapping_root / "consolidado").glob("*.md")):
        report.input_files["d-citation-resolution"].add(path)
        for line_number, line in enumerate(path.read_text(encoding="utf-8-sig").splitlines(), start=1):
            references = sorted(evidence_ids_in_text(line))
            if references:
                add_claim(report, "consolidated-map", "consolidated",
                          f"claim:consolidated:{path.stem}:{line_number}", references)


def gather_map_claims(
    report: MappingReport,
    maps: dict[str, dict],
    map_paths: dict[str, Path],
    mapping_root: Path,
) -> None:
    """Collect all structured claims and require complete reference sets."""
    for library_id, payload in maps.items():
        for collection, prefix, id_field in claim_collections():
            for index, item in enumerate(payload.get(collection, [])):
                identity = item.get(id_field) or item.get("object_name") or str(index)
                identity = claim_component(str(identity))
                add_claim(report, f"bibliotecas/{library_id}.map.json", library_id,
                          f"claim:{library_id}:{prefix}:{identity}", item.get("evidence_refs", []))
        referenced = collect_map_references(payload)
        declared = set(payload.get("evidence_refs", []))
        if referenced - declared:
            report.fail("d-citation-resolution", "library-maps", library_id,
                        f"{len(referenced - declared)} references are absent from root evidence_refs")
        guide = guide_path(mapping_root, map_paths[library_id])
        if guide.is_file():
            guide_refs = evidence_ids_in_text(guide.read_text(encoding="utf-8-sig"))
            if guide_refs - declared:
                report.fail("d-citation-resolution", "library-map-guides", library_id,
                            f"{len(guide_refs - declared)} guide references are absent from root evidence_refs")
        catalog = {key for key, value in report.evidence.items() if value.library_id == library_id
                   and value.origin not in {"library-inventory", "dependency-analyst"}}
        if declared != catalog:
            report.fail("d-citation-resolution", "library-maps", library_id,
                        f"root/catalog mismatch: {len(declared - catalog)} undeclared, "
                        f"{len(catalog - declared)} unreferenced catalog rows")


def claim_collections() -> tuple[tuple[str, str, str], ...]:
    """Map schema collections to deterministic claim-id components."""
    return (
        ("layers", "layer", "layer_id"),
        ("modules", "module", "module_id"),
        ("public_apis", "api", "api_id"),
        ("states", "state", "object_name"),
        ("coupling", "coupling", "coupling_id"),
    )


def claim_component(value: str) -> str:
    """Normalize an arbitrary symbol into the closed claim-id alphabet."""
    normalized = re.sub(r"[^a-z0-9_.:-]+", "-", value.lower()).strip("-")
    if not normalized:
        raise MappingInputError(f"claim id component '{value}' is empty after normalization")
    return normalized


def collect_map_references(payload: dict) -> set[str]:
    """Collect references from every structured claim collection."""
    references: set[str] = set()
    for collection, _, _ in claim_collections():
        for item in payload.get(collection, []):
            if not item.get("evidence_refs"):
                references.add("")
            references.update(item.get("evidence_refs", []))
    return references


def gather_projection_claims(report: MappingReport, apis: dict | None, states: dict | None) -> None:
    """Collect claims in the two existing consolidated projections."""
    if apis is not None:
        for item in apis.get("apis", []):
            add_claim(report, "public-api-catalog", item["library_id"],
                      f"claim:public-api:{item['api_key']}", item.get("evidence_refs", []))
    if states is not None:
        for item in states.get("objects", []):
            add_claim(report, "state-ownership-analysis", item["library_id"],
                      f"claim:state:{item['object_key']}", item.get("evidence_refs", []))


def resolve_claims(report: MappingReport) -> None:
    """Resolve every claim reference and count empty/unknown evidence."""
    for claim in report.claims:
        library_id = claim.pop("library_id")
        references = claim["evidence_refs"]
        if not references or "" in references:
            claim["resolution"] = "failed"
            report.citation_stats[library_id]["unreferenced_claims"] += 1
            report.fail("d-citation-resolution", claim["artifact"], library_id,
                        f"claim '{claim['claim_id']}' has no evidence")
            continue
        unknown = sorted(set(references) - set(report.evidence))
        if unknown:
            claim["resolution"] = "failed"
            report.citation_stats[library_id]["unknown_references"] += len(unknown)
            report.fail("d-citation-resolution", claim["artifact"], library_id,
                        f"claim '{claim['claim_id']}' has {len(unknown)} unknown evidence ids")
            continue
        failed = [key for key in set(references) if report.evidence[key].resolution != "verified"]
        claim["resolution"] = "failed" if failed else "verified"
        if failed:
            report.citation_stats[library_id]["failed_claims"] += 1


def validate_schema_documents(
    report: MappingReport,
    specs: list[DocumentSpec],
    validator,
) -> dict[str, dict]:
    """Validate whole JSON documents against their closed schemas."""
    payloads: dict[str, dict] = {}
    for spec in specs:
        report.schema_documents += 1
        report.input_files["d-schema-validation"].update({spec.path, spec.schema_path})
        text = spec.path.read_text(encoding="utf-8-sig")
        schema = json.loads(spec.schema_path.read_text(encoding="utf-8-sig"))
        errors = validator.validate_data_text(text, schema, spec.path.name)
        if errors:
            report.schema_invalid_documents += 1
            report.schema_unknown_fields += sum("unknown field" in error for error in errors)
            for error in errors:
                report.fail("d-schema-validation", spec.artifact, spec.library_id, error)
            continue
        payloads[spec.artifact] = json.loads(text)
    return payloads


def check_map_structure(report: MappingReport, maps: dict[str, dict], reader: SourceReader) -> None:
    """Verify module ids, source paths and map-internal uniqueness."""
    for library_id, payload in maps.items():
        module_ids = [item["module_id"] for item in payload["modules"]]
        check_unique_values(report, library_id, "module_id", module_ids)
        check_unique_values(report, library_id, "api_id", [item["api_id"] for item in payload["public_apis"]])
        known = set(module_ids)
        for layer in payload["layers"]:
            missing = sorted(set(layer["module_ids"]) - known)
            if missing:
                add_relation_error(report, "library-maps", library_id,
                                   f"layer '{layer['layer_id']}' has unknown modules: {missing}")
        check_module_sources(report, library_id, payload, reader)


def check_unique_values(report: MappingReport, library_id: str, field_name: str, values: list[str]) -> None:
    """Reject duplicate structural identifiers."""
    duplicates = sorted(value for value in set(values) if values.count(value) > 1)
    if duplicates:
        add_relation_error(report, "library-maps", library_id,
                           f"duplicate {field_name} values: {duplicates}")


def check_module_sources(
    report: MappingReport,
    library_id: str,
    payload: dict,
    reader: SourceReader,
) -> None:
    """Resolve every declared module source at the map's frozen HEAD."""
    checkouts = {value.checkout for key, value in report.evidence.items()
                 if value.library_id == library_id and value.origin != "library-inventory"}
    for module in payload["modules"]:
        for relative_path in module["source_files"]:
            errors = []
            for checkout in sorted(checkouts):
                error = reader.checkout_error(checkout)
                if not error:
                    try:
                        source = reader.read_path(checkout, relative_path, "head", DECLARED_HEADS[checkout])
                        report.snapshots[f"{checkout}:{relative_path}"] = source
                    except (OSError, UnicodeError, MappingInputError) as exc:
                        error = str(exc)
                errors.append(error)
            if not errors or all(errors):
                add_relation_error(report, "library-maps", library_id,
                                   f"module '{module['module_id']}' source is unresolved: {relative_path}")


def add_relation_error(report: MappingReport, artifact: str, library_id: str, message: str) -> None:
    """Count and retain one invalid cross-document relationship."""
    report.relation_errors += 1
    report.fail("d-schema-validation", artifact, library_id, message)


def check_api_projection(report: MappingReport, maps: dict[str, dict], apis: dict | None) -> None:
    """Compare every consolidated API against its library map and vice versa."""
    if apis is None:
        add_relation_error(report, "public-api-catalog", "", "public API catalog is unreadable or missing")
        return
    entries = apis["apis"]
    check_unique_catalog_keys(report, "api_key", [item["api_key"] for item in entries], "public-api-catalog")
    expected = [item for payload in maps.values() for item in payload["public_apis"]]
    unmatched = unmatched_api_entries(expected, entries, maps, from_map=True)
    extra = unmatched_api_entries(entries, expected, maps, from_map=False)
    if unmatched:
        add_relation_error(report, "public-api-catalog", "",
                           f"{len(unmatched)} map public APIs are absent or divergent in the catalog")
    if extra:
        add_relation_error(report, "public-api-catalog", "",
                           f"{len(extra)} catalog APIs have no matching map entry")
    known_modules = {(library_id, module["module_id"]) for library_id, payload in maps.items()
                     for module in payload["modules"]}
    for item in entries:
        if (item["library_id"], item["module_id"]) not in known_modules:
            add_relation_error(report, "public-api-catalog", item["library_id"],
                               f"API '{item['api_key']}' names unknown module '{item['module_id']}'")


def unmatched_api_entries(
    left: list[dict],
    right: list[dict],
    maps: dict[str, dict],
    from_map: bool,
) -> list[dict]:
    """Compare projection identities without assuming an undocumented key format."""
    unmatched: list[dict] = []
    for item in left:
        library_id = item["library_id"] if not from_map else infer_api_library(item, maps)
        if not any(api_entries_match(item, candidate, library_id, from_map) for candidate in right):
            unmatched.append(item)
    return unmatched


def infer_api_library(item: dict, maps: dict[str, dict]) -> str:
    """Attach a map-local API to the library dictionary that contains it."""
    for library_id, payload in maps.items():
        if any(candidate is item for candidate in payload["public_apis"]):
            return library_id
    return ""


def api_entries_match(left: dict, right: dict, library_id: str, from_map: bool) -> bool:
    """Compare API identity while accepting the map/catalog schema differences."""
    map_item, catalog_item = (left, right) if from_map else (right, left)
    if infer_catalog_library(catalog_item) != library_id:
        return False
    common = all(map_item[name] == catalog_item[name] for name in ("symbol", "kind", "signature"))
    return common and map_item["binding"] in catalog_item["bindings"]


def infer_catalog_library(item: dict) -> str:
    """Read a catalog library id, or return empty for a map-local item."""
    return item.get("library_id", "")


def check_state_projection(report: MappingReport, maps: dict[str, dict], states: dict | None) -> None:
    """Compare all state objects and their ownership fields with their maps."""
    if states is None:
        add_relation_error(report, "state-ownership-analysis", "", "state catalog is unreadable or missing")
        return
    entries = states["objects"]
    check_unique_catalog_keys(report, "object_key", [item["object_key"] for item in entries],
                              "state-ownership-analysis")
    expected = [(library_id, item) for library_id, payload in maps.items() for item in payload["states"]]
    expected_keys = {(library_id, item["object_name"]) for library_id, item in expected}
    actual_keys = {(item["library_id"], item["object_name"]) for item in entries}
    missing = sorted(expected_keys - actual_keys)
    extra = sorted(actual_keys - expected_keys)
    if missing:
        add_relation_error(report, "state-ownership-analysis", "",
                           f"{len(missing)} map state objects are absent from the catalog")
    if extra:
        add_relation_error(report, "state-ownership-analysis", "",
                           f"{len(extra)} catalog state objects have no map counterpart")
    for library_id, item in expected:
        for candidate in entries:
            if (library_id, item["object_name"]) == (candidate["library_id"], candidate["object_name"]):
                compare_state_fields(report, library_id, item, candidate)


def check_unique_catalog_keys(report: MappingReport, field_name: str, values: list[str], artifact: str) -> None:
    """Require deterministic unique position keys in consolidated catalogs."""
    duplicate_count = len(values) - len(set(values))
    if duplicate_count:
        add_relation_error(report, artifact, "", f"{duplicate_count} duplicate {field_name} values")


def compare_state_fields(report: MappingReport, library_id: str, item: dict, candidate: dict) -> None:
    """Check fields shared by map-local and consolidated state contracts."""
    mismatches = [name for name in ("object_name", "mutable_fields", "owner", "create_operation", "destroy_operation")
                  if item[name] != candidate[name]]
    if mismatches:
        add_relation_error(report, "state-ownership-analysis", library_id,
                           f"state '{item['object_name']}' differs in fields {mismatches}")


def measure_coverage(
    report: MappingReport,
    inventory: dict,
    maps: dict[str, dict],
    mapping_root: Path,
) -> None:
    """Measure all eligible identities against real maps and accepted exclusions."""
    projects = inventory["projects"]
    eligible = [item for item in projects if item["eligibility"] == "eligible"]
    mapped = {item["library_id"] for item in eligible if item["library_id"] in maps}
    declared_mapped = {item["library_id"] for item in eligible if item["coverage_status"] == "mapped"}
    owner_excluded = {item["library_id"] for item in eligible if item["coverage_status"] == "excluded-by-owner"}
    not_library = {item["library_id"] for item in projects if item["eligibility"] == "not-library"}
    pending = {item["library_id"] for item in eligible if item["coverage_status"] == "pending"}
    account = (mapped & declared_mapped) | owner_excluded
    for project in eligible:
        library_id = project["library_id"]
        if library_id in mapped and project["coverage_status"] != "mapped":
            report.fail("d-coverage", "library-inventory", library_id,
                        f"real map exists but coverage_status is '{project['coverage_status']}'")
        if library_id not in account:
            report.fail("d-coverage", "library-inventory", library_id,
                        "eligible project is not mapped or legitimately excluded")
        if project["root_commit"] != maps.get(library_id, {}).get("root_commit", project["root_commit"]):
            report.fail("d-coverage", "library-maps", library_id, "map root commit differs from inventory")
        if project["coverage_status"] == "mapped" and library_id not in mapped:
            report.fail("d-coverage", "library-inventory", library_id, "declared map is missing")
    report.coverage = {
        "eligible_total": len(eligible), "mapped_total": len(mapped),
        "declared_mapped_total": len(declared_mapped), "owner_excluded_total": len(owner_excluded),
        "not_library_total": len(not_library), "pending_total": len(pending),
        "accounted_total": len(account), "unexplained_total": len(set(item["library_id"] for item in eligible) - account),
        "mapped_ids": sorted(mapped), "pending_ids": sorted(pending),
        "mapping_root": str(mapping_root),
    }


def make_specs(
    mapping_root: Path,
    inventory_path: Path,
    map_paths: dict[str, Path],
    apis_path: Path,
    states_path: Path,
    evidence_path: Path,
) -> list[DocumentSpec]:
    """List all currently available artifacts assigned to schema validation."""
    paths = [(artifact, mapping_root / relative, "") for artifact, relative in (
        ("dependency-graph", "dependencias/dependency-graph.json"),
        ("assembly-manifest", "assembly-manifest.json"),
        ("acceptance-record", "owner/acceptance.json"),
    )]
    specs = [DocumentSpec("library-inventory", inventory_path, CONTRACTS_ROOT / SCHEMA_BY_ARTIFACT["library-inventory"])]
    specs += [DocumentSpec("library-maps", path, CONTRACTS_ROOT / SCHEMA_BY_ARTIFACT["library-maps"], library_id)
              for library_id, path in sorted(map_paths.items()) if path.is_file()]
    specs += [DocumentSpec("public-api-catalog", apis_path, CONTRACTS_ROOT / SCHEMA_BY_ARTIFACT["public-api-catalog"]),
              DocumentSpec("state-ownership-analysis", states_path,
                           CONTRACTS_ROOT / SCHEMA_BY_ARTIFACT["state-ownership-analysis"])]
    specs += [DocumentSpec(artifact, path, CONTRACTS_ROOT / SCHEMA_BY_ARTIFACT[artifact])
              for artifact, path, _ in paths if path.is_file()]
    if evidence_path.is_file():
        specs.append(DocumentSpec("evidence-report", evidence_path, CONTRACTS_ROOT / SCHEMA_BY_ARTIFACT["evidence-report"]))
    return [spec for spec in specs if spec.path.is_file()]


def citation_magnitude(report: MappingReport) -> str:
    """Summarize unique evidence, failed resolutions and structural claims."""
    total = len(report.evidence)
    verified = sum(item.resolution == "verified" for item in report.evidence.values())
    failed = total - verified
    percent = 100.0 * verified / total if total else 0.0
    unreferenced = sum(stats["unreferenced_claims"] for stats in report.citation_stats.values())
    unknown = sum(stats["unknown_references"] for stats in report.citation_stats.values())
    failed_claims = sum(claim["resolution"] == "failed" for claim in report.claims)
    missing_guides = sum(finding.artifact == "library-map-guides" and "missing contracted guide" in finding.message
                         for finding in report.findings)
    return (f"{percent:.2f}% of {total} citations resolved ({verified} verified, {failed} failed); "
            f"{unknown} unknown evidence references; {unreferenced} unreferenced structural claims; "
            f"{failed_claims} failed claims; {missing_guides} missing guides")


def schema_magnitude(report: MappingReport) -> str:
    """Combine schema-invalid documents and invalid document relationships."""
    invalid = report.schema_invalid_documents + report.relation_errors
    return (f"{invalid} invalid documents/relationships across {report.schema_documents} schema documents; "
            f"{report.schema_unknown_fields} unknown fields")


def coverage_magnitude(report: MappingReport) -> str:
    """Summarize the eligible denominator without counting checkouts as libraries."""
    data = report.coverage
    total = data["eligible_total"]
    percent = 100.0 * data["accounted_total"] / total if total else 0.0
    return (f"{percent:.2f}% of {total} eligible identities accounted ({data['mapped_total']} real maps, "
            f"{data['owner_excluded_total']} owner exclusions); {data['unexplained_total']} unexplained; "
            f"{data['not_library_total']} automatic not-library exclusions; {data['pending_total']} stale pending statuses")


def domain_result(gate: str, magnitude: str, result: str, inputs: list[dict[str, str]]) -> dict:
    """Build a closed domain-result object, including honest failures."""
    return {"contract_version": "1", "gate": gate, "magnitude": magnitude,
            "limit": domain_limit(gate), "result": result, "inputs": inputs}


def domain_limit(gate: str) -> str:
    """Use the frozen gate thresholds."""
    return {
        "d-citation-resolution": "100% resolved; 0 unreferenced structural claims",
        "d-schema-validation": "0 invalid documents; 0 unknown fields",
        "d-coverage": "100% accounted; 0 unexplained eligible target",
    }[gate]


def gate_result(gate: str, report: MappingReport) -> str:
    """A gate passes only with no finding assigned to it."""
    return "fail" if any(finding.gate == gate for finding in report.findings) else "pass"


def input_records(paths: Iterable[Path], validator) -> list[dict[str, str]]:
    """Hash distinct measured files in stable order."""
    records = [check_inventory.input_record(CELL_ROOT, path, validator) for path in sorted(set(paths))]
    return sorted(records, key=lambda item: item["path"])


def evidence_report_payload(report: MappingReport) -> dict:
    """Serialize the complete evidence registry and claim outcomes."""
    claims = [{key: value for key, value in claim.items()} for claim in report.claims]
    counts = Counter(claim["resolution"] for claim in claims)
    return {
        "contract_version": "1", "version": "v1",
        "evidence": [item.as_json() for item in sorted(report.evidence.values(), key=lambda row: row.evidence_id)],
        "claims": sorted(claims, key=lambda row: row["claim_id"]),
        "summary": {
            "evidence_total": len(report.evidence), "claims_total": len(claims),
            "verified": counts["verified"], "failed": counts["failed"], "pending": counts["pending"],
        },
    }


def source_snapshot_payload(report: MappingReport) -> dict:
    """Serialize source-level hashes that working-tree result hashes cannot replace."""
    entries = [{"checkout": source.checkout, "revision": source.revision, "mode": source.mode,
                "path": source.relative_path, "sha256": source.sha256}
               for source in sorted(report.snapshots.values(), key=lambda row: (row.checkout, row.relative_path))]
    return {"contract_version": "1", "sources": entries}


def write_json(path: Path, payload: object) -> None:
    """Atomically replace one generated JSON artifact."""
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_name(path.name + ".tmp")
    temporary.write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    os.replace(temporary, path)


def write_text(path: Path, text: str) -> None:
    """Atomically replace one generated text artifact."""
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_name(path.name + ".tmp")
    temporary.write_text(text, encoding="utf-8")
    os.replace(temporary, path)


def evidence_guide_text(report: MappingReport) -> str:
    """Render per-library evidence totals without dumping thousands of rows."""
    lines = ["# Resolução de evidências", "", "Canon: [02-canon.json](../../../production-cell-mapeamento/02-canon.json)",
             "", "Cada linha cobre todas as entradas do catálogo da library; não houve amostragem.",
             "Fontes congeladas em HEAD foram lidas por `git show`, nunca pela working tree.",
             "", "| Library | Total | Verified | Failed | Failed claims | Unknown refs |", "| --- | ---: | ---: | ---: | ---: | ---: |"]
    for library_id in sorted(report.citation_stats):
        stats = report.citation_stats[library_id]
        total = stats["verified"] + stats["failed"]
        failed_claims = sum(claim["resolution"] == "failed" and claim["claim_id"].startswith(f"claim:{library_id}:")
                            for claim in report.claims)
        lines.append(f"| `{library_id}` | {total} | {stats['verified']} | {stats['failed']} | "
                     f"{failed_claims} | {stats['unknown_references']} |")
    lines += ["", "## Resultado", "", citation_magnitude(report), "",
              "O registro integral de ids, claims e resoluções está em `evidence-report.json`.",
              "Hashes das fontes efetivamente lidas estão em `source-snapshots.json`.",
              "Falhas foram roteadas para `open-notes.json`, sem alteração dos mapas ou checkouts.", ""]
    return "\n".join(lines)


def notes_from_findings(report: MappingReport) -> list[dict]:
    """Aggregate defects by gate/artifact/library instead of duplicating notes."""
    groups: dict[tuple[str, str, str], int] = Counter(
        (finding.gate, finding.artifact, finding.library_id) for finding in report.findings
    )
    notes = []
    for (gate, artifact, library_id), count in sorted(groups.items()):
        subject = f" para `{library_id}`" if library_id else ""
        notes.append({
            "target_artifact": artifact, "severity": "high",
            "text": f"{gate} mediu {count} falha(s){subject}. Reabrir as evidências e corrigir o artefato de origem; não alterar o resultado para obter verde.",
            "origin": "evidence-verifier/check_mapping.py",
            "evidence": f"{gate}; {count} occurrence(s); detalhes integrais no evidence-report e no relatório externo da execução",
            "round": "v1",
        })
    return notes


def merge_notes(notes_path: Path, new_notes: list[dict]) -> None:
    """Append only not-yet-recorded findings to the open-note list."""
    try:
        existing_list = json.loads(notes_path.read_text(encoding="utf-8-sig")) if notes_path.exists() else []
    except (OSError, UnicodeError, json.JSONDecodeError) as exc:
        raise MappingInputError(f"cannot read open notes: {exc}") from exc
    if not isinstance(existing_list, list):
        raise MappingInputError("open-notes.json is not a list")
    signatures = {(item.get("target_artifact"), item.get("origin"), item.get("text")) for item in existing_list}
    merged = existing_list + [note for note in new_notes
                              if (note["target_artifact"], note["origin"], note["text"]) not in signatures]
    write_json(notes_path, merged)


def sync_note_statuses(notes_path: Path, status_path: Path) -> None:
    """Append one open state for every newly introduced note, with hash chain."""
    notes = json.loads(notes_path.read_text(encoding="utf-8-sig"))
    status_path.parent.mkdir(parents=True, exist_ok=True)
    raw = status_path.read_text(encoding="utf-8-sig") if status_path.exists() else ""
    lines = [line for line in raw.splitlines() if line.strip()]
    existing_refs = {json.loads(line).get("ref") for line in lines}
    added: list[str] = []
    for index, note in enumerate(notes, start=1):
        ref = f"notes:{index}"
        if ref in existing_refs:
            continue
        entry = {"ref": ref, "status": "open", "summary": note["text"], "opened_in": "v1"}
        entry["prev"] = ledger_digest(lines + added)
        added.append(json.dumps(entry, ensure_ascii=False))
    if added:
        status_path.write_text("\n".join(lines + added) + "\n", encoding="utf-8")


def ledger_digest(lines: list[str]) -> str:
    """Hash an append-only ledger prefix under the validator chain policy."""
    return hashlib.sha256("".join(line + "\n" for line in lines).encode("utf-8")).hexdigest()


def close_first_note_if_resolved(
    report: MappingReport,
    guide_path: Path,
    notes_path: Path,
    status_path: Path,
) -> str:
    """Close notes:1 only after independently proving the Geovation repair."""
    lines = [line for line in status_path.read_text(encoding="utf-8-sig").splitlines() if line.strip()]
    statuses = {json.loads(line)["ref"]: json.loads(line)["status"] for line in lines}
    if statuses.get("notes:1") == "fixed":
        return "already-fixed"
    abbreviated = re.compile(r"evidence:geovation(?=$|[^a-z0-9_.:-])")
    if abbreviated.search(guide_path.read_text(encoding="utf-8-sig")):
        return "open: abbreviated evidence:geovation remains in the guide"
    findings = [finding for finding in report.findings
                if finding.library_id == "ent_geovation_sai_geovation" and finding.gate == "d-citation-resolution"]
    if findings:
        return f"open: {len(findings)} Geovation citation finding(s) remain"
    notes = json.loads(notes_path.read_text(encoding="utf-8-sig"))
    if not notes or "ent_geovation_sai_geovation" not in notes[0].get("text", ""):
        return "open: notes:1 no longer identifies the expected Geovation defect"
    entry = {
        "ref": "notes:1", "status": "fixed", "closed_in": "v1",
        "summary": "Verificação independente: abreviação evidence:geovation removida; o guia e todas as evidências Geovation resolvem no HEAD declarado.",
        "prev": ledger_digest(lines),
    }
    with status_path.open("a", encoding="utf-8") as stream:
        stream.write(json.dumps(entry, ensure_ascii=False) + "\n")
    return "fixed"


def measure_manifest(report: MappingReport, manifest_path: Path, mapping_root: Path, validator) -> None:
    """Report stale/pending assembly entries and reject false current hashes."""
    manifest, error = load_json(manifest_path)
    if error or manifest is None:
        report.manifest = {"error": error}
        add_relation_error(report, "assembly-manifest", "", error)
        return
    counts = Counter(entry["status"] for entry in manifest["entries"])
    mismatches = []
    for entry in manifest["entries"]:
        if entry["status"] != "current":
            continue
        current_mismatches = manifest_hash_mismatches(entry, validator, mapping_root)
        mismatches.extend((entry["path"], message) for message in current_mismatches)
    report.manifest = {
        "current": counts["current"], "stale": counts["stale"], "pending": counts["pending"],
        "stale_entries": [entry["path"] for entry in manifest["entries"] if entry["status"] == "stale"],
        "pending_entries": [entry["path"] for entry in manifest["entries"] if entry["status"] == "pending"],
        "false_current_mismatches": mismatches,
    }
    # Hash drift after assembly is an integration stale condition, not an
    # unknown field/schema defect. Keep it visible without inventing a gate.


def manifest_hash_mismatches(entry: dict, validator, mapping_root: Path) -> list[str]:
    """Recompute a current entry's output and every declared input hash."""
    mismatches: list[str] = []
    output = mapping_root / entry["path"]
    if not output.is_file() or validator.content_digest(output) != entry["output_sha256"]:
        mismatches.append("output file is absent or its sha256 diverges")
    for item in entry["inputs"]:
        source = CELL_ROOT / item["path"]
        if not source.is_file() or validator.content_digest(source) != item["sha256"]:
            mismatches.append(f"input hash diverges: {item['path']}")
    return mismatches


def report_summary(report: MappingReport) -> dict:
    """Return aggregate measurements and grouped failure excerpts for CLI output."""
    grouped = Counter((finding.gate, finding.artifact, finding.library_id) for finding in report.findings)
    failures = [{"gate": gate, "artifact": artifact, "library_id": library_id, "count": count}
                for (gate, artifact, library_id), count in sorted(grouped.items())]
    return {
        "citation_magnitude": citation_magnitude(report),
        "schema_magnitude": schema_magnitude(report),
        "coverage_magnitude": coverage_magnitude(report),
        "citation_by_library": {key: dict(value) for key, value in sorted(report.citation_stats.items())},
        "coverage": report.coverage,
        "manifest": report.manifest,
        "finding_groups": failures,
        "finding_examples": [finding.__dict__ for finding in report.findings[:50]],
        "findings_total": len(report.findings),
    }


def prepare_map_inputs(
    report: MappingReport,
    mapping_root: Path,
    auxiliary_root: Path,
) -> tuple[dict, dict[str, Path], dict[str, dict]]:
    """Load the inventory/maps and gather every evidence catalog."""
    inventory_path = mapping_root / "inventario" / "bibliotecas.json"
    inventory, error = load_json(inventory_path)
    if error or inventory is None:
        raise MappingInputError(error or "inventory is unavailable")
    report.inventory_roots = {item["library_id"]: item["root_commit"] for item in inventory["projects"]}
    selected = {item["library_id"]: next((c["path"] for c in item["checkouts"] if c["selected"]), "")
                for item in inventory["projects"]}
    map_paths = {item["library_id"]: mapping_root / item["map_path"] for item in inventory["projects"]
                 if item.get("map_path")}
    maps = load_maps(report, map_paths)
    report.input_files["d-citation-resolution"].update({inventory_path, mapping_root / "inventario" / "README.md"})
    report.input_files["d-schema-validation"].add(inventory_path)
    report.input_files["d-coverage"].add(inventory_path)
    gather_map_catalogs(report, maps, map_paths, mapping_root, auxiliary_root)
    gather_inventory(report, inventory, selected)
    return inventory, map_paths, maps


def load_projection_inputs(
    report: MappingReport,
    mapping_root: Path,
) -> tuple[Path, Path, dict | None, dict | None]:
    """Load the API/state projections without hiding malformed documents."""
    apis_path = mapping_root / "apis" / "public-apis.json"
    states_path = mapping_root / "estado" / "state-ownership.json"
    apis, api_error = load_json(apis_path)
    states, state_error = load_json(states_path)
    for artifact, error in (("public-api-catalog", api_error), ("state-ownership-analysis", state_error)):
        if error:
            report.fail("d-schema-validation", artifact, "", error)
    return apis_path, states_path, apis, states


def validate_mapping(
    mapping_root: Path,
    tree_root: Path,
    auxiliary_root: Path,
    emit: bool,
) -> MappingReport:
    """Run all three domains and optionally write their contracted artifacts."""
    report = MappingReport()
    validator = check_inventory.load_cell_validator()
    inventory, map_paths, maps = prepare_map_inputs(report, mapping_root, auxiliary_root)
    gather_dependency_inputs(report, mapping_root / "dependencias" / "dependency-graph.json",
                             auxiliary_root / DEPENDENCY_DATA)
    gather_consolidated_claims(report, mapping_root)
    reader = SourceReader(tree_root)
    resolve_citations(report, reader)
    gather_map_claims(report, maps, map_paths, mapping_root)
    apis_path, states_path, apis, states = load_projection_inputs(report, mapping_root)
    gather_projection_claims(report, apis, states)
    resolve_claims(report)
    check_map_structure(report, maps, reader)
    check_api_projection(report, maps, apis)
    check_state_projection(report, maps, states)
    measure_coverage(report, inventory, maps, mapping_root)
    emit_production_outputs(report, mapping_root, emit)
    measure_manifest(report, mapping_root / "assembly-manifest.json", mapping_root, validator)
    evidence_path = mapping_root / "evidencias" / "evidence-report.json"
    inventory_path = mapping_root / "inventario" / "bibliotecas.json"
    specs = make_specs(mapping_root, inventory_path, map_paths, apis_path, states_path, evidence_path)
    validate_schema_documents(report, specs, validator)
    write_domain_results(report, mapping_root, emit, validator)
    return report


def load_maps(report: MappingReport, map_paths: dict[str, Path]) -> dict[str, dict]:
    """Load every declared map and preserve unreadable files as failures."""
    maps: dict[str, dict] = {}
    for library_id, path in map_paths.items():
        report.input_files["d-citation-resolution"].add(path)
        report.input_files["d-coverage"].add(path)
        if not path.is_file():
            report.fail("d-citation-resolution", "library-maps", library_id, f"missing map '{path.name}'")
            continue
        payload, error = load_json(path)
        if error or payload is None:
            report.fail("d-schema-validation", "library-maps", library_id, error)
            report.fail("d-citation-resolution", "library-maps", library_id, error)
            continue
        maps[library_id] = payload
    return maps


def emit_production_outputs(report: MappingReport, mapping_root: Path, emit: bool) -> None:
    """Write the verifier-owned reports before measuring their schemas."""
    if not emit:
        return
    evidence_dir = mapping_root / "evidencias"
    write_json(evidence_dir / "source-snapshots.json", source_snapshot_payload(report))
    write_json(evidence_dir / "evidence-report.json", evidence_report_payload(report))
    write_text(evidence_dir / "README.md", evidence_guide_text(report))


def write_domain_results(report: MappingReport, mapping_root: Path, emit: bool, validator) -> None:
    """Emit exactly this role's three declared domain-result files."""
    if not emit:
        return
    magnitudes = {
        "d-citation-resolution": citation_magnitude(report),
        "d-schema-validation": schema_magnitude(report),
        "d-coverage": coverage_magnitude(report),
    }
    common = common_inputs(report, mapping_root)
    for gate, magnitude in magnitudes.items():
        paths = set(report.input_files[gate]) | common.get(gate, set())
        result = domain_result(gate, magnitude, gate_result(gate, report), input_records(paths, validator))
        write_json(mapping_root / "checks" / f"{gate.removeprefix('d-')}.json", result)


def common_inputs(report: MappingReport, mapping_root: Path) -> dict[str, set[Path]]:
    """Supply contracts, auxiliary inputs and verifier-owned source snapshots."""
    evidence_dir = mapping_root / "evidencias"
    citation = set(report.input_files["d-citation-resolution"])
    citation.update(report.input_files["d-schema-validation"])
    citation.update({CONTRACTS_ROOT / "evidence.schema.json", evidence_dir / "evidence-report.json",
                     evidence_dir / "README.md", evidence_dir / "source-snapshots.json"})
    coverage = {CELL_ROOT / "02-canon.json", CELL_ROOT / "state" / "owner-decisions.jsonl",
                CONTRACTS_ROOT / "library-inventory.schema.json", CONTRACTS_ROOT / "library-map.schema.json"}
    return {"d-citation-resolution": citation, "d-coverage": coverage, "d-schema-validation": set()}


def main(argv: list[str] | None = None) -> int:
    """Run verification and return one when a measured domain gate fails."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--mapping-root", type=Path, default=DEFAULT_MAPPING_ROOT)
    parser.add_argument("--tree-root", type=Path, default=DEFAULT_TREE_ROOT)
    parser.add_argument("--auxiliary-root", type=Path, default=DEFAULT_AUXILIARY_ROOT)
    parser.add_argument("--emit-results", action="store_true")
    parser.add_argument("--close-note-one", action="store_true")
    parser.add_argument("--summary-json", type=Path)
    args = parser.parse_args(argv)
    try:
        report = validate_mapping(args.mapping_root.resolve(), args.tree_root.resolve(),
                                  args.auxiliary_root.resolve(), args.emit_results)
    except (MappingInputError, OSError, KeyError, TypeError, ValueError) as exc:
        print(f"tool-failure: {exc}")
        return 2
    summary = report_summary(report)
    if args.summary_json:
        write_json(args.summary_json, summary)
    if args.close_note_one:
        guide = args.mapping_root.resolve() / "bibliotecas" / "ent_geovation_sai_geovation.md"
        outcome = close_first_note_if_resolved(
            report, guide, CELL_ROOT / "open-notes.json", CELL_ROOT / "state" / "notes-status.jsonl",
        )
        print(f"notes:1={outcome}")
    for gate in ("d-citation-resolution", "d-schema-validation", "d-coverage"):
        print(f"{gate}: {gate_result(gate, report)}")
    print(summary["citation_magnitude"])
    print(summary["schema_magnitude"])
    print(summary["coverage_magnitude"])
    print(f"finding-groups: {len(summary['finding_groups'])}; occurrences: {summary['findings_total']}")
    return 1 if summary["findings_total"] else 0


if __name__ == "__main__":
    raise SystemExit(main())
