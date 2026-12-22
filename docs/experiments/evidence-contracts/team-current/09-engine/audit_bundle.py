#!/usr/bin/env python3
"""Measure and freeze declared audit inputs as regular, self-contained files."""

from __future__ import annotations

import argparse
from dataclasses import dataclass
import json
import os
from pathlib import Path, PurePosixPath
import stat
import subprocess
import sys
from typing import Callable, Iterable

CELL_ROOT = Path(__file__).resolve().parents[1]
VALIDATOR_ROOT = CELL_ROOT / "08-validator"
if str(VALIDATOR_ROOT) not in sys.path:
    sys.path.insert(0, str(VALIDATOR_ROOT))

from check_mapping import (
    MappingInputError,
    SourceReader,
    SourceText,
    WORKING_EVIDENCE_IDS,
    decode_source,
    run_command,
    source_digest,
)
from content_identity import CONTENT_IDENTITY_POLICY, content_digest_bytes

CONTRACT_VERSION = "1"
DEFAULT_BYTE_BUDGET = 268435456
UNKNOWN_REVISION = "unknown"
SOURCE_KINDS = frozenset({"source", "instrument", "contract", "map-input"})
AUDIT_SCHEMA_NAME = "audit-manifest.schema.json"
ROOTS_SCHEMA_NAME = "bundle-roots.schema.json"
EXCLUDED_DIRECTORIES = frozenset({"__pycache__", ".pytest_cache", "domain-fixtures"})
REVIEW_TEST_INPUTS = frozenset({
    "08-validator/test_check_mapping.py",
    "09-engine/test_audit_bundle.py",
    "09-engine/test_replay.py",
})
INVENTORY_EVIDENCE_PREFIX = "evidence:inventory:"
WORKING_BUNDLE_DIRECTORY = ".working"
ROOT_INPUT_NAMES = frozenset({
    "01-brief.md", "02-canon.json", "03-artifacts.json", "06-gates.md",
    "07-rubric.md", "07-rubric.sha256", "layout.json", "open-notes.json", "priors.json",
})
CELL_INPUT_DIRECTORIES = ("04-roles", "05-contracts", "08-validator", "09-engine", "state")
HeadReader = Callable[[str, str, str], bytes]
WorkingReader = Callable[[str, str, str], bytes]
IDENTITY_FIELDS = (
    "id", "kind", "source_root", "source_revision", "path", "bundle_path", "mode", "sha256", "bytes",
)


class AuditSourceError(ValueError):
    """A declared audit input is missing, ambiguous or unsafe."""


class AuditDigestMismatch(AuditSourceError):
    """Measured bytes differ from their declared canonical identity."""


class AuditBudgetExceeded(AuditSourceError):
    """The fully measured payload exceeds the configured byte budget."""

    def __init__(self, measured_bytes: int, byte_budget: int) -> None:
        self.measured_bytes = measured_bytes
        self.byte_budget = byte_budget
        super().__init__(f"measured {measured_bytes} bytes exceed budget {byte_budget}")


@dataclass(frozen=True)
class MeasuredBlob:
    """One completely measured payload and its closed provenance identity."""

    data: bytes
    bundle_path: str
    identity: dict
    executable: bool = False


def safe_logical_path(value: str, label: str) -> str:
    """Reject absolute, escaping, empty and non-portable bundle paths."""
    path = PurePosixPath(value)
    if not value or "\\" in value or path.is_absolute() or ".." in path.parts:
        raise AuditSourceError(f"unsafe {label}: {value!r}")
    if any(part in ("", ".") for part in path.parts):
        raise AuditSourceError(f"ambiguous {label}: {value!r}")
    return path.as_posix()


def valid_revision(revision: str) -> bool:
    """Accept only an immutable non-zero commit or an explicitly unknown version."""
    if revision == UNKNOWN_REVISION:
        return True
    return (len(revision) == 40 and revision != "0" * 40
            and all(character in "0123456789abcdef" for character in revision))


