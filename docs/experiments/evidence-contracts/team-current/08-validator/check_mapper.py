#!/usr/bin/env python3
"""Gate one mapper's local map, complete guide and evidence catalog."""

from __future__ import annotations

import argparse
from copy import deepcopy
from dataclasses import dataclass
import json
import os
from pathlib import Path
import re

import check_inventory
import check_mapping
from content_identity import CONTENT_IDENTITY_POLICY

CELL_ROOT = Path(__file__).resolve().parents[1]
CONTRACTS_ROOT = CELL_ROOT / "05-contracts"
MAP_SCHEMA = CONTRACTS_ROOT / "library-map.schema.json"
CATALOG_SCHEMA = CONTRACTS_ROOT / "mapper-evidence-catalog.schema.json"
COMPLETION_SCHEMA = CONTRACTS_ROOT / "mapper-completion.schema.json"
ARTIFACTS = ("library-maps", "library-map-guides", "mapper-evidence-catalogs")
SAFE_LIBRARY_ID = re.compile(r"^[a-z0-9][a-z0-9_-]*$")
REQUIRED_GUIDE_SECTIONS = (
    "Identity and coverage",
    "Layers and responsibilities",
    "Public API",
    "Internal modules",
    "Dependencies",
    "Ownership and lifetime",
    "State and concurrency",
    "Coupling and invariants",
    "Evidence and limitations",
)
GUIDE_DECLARATION_FIELDS = (
    "evidence_id", "library_id", "checkout", "root_commit", "citation", "symbol",
    "source_kind", "revision", "mode", "sha256", "digest_policy", "scope", "consumers",
)


@dataclass(frozen=True)
class MapperCheck:
    """Measured local completion; done never means global verification passed."""

    library_id: str
    status: str
    errors: tuple[str, ...]
    measured: dict


def load_document(path: Path, schema_path: Path) -> tuple[dict | None, list[str]]:
    """Read and schema-validate a closed JSON document without mutating it."""
    try:
        text = path.read_text(encoding="utf-8-sig")
        schema = json.loads(schema_path.read_text(encoding="utf-8-sig"))
    except (OSError, UnicodeError, json.JSONDecodeError) as exc:
        return None, [f"invalid:{path.name}: {exc}"]
    validator = check_inventory.load_cell_validator()
    errors = validator.validate_data_text(text, schema, path.name)
    if errors:
        return None, [f"schema:{path.name}: {error}" for error in errors]
    payload = json.loads(text)
    return payload, []


def read_guide(path: Path) -> tuple[str, list[str]]:
    """Read the authored guide without creating or repairing its content."""
    try:
        return path.read_text(encoding="utf-8-sig"), []
    except (OSError, UnicodeError) as exc:
        return "", [f"invalid:{path.name}: {exc}"]


def map_evidence_ids(payload: object) -> set[str]:
    """Recursively collect every evidence_refs list in the structured map."""
    references: set[str] = set()
    if isinstance(payload, dict):
        for key, value in payload.items():
            if key == "evidence_refs" and isinstance(value, list):
                references.update(item for item in value if isinstance(item, str))
            else:
                references.update(map_evidence_ids(value))
    elif isinstance(payload, list):
        for item in payload:
            references.update(map_evidence_ids(item))
    return references


def normalized_heading(value: str) -> str:
    """Normalize a guide declaration column to its contract field name."""
    return value.strip().strip("`").strip().lower().replace("-", "_").replace(" ", "_")


def declaration_cells(line: str) -> list[str]:
    """Split a Markdown declaration row without executing its content."""
    return [cell.strip().strip("`").strip() for cell in line.strip().strip("|").split("|")]


def is_declaration_separator(line: str) -> bool:
    """Recognize only Markdown separator cells, never arbitrary malformed rows."""
    cells = declaration_cells(line)
    return bool(cells) and all(re.fullmatch(r":?-{3,}:?", cell) for cell in cells)


def guide_declarations(text: str) -> tuple[list[dict], list[str]]:
    """Parse the one local declaration table required in a complete guide."""
    lines = text.splitlines()
    header_index = -1
    fields: list[str] = []
    for index, line in enumerate(lines):
        cells = [normalized_heading(cell) for cell in declaration_cells(line)]
        if "evidence_id" in cells and "citation" in cells:
            header_index, fields = index, cells
            break
    if header_index < 0:
        return [], ["guide evidence declaration table is missing"]
    absent = [name for name in GUIDE_DECLARATION_FIELDS if name not in fields]
    if absent:
        return [], [f"guide declaration fields missing: {absent}"]
    records = [declaration_record(line, fields) for line in lines[header_index + 2:]
               if line.lstrip().startswith("|") and not is_declaration_separator(line)]
    return records, []


