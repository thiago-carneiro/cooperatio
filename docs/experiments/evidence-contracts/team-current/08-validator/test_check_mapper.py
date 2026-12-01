"""Behavioral tests for the mapper's local map+guide+catalog completion gate."""

from __future__ import annotations

from copy import deepcopy
import json
from pathlib import Path
import sys

import pytest

import check_inventory
import check_mapper
import check_mapping

CELL_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(CELL_ROOT / "09-engine"))
import assembly

ROOT_COMMIT = "a" * 40
DIGEST_POLICY = "cooperatio-sha256-utf8-sig-lf-or-raw-v1"
ARTIFACTS = ("library-maps", "library-map-guides", "mapper-evidence-catalogs")


@pytest.fixture(autouse=True)
def declare_synthetic_checkout(monkeypatch: pytest.MonkeyPatch) -> None:
    """Declare the synthetic checkout HEAD only within this test module."""
    monkeypatch.setitem(check_mapping.DECLARED_HEADS, "lib", ROOT_COMMIT)


def evidence_record(evidence_id: str, number: int) -> dict:
    """Create one fully measured local evidence declaration."""
    return {
        "evidence_id": evidence_id,
        "library_id": "lib",
        "checkout": "lib",
        "root_commit": ROOT_COMMIT,
        "citation": f"Include/api.h:{number}",
        "symbol": f"symbol_{number}",
        "source_kind": "code-header",
        "revision": ROOT_COMMIT,
        "mode": "head",
        "sha256": str(number) * 64,
        "digest_policy": DIGEST_POLICY,
        "scope": "declared-static-mapping",
        "consumers": ["dependency-analysis", "library-maps"],
    }


def valid_records() -> list[dict]:
    """Create three records used by distinct map positions."""
    return [evidence_record(f"evidence:lib:item-{number}", number) for number in (1, 2, 3)]


def valid_map() -> dict:
    """Create a complete legacy-compatible map whose nested refs need three records."""
    return {
        "contract_version": "1",
        "version": "v2",
        "library_id": "lib",
        "root_commit": ROOT_COMMIT,
        "layers": [],
        "modules": [{
            "module_id": "core", "name": "Core", "responsibility": "Run the library",
            "visibility": "public", "source_files": ["Include/api.h"],
            "evidence_refs": ["evidence:lib:item-2"],
        }],
        "public_apis": [{
            "api_id": "function-run", "symbol": "run", "kind": "function",
            "signature": "void run(void)", "binding": "C",
            "evidence_refs": ["evidence:lib:item-3"],
        }],
        "states": [], "coupling": [], "limitations": [],
        "evidence_refs": ["evidence:lib:item-1"],
    }


def valid_catalog() -> dict:
    """Create the local target catalog, not a global evidence projection."""
    return {
        "contract_version": "1",
        "version": "v2",
        "library_id": "lib",
        "root_commit": ROOT_COMMIT,
        "evidence": valid_records(),
    }


def guide_text(records: list[dict], omitted_section: str = "") -> str:
    """Render a complete guide with a machine-reconcilable declaration table."""
    headings = ["Identity and coverage"] + list(check_mapper.REQUIRED_GUIDE_SECTIONS[1:])
    lines = ["# library-map-guide: lib", ""]
    for heading in headings:
        if heading != omitted_section:
            lines.extend([f"## {heading}", "", "Declared locally; global verification remains mandatory.", ""])
    columns = [
        "evidence_id", "library_id", "checkout", "root_commit", "citation", "symbol",
        "source_kind", "revision", "mode", "sha256", "digest_policy", "scope", "consumers",
    ]
    lines.extend(["| " + " | ".join(columns) + " |", "| " + " | ".join(["---"] * len(columns)) + " |"])
    for record in records:
        cells = [format_guide_value(record[column]) for column in columns]
        lines.append("| " + " | ".join(cells) + " |")
    return "\n".join(lines) + "\n"


def format_guide_value(value: object) -> str:
    """Format one declaration cell without hiding null or consumer structure."""
    if value is None:
        return "null"
    if isinstance(value, list):
        return ",".join(value)
    return f"`{value}`"


def package_paths(root: Path) -> tuple[Path, Path, Path]:
    """Return the three contracted paths for one target."""
    return (
        root / "bibliotecas" / "lib.map.json",
        root / "bibliotecas" / "lib.md",
        root / "evidencias" / "catalogs" / "lib.mapper-evidence-catalog.json",
    )