def normalized_record(record: dict) -> dict:
    """Copy a source declaration while validating its closed input fields."""
    normalized = {name: record[name] for name in (
        "id", "kind", "source_root", "source_revision", "path", "mode", "sha256"
    )}
    if normalized["kind"] not in SOURCE_KINDS or normalized["mode"] not in {"head", "working"}:
        raise AuditSourceError(f"unknown source kind or mode: {normalized}")
    if not valid_revision(normalized["source_revision"]):
        raise AuditSourceError(f"ambiguous source revision: {normalized['source_revision']}")
    safe_logical_path(normalized["source_root"], "source root")
    safe_logical_path(normalized["path"], "source path")
    bundle_path = record.get("bundle_path")
    if bundle_path is None:
        bundle_path = f"{normalized['source_root']}/{normalized['path']}"
        if normalized["kind"] == "source":
            bundle_path = f"sources/{normalized['source_root']}/{normalized['path']}"
    normalized["bundle_path"] = safe_logical_path(bundle_path, "bundle path")
    normalized["executable"] = bool(record.get("executable", False))
    return normalized


def prevalidate_records(records: Iterable[dict]) -> list[dict]:
    """Validate every identity and reject collisions before consuming any bytes."""
    normalized = [normalized_record(record) for record in records]
    identities = [record["id"] for record in normalized]
    paths = [record["bundle_path"] for record in normalized]
    if len(set(identities)) != len(identities):
        raise AuditSourceError("duplicate identity in source declarations")
    if len(set(paths)) != len(paths):
        raise AuditSourceError("duplicate bundle path in source declarations")
    return sorted(normalized, key=lambda row: (row["bundle_path"], row["id"]))


def read_declared_bytes(
    record: dict,
    head_reader: HeadReader,
    working_reader: WorkingReader,
    working_allowlist: frozenset[str],
) -> bytes:
    """Read exactly one provenance backend, never falling back to another root."""
    arguments = (record["source_root"], record["path"], record["source_revision"])
    try:
        if record["mode"] == "head":
            if record["source_revision"] == UNKNOWN_REVISION:
                raise AuditSourceError(f"HEAD source has unknown revision: {record['id']}")
            return head_reader(*arguments)
        if record["id"] not in working_allowlist:
            raise AuditSourceError(f"working source is not allowlisted: {record['id']}")
        return working_reader(*arguments)
    except AuditSourceError:
        raise
    except (OSError, MappingInputError, subprocess.SubprocessError) as exc:
        raise AuditSourceError(f"cannot measure {record['id']}: {exc}") from exc


def measured_identity(record: dict, data: bytes) -> dict:
    """Return the exact closed per-file schema with measured size and digest."""
    actual_digest = content_digest_bytes(data)
    declared_digest = record["sha256"]
    if declared_digest and declared_digest != actual_digest:
        raise AuditDigestMismatch(f"digest mismatch for {record['id']}")
    identity = {name: record[name] for name in IDENTITY_FIELDS if name in record}
    identity["sha256"] = actual_digest
    identity["bytes"] = len(data)
    return identity


def measured_total(measured: Iterable[MeasuredBlob], byte_budget: int) -> int:
    """Measure the raw payload total and reject a deficit before output creation."""
    total = sum(len(blob.data) for blob in measured)
    if byte_budget < 1:
        raise AuditSourceError(f"invalid byte budget: {byte_budget}")
    if total > byte_budget:
        raise AuditBudgetExceeded(total, byte_budget)
    return total


def measure_sources(
    records: Iterable[dict],
    head_reader: HeadReader,
    working_reader: WorkingReader,
    working_allowlist: Iterable[str] | None = None,
) -> list[MeasuredBlob]:
    """Read and size every declared input before the freezer writes anything."""
    allowed = frozenset(WORKING_EVIDENCE_IDS if working_allowlist is None else working_allowlist)
    measured = []
    for record in prevalidate_records(records):
        data = read_declared_bytes(record, head_reader, working_reader, allowed)
        identity = measured_identity(record, data)
        measured.append(MeasuredBlob(data, record["bundle_path"], identity, record["executable"]))
    return measured


def validate_measured(measured: Iterable[MeasuredBlob]) -> list[MeasuredBlob]:
    """Verify in-memory blobs independently before the first filesystem write."""
    blobs = list(measured)
    identities = [blob.identity.get("id") for blob in blobs]
    paths = [blob.bundle_path for blob in blobs]
    if len(set(identities)) != len(identities):
        raise AuditSourceError("duplicate identity in measured blobs")
    if len(set(paths)) != len(paths):
        raise AuditSourceError("duplicate bundle path in measured blobs")
    for blob in blobs:
        safe_logical_path(blob.bundle_path, "bundle path")
        expected = content_digest_bytes(blob.data)
        if blob.identity.get("sha256") != expected or blob.identity.get("bytes") != len(blob.data):
            raise AuditDigestMismatch(f"measured identity differs for {blob.identity.get('id')}")
    return sorted(blobs, key=lambda blob: blob.bundle_path)


