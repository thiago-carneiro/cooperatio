"""Behavioral tests for the inventory-only domain checks."""

from __future__ import annotations

from copy import deepcopy
import json
from pathlib import Path

import pytest

import check_inventory


ROOT_COMMIT = "a" * 40
SECOND_ROOT_COMMIT = "b" * 40
CELL_ROOT = Path(__file__).resolve().parents[1]
SCHEMA_PATH = CELL_ROOT / "05-contracts" / "library-inventory.schema.json"


def build_inventory_fixture(tmp_path: Path) -> tuple[Path, Path, Path, dict]:
    """Create one eligible project with a resolvable build citation."""
    tree_root = tmp_path / "tree"
    checkout = tree_root / "alpha"
    checkout.mkdir(parents=True)
    (checkout / "CMakeLists.txt").write_text("project(alpha LANGUAGES C)\n", encoding="utf-8")
    mapping_root = tmp_path / "mapping"
    mapping_root.mkdir()
    guide_path = mapping_root / "inventario" / "README.md"
    guide_path.parent.mkdir()
    payload = {
        "contract_version": "1",
        "version": "v1",
        "projects": [
            {
                "library_id": "alpha",
                "canonical_name": "alpha",
                "root_commit": ROOT_COMMIT,
                "checkouts": [{"path": "alpha", "worktree": False, "selected": True}],
                "eligibility": "eligible",
                "coverage_status": "pending",
                "map_path": "bibliotecas/alpha.map.json",
                "exclusion_kind": "none",
                "owner_decision": None,
                "evidence": [
                    {
                        "citation": "CMakeLists.txt:1",
                        "symbol": "alpha",
                        "source_kind": "build",
                        "root_commit": ROOT_COMMIT,
                    }
                ],
            }
        ],
    }
    guide_path.write_text("`alpha`: `CMakeLists.txt:1`\n", encoding="utf-8")
    inventory_path = mapping_root / "inventario" / "bibliotecas.json"
    inventory_path.write_text(json.dumps(payload), encoding="utf-8")
    return inventory_path, tree_root, mapping_root, payload


def validate_fixture(
    inventory_path: Path,
    tree_root: Path,
    mapping_root: Path,
    *,
    require_maps: bool = False,
) -> check_inventory.InventoryReport:
    """Validate a fixture with git identity resolution replaced at the boundary."""
    return check_inventory.validate_inventory(
        inventory_path=inventory_path,
        tree_root=tree_root,
        schema_path=SCHEMA_PATH,
        mapping_root=mapping_root,
        require_maps=require_maps,
        root_resolver=lambda checkout: ROOT_COMMIT,
    )


def test_valid_inventory_passes_schema_citations_and_structure(tmp_path: Path) -> None:
    """A well-formed eligible project passes every inventory-local check."""
    inventory_path, tree_root, mapping_root, _ = build_inventory_fixture(tmp_path)

    report = validate_fixture(inventory_path, tree_root, mapping_root)

    assert report.schema_errors == ()
    assert report.structure_errors == ()
    assert report.citation_errors == ()
    assert report.coverage_errors == ()
    assert report.citations_total == 1
    assert report.eligible_total == 1


def test_duplicate_library_id_is_rejected(tmp_path: Path) -> None:
    """Two entries with one position key cannot silently enter the inventory."""
    inventory_path, tree_root, mapping_root, payload = build_inventory_fixture(tmp_path)
    duplicate = deepcopy(payload["projects"][0])
    duplicate["root_commit"] = SECOND_ROOT_COMMIT
    duplicate["checkouts"] = [{"path": "beta", "worktree": False, "selected": True}]
    duplicate["evidence"] = []
    payload["projects"].append(duplicate)
    (tree_root / "beta").mkdir()
    inventory_path.write_text(json.dumps(payload), encoding="utf-8")

    report = validate_fixture(inventory_path, tree_root, mapping_root)

    assert any("duplicate library_id 'alpha'" in error for error in report.structure_errors)


def test_unknown_inventory_field_is_rejected_by_schema(tmp_path: Path) -> None:
    """An unknown top-level field fails the closed inventory contract."""
    inventory_path, tree_root, mapping_root, payload = build_inventory_fixture(tmp_path)
    payload["unexpected_field"] = True
    inventory_path.write_text(json.dumps(payload), encoding="utf-8")

    report = validate_fixture(inventory_path, tree_root, mapping_root)

    assert any("unknown field 'unexpected_field'" in error for error in report.schema_errors)


def test_out_of_range_evidence_line_is_rejected(tmp_path: Path) -> None:
    """A citation beyond the end of its source file fails resolution."""
    inventory_path, tree_root, mapping_root, payload = build_inventory_fixture(tmp_path)
    payload["projects"][0]["evidence"][0]["citation"] = "CMakeLists.txt:2"
    inventory_path.write_text(json.dumps(payload), encoding="utf-8")

    report = validate_fixture(inventory_path, tree_root, mapping_root)

    assert any("outside the source file" in error for error in report.citation_errors)