def write_package(root: Path, records: list[dict] | None = None) -> tuple[Path, Path, Path]:
    """Write an internally consistent valid trio under a temporary mapping root."""
    paths = package_paths(root)
    for path in paths:
        path.parent.mkdir(parents=True, exist_ok=True)
    paths[0].write_text(json.dumps(valid_map()), encoding="utf-8")
    catalog = valid_catalog()
    if records is not None:
        catalog["evidence"] = records
    paths[1].write_text(guide_text(catalog["evidence"]), encoding="utf-8")
    paths[2].write_text(json.dumps(catalog), encoding="utf-8")
    return paths


def check_paths(paths: tuple[Path, Path, Path]) -> check_mapper.MapperCheck:
    """Run the public package checker on a path trio."""
    return check_mapper.check_mapper_package(*paths)


def test_valid_trio_is_done_and_assembly_imports_the_same_guide_canon(tmp_path: Path) -> None:
    """A valid package contains every measured declaration and one section canon."""
    check = check_paths(write_package(tmp_path))

    assert check.status == "done"
    assert check.errors == ()
    assert check.measured["missing"] == []
    assert check.measured["evidence_counts"] == {"map": 3, "guide": 3, "catalog": 3}
    assert assembly.MANDATORY_GUIDE_SECTIONS is check_mapper.REQUIRED_GUIDE_SECTIONS
    assert len(check_mapper.REQUIRED_GUIDE_SECTIONS) == 9


def test_map_only_is_pending_with_real_outputs_and_no_fabricated_files(tmp_path: Path) -> None:
    """A saved map cannot infer a guide/catalog or manufacture them."""
    map_path, guide_path, catalog_path = write_package(tmp_path)
    guide_path.unlink()
    catalog_path.unlink()

    check = check_paths((map_path, guide_path, catalog_path))

    assert check.status == "pending"
    assert check.measured["missing"] == ["library-map-guides", "mapper-evidence-catalogs"]
    assert [row["present"] for row in check.measured["outputs"]] == [True, False, False]
    assert any("missing:library-map-guides" in error for error in check.errors)
    assert not guide_path.exists() and not catalog_path.exists()


def test_guide_only_is_pending_and_reports_map_and_catalog_absence(tmp_path: Path) -> None:
    """The guide alone has no completion authority either."""
    map_path, guide_path, catalog_path = write_package(tmp_path)
    map_path.unlink()
    catalog_path.unlink()

    check = check_paths((map_path, guide_path, catalog_path))

    assert check.status == "pending"
    assert check.measured["missing"] == ["library-maps", "mapper-evidence-catalogs"]
    assert [row["present"] for row in check.measured["outputs"]] == [False, True, False]


def test_missing_catalog_is_pending_without_becoming_empty_evidence(tmp_path: Path) -> None:
    """Catalog absence remains explicit rather than becoming an empty set."""
    map_path, guide_path, catalog_path = write_package(tmp_path)
    catalog_path.unlink()

    check = check_paths((map_path, guide_path, catalog_path))

    assert check.status == "pending"
    assert check.measured["missing"] == ["mapper-evidence-catalogs"]
    assert any("missing:mapper-evidence-catalogs" in error for error in check.errors)


@pytest.mark.parametrize("section", list(check_mapper.REQUIRED_GUIDE_SECTIONS))
def test_each_missing_mandatory_heading_blocks_done(tmp_path: Path, section: str) -> None:
    """Every model section is mandatory independently of evidence reconciliation."""
    map_path, guide_path, catalog_path = write_package(tmp_path)
    records = valid_records()
    guide_path.write_text(guide_text(records, section), encoding="utf-8")

    check = check_paths((map_path, guide_path, catalog_path))

    assert check.status == "failed"
    assert any("missing guide section" in error and section in error for error in check.errors)


@pytest.mark.parametrize("side", ["map", "guide"])
def test_symmetric_set_difference_on_either_side_blocks_done(tmp_path: Path, side: str) -> None:
    """Map and guide ids must reconcile exactly with the local catalog."""
    map_path, guide_path, catalog_path = write_package(tmp_path)
    if side == "map":
        payload = valid_map()
        payload["evidence_refs"] = []
        map_path.write_text(json.dumps(payload), encoding="utf-8")
    else:
        guide_path.write_text(guide_text(valid_records()[1:]), encoding="utf-8")

    check = check_paths((map_path, guide_path, catalog_path))

    assert check.status == "failed"
    assert any("evidence ids diverge" in error for error in check.errors)