def working_deltas(blobs: Iterable[MeasuredBlob]) -> list[dict]:
    """Group explicit working-byte deltas while retaining each base revision."""
    rows = [blob.identity for blob in blobs if blob.identity["mode"] == "working"]
    return [{
        "id": row["id"], "source_root": row["source_root"], "path": row["path"],
        "base_revision": row["source_revision"], "working_sha256": row["sha256"],
    } for row in sorted(rows, key=lambda item: item["id"])]


def manifest_payload(blobs: list[MeasuredBlob], byte_budget: int) -> dict:
    """Build a deterministic manifest solely from fully measured inputs."""
    files = [{name: blob.identity[name] for name in IDENTITY_FIELDS} for blob in blobs]
    instrument_digests = {
        blob.identity["id"]: blob.identity["sha256"]
        for blob in blobs if blob.identity["kind"] == "instrument"
    }
    return {
        "contract_version": CONTRACT_VERSION,
        "digest_policy": CONTENT_IDENTITY_POLICY,
        "byte_budget": byte_budget,
        "total_bytes": sum(row["bytes"] for row in files),
        "regular_file_count": len(files),
        "instrument_digests": instrument_digests,
        "working_deltas": working_deltas(blobs),
        "files": files,
    }


def require_new_output(output_root: Path) -> None:
    """Refuse existing or symlinked output targets before creating anything."""
    if output_root.is_symlink() or output_root.exists():
        raise AuditSourceError(f"output root exists or is a symlink: {output_root}")
    if output_root.parent.absolute() != output_root.parent.resolve():
        raise AuditSourceError(f"output parent contains a symlink: {output_root.parent}")


def write_regular_file(path: Path, data: bytes, executable: bool = False) -> None:
    """Create one new regular file without links or replacement."""
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("xb") as stream:
        stream.write(data)
    if executable:
        path.chmod(0o755)
    if path.is_symlink() or not stat.S_ISREG(path.lstat().st_mode):
        raise AuditSourceError(f"bundle payload is not a regular file: {path}")


def json_bytes(payload: dict) -> bytes:
    """Serialize deterministic UTF-8/LF contract documents."""
    return (json.dumps(payload, ensure_ascii=False, indent=2) + "\n").encode("utf-8")


def write_json(path: Path, payload: dict) -> None:
    """Write deterministic JSON into an already selected evidence location."""
    path.write_bytes(json_bytes(payload))


def bundle_roots_payload(blobs: list[MeasuredBlob]) -> dict:
    """Declare only bundle-relative logical roots and grouped replay auxiliaries."""
    allowlist = sorted({
        blob.identity["id"] for blob in blobs
        if blob.identity["kind"] == "source" and (
            blob.identity["id"] in WORKING_EVIDENCE_IDS
            or blob.identity["id"].startswith(INVENTORY_EVIDENCE_PREFIX)
        )
    })
    return {
        "contract_version": CONTRACT_VERSION,
        "roots": {"cell": "cell", "mapping": "mapping", "tree": "sources",
                  "sources": "sources", "auxiliary": "aux", "bin": "bin"},
        "auxiliary": {
            "python_path": ["cell/08-validator", "cell/09-engine"],
            "git_path": "bin",
            "path_resolver": "cell/09-engine/audit_bundle.py",
            "working_allowlist": allowlist,
        },
    }


def build_audit_bundle(
    measured: Iterable[MeasuredBlob], output_root: Path, byte_budget: int
) -> dict:
    """Freeze pre-measured bytes under budget, then emit closed root contracts."""
    blobs = validate_measured(measured)
    measured_total(blobs, byte_budget)
    require_new_output(Path(output_root))
    output = Path(output_root)
    output.mkdir()
    for blob in blobs:
        write_regular_file(output / blob.bundle_path, blob.data, blob.executable)
    manifest = manifest_payload(blobs, byte_budget)
    schema = (CELL_ROOT / "05-contracts" / AUDIT_SCHEMA_NAME).read_bytes()
    write_regular_file(output / AUDIT_SCHEMA_NAME, schema)
    write_regular_file(output / "audit-manifest.json", json_bytes(manifest))
    write_regular_file(output / "bundle-roots.json", json_bytes(bundle_roots_payload(blobs)))
    return manifest


