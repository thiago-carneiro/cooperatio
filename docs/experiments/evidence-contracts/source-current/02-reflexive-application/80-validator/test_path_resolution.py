"""Behavior tests for declared external path and glob resolution."""

from __future__ import annotations

from pathlib import Path

import pytest

import path_resolution as paths
import validator

MAP_GLOB = "../mapeamento/{version}/bibliotecas/*.map.json"
GUIDE_GLOB = "../mapeamento/{version}/guias/*.md"
EXTERNAL_LAYOUT = {
    "version-label": "v2",
    "external-roots": {"mapping": "../mapeamento/{version}"},
}


def external_cell(root: Path) -> Path:
    """Create a cell beside ten external maps and ten external guides."""
    folder = root / "production-cell-mapeamento-v2"
    libraries = root / "mapeamento" / "v2" / "bibliotecas"
    guides = root / "mapeamento" / "v2" / "guias"
    libraries.mkdir(parents=True)
    guides.mkdir(parents=True)
    folder.mkdir()
    for index in range(10):
        (libraries / f"library-{index:02d}.map.json").write_text("{}\n", encoding="utf-8")
        (guides / f"library-{index:02d}.md").write_text("# Guide\n", encoding="utf-8")
    return folder


def declared_roots(folder: Path) -> dict[str, Path]:
    roots = paths.declared_external_roots(folder, EXTERNAL_LAYOUT)
    assert roots is not None
    return roots


def test_external_globs_resolve_ten_stable_posix_ids_each(tmp_path: Path) -> None:
    folder = external_cell(tmp_path)
    roots = declared_roots(folder)
    maps = paths.resolve_patterns(folder, [MAP_GLOB], roots, "v2")
    guides = paths.resolve_patterns(folder, [GUIDE_GLOB], roots, "v2")
    assert len(maps) == len(guides) == 10
    assert [Path(row).name for row in maps] == [f"library-{i:02d}.map.json" for i in range(10)]
    assert [Path(row).name for row in guides] == [f"library-{i:02d}.md" for i in range(10)]
    assert maps == paths.resolve_patterns(folder, [MAP_GLOB], roots, "v2")
    assert all(row.startswith("../mapeamento/v2/") for row in maps + guides)
    assert all("\\" not in row for row in maps + guides)


def test_existing_external_literal_resolves(tmp_path: Path) -> None:
    folder = external_cell(tmp_path)
    literal = "../mapeamento/v2/bibliotecas/library-03.map.json"
    assert paths.resolve_patterns(folder, [literal], declared_roots(folder)) == [literal]


def test_absent_literal_and_glob_stay_empty_for_pending(tmp_path: Path) -> None:
    folder = external_cell(tmp_path)
    roots = declared_roots(folder)
    absent = "../mapeamento/v2/bibliotecas/absent.map.json"
    absent_glob = "../mapeamento/v2/bibliotecas/absent-*.map.json"
    assert paths.resolve_patterns(folder, [absent, absent_glob], roots) == []


def test_version_field_is_substituted_and_requires_a_label(tmp_path: Path) -> None:
    folder = external_cell(tmp_path)
    roots = declared_roots(folder)
    assert len(paths.resolve_patterns(folder, [MAP_GLOB], roots, "v2")) == 10
    with pytest.raises(paths.PathResolutionError, match="version-label"):
        paths.resolve_patterns(folder, [MAP_GLOB], roots)
    with pytest.raises(paths.PathResolutionError, match="version-label"):
        paths.declared_external_roots(folder, {"external-roots": EXTERNAL_LAYOUT["external-roots"]})


@pytest.mark.parametrize("pattern", [
    "../outside.txt",
    "../other/secret.md",
    "../mapeamento/v2/**/*.map.json",
])
def test_escape_undeclared_root_and_recursive_patterns_are_rejected(
        tmp_path: Path, pattern: str) -> None:
    folder = external_cell(tmp_path)
    (tmp_path / "outside.txt").write_text("secret\n", encoding="utf-8")
    with pytest.raises(paths.PathResolutionError):
        paths.resolve_patterns(folder, [pattern], declared_roots(folder))


def test_absolute_undeclared_path_is_rejected(tmp_path: Path) -> None:
    folder = external_cell(tmp_path)
    outside = tmp_path / "outside.txt"
    outside.write_text("secret\n", encoding="utf-8")
    with pytest.raises(paths.PathResolutionError, match="outside declared roots"):
        paths.resolve_patterns(folder, [str(outside)], declared_roots(folder))


def test_symlink_escaping_a_declared_root_is_rejected(tmp_path: Path) -> None:
    folder = external_cell(tmp_path)
    outside = tmp_path / "outside.txt"
    outside.write_text("secret\n", encoding="utf-8")
    link = tmp_path / "mapeamento" / "v2" / "bibliotecas" / "escape.map.json"
    link.symlink_to(outside)
    literal = "../mapeamento/v2/bibliotecas/escape.map.json"
    with pytest.raises(paths.PathResolutionError, match="outside declared roots"):
        paths.resolve_patterns(folder, [literal], declared_roots(folder))


def test_absolute_contracted_literal_and_deduplication_resolve(tmp_path: Path) -> None:
    folder = external_cell(tmp_path)
    roots = declared_roots(folder)
    absolute = tmp_path / "mapeamento" / "v2" / "bibliotecas" / "library-03.map.json"
    rows = paths.resolve_patterns(
        folder, [str(absolute), MAP_GLOB, "../mapeamento/v2/bibliotecas/library-03.map.json"],
        roots, "v2")
    assert len(rows) == 10
    assert rows == sorted(set(rows))
    assert "../mapeamento/v2/bibliotecas/library-03.map.json" in rows