def test_unknown_map_reference_is_named_and_not_found_in_root_or_guide(tmp_path: Path) -> None:
    """An undeclared reference is not silently discarded by set union."""
    map_path, guide_path, catalog_path = write_package(tmp_path)
    payload = valid_map()
    payload["evidence_refs"].append("evidence:lib:unknown")
    map_path.write_text(json.dumps(payload), encoding="utf-8")

    check = check_paths((map_path, guide_path, catalog_path))

    assert check.status == "failed"
    assert any("map-only ids=['evidence:lib:unknown']" in error for error in check.errors)


@pytest.mark.parametrize(
    "field,value",
    [
        ("citation", "Include/other.h:99"),
        ("symbol", "other_symbol"),
        ("source_kind", "build"),
        ("sha256", "f" * 64),
        ("revision", "b" * 40),
        ("mode", "working"),
        ("digest_policy", "legacy-sha256"),
        ("scope", "declared-static-dependencies"),
        ("consumers", ["dependency-graph"]),
    ],
)
def test_amended_record_attributes_fail_against_map_and_guide(
    tmp_path: Path, field: str, value: object,
) -> None:
    """Citation, identity, hash, scope and consumers reconcile against local declarations."""
    records = valid_records()
    records[0][field] = value
    paths = write_package(tmp_path, records)
    paths[1].write_text(guide_text(valid_records()), encoding="utf-8")

    check = check_paths(paths)

    assert check.status == "failed"
    assert any(field in error or "schema" in error for error in check.errors)


def test_allowlisted_working_mode_keeps_head_revision_separate_from_project_root(tmp_path: Path) -> None:
    """The two tupi working declarations do not alias project identity to HEAD."""
    records = valid_records()
    record = records[0]
    record["evidence_id"] = "evidence:tupi:api-python-get_minmax_header_words"
    record["checkout"] = "tupi"
    record["revision"] = check_mapping.DECLARED_HEADS["tupi"]
    record["mode"] = "working"
    paths = write_package(tmp_path, records)
    map_payload = valid_map()
    map_payload["evidence_refs"] = [record["evidence_id"]]
    paths[0].write_text(json.dumps(map_payload), encoding="utf-8")

    check = check_paths(paths)

    assert check.status == "done"
    assert check.measured["evidence_counts"]["catalog"] == 3


def test_duplicate_catalog_id_is_rejected_even_when_rows_are_identical(tmp_path: Path) -> None:
    """Set comparison never hides a duplicate evidence declaration."""
    records = valid_records()
    records.append(deepcopy(records[0]))
    paths = write_package(tmp_path, records)
    paths[1].write_text(guide_text(records), encoding="utf-8")

    check = check_paths(paths)

    assert check.status == "failed"
    assert any("duplicate catalog evidence id" in error for error in check.errors)


@pytest.mark.parametrize("field,value", [("library_id", "other"), ("root_commit", "b" * 40)])
def test_catalog_identity_must_match_the_map(tmp_path: Path, field: str, value: str) -> None:
    """Local target identity is the map identity, not the filename alone."""
    paths = write_package(tmp_path)
    catalog = valid_catalog()
    catalog[field] = value
    paths[2].write_text(json.dumps(catalog), encoding="utf-8")

    check = check_paths(paths)

    assert check.status == "failed"
    assert any(field in error for error in check.errors)


def test_closed_schemas_accept_valid_documents_and_reject_unknown_fields(tmp_path: Path) -> None:
    """New package contracts are closed while legacy map shape remains accepted."""
    map_path, _guide_path, catalog_path = write_package(tmp_path)
    validator = check_inventory.load_cell_validator()
    contracts = CELL_ROOT / "05-contracts"
    catalog_schema = json.loads((contracts / "mapper-evidence-catalog.schema.json").read_text(encoding="utf-8"))
    map_schema = json.loads((contracts / "library-map.schema.json").read_text(encoding="utf-8"))
    catalog = json.loads(catalog_path.read_text(encoding="utf-8"))
    catalog["unexpected"] = True

    assert validator.validate_data_text(map_path.read_text(encoding="utf-8"), map_schema, "map") == []
    errors = validator.validate_data_text(json.dumps(catalog), catalog_schema, "catalog")
    assert any("unknown field" in error for error in errors)


