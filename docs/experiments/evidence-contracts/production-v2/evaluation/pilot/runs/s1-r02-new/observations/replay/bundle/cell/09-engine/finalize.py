#!/usr/bin/env python3
"""Adapt mapping production to the bounded, state-preserving A1 finalizer."""

from __future__ import annotations

import argparse
import dataclasses
from pathlib import Path
import subprocess
import sys

import assembly
import check_diagrams
import check_inventory
import check_mapping
import check_review_findings
import dependency_contracts
import finalization

CELL_ROOT = Path(__file__).resolve().parents[1]
DEFAULT_MAPPING_ROOT = (CELL_ROOT / "../mapeamento/v2").resolve()
DOMAIN_RESULT_NAMES = (
    "citation-resolution.json",
    "coverage.json",
    "dependency-evidence.json",
    "schema-validation.json",
    "diagram-consistency.json",
    "review-findings.json",
)
MAPPING_RESULT_NAMES = frozenset(
    ("citation-resolution.json", "coverage.json", "schema-validation.json")
)
EXIT_MEASUREMENT = {0: "pass", 1: "fail", 2: "tool-failure", 4: "pending"}


class FinalizationAdapterError(ValueError):
    """A domain emitter or complete validator could not finish its measurement."""


def result_path(mapping_root: Path, name: str) -> Path:
    """Resolve one closed domain-result filename below the mapping checks."""
    if name not in DOMAIN_RESULT_NAMES:
        raise FinalizationAdapterError(f"unknown domain result: {name}")
    return mapping_root / "checks" / name


def needs_refresh(path: Path) -> bool:
    """Missing, stale or failing results are reevaluated without erasing them."""
    if not path.is_file():
        return True
    try:
        return not assembly.domain_output_is_current(path)
    except (assembly.AssemblyError, OSError, KeyError, TypeError, ValueError):
        return True


def tree_snapshot(mapping_root: Path) -> dict[str, str]:
    """Measure effective content changes, not rewritten timestamps."""
    if not mapping_root.is_dir():
        return {}
    files = sorted(path for path in mapping_root.rglob("*") if path.is_file())
    return {path.relative_to(mapping_root).as_posix(): assembly.file_sha256(path)
            for path in files}


def mapping_emitter(mapping_root: Path) -> int:
    """Run the three mapping domains with their complete production input roots."""
    return check_mapping.main([
        "--mapping-root", str(mapping_root),
        "--tree-root", str(check_mapping.DEFAULT_TREE_ROOT),
        "--auxiliary-root", str(check_mapping.DEFAULT_AUXILIARY_ROOT),
        "--emit-results",
    ])


def rebuild_mapping_results(mapping_root: Path) -> bool:
    """Refresh all three verifier domains whenever any assigned input is stale."""
    paths = [result_path(mapping_root, name) for name in MAPPING_RESULT_NAMES]
    if not any(needs_refresh(path) for path in paths):
        return False
    before = tree_snapshot(mapping_root)
    exit_code = mapping_emitter(mapping_root)
    if exit_code == 2:
        raise FinalizationAdapterError("mapping domain emitter failed with exit 2")
    if exit_code not in (0, 1):
        raise FinalizationAdapterError(f"unexpected mapping emitter exit {exit_code}")
    return tree_snapshot(mapping_root) != before


def dependency_handoffs(mapping_root: Path) -> list[dict]:
    """Read analyst handoffs without treating them as a competing global graph."""
    paths = sorted((mapping_root / "handoffs").glob(
        check_mapping.DEPENDENCY_HANDOFF_GLOB,
    ))
    return [assembly.load_json(path) for path in paths]


def dependency_inputs(mapping_root: Path) -> list[dict[str, str]]:
    """Hash the graph, every handoff and the contracts measured by the gate."""
    handoffs = sorted((mapping_root / "handoffs").glob(
        check_mapping.DEPENDENCY_HANDOFF_GLOB,
    ))
    paths = handoffs + [
        mapping_root / "dependencias" / "dependency-graph.json",
        check_inventory.ASSERTIONS_PATH,
        CELL_ROOT / "05-contracts" / "dependency-graph.schema.json",
        CELL_ROOT / "05-contracts" / "evidence-handoff.schema.json",
    ]
    validator = check_inventory.load_cell_validator()
    return [check_inventory.input_record(CELL_ROOT, path, validator) for path in paths]