def test_pending_map_blocks_only_final_coverage(tmp_path: Path) -> None:
    """Inventory-local checks pass while final map coverage remains honestly pending."""
    inventory_path, tree_root, mapping_root, _ = build_inventory_fixture(tmp_path)

    inventory_report = validate_fixture(inventory_path, tree_root, mapping_root)
    final_report = validate_fixture(inventory_path, tree_root, mapping_root, require_maps=True)

    assert inventory_report.pending_eligible == ("alpha",)
    assert inventory_report.coverage_errors == ()
    assert any("eligible target 'alpha' has no map" in error for error in final_report.coverage_errors)


def test_result_emission_does_not_fabricate_dependent_domain_results(tmp_path: Path) -> None:
    """Only the self-contained schema result is emitted in this wave."""
    inventory_path, tree_root, mapping_root, _ = build_inventory_fixture(tmp_path)
    report = validate_fixture(inventory_path, tree_root, mapping_root)
    checks_dir = mapping_root / "checks"

    check_inventory.write_inventory_domain_results(
        report=report,
        cell_root=CELL_ROOT,
        schema_path=SCHEMA_PATH,
        checks_dir=checks_dir,
    )

    result = json.loads((checks_dir / "schema-validation.json").read_text(encoding="utf-8"))
    assert result["format_version"] == "2"
    assert "contract_version" not in result
    assert any(item["path"].endswith("05-contracts/domain-assertions.json")
               for item in result["inputs"])
    assert not (checks_dir / "citation-resolution.json").exists()
    assert not (checks_dir / "coverage.json").exists()


def test_valid_inventory_requires_a_nonempty_projects_array(tmp_path: Path) -> None:
    """An empty catalog cannot claim that discovery measured the tree."""
    inventory_path, tree_root, mapping_root, payload = build_inventory_fixture(tmp_path)
    payload["projects"] = []
    inventory_path.write_text(json.dumps(payload), encoding="utf-8")

    with pytest.raises(check_inventory.InventoryInputError, match="non-empty projects array"):
        validate_fixture(inventory_path, tree_root, mapping_root)


def test_pending_coverage_is_printed_as_pending(
    tmp_path: Path,
    capsys: pytest.CaptureFixture[str],
) -> None:
    """A map-free inventory cannot print final coverage as passed."""
    inventory_path, tree_root, mapping_root, _ = build_inventory_fixture(tmp_path)
    report = validate_fixture(inventory_path, tree_root, mapping_root)

    check_inventory.print_report(report)

    assert "d-coverage: pending" in capsys.readouterr().out


def test_external_domain_result_paths_avoid_unexpanded_globs() -> None:
    """The validator's external-path policy requires literal result paths."""
    layout = json.loads((CELL_ROOT / "layout.json").read_text(encoding="utf-8"))

    assert layout["domain-results"]
    assert all("*" not in path for path in layout["domain-results"])


def test_inventory_schema_applies_min_length(tmp_path: Path) -> None:
    """Inventory document validation does not discard standard string constraints."""
    inventory_path, tree_root, mapping_root, payload = build_inventory_fixture(tmp_path)
    payload["projects"][0]["library_id"] = "a"
    inventory_path.write_text(json.dumps(payload), encoding="utf-8")
    schema = json.loads(SCHEMA_PATH.read_text(encoding="utf-8"))
    library_id_schema = schema["properties"]["projects"]["items"]["properties"]["library_id"]
    del library_id_schema["pattern"]
    library_id_schema["minLength"] = 2
    schema_path = tmp_path / "inventory.schema.json"
    schema_path.write_text(json.dumps(schema), encoding="utf-8")

    report = check_inventory.validate_inventory(
        inventory_path=inventory_path,
        tree_root=tree_root,
        schema_path=schema_path,
        mapping_root=mapping_root,
        root_resolver=lambda checkout: ROOT_COMMIT,
    )

    assert report.schema_errors != ()


def test_inventory_invalid_schema_reports_metaschema_not_instance_errors(tmp_path: Path) -> None:
    """The inventory boundary never uses a malformed schema to validate its document."""
    inventory_path, tree_root, mapping_root, _ = build_inventory_fixture(tmp_path)
    schema = json.loads(SCHEMA_PATH.read_text(encoding="utf-8"))
    schema["required"] = "projects"
    schema_path = tmp_path / "inventory.schema.json"
    schema_path.write_text(json.dumps(schema), encoding="utf-8")

    report = check_inventory.validate_inventory(
        inventory_path=inventory_path,
        tree_root=tree_root,
        schema_path=schema_path,
        mapping_root=mapping_root,
        root_resolver=lambda checkout: ROOT_COMMIT,
    )

    assert any("metaschema" in error for error in report.schema_errors)
    assert "unknown field" not in " ".join(report.schema_errors)