def read_bundle_json(root: Path, relative_path: str) -> dict:
    """Read one non-symlink regular JSON document from inside a bundle."""
    safe_logical_path(relative_path, "bundle metadata path")
    path = root / relative_path
    if path.is_symlink() or not path.is_file():
        raise AuditSourceError(f"missing regular bundle metadata: {relative_path}")
    payload = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(payload, dict):
        raise AuditSourceError(f"bundle metadata is not an object: {relative_path}")
    return payload


class BundleSourceReader:
    """Resolve SourceText exclusively from manifest-declared frozen payloads."""

    def __init__(self, bundle_root: Path) -> None:
        self.bundle_root = Path(bundle_root).resolve()
        manifest = read_bundle_json(self.bundle_root, "audit-manifest.json")
        self.sources = {
            (row["source_root"], row["path"], row["mode"], row["source_revision"]): row
            for row in manifest["files"] if row["kind"] == "source"
        }

    def checkout_error(self, checkout: str) -> str:
        """Accept only checkouts represented by frozen sources, never run Git."""
        if any(key[0] == checkout for key in self.sources):
            return ""
        return f"checkout '{checkout}' has no declared source in the bundle"

    def read_evidence(self, evidence) -> tuple[SourceText | None, str]:
        """Read one evidence record at its declared revision and explicit mode."""
        mode = "working" if evidence.evidence_id in WORKING_EVIDENCE_IDS else "head"
        revision = evidence.revision or evidence.root_commit
        relative_path = evidence.citation.rsplit(":", 1)[0]
        try:
            source = self.read_path(evidence.checkout, relative_path, mode, revision)
        except (OSError, UnicodeError, MappingInputError, AuditSourceError) as exc:
            return None, str(exc)
        return source, ""

    def inventory_identity(self, checkout: str, relative_path: str) -> dict:
        """Resolve the working-checkout inventory alias to one frozen declaration."""
        matches = [row for key, row in self.sources.items()
                   if key[0] == checkout and key[1] == relative_path and key[2] == "working"]
        if len(matches) != 1:
            raise AuditSourceError(f"inventory source is not uniquely declared: {checkout}/{relative_path}")
        return matches[0]

    def read_path(self, checkout: str, relative_path: str, mode: str, revision: str) -> SourceText:
        """Read the exact declared source without Git or working-tree fallback."""
        safe_logical_path(relative_path, "source path")
        key = (checkout, relative_path, mode, revision)
        if key in self.sources:
            identity = self.sources[key]
        elif mode == "working-tree" and revision == "working-tree":
            identity = self.inventory_identity(checkout, relative_path)
        else:
            raise AuditSourceError(f"source is not declared in the bundle: {key}")
        return self.read_identity(identity, checkout, relative_path, mode, revision)

    def read_identity(
        self, identity: dict, checkout: str, relative_path: str, mode: str, revision: str
    ) -> SourceText:
        """Verify one frozen file immediately before decoding its bytes."""
        path = self.bundle_root / identity["bundle_path"]
        if path.is_symlink() or not path.is_file():
            raise AuditSourceError(f"missing regular bundle source: {identity['bundle_path']}")
        path.resolve().relative_to(self.bundle_root)
        data = path.read_bytes()
        if len(data) != identity["bytes"] or content_digest_bytes(data) != identity["sha256"]:
            raise AuditDigestMismatch(f"frozen source differs: {identity['bundle_path']}")
        return SourceText(
            decode_source(data), source_digest(data), mode, checkout, revision, relative_path
        )


def scanned_regular_files(root: Path) -> list[Path]:
    """Enumerate regular input files, rejecting symlinks within scanned material."""
    selected = []
    for directory, dirnames, filenames in os.walk(root, followlinks=False):
        dirnames[:] = sorted(name for name in dirnames if name not in EXCLUDED_DIRECTORIES)
        for name in dirnames + filenames:
            path = Path(directory) / name
            if path.is_symlink():
                raise AuditSourceError(f"symlink in declared audit material: {path}")
        for name in sorted(filenames):
            path = Path(directory) / name
            if stat.S_ISREG(path.lstat().st_mode):
                selected.append(path)
    return selected


# Local auxiliary declarations below are explicitly allowlisted by their caller.