def test_directory_and_non_file_matches_vanish(tmp_path: Path) -> None:
    folder = external_cell(tmp_path)
    root_file = tmp_path / "mapeamento" / "v2" / "root.txt"
    root_file.write_text("file\n", encoding="utf-8")
    roots = declared_roots(folder)
    directory = "../mapeamento/v2/bibliotecas"
    assert paths.resolve_patterns(folder, [directory], roots) == []
    assert paths.resolve_patterns(folder, ["../mapeamento/v2/*"], roots) == [
        "../mapeamento/v2/root.txt"]


def test_secure_mode_still_resolves_declared_cell_paths(tmp_path: Path) -> None:
    folder = external_cell(tmp_path)
    local = folder / "local"
    local.mkdir()
    (local / "artifact.md").write_text("# Artifact\n", encoding="utf-8")
    assert paths.resolve_patterns(
        folder, ["local/*.md", "local/artifact.md"], declared_roots(folder)) == [
            "local/artifact.md"]


def test_legacy_none_preserves_parent_literal_and_rejects_parent_glob(tmp_path: Path) -> None:
    folder = external_cell(tmp_path)
    outside = tmp_path / "prior-method.md"
    outside.write_text("# Prior\n", encoding="utf-8")
    assert paths.resolve_patterns(folder, ["../prior-method.md"]) == ["../prior-method.md"]
    assert validator.resolve_patterns(folder, ["../prior-method.md"]) == ["../prior-method.md"]
    assert paths.resolve_patterns(folder, [MAP_GLOB], version_label="v2") == []
    assert validator.resolve_patterns(folder, [MAP_GLOB]) == []


def test_layout_merge_keeps_the_explicit_external_roots() -> None:
    override = {"version": 1, **EXTERNAL_LAYOUT}
    merged = validator.merge_layout(validator.DEFAULT_LAYOUT, override)
    assert merged["external-roots"] == EXTERNAL_LAYOUT["external-roots"]
    assert "external-roots" in validator.LAYOUT_TOP_KEYS


def test_gate_map_pairs_receives_secure_roots_and_version(tmp_path: Path) -> None:
    folder = external_cell(tmp_path)
    artifact = validator.Artifact("maps", [MAP_GLOB], "writer", [], gates=["d-coverage"])
    pairs = validator.gate_map_pairs(
        folder, {"maps": artifact}, declared_roots(folder), "v2")
    assert len(pairs) == 10
    assert {gate for gate, _ in pairs} == {"d-coverage"}


def declaration_checker(
        folder: Path, artifacts: dict[str, validator.Artifact]) -> validator.Checker:
    checker = validator.Checker.__new__(validator.Checker)
    checker.folder = folder
    checker.artifacts = artifacts
    checker.external_roots = declared_roots(folder)
    checker.layout = {"version-label": "v2"}
    checker.measurements = []
    checker.notes = []
    return checker


def test_existing_proposed_external_glob_has_no_pending(tmp_path: Path) -> None:
    folder = external_cell(tmp_path)
    artifact = validator.Artifact("maps", [MAP_GLOB], "writer", [], proposed=True)
    checker = declaration_checker(folder, {"maps": artifact})
    checker.check_declared_artifacts()
    assert checker.measurements == []
    assert checker.pending_by_gate() == {}
    assert checker.unaccepted_pending(frozenset()) == {}
    assert checker.artifacts["maps"].proposed is True


def test_truly_absent_proposed_literal_remains_pending(tmp_path: Path) -> None:
    folder = external_cell(tmp_path)
    absent = "../mapeamento/v2/bibliotecas/absent.map.json"
    artifact = validator.Artifact("missing", [absent], "writer", [], proposed=True)
    checker = declaration_checker(folder, {"missing": artifact})
    checker.check_declared_artifacts()
    assert [(row.document, row.passed) for row in checker.measurements] == [(absent, None)]
    assert checker.unaccepted_pending(frozenset()) == {"p-declared": 1}


def test_version_traversal_cannot_resolve_or_read_external_file(tmp_path: Path) -> None:
    folder = tmp_path / "cell"
    folder.mkdir()
    attack = "../../../etc"
    layout = {"version-label": attack, "external-roots": {"mapping": "/opt/{version}"}}
    with pytest.raises(paths.PathResolutionError, match="version-label"):
        roots = paths.declared_external_roots(folder, layout)
        resolved = paths.resolve_patterns(
            folder, ["/opt/{version}/passwd"], roots, attack)
        for relative in resolved:
            content = (folder / relative).read_text(encoding="utf-8")
            print(f"escape_read={(folder / relative).resolve()}: {content.splitlines()[0]}")


TRAVERSAL_LABELS = (
    "../../../etc",
    "/etc",
    "..",
    "../etc",
    "v2/../../etc",
    "v2//../etc",
    r"..\..\etc",
)


@pytest.mark.parametrize("attack", TRAVERSAL_LABELS)
def test_version_label_rejects_traversal_and_path_separators(attack: str) -> None:
    with pytest.raises(paths.PathResolutionError, match="version-label"):
        paths.versioned("mapeamento/{version}", attack)


@pytest.mark.parametrize("label", ["v1", "v2", "v1.2"])
def test_normal_version_labels_remain_valid(label: str) -> None:
    assert paths.versioned("mapeamento/{version}", label) == f"mapeamento/{label}"


def test_path_without_version_field_ignores_the_label(tmp_path: Path) -> None:
    folder = external_cell(tmp_path)
    literal = "../mapeamento/v2/bibliotecas/library-03.map.json"
    roots = declared_roots(folder)
    assert paths.versioned(literal, "../../../etc") == literal
    assert paths.resolve_patterns(folder, [literal], roots, "../../../etc") == [literal]