def test_completion_is_local_canonical_idempotent_and_owner_bounded(tmp_path: Path) -> None:
    """Only handoffs/<library>.completion.json is emitted, and only when changed."""
    paths = write_package(tmp_path)
    output = check_mapper.write_mapper_completion(check_paths(paths), tmp_path)
    first_bytes = output.read_bytes()
    first_mtime = output.stat().st_mtime_ns

    assert output == tmp_path / "handoffs" / "lib.completion.json"
    assert check_mapper.write_mapper_completion(check_paths(paths), tmp_path) == output
    assert output.read_bytes() == first_bytes
    assert output.stat().st_mtime_ns == first_mtime
    payload = json.loads(first_bytes)
    assert payload["status"] == "done" and payload["errors"] == []
    assert payload["measured"]["evidence_counts"]["catalog"] == 3
    assert all(not row["path"].startswith("/") for row in payload["measured"]["inputs"])
    for directory in ("apis", "estado", "dependencias"):
        assert not (tmp_path / directory).exists()
    assert not (tmp_path / "assembly-manifest.json").exists()
    validate_completion(output)


def validate_completion(path: Path) -> None:
    """Assert the emitted early handoff against its closed schema."""
    schema = json.loads(
        (CELL_ROOT / "05-contracts" / "mapper-completion.schema.json").read_text(encoding="utf-8")
    )
    validator = check_inventory.load_cell_validator()
    assert validator.validate_data_text(path.read_text(encoding="utf-8"), schema, path.name) == []


def test_completion_preserves_failure_and_real_missing_outputs(tmp_path: Path) -> None:
    """A failed early handoff remains evidence of failure rather than fabricated done."""
    map_path, guide_path, catalog_path = write_package(tmp_path)
    guide_path.unlink()
    catalog_path.unlink()

    output = check_mapper.write_mapper_completion(
        check_paths((map_path, guide_path, catalog_path)), tmp_path,
    )
    payload = json.loads(output.read_text(encoding="utf-8"))

    assert payload["status"] == "pending"
    assert payload["measured"]["missing"] == ["library-map-guides", "mapper-evidence-catalogs"]
    assert len(payload["measured"]["inputs"]) == 1
    validate_completion(output)


def test_artifact_graph_sequences_early_handoff_before_dependency_and_integration() -> None:
    """The graph, not a prompt comment, makes the early package a real prerequisite."""
    artifacts = json.loads((CELL_ROOT / "03-artifacts.json").read_text(encoding="utf-8"))
    by_name = {item["name"]: item for item in artifacts}

    assert by_name["mapper-evidence-catalogs"]["owner"] == "library-mapper"
    assert by_name["mapper-completions"]["depends_on"] == ["mapper-evidence-catalogs"]
    for name in ("dependency-graph", "public-api-catalog", "state-ownership-analysis", "consolidated-map"):
        assert "mapper-completions" in by_name[name]["depends_on"]
    for name in ("public-api-catalog", "state-ownership-analysis"):
        assert by_name[name]["owner"] == "integrator"
    order = list(assembly.PRODUCTION_ORDER)
    assert order.index("mapper-completions") < order.index("dependency-graph")
    assert_acyclic(by_name)


def assert_acyclic(artifacts: dict[str, dict]) -> None:
    """Assert artifact sequencing has no dependency cycle."""
    visiting: set[str] = set()
    visited: set[str] = set()

    def visit(name: str) -> None:
        if name in visiting:
            pytest.fail(f"artifact cycle at {name}")
        if name in visited:
            return
        visiting.add(name)
        for dependency in artifacts[name]["depends_on"]:
            if dependency in artifacts:
                visit(dependency)
        visiting.remove(name)
        visited.add(name)

    for artifact_name in artifacts:
        visit(artifact_name)


def test_mapper_card_outputs_only_the_early_package() -> None:
    """Global projections are explicitly outside the mapper's write boundary."""
    text = (CELL_ROOT / "04-roles" / "library-mapper.md").read_text(encoding="utf-8")
    outputs = text.split("**Outputs:**", 1)[1].split("**Exit gate:**", 1)[0]

    for artifact in ARTIFACTS + ("mapper-completions",):
        assert artifact in outputs
    assert "public-api-catalog" not in outputs
    assert "state-ownership-analysis" not in outputs
    assert "projeções globais" in outputs