def local_record(path: Path, checkout: Path, source_root: str, bundle_root: str, kind: str) -> dict:
    """Declare a working auxiliary file relative to an arbitrary local checkout."""
    data = path.read_bytes()
    relative = path.relative_to(checkout).as_posix()
    return {
        "id": f"{kind}:{bundle_root}/{relative}", "kind": kind,
        "source_root": source_root, "source_revision": UNKNOWN_REVISION,
        "path": relative, "bundle_path": f"{bundle_root}/{relative}", "mode": "working",
        "sha256": content_digest_bytes(data),
        "executable": bool(path.stat().st_mode & stat.S_IXUSR),
    }


def excluded_cell_file(relative: str) -> bool:
    """Exclude generated files while retaining declared review test materials."""
    if relative in REVIEW_TEST_INPUTS:
        return False
    name = PurePosixPath(relative).name
    return name.startswith("test_") or name.endswith(".pyc") or name == "report.md"


def collect_cell_records(cell_root: Path) -> list[dict]:
    """Collect only checker/helper/config/state files required by the frozen cell."""
    paths = [cell_root / name for name in sorted(ROOT_INPUT_NAMES) if (cell_root / name).exists()]
    for directory in CELL_INPUT_DIRECTORIES:
        if (cell_root / directory).is_dir():
            paths.extend(scanned_regular_files(cell_root / directory))
    records = []
    for path in sorted(set(paths)):
        relative = path.relative_to(cell_root).as_posix()
        if excluded_cell_file(relative):
            continue
        kind = "contract" if relative.startswith("05-contracts/") else "instrument"
        records.append(local_record(path, cell_root, "cell", "cell", kind))
    return records


def collect_directory_records(root: Path, logical_root: str, kind: str) -> list[dict]:
    """Freeze every declared small map or auxiliary input, never a whole checkout."""
    return [local_record(path, root, logical_root, logical_root, kind)
            for path in scanned_regular_files(root)]


def collect_fixture_metadata_records(tree_root: Path) -> list[dict]:
    """Keep fake-Git identity metadata beside frozen sources, not source worktrees."""
    records = []
    bin_root = tree_root.parent / "bin"
    if bin_root.is_dir():
        records.extend(collect_directory_records(bin_root, "bin", "instrument"))
    for checkout in sorted(path for path in tree_root.iterdir() if path.is_dir()):
        for name in (".fixture-identity.json", ".head-manifest.json"):
            path = checkout / name
            if path.exists():
                records.append(local_record(
                    path, checkout, f"sources/{checkout.name}", f"sources/{checkout.name}", "instrument"
                ))
    return records


def source_bundle_path(checkout: str, path: str, mode: str) -> str:
    """Keep mutable working bytes physically distinct from their immutable BASE."""
    working_directory = f"{WORKING_BUNDLE_DIRECTORY}/" if mode == "working" else ""
    return f"sources/{checkout}/{working_directory}{path}"


def evidence_source_record(row: dict, default_checkout: str = "") -> dict:
    """Translate one mapper/handoff evidence row into a unique HEAD/working input."""
    checkout = row.get("checkout") or default_checkout
    mode = "working" if row["mode"] == "working-tree" else row["mode"]
    path = row["citation"].rsplit(":", 1)[0]
    return {
        "id": row["evidence_id"], "kind": "source", "source_root": checkout,
        "source_revision": row["revision"], "path": path, "mode": mode,
        "bundle_path": source_bundle_path(checkout, path, mode), "sha256": row["sha256"],
    }


def source_records_from_json(path: Path) -> list[dict]:
    """Collect declared source rows from one catalog, handoff or snapshot shape."""
    payload = json.loads(path.read_text(encoding="utf-8"))
    if path.name == "source-snapshots.json":
        return [dict(row, id=f"source:{row['checkout']}:{row['path']}", kind="source",
                         source_root=row["checkout"], source_revision=row["revision"],
                         bundle_path=source_bundle_path(row["checkout"], row["path"], row["mode"]))
                for row in payload.get("sources", []) if row["mode"] == "head"]
    if path.name.endswith(".dependency-evidence.json"):
        return [evidence_source_record(row, payload["origin"]["checkout"])
                for row in payload.get("records", [])]
    return [evidence_source_record(row) for row in payload.get("evidence", [])]


