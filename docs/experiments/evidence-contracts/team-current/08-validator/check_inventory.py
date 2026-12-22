#!/usr/bin/env python3
"""Validate the inventory without inventing results for absent library maps."""

from __future__ import annotations

import argparse
from dataclasses import dataclass
import importlib.util
import json
import os
from pathlib import Path
import subprocess
import sys
from types import ModuleType
from typing import Callable

import domain_results as dr
import schema_engine

CELL_ROOT = Path(__file__).resolve().parents[1]
DEFAULT_MAPPING_ROOT = (CELL_ROOT / "../mapeamento/v2").resolve()
DEFAULT_TREE_ROOT = CELL_ROOT.parents[2]
SCHEMA_PATH = CELL_ROOT / "05-contracts" / "library-inventory.schema.json"
ASSERTIONS_PATH = CELL_ROOT / "05-contracts" / "domain-assertions.json"
MAPPING_SCOPE = "declared-static-mapping"
VALIDATOR_PATH = CELL_ROOT / "08-validator" / "validator.py"


class InventoryInputError(ValueError):
    """The inventory cannot be inspected as the declared JSON document."""


@dataclass(frozen=True)
class InventoryReport:
    """Measurements and findings produced by the inventory-local checks."""

    inventory_path: Path
    schema_errors: tuple[str, ...]
    schema_invalid_documents: int
    schema_unknown_fields: int
    structure_errors: tuple[str, ...]
    citation_errors: tuple[str, ...]
    coverage_errors: tuple[str, ...]
    citations_total: int
    project_total: int
    eligible_total: int
    not_library_total: int
    checkout_total: int
    worktree_total: int
    pending_eligible: tuple[str, ...]
    evidence_paths: tuple[Path, ...]

    @property
    def passed(self) -> bool:
        """Whether all checks that can run without map production passed."""
        return not (
            self.schema_errors
            or self.structure_errors
            or self.citation_errors
            or self.coverage_errors
        )


def load_cell_validator() -> ModuleType:
    """Load the distributed checker to share its schema and hash policies."""
    specification = importlib.util.spec_from_file_location("inventory_cell_validator", VALIDATOR_PATH)
    if specification is None or specification.loader is None:
        raise InventoryInputError(f"Cannot load cell validator from {VALIDATOR_PATH}")
    module = importlib.util.module_from_spec(specification)
    sys.modules[specification.name] = module
    specification.loader.exec_module(module)
    return module


def resolve_root_commit(checkout: Path) -> str:
    """Resolve one checkout's root commit with a local, read-only git query."""
    completed = subprocess.run(
        ["git", "-C", str(checkout), "rev-list", "--max-parents=0", "HEAD"],
        check=False,
        capture_output=True,
        text=True,
    )
    if completed.returncode != 0:
        raise InventoryInputError(f"Cannot resolve project identity for {checkout}: {completed.stderr.strip()}")
    roots = sorted(line.strip() for line in completed.stdout.splitlines() if line.strip())
    if not roots:
        raise InventoryInputError(f"Checkout has no root commit: {checkout}")
    return roots[0]