def declaration_record(line: str, fields: list[str]) -> dict:
    """Convert one declaration row to the same value types as its catalog row."""
    values = declaration_cells(line)
    row = dict(zip(fields, values))
    record = {name: row.get(name, "") for name in GUIDE_DECLARATION_FIELDS}
    record["symbol"] = None if record["symbol"] in {"", "null"} else record["symbol"]
    record["consumers"] = sorted(item for item in record["consumers"].split(",") if item)
    return record


def guide_errors(text: str) -> list[str]:
    """Require all authored model sections, including their exact headings."""
    return [f"missing guide section '{name}'" for name in REQUIRED_GUIDE_SECTIONS
            if f"## {name}\n" not in text]


def duplicate_errors(records: list[dict], origin: str) -> list[str]:
    """Reject duplicate declarations even when their complete rows are equal."""
    identifiers = [record.get("evidence_id", "") for record in records]
    duplicates = sorted({item for item in identifiers if identifiers.count(item) > 1})
    return [f"duplicate {origin} evidence id: {item}" for item in duplicates]


def evidence_mode_is_allowed(record: dict) -> bool:
    """Accept HEAD or only the explicitly allowlisted working-tree evidence."""
    mode = record.get("mode")
    return mode == "head" or (
        mode == "working" and record.get("evidence_id") in check_mapping.WORKING_EVIDENCE_IDS
    )


def identity_errors(map_payload: dict, catalog: dict) -> list[str]:
    """Reconcile project identity and checkout revision without conflating them."""
    errors = []
    for field_name in ("library_id", "root_commit"):
        if catalog.get(field_name) != map_payload.get(field_name):
            errors.append(f"catalog {field_name} differs from map {field_name}")
    for record in catalog.get("evidence", []):
        for field_name in ("library_id", "root_commit"):
            if record.get(field_name) != map_payload.get(field_name):
                errors.append(f"record {record.get('evidence_id')}: {field_name} differs from map")
        checkout = record.get("checkout", "")
        expected_revision = check_mapping.DECLARED_HEADS.get(checkout)
        if record.get("revision") != expected_revision:
            errors.append(
                f"record {record.get('evidence_id')}: revision differs from declared checkout HEAD"
            )
        if not evidence_mode_is_allowed(record):
            errors.append(f"record {record.get('evidence_id')}: mode is not allowed")
    return errors


def reconciliation_errors(map_ids: set[str], guide_ids: set[str], catalog_ids: set[str]) -> list[str]:
    """Require exact symmetric evidence sets across all three local artifacts."""
    if map_ids == guide_ids == catalog_ids:
        return []
    return [
        "evidence ids diverge: "
        f"map-only ids={sorted(map_ids - guide_ids - catalog_ids)}; "
        f"guide-only ids={sorted(guide_ids - map_ids - catalog_ids)}; "
        f"catalog-only ids={sorted(catalog_ids - map_ids - guide_ids)}"
    ]


def declaration_reconciliation_errors(guide_records: list[dict], catalog_records: list[dict]) -> list[str]:
    """Compare all measured evidence attributes against the guide declaration."""
    guide_by_id = {record.get("evidence_id"): record for record in guide_records}
    errors = []
    for record in catalog_records:
        evidence_id = record.get("evidence_id")
        declared = guide_by_id.get(evidence_id)
        if declared is None:
            continue
        for field_name in GUIDE_DECLARATION_FIELDS:
            if record.get(field_name) != declared.get(field_name):
                errors.append(f"record {evidence_id}: {field_name} differs from guide declaration")
    return errors


def measure_inputs(paths: tuple[Path, Path, Path]) -> dict:
    """Hash only real present outputs and report each absent output explicitly."""
    outputs = [{"artifact": name, "path": str(path), "present": path.is_file()}
               for name, path in zip(ARTIFACTS, paths)]
    missing = [row["artifact"] for row in outputs if not row["present"]]
    inputs = [{"artifact": row["artifact"], "path": row["path"],
               "sha256": check_mapping.source_digest(Path(row["path"]).read_bytes())}
              for row in outputs if row["present"]]
    return {"digest_policy": CONTENT_IDENTITY_POLICY, "inputs": inputs,
            "outputs": outputs, "missing": missing}


def check_mapper_package(map_path: Path, guide_path: Path, catalog_path: Path) -> MapperCheck:
    """Measure the complete local trio and return done only with zero errors."""
    paths = (map_path, guide_path, catalog_path)
    measured = measure_inputs(paths)
    errors = [f"missing:{name}:{path.name}" for name, path in zip(ARTIFACTS, paths) if not path.is_file()]
    map_payload = catalog = None
    guide_text = ""
    guide_records: list[dict] = []
    for path, schema in ((map_path, MAP_SCHEMA), (catalog_path, CATALOG_SCHEMA)):
        if path.is_file():
            payload, document_errors = load_document(path, schema)
            errors.extend(document_errors)
            if path == map_path:
                map_payload = payload
            else:
                catalog = payload
    if guide_path.is_file():
        guide_text, errors_from_guide = read_guide(guide_path)
        errors.extend(errors_from_guide)
    library_id = package_library_id(map_path, map_payload)
    errors.extend(validate_loaded_package(map_payload, guide_text, catalog, guide_records))
    ids = measured_ids(map_payload, guide_text, catalog)
    measured["evidence_counts"] = {name: len(value) for name, value in ids.items()}
    status = "pending" if errors and all(error.startswith("missing:") for error in errors) else "failed"
    return MapperCheck(library_id, "done" if not errors else status, tuple(errors), measured)