def merge_source_records(records: Iterable[dict]) -> list[dict]:
    """Deduplicate repeated citations by path while rejecting provenance conflicts."""
    merged = {}
    for record in records:
        key = record["bundle_path"]
        if key in merged:
            previous = merged[key]
            comparable = ("mode", "source_revision", "sha256")
            if any(previous[name] != record[name] for name in comparable):
                raise AuditSourceError(f"conflicting source declarations for {key}")
            if record["id"] in WORKING_EVIDENCE_IDS:
                previous["id"] = record["id"]
        else:
            merged[key] = record
    return sorted(merged.values(), key=lambda row: row["bundle_path"])


def inventory_source_record(project: dict, item: dict, index: int) -> dict:
    """Declare one inventory citation from its selected working checkout."""
    checkout = next(row["path"] for row in project["checkouts"] if row["selected"])
    relative_path = item["citation"].rsplit(":", 1)[0]
    return {
        "id": f"{INVENTORY_EVIDENCE_PREFIX}{project['library_id']}:{index}",
        "kind": "source", "source_root": checkout,
        "source_revision": item["root_commit"], "path": relative_path, "mode": "working",
        "bundle_path": source_bundle_path(checkout, relative_path, "working"), "sha256": "",
    }


def collect_inventory_source_records(mapping_root: Path) -> list[dict]:
    """Freeze inventory evidence used by its distinct working-checkout reader."""
    inventory_path = mapping_root / "inventario" / "bibliotecas.json"
    payload = json.loads(inventory_path.read_text(encoding="utf-8"))
    return [
        inventory_source_record(project, item, index)
        for project in payload["projects"]
        for index, item in enumerate(project["evidence"], start=1)
    ]


def collect_source_records(mapping_root: Path) -> list[dict]:
    """Read only machine-declared evidence sources, including handoff payloads."""
    candidates = sorted((mapping_root / "evidencias" / "catalogs").glob("*.json"))
    candidates += sorted((mapping_root / "handoffs").glob("*.dependency-evidence.json"))
    snapshots = mapping_root / "evidencias" / "source-snapshots.json"
    if snapshots.is_file():
        candidates.append(snapshots)
    rows = [record for path in candidates for record in source_records_from_json(path)]
    rows += collect_inventory_source_records(mapping_root)
    return merge_source_records(rows)


def collect_input_records(
    cell_root: Path, mapping_root: Path, tree_root: Path, auxiliary_root: Path
) -> list[dict]:
    """Declare all and only the small replay sources, instruments and map payloads."""
    records = collect_source_records(mapping_root)
    records += collect_cell_records(cell_root)
    records += collect_directory_records(mapping_root, "mapping", "map-input")
    records += collect_directory_records(auxiliary_root, "aux", "map-input")
    records += collect_fixture_metadata_records(tree_root)
    return prevalidate_records(records)


def regular_working_path(roots: dict[str, Path], checkout: str, relative_path: str) -> Path:
    """Resolve a declared logical auxiliary root or a real evidence checkout."""
    if checkout not in roots:
        raise AuditSourceError(f"working input has no declared root: {checkout}")
    root = roots[checkout].resolve()
    candidate = root / relative_path
    if candidate.is_symlink():
        raise AuditSourceError(f"working input is a symlink: {candidate}")
    path = candidate.resolve()
    path.relative_to(root)
    if not path.is_file():
        raise AuditSourceError(f"working input is not a regular file: {path}")
    return path


def logical_working_roots(args: argparse.Namespace) -> dict[str, Path]:
    """Map portable logical names to original roots only during measurement."""
    roots = {"cell": args.cell_root, "mapping": args.mapping_root,
             "aux": args.auxiliary_root, "bin": args.tree_root.parent / "bin"}
    for checkout in args.tree_root.iterdir():
        if checkout.is_dir():
            roots[f"sources/{checkout.name}"] = checkout
            roots[checkout.name] = checkout
    return roots


def regular_working_reader(
    roots: dict[str, Path], checkout: str, relative_path: str, revision: str
) -> bytes:
    """Read an explicitly allowed working file only when it is a regular file."""
    return regular_working_path(roots, checkout, relative_path).read_bytes()


def git_runner(executable: str) -> Callable[..., subprocess.CompletedProcess]:
    """Pin the Git boundary, including the small fixture's explicit fake runner."""
    def runner(argv: list[str]) -> subprocess.CompletedProcess:
        return run_command([executable, *argv[1:]])
    return runner