def load_inventory(inventory_path: Path) -> dict:
    """Read the inventory and reject an empty or structurally unusable catalog."""
    try:
        payload = json.loads(inventory_path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise InventoryInputError(f"Cannot read inventory {inventory_path}: {exc}") from exc
    if not isinstance(payload, dict) or not isinstance(payload.get("projects"), list):
        raise InventoryInputError("Inventory must be an object with a projects array")
    if not payload["projects"]:
        raise InventoryInputError("Discovery requires a non-empty projects array")
    return payload


def worktree_rule_applies(relative_path: str) -> bool:
    """Apply the canon's mechanical exclusion for auxiliary checkout paths."""
    path = Path(relative_path)
    return path.name.endswith("_worktree") or path.parts[0] == "worktrees"


def duplicate_values(values: list[str]) -> set[str]:
    """Return every value that occurs more than once."""
    return {value for value in values if values.count(value) > 1}


def check_discovery(payload: dict, tree_root: Path) -> tuple[list[str], dict[str, Path]]:
    """Check deduplication, checkout selection and complete tree discovery."""
    projects = payload["projects"]
    errors = [f"duplicate library_id '{value}'" for value in duplicate_values(
        [project["library_id"] for project in projects])]
    errors += [f"duplicate project identity '{value}'" for value in duplicate_values(
        [project["root_commit"] for project in projects])]
    checkout_paths = [checkout["path"] for project in projects for checkout in project["checkouts"]]
    errors += [f"duplicate checkout path '{value}'" for value in duplicate_values(checkout_paths)]
    selected: dict[str, Path] = {}
    for project in projects:
        chosen = [item for item in project["checkouts"] if item["selected"]]
        library_id = project["library_id"]
        if len(chosen) != 1:
            errors.append(f"project '{library_id}' must select exactly one checkout")
            continue
        if chosen[0]["worktree"]:
            errors.append(f"project '{library_id}' selects an auxiliary worktree")
            continue
        selected[library_id] = tree_root / chosen[0]["path"]
    errors += check_tree_coverage(projects, checkout_paths, tree_root)
    return errors, selected


def check_tree_coverage(projects: list[dict], checkout_paths: list[str], tree_root: Path) -> list[str]:
    """Compare the real immediate tree entries with the represented checkouts."""
    errors: list[str] = []
    for project in projects:
        for checkout in project["checkouts"]:
            path = tree_root / checkout["path"]
            if not path.is_dir():
                errors.append(f"checkout does not exist: {checkout['path']}")
            marked = worktree_rule_applies(checkout["path"])
            if checkout["worktree"] != marked:
                errors.append(f"worktree flag disagrees with checkout rule: {checkout['path']}")
    actual = {path.name for path in tree_root.iterdir() if path.is_dir() and path.name != "worktrees"}
    represented = {Path(path).parts[0] for path in checkout_paths if Path(path).parts[0] != "worktrees"}
    errors += [f"unrepresented tree entry: {name}" for name in sorted(actual - represented)]
    errors += [f"represented tree entry is absent: {name}" for name in sorted(represented - actual)]
    return errors


def check_selected_identities(
    payload: dict,
    selected: dict[str, Path],
    root_resolver: Callable[[Path], str],
) -> list[str]:
    """Confirm selected checkouts against the declared root-commit identity."""
    errors: list[str] = []
    for project in payload["projects"]:
        library_id = project["library_id"]
        if library_id not in selected:
            continue
        try:
            observed = root_resolver(selected[library_id])
        except InventoryInputError as exc:
            errors.append(str(exc))
            continue
        if observed != project["root_commit"]:
            errors.append(
                f"project '{library_id}' declares {project['root_commit']} but checkout resolves {observed}"
            )
    return errors


def map_file(mapping_root: Path, project: dict) -> Path | None:
    """Resolve a declared map path without allowing escape from the mapping root."""
    if project["map_path"] is None:
        return None
    candidate = (mapping_root / project["map_path"]).resolve()
    try:
        candidate.relative_to(mapping_root.resolve())
    except ValueError:
        return None
    return candidate


def check_classifications(payload: dict, mapping_root: Path, require_maps: bool) -> tuple[list[str], list[str], list[str]]:
    """Check eligibility invariants and measure only coverage that currently exists."""
    structure: list[str] = []
    coverage: list[str] = []
    pending: list[str] = []
    for project in payload["projects"]:
        library_id = project["library_id"]
        eligibility = project["eligibility"]
        status = project["coverage_status"]
        exclusion = project["exclusion_kind"]
        if eligibility == "eligible":
            structure += check_eligible_project(project)
            if status == "pending":
                pending.append(library_id)
                if require_maps:
                    coverage.append(f"eligible target '{library_id}' has no map")
        elif eligibility == "not-library":
            if (status, exclusion, project["map_path"]) != ("excluded-by-not-library", "not-library", None):
                structure.append(f"not-library project '{library_id}' has inconsistent exclusion fields")
        elif eligibility == "pending":
            pending.append(library_id)
            coverage.append(f"project '{library_id}' remains unclassified")
        else:
            structure.append(f"duplicate project '{library_id}' must be consolidated by identity")
        candidate = map_file(mapping_root, project)
        if status == "mapped" and (candidate is None or not candidate.is_file()):
            coverage.append(f"mapped target '{library_id}' has no valid map file")
        if status == "pending" and eligibility == "eligible" and candidate is not None and candidate.is_file():
            coverage.append(f"pending target '{library_id}' already has a map file")
    return structure, coverage, sorted(pending)


def check_eligible_project(project: dict) -> list[str]:
    """Validate fields whose values depend on eligible-project semantics."""
    library_id = project["library_id"]
    errors: list[str] = []
    if project["exclusion_kind"] != "none" and project["coverage_status"] != "excluded-by-owner":
        errors.append(f"eligible project '{library_id}' has an automatic exclusion")
    if project["map_path"] is None:
        errors.append(f"eligible project '{library_id}' has no declared map position")
    if project["coverage_status"] == "excluded-by-owner":
        if project["owner_decision"] != "production-exclusions":
            errors.append(f"owner exclusion of '{library_id}' lacks production-exclusions")
    elif project["owner_decision"] is not None:
        errors.append(f"eligible project '{library_id}' names an owner decision without owner exclusion")
    return errors


def check_citations(
    payload: dict,
    selected: dict[str, Path],
    mapping_root: Path,
) -> tuple[list[str], int, tuple[Path, ...]]:
    """Resolve every evidence line and connect each project to report evidence."""
    errors: list[str] = []
    evidence_paths: list[Path] = []
    total = 0
    for project in payload["projects"]:
        library_id = project["library_id"]
        if not project["evidence"]:
            errors.append(f"project '{library_id}' has an unreferenced structural claim")
        if library_id not in selected:
            total += len(project["evidence"])
            continue
        for evidence in project["evidence"]:
            total += 1
            errors += check_one_citation(project, evidence, selected[library_id], evidence_paths)
    guide_path = mapping_root / "inventario" / "README.md"
    errors += check_inventory_guide(payload, guide_path)
    return errors, total, tuple(sorted(set(evidence_paths), key=lambda path: path.as_posix()))


def check_one_citation(project: dict, evidence: dict, checkout: Path, evidence_paths: list[Path]) -> list[str]:
    """Resolve one citation to a real source line and optional symbol."""
    library_id = project["library_id"]
    if evidence["root_commit"] != project["root_commit"]:
        return [f"citation root commit differs from project '{library_id}'"]
    relative_name, line_text = evidence["citation"].rsplit(":", 1)
    source = (checkout / relative_name).resolve()
    try:
        source.relative_to(checkout.resolve())
    except ValueError:
        return [f"citation escapes checkout '{library_id}': {evidence['citation']}"]
    if not source.is_file():
        return [f"citation source does not exist for '{library_id}': {evidence['citation']}"]
    lines = source.read_text(encoding="utf-8-sig").splitlines()
    line_number = int(line_text)
    if line_number > len(lines):
        return [f"citation line is outside the source file for '{library_id}': {evidence['citation']}"]
    symbol = evidence["symbol"]
    if symbol is not None and symbol not in lines[line_number - 1]:
        return [f"citation symbol is absent from the cited line for '{library_id}': {symbol}"]
    evidence_paths.append(source)
    return []


def check_inventory_guide(payload: dict, guide_path: Path) -> list[str]:
    """Require every project row and its evidence to appear in the report."""
    if not guide_path.is_file():
        return [f"inventory report is missing: {guide_path}"]
    guide = guide_path.read_text(encoding="utf-8")
    errors: list[str] = []
    for project in payload["projects"]:
        if f"`{project['library_id']}`" not in guide:
            errors.append(f"inventory report has no row for '{project['library_id']}'")
        for evidence in project["evidence"]:
            if evidence["citation"] not in guide:
                errors.append(
                    f"inventory report omits evidence for '{project['library_id']}': {evidence['citation']}"
                )
    return errors


def validate_inventory(
    inventory_path: Path,
    tree_root: Path,
    schema_path: Path,
    mapping_root: Path,
    require_maps: bool = False,
    root_resolver: Callable[[Path], str] | None = None,
) -> InventoryReport:
    """Run schema, structural, citation and currently possible coverage checks."""
    payload = load_inventory(inventory_path)
    validator = load_cell_validator()
    schema_text = inventory_path.read_text(encoding="utf-8")
    schema = schema_engine.load_local_schema(schema_path, (schema_path.parent.resolve(),))
    schema_errors = tuple(validator.validate_data_text(
        schema_text, schema, schema_path.name, schema_path
    ))
    discovery_errors, selected = check_discovery(payload, tree_root)
    resolver = root_resolver or resolve_root_commit
    discovery_errors += check_selected_identities(payload, selected, resolver)
    class_errors, coverage_errors, pending = check_classifications(payload, mapping_root, require_maps)
    citation_errors, total, evidence_paths = check_citations(payload, selected, mapping_root)
    projects = payload["projects"]
    checkouts = [checkout for project in projects for checkout in project["checkouts"]]
    return InventoryReport(
        inventory_path=inventory_path,
        schema_errors=schema_errors,
        schema_invalid_documents=int(bool(schema_errors)),
        schema_unknown_fields=sum("unknown field" in error for error in schema_errors),
        structure_errors=tuple(discovery_errors + class_errors),
        citation_errors=tuple(citation_errors),
        coverage_errors=tuple(coverage_errors),
        citations_total=total,
        project_total=len(projects),
        eligible_total=sum(project["eligibility"] == "eligible" for project in projects),
        not_library_total=sum(project["eligibility"] == "not-library" for project in projects),
        checkout_total=len(checkouts),
        worktree_total=sum(checkout["worktree"] for checkout in checkouts),
        pending_eligible=tuple(pending),
        evidence_paths=evidence_paths,
    )


def input_record(cell_root: Path, path: Path, validator: ModuleType) -> dict[str, str]:
    """Hash one measured input using the validator's portable relative path policy."""
    relative = Path(os.path.relpath(path.resolve(), start=cell_root.resolve())).as_posix()
    return {"path": relative, "sha256": validator.content_digest(path)}


def assertions_for(gate: str) -> tuple[dr.GateAssertion, ...]:
    """Load one gate's external comparisons from the cell-owned contract."""
    try:
        payload = dr.strict_json_loads(ASSERTIONS_PATH.read_text(encoding="utf-8"))
        config = dr.load_assertion_config(payload)
    except (OSError, dr.DomainResultError) as exc:
        raise InventoryInputError(f"Cannot load domain assertions for {gate}: {exc}") from exc
    if gate not in config:
        raise InventoryInputError(f"Domain assertions declare no measurements for {gate}")
    return config[gate]


def domain_measurements(gate: str, observed: dict[str, int]) -> list[dict]:
    """Pair observed counts with their externally declared scope, unit and bound."""
    measurements = []
    for expected in assertions_for(gate):
        if expected.name not in observed:
            raise InventoryInputError(f"Missing observed measurement {expected.name} for {gate}")
        value = observed[expected.name]
        if not dr.finite_number(value):
            raise InventoryInputError(f"Invalid observed measurement {expected.name} for {gate}")
        measurements.append({
            "name": expected.name, "value": value, "unit": expected.unit, "scope": expected.scope,
            "comparison": {"operator": expected.operator, "value": expected.value},
        })
    return measurements


def informational_measurement(name: str, value: int, unit: str) -> dict:
    """Build a denominator that never substitutes a required comparison."""
    return {"name": name, "value": value, "unit": unit, "scope": MAPPING_SCOPE}


def domain_result(gate: str, report: InventoryReport, inputs: list[dict[str, str]]) -> dict:
    """Build the inventory schema result through the shared numeric v2 builder."""
    if gate != "d-schema-validation":
        raise InventoryInputError(f"Inventory only emits d-schema-validation, not {gate}")
    observed = {
        "invalid_documents": report.schema_invalid_documents,
        "unknown_fields": report.schema_unknown_fields,
    }
    measurements = domain_measurements(gate, observed)
    return dr.build_domain_result(gate, measurements, assertions_for(gate), inputs)


def write_inventory_domain_results(
    report: InventoryReport,
    cell_root: Path,
    schema_path: Path,
    checks_dir: Path,
) -> None:
    """Emit the schema result, retaining rather than masking failed counts."""
    validator = load_cell_validator()
    checks_dir.mkdir(parents=True, exist_ok=True)
    paths = (report.inventory_path, schema_path, ASSERTIONS_PATH)
    schema_inputs = [input_record(cell_root, path, validator) for path in paths]
    result = domain_result("d-schema-validation", report, schema_inputs)
    output = checks_dir / "schema-validation.json"
    output.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")


def print_report(report: InventoryReport) -> None:
    """Print stable, literal measurements and every finding for capture."""
    for gate, errors in (
        ("d-schema-validation", report.schema_errors),
        ("inventory-structure", report.structure_errors),
        ("d-citation-resolution", report.citation_errors),
    ):
        print(f"{gate}: {'pass' if not errors else 'fail'}")
        for error in errors:
            print(f"  - {error}")
    coverage_state = "fail" if report.coverage_errors else "pending" if report.pending_eligible else "pass"
    print(f"d-coverage: {coverage_state}")
    for error in report.coverage_errors:
        print(f"  - {error}")
    print(
        "inventory-magnitude: "
        f"{report.project_total} project identities; {report.eligible_total} eligible; "
        f"{report.not_library_total} not-library; {report.checkout_total} checkouts; "
        f"{report.worktree_total} worktrees"
    )
    print(f"citation-magnitude: {report.citations_total} citations inspected")
    print(f"coverage-pending: {', '.join(report.pending_eligible) if report.pending_eligible else 'none'}")


def main(argv: list[str] | None = None) -> int:
    """Run the inventory-local gate set from the production cell."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--tree-root", type=Path, default=DEFAULT_TREE_ROOT)
    parser.add_argument("--mapping-root", type=Path, default=DEFAULT_MAPPING_ROOT)
    parser.add_argument("--require-maps", action="store_true")
    parser.add_argument("--emit-results", action="store_true")
    args = parser.parse_args(argv)
    mapping_root = args.mapping_root.resolve()
    report = validate_inventory(
        inventory_path=mapping_root / "inventario" / "bibliotecas.json",
        tree_root=args.tree_root.resolve(),
        schema_path=SCHEMA_PATH,
        mapping_root=mapping_root,
        require_maps=args.require_maps,
    )
    print_report(report)
    if args.emit_results:
        write_inventory_domain_results(report, CELL_ROOT, SCHEMA_PATH, mapping_root / "checks")
        print("domain-results-emitted: schema-validation.json")
        print("domain-results-not-emitted: citation-resolution.json (external evidence inputs)")
        print("domain-results-pending: coverage.json requires the library maps")
    return 0 if report.passed else 1


if __name__ == "__main__":
    raise SystemExit(main())
