"""Resolve only declared cell paths and explicitly authorized external roots."""

from __future__ import annotations

import glob
import os
from collections.abc import Mapping
from pathlib import Path

VERSION_FIELD = "{version}"


class PathResolutionError(Exception):
    """A declared path or root violates the external containment contract."""


def validate_version_label(version_label: str | None) -> None:
    """Reject labels that can become an absolute path or a parent component."""
    if not isinstance(version_label, str) or not version_label:
        raise PathResolutionError(f"{VERSION_FIELD} requires a nonempty version-label")
    if version_label == "..":
        raise PathResolutionError("version-label cannot be '..': parent traversal")
    if "/" in version_label or "\\" in version_label:
        raise PathResolutionError("version-label cannot contain path separators ('/' or '\\')")


def versioned(value: str, version_label: str | None) -> str:
    """Substitute a safe layout version field; other paths stay unchanged."""
    if VERSION_FIELD not in value:
        return value
    validate_version_label(version_label)
    return value.replace(VERSION_FIELD, version_label)


def absolute_path(folder: Path, candidate: Path) -> Path:
    """Normalize a path lexically against the cell, without resolving links."""
    path = candidate if candidate.is_absolute() else folder / candidate
    return Path(os.path.abspath(str(path)))


def contained(candidate: Path, root: Path) -> bool:
    """Whether candidate is root itself or is lexically below root."""
    try:
        candidate.relative_to(root)
        return True
    except ValueError:
        return False


def declared_external_roots(folder: Path, layout: dict) -> dict[str, Path] | None:
    """Parse only the layout's explicit roots; absence selects legacy mode."""
    if "external-roots" not in layout:
        return None
    declarations = layout["external-roots"]
    if not isinstance(declarations, dict):
        raise PathResolutionError("layout 'external-roots' has to be an object of named paths")
    label = layout.get("version-label")
    roots: dict[str, Path] = {}
    base = absolute_path(Path.cwd(), folder)
    for logical_id in sorted(declarations):
        declared = declarations[logical_id]
        if not logical_id or not isinstance(declared, str) or not declared:
            raise PathResolutionError("each external root needs a nonempty id and path string")
        roots[logical_id] = absolute_path(base, Path(versioned(declared, label)))
    return roots


def authorized_root(candidate: Path, folder: Path, roots: Mapping[str, Path]) -> Path:
    """Select the deepest explicitly declared root containing candidate."""
    normalized = absolute_path(folder, candidate)
    ordered = sorted(roots.values(), key=lambda path: len(path.parts), reverse=True)
    for root in ordered:
        normalized_root = absolute_path(folder, root)
        if contained(normalized, normalized_root):
            return normalized_root
    raise PathResolutionError(f"path is outside declared roots: {normalized}")


def resolve_files(candidate: Path, *, magic: bool) -> list[Path]:
    """Expand exactly one non-recursive pattern and keep only file matches."""
    rows = glob.glob(str(candidate), recursive=False) if magic else [str(candidate)]
    return [Path(row) for row in sorted(rows) if Path(row).is_file()]


def legacy_patterns(folder: Path, patterns: list[str]) -> list[str]:
    """Preserve the old parent-literal behavior when no roots were declared."""
    out = []
    for pattern in patterns:
        if pattern.startswith("../"):
            literal = folder / pattern
            if literal.is_file():
                out.append(Path(os.path.relpath(literal, folder)).as_posix())
            continue
        out.extend(sorted(path.relative_to(folder).as_posix() for path in folder.glob(pattern)))
    return out


def pattern_root(candidate: Path, folder: Path, roots: Mapping[str, Path],
               absolute_declared: bool) -> Path:
    """Allow cell-relative paths; absolute paths need a declared external root."""
    if not absolute_declared and contained(candidate, folder):
        return folder
    return authorized_root(candidate, folder, roots)


def secure_pattern(folder: Path, pattern: str, roots: Mapping[str, Path],
                   version_label: str | None) -> list[str]:
    """Resolve one declared pattern, checking every file's resolved identity."""
    if not pattern:
        raise PathResolutionError("a declared path cannot be empty")
    if "**" in pattern:
        raise PathResolutionError(f"recursive patterns are not allowed: {pattern}")
    expanded = versioned(pattern, version_label)
    declared = Path(expanded)
    candidate = absolute_path(folder, declared)
    root = pattern_root(candidate, folder, roots, declared.is_absolute())
    resolved_root = absolute_path(folder, root).resolve()
    matches: dict[Path, str] = {}
    for match in resolve_files(candidate, magic=glob.has_magic(expanded)):
        identity = match.resolve()
        if not contained(identity, resolved_root):
            raise PathResolutionError(f"path is outside declared roots: {identity}")
        relative = Path(os.path.relpath(str(match), str(folder))).as_posix()
        matches.setdefault(identity, relative)
    return sorted(matches.values())


def resolve_patterns(folder: Path, patterns: list[str], external_roots=None,
                     version_label: str | None = None) -> list[str]:
    """Resolve declared paths in legacy mode or under explicit external roots."""
    if external_roots is None:
        return legacy_patterns(folder, patterns)
    base = absolute_path(Path.cwd(), folder)
    resolved: dict[Path, str] = {}
    for pattern in patterns:
        for relative in secure_pattern(base, pattern, external_roots, version_label):
            identity = (base / relative).resolve()
            resolved.setdefault(identity, relative)
    return [resolved[identity] for identity in sorted(resolved, key=lambda path: resolved[path])]