def grouped_totals(blobs: list[MeasuredBlob], field: str) -> dict:
    """Measure exact regular-file and byte counts grouped by kind or mode."""
    result = {}
    for value in sorted({blob.identity[field] for blob in blobs}):
        group = [blob for blob in blobs if blob.identity[field] == value]
        result[value] = {"regular_file_count": len(group),
                         "total_bytes": sum(len(blob.data) for blob in group)}
    return result


def preflight_payload(blobs: list[MeasuredBlob], byte_budget: int) -> dict:
    """Record real pre-copy measurements, never estimates or fabricated zeros."""
    return {
        "contract_version": CONTRACT_VERSION,
        "digest_policy": CONTENT_IDENTITY_POLICY,
        "measurement_order": "all-sources-measured-before-bundle-write",
        "pre_copy": {
            "regular_file_count": len(blobs),
            "total_bytes": sum(len(blob.data) for blob in blobs),
            "byte_budget": byte_budget,
            "within_budget": sum(len(blob.data) for blob in blobs) <= byte_budget,
            "by_kind": grouped_totals(blobs, "kind"),
            "by_mode": grouped_totals(blobs, "mode"),
            "errors": [],
        },
    }


def configured_budget(args: argparse.Namespace) -> int:
    """Use an explicit budget or the configured canonical value, not an estimate."""
    if args.byte_budget is not None:
        return args.byte_budget
    canon = json.loads((args.cell_root / "02-canon.json").read_text(encoding="utf-8"))
    return int(canon["audit_bundle_byte_budget"])


def frozen_totals(output_root: Path) -> dict:
    """Measure the completed bundle independently, including emitted contracts."""
    files = scanned_regular_files(output_root)
    return {"regular_file_count": len(files), "total_bytes": sum(path.stat().st_size for path in files)}


def execute(args: argparse.Namespace) -> dict:
    """Run the complete measure-preflight-freeze sequence without replay."""
    budget = configured_budget(args)
    records = collect_input_records(args.cell_root, args.mapping_root, args.tree_root, args.auxiliary_root)
    reader = SourceReader(args.tree_root, git_runner(args.git_executable))
    working_ids = WORKING_EVIDENCE_IDS | frozenset(
        row["id"] for row in records if row["mode"] == "working" and (
            row["kind"] != "source" or row["id"].startswith(INVENTORY_EVIDENCE_PREFIX)
        )
    )
    roots = logical_working_roots(args)
    measured = measure_sources(
        records, reader.read_git_object,
        lambda checkout, path, revision: regular_working_reader(roots, checkout, path, revision),
        working_ids,
    )
    summary = preflight_payload(measured, budget)
    if not summary["pre_copy"]["within_budget"]:
        raise AuditBudgetExceeded(summary["pre_copy"]["total_bytes"], budget)
    write_json(args.preflight_output, summary)
    manifest = build_audit_bundle(measured, args.output_root, budget)
    summary["frozen_bundle"] = frozen_totals(args.output_root)
    write_json(args.preflight_output, summary)
    return manifest


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    """Parse explicit source roots and the audit/preflight destinations."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cell-root", required=True, type=Path)
    parser.add_argument("--mapping-root", required=True, type=Path)
    parser.add_argument("--tree-root", type=Path)
    parser.add_argument("--auxiliary-root", type=Path)
    parser.add_argument("--git-executable", default="git")
    parser.add_argument("--output-root", type=Path)
    parser.add_argument("--preflight-output", required=True, type=Path)
    parser.add_argument("--byte-budget", type=int)
    args = parser.parse_args(argv)
    if args.tree_root is None:
        args.tree_root = args.cell_root.parents[2]
    if args.auxiliary_root is None:
        args.auxiliary_root = args.cell_root.parents[4] / "home2" / "tmp"
    if args.output_root is None:
        args.output_root = args.mapping_root / "audit-bundle"
    return args


def main(argv: list[str] | None = None) -> int:
    """Freeze evidence only; isolated replay belongs to the separate A2-T20 task."""
    args = parse_args(argv)
    try:
        manifest = execute(args)
    except (AuditSourceError, OSError, KeyError, ValueError, json.JSONDecodeError) as exc:
        print(f"audit bundle error: {exc}", file=sys.stderr)
        return 2
    print(f"measured_regular_files={manifest['regular_file_count']}")
    print(f"measured_bytes={manifest['total_bytes']}; byte_budget={manifest['byte_budget']}")
    print(f"audit_bundle={args.output_root}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