def package_library_id(map_path: Path, payload: dict | None) -> str:
    """Use validated map identity, with a non-authoritative filename fallback."""
    if payload and SAFE_LIBRARY_ID.fullmatch(payload["library_id"]):
        return payload["library_id"]
    candidate = map_path.name.removesuffix(".map.json")
    return candidate if SAFE_LIBRARY_ID.fullmatch(candidate) else "unknown"


def measured_ids(map_payload: dict | None, guide_text: str, catalog: dict | None) -> dict[str, set[str]]:
    """Compute evidence counts from the three actual sources independently."""
    records = catalog.get("evidence", []) if catalog else []
    return {
        "map": map_evidence_ids(map_payload),
        "guide": check_mapping.evidence_ids_in_text(guide_text),
        "catalog": {record["evidence_id"] for record in records},
    }


def validate_loaded_package(
    map_payload: dict | None,
    guide_text: str,
    catalog: dict | None,
    guide_records: list[dict],
) -> list[str]:
    """Run only checks whose required source document really loaded."""
    errors: list[str] = []
    if guide_text:
        errors.extend(guide_errors(guide_text))
        guide_records.extend(guide_declarations(guide_text)[0])
        declaration_errors = guide_declarations(guide_text)[1]
        errors.extend(declaration_errors)
        errors.extend(duplicate_errors(guide_records, "guide"))
    if map_payload is not None and catalog is not None:
        errors.extend(identity_errors(map_payload, catalog))
        errors.extend(duplicate_errors(catalog["evidence"], "catalog"))
        ids = measured_ids(map_payload, guide_text, catalog)
        errors.extend(reconciliation_errors(ids["map"], ids["guide"], ids["catalog"]))
        errors.extend(declaration_reconciliation_errors(guide_records, catalog["evidence"]))
    return errors


def canonical_completion(check: MapperCheck, mapping_root: Path) -> dict:
    """Convert measured input paths to mapping-root-relative canonical paths."""
    measured = deepcopy(check.measured)
    for collection in ("inputs", "outputs"):
        for row in measured[collection]:
            row["path"] = Path(os.path.relpath(Path(row["path"]).resolve(), mapping_root.resolve())).as_posix()
    return {
        "contract_version": "1", "version": "v2", "library_id": check.library_id,
        "status": check.status, "errors": list(check.errors), "measured": measured,
    }


def write_mapper_completion(check: MapperCheck, mapping_root: Path) -> Path:
    """Write exactly one local handoff, with no shared projections or merging."""
    if not SAFE_LIBRARY_ID.fullmatch(check.library_id):
        raise ValueError(f"unsafe library_id for mapper completion: {check.library_id!r}")
    payload = canonical_completion(check, mapping_root)
    text = json.dumps(payload, ensure_ascii=False, indent=2) + "\n"
    schema = json.loads(COMPLETION_SCHEMA.read_text(encoding="utf-8-sig"))
    validator = check_inventory.load_cell_validator()
    errors = validator.validate_data_text(text, schema, COMPLETION_SCHEMA.name)
    if errors:
        raise ValueError(f"invalid mapper completion: {errors}")
    path = mapping_root / "handoffs" / f"{check.library_id}.completion.json"
    path.parent.mkdir(parents=True, exist_ok=True)
    if not path.is_file() or path.read_bytes() != text.encode("utf-8"):
        path.write_bytes(text.encode("utf-8"))
    return path


def main(argv: list[str] | None = None) -> int:
    """Check one package and optionally emit its schema-validated local handoff."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--map", dest="map_path", required=True, type=Path)
    parser.add_argument("--guide", required=True, type=Path)
    parser.add_argument("--catalog", required=True, type=Path)
    parser.add_argument("--mapping-root", type=Path)
    args = parser.parse_args(argv)
    try:
        check = check_mapper_package(args.map_path, args.guide, args.catalog)
        if args.mapping_root:
            write_mapper_completion(check, args.mapping_root)
    except (OSError, ValueError) as exc:
        print(f"tool-failure: {exc}")
        return 2
    print(json.dumps({"library_id": check.library_id, "status": check.status,
                      "errors": check.errors, "missing": check.measured["missing"]}, indent=2))
    return 0 if check.status == "done" else 1


if __name__ == "__main__":
    raise SystemExit(main())