def rebuild_dependency_result(mapping_root: Path) -> bool:
    """Recompute dependency evidence and preserve pass/fail as structured data."""
    path = result_path(mapping_root, "dependency-evidence.json")
    if not needs_refresh(path):
        return False
    graph = assembly.load_json(mapping_root / "dependencias" / "dependency-graph.json")
    result = dependency_contracts.domain_result(
        graph, dependency_handoffs(mapping_root), dependency_inputs(mapping_root),
    )
    return assembly.write_if_changed(
        path, assembly.json_text(result), owner="evidence-verifier",
        artifact="evidence-results", mapping_root=mapping_root,
    )


def rebuild_diagram_result(mapping_root: Path) -> bool:
    """Refresh the diagram gate only when its recorded inputs are not current."""
    path = result_path(mapping_root, "diagram-consistency.json")
    if not needs_refresh(path):
        return False
    graph = assembly.load_json(mapping_root / "dependencias" / "dependency-graph.json")
    return bool(assembly.write_diagram_measurement(mapping_root, graph))


def rebuild_review_result(mapping_root: Path) -> bool:
    """Keep valid owner-covered or genuinely pending review states intact."""
    path = result_path(mapping_root, "review-findings.json")
    if not needs_refresh(path):
        return False
    result = check_review_findings.result_from_files(CELL_ROOT, mapping_root)
    return assembly.write_if_changed(
        path, assembly.json_text(result), owner="evidence-verifier",
        artifact="review-result", mapping_root=mapping_root,
    )


def rebuild_domain_results(mapping_root: Path) -> bool:
    """Run every stale emitter before any global manifest refresh."""
    changed = rebuild_mapping_results(mapping_root)
    changed = rebuild_dependency_result(mapping_root) or changed
    changed = rebuild_diagram_result(mapping_root) or changed
    changed = rebuild_review_result(mapping_root) or changed
    return changed


def refresh_integrator_outputs(mapping_root: Path) -> bool:
    """Rebuild all six global projections and the manifest in one owner boundary."""
    return bool(assembly.assemble(mapping_root))


def validator_command(mapping_root: Path) -> list[str]:
    """Build the complete validator invocation, including rubric and notes."""
    del mapping_root  # The cell layout resolves the mapping root contractually.
    return [
        sys.executable, "-B", str(CELL_ROOT / "08-validator" / "validator.py"),
        "--folder", str(CELL_ROOT), "--layout", str(CELL_ROOT / "layout.json"),
        "--rubric-hash", str(CELL_ROOT / "07-rubric.sha256"),
        "--notes", str(CELL_ROOT / "open-notes.json"),
        "--output", str(CELL_ROOT / "08-validator" / "report.md"),
    ]


def run_complete_validator(mapping_root: Path) -> int:
    """Preserve measured 0/1/2/4 exits from a complete deterministic validation."""
    completed = subprocess.run(validator_command(mapping_root), check=False, capture_output=True)
    if completed.returncode not in EXIT_MEASUREMENT:
        raise FinalizationAdapterError(
            f"validator returned undocumented exit {completed.returncode}: "
            f"{completed.stderr.decode('utf-8', errors='replace')}"
        )
    return completed.returncode


def files_fingerprint(paths: list[Path]) -> str:
    """Include stable file identities and their current content in every hash record."""
    records = []
    for path in sorted(paths):
        digest = assembly.file_sha256(path) if path.is_file() else "missing"
        records.append(f"{path.as_posix()}={digest}")
    return ";".join(records)


def mapping_fingerprint(mapping_root: Path, validator_exit: int) -> dict[str, str]:
    """Fingerprint domains, manifest, complete report and the actual last exit."""
    domain_paths = [result_path(mapping_root, name) for name in DOMAIN_RESULT_NAMES]
    return {
        "domain_results": files_fingerprint(domain_paths),
        "manifest": files_fingerprint([mapping_root / "assembly-manifest.json"]),
        "report": files_fingerprint([CELL_ROOT / "08-validator" / "report.md"]),
        "exit_code": str(validator_exit),
    }


def measurement_for_artifact(definition: dict, mapping_root: Path) -> str:
    """Combine only the artifact's assigned domain results, never its freshness."""
    states = []
    for gate in definition["gates"]:
        name = assembly.CHECK_BY_GATE.get(gate)
        if name is None:
            continue
        path = mapping_root / "checks" / name
        if not path.is_file():
            states.append("pending")
            continue
        try:
            states.append(assembly.load_json(path).get("result", "pending"))
        except (assembly.AssemblyError, OSError, ValueError):
            states.append("tool-failure")
    for failure in ("tool-failure", "fail", "pending"):
        if failure in states:
            return failure
    return "pass"


def manifest_dimension_rows(
    mapping_root: Path, manifest: dict, definitions: dict[str, dict], exit_code: int,
) -> list[tuple[str, dict, str, str]]:
    """Joined rows keep path/existence/freshness/promotion/measurement independent."""
    rows = []
    for entry in manifest["entries"]:
        definition = definitions[entry["artifact"]]
        path = mapping_root / entry["path"]
        measurement = measurement_for_artifact(definition, mapping_root)
        if not any(gate in assembly.CHECK_BY_GATE for gate in definition["gates"]):
            measurement = EXIT_MEASUREMENT[exit_code]
        rows.append((entry["path"], entry, definition, measurement))
    return rows


def build_audit_dimensions(mapping_root: Path, exit_code: int) -> dict[str, dict[str, str]]:
    """Derive four disjoint audit views from the actual last on-disk state."""
    definitions = assembly.artifact_definitions()
    manifest_path = mapping_root / "assembly-manifest.json"
    manifest = assembly.load_json(manifest_path) if manifest_path.is_file() else {"entries": []}
    dimensions: dict[str, dict[str, str]] = {key: {} for key in (
        "existence", "freshness", "promotion", "measurement",
    )}
    rows = manifest_dimension_rows(mapping_root, manifest, definitions, exit_code)
    for relative, entry, definition, measurement in rows:
        path = mapping_root / relative
        dimensions["existence"][relative] = "present" if path.is_file() else "missing"
        dimensions["freshness"][relative] = entry["status"]
        dimensions["promotion"][relative] = "proposed" if definition["proposed"] else "accepted"
        dimensions["measurement"][relative] = measurement
    relative = "assembly-manifest.json"
    dimensions["existence"][relative] = "present" if manifest_path.is_file() else "missing"
    dimensions["freshness"][relative] = "current" if manifest_path.is_file() else "pending"
    dimensions["promotion"][relative] = "proposed"
    dimensions["measurement"][relative] = EXIT_MEASUREMENT[exit_code]
    return dimensions


def write_final_summary(mapping_root: Path, result: finalization.FinalizationResult) -> None:
    """Write the validated final record through the integrator-only pipeline."""
    record = finalization.finalization_record(result)
    path = mapping_root / "checks" / "final-summary.json"
    assembly.write_if_changed(
        path, assembly.json_text(record), owner="integrator",
        artifact="final-summary", mapping_root=mapping_root,
    )


def finalize_mapping(
    mapping_root: Path, max_iterations: int = finalization.DEFAULT_MAX_ITERATIONS,
) -> finalization.FinalizationResult:
    """Run A1 callbacks and report the effective last state, including failures."""
    root = mapping_root.resolve()
    result = finalization.run_finalization(
        lambda: rebuild_domain_results(root),
        lambda: refresh_integrator_outputs(root),
        lambda: run_complete_validator(root),
        lambda exit_code: mapping_fingerprint(root, exit_code),
        max_iterations,
    )
    dimensions = build_audit_dimensions(root, result.exit_code)
    completed = dataclasses.replace(result, dimensions=dimensions)
    write_final_summary(root, completed)
    return completed


def main(argv: list[str] | None = None) -> int:
    """Finalize v2 and expose cycle/file details on non-convergence."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--mapping-root", type=Path, default=DEFAULT_MAPPING_ROOT)
    parser.add_argument("--max-iterations", type=int, default=finalization.DEFAULT_MAX_ITERATIONS)
    args = parser.parse_args(argv)
    try:
        result = finalize_mapping(args.mapping_root, args.max_iterations)
    except (FinalizationAdapterError, finalization.FinalizationError,
            assembly.AssemblyError, OSError, KeyError, TypeError, ValueError) as exc:
        print(f"tool-failure: {exc}")
        return 2
    print(f"finalization: {result.reason}; cycles={len(result.cycles)}; exit={result.exit_code}")
    if not result.converged:
        for component, value in result.final_fingerprint.items():
            print(f"{component}: {value}")
    return result.exit_code


if __name__ == "__main__":
    raise SystemExit(main())
