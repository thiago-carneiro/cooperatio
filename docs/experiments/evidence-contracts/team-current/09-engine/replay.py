#!/usr/bin/env python3
"""Verify and replay a frozen audit bundle without original-tree fallback."""

from __future__ import annotations

import argparse
import hashlib
import json
import os
from pathlib import Path, PurePosixPath
import stat
import subprocess
import sys

import audit_bundle
from content_identity import content_digest_bytes

CONTRACT_VERSION = "1"
VALID_EXIT = 0
MEASURED_FAILURE_EXIT = 1
REPLAY_ERROR_EXIT = 2
SUMMARY_RELATIVE_PATH = "replay-outputs/mapping-summary.json"
COMMAND_TEMPLATES = ({
    "id": "mapping-validation",
    "argv": (
        sys.executable,
        "{bundle}/cell/08-validator/check_mapping.py",
        "--mapping-root", "{bundle}/mapping",
        "--auxiliary-root", "{bundle}/aux",
        "--source-bundle", "{bundle}",
        "--summary-json", "{bundle}/" + SUMMARY_RELATIVE_PATH,
    ),
    "outputs": (SUMMARY_RELATIVE_PATH,),
},)
METADATA_PATHS = ("audit-manifest.json", "audit-manifest.schema.json", "bundle-roots.json")
DECLARED_BUNDLE_SCOPE = "declared-bundle"
DOMAIN_GATE_SCOPE = {
    "executed": ["d-citation-resolution", "d-coverage", "d-schema-validation"],
    "not_executed": ["d-dependency-evidence", "d-diagram-consistency", "d-review-findings"],
    "declaration": "Replay and semantic equivalence cover only the three executed gates.",
}


class ReplayError(ValueError):
    """The frozen bundle cannot be verified or safely executed."""


def contained_path(root: Path, candidate: Path, label: str) -> Path:
    """Require one resolved path to remain below its resolved logical root."""
    try:
        candidate.relative_to(root)
    except ValueError as exc:
        raise ReplayError(f"{label} escapes its declared root: {candidate}") from exc
    return candidate


def reject_symlink_components(bundle_root: Path, path: Path) -> None:
    """Reject every consulted symlink below the already-resolved bundle root."""
    relative = contained_path(bundle_root, path, "bundle path").relative_to(bundle_root)
    current = bundle_root
    for part in relative.parts:
        current = current / part
        if current.is_symlink():
            raise ReplayError(f"symlink in bundle path: {relative.as_posix()}")


class BundlePathResolver:
    """Resolve logical names exclusively through bundle-roots.json."""

    def __init__(self, bundle_root: Path) -> None:
        self.bundle_root = Path(bundle_root).resolve()
        payload = audit_bundle.read_bundle_json(self.bundle_root, "bundle-roots.json")
        if payload.get("contract_version") != CONTRACT_VERSION:
            raise ReplayError("unsupported bundle-roots contract version")
        self.declarations = payload.get("roots", {})
        self.auxiliary = payload.get("auxiliary", {})
        if not isinstance(self.declarations, dict) or not isinstance(self.auxiliary, dict):
            raise ReplayError("bundle roots must be an object")
        self.logical_roots = {
            name: self.declare_root(name, relative)
            for name, relative in self.declarations.items()
        }
        self.python_paths = self.declare_auxiliary_paths("python_path")
        self.git_path = self.declare_auxiliary_path(self.auxiliary["git_path"], "git_path")
        self.path_resolver = self.declare_auxiliary_path(
            self.auxiliary["path_resolver"], "path_resolver"
        )

    def declare_auxiliary_path(self, relative: str, label: str) -> Path:
        """Close auxiliary helper declarations to the same isolated root."""
        try:
            safe = audit_bundle.safe_logical_path(relative, label)
        except audit_bundle.AuditSourceError as exc:
            raise ReplayError(str(exc)) from exc
        path = (self.bundle_root / safe).resolve()
        contained_path(self.bundle_root, path, label)
        reject_symlink_components(self.bundle_root, path)
        return path

    def declare_auxiliary_paths(self, field: str) -> list[Path]:
        """Validate every interpreter search path before checker loading."""
        values = self.auxiliary.get(field)
        if not isinstance(values, list) or not values:
            raise ReplayError(f"auxiliary {field} must be a nonempty array")
        return [self.declare_auxiliary_path(item, field) for item in values]

    def declare_root(self, name: str, relative: str) -> Path:
        """Resolve one declared root and forbid absolute or escaping values."""
        try:
            safe = audit_bundle.safe_logical_path(relative, f"logical root {name}")
        except audit_bundle.AuditSourceError as exc:
            raise ReplayError(str(exc)) from exc
        root = (self.bundle_root / safe).resolve()
        contained_path(self.bundle_root, root, f"logical root {name}")
        reject_symlink_components(self.bundle_root, root)
        return root

    def resolve(self, logical_root: str, relative_path: str = "") -> Path:
        """Resolve a declared path without consulting any original checkout."""
        if logical_root not in self.logical_roots:
            raise ReplayError(f"undeclared logical root: {logical_root}")
        root = self.logical_roots[logical_root]
        try:
            if relative_path:
                relative_path = audit_bundle.safe_logical_path(relative_path, "bundle relative path")
        except audit_bundle.AuditSourceError as exc:
            raise ReplayError(str(exc)) from exc
        candidate = (root / relative_path).resolve()
        contained_path(root, candidate, "resolved logical path")
        reject_symlink_components(self.bundle_root, candidate)
        return candidate


def bundle_file(root: Path, relative_path: str) -> Path:
    """Resolve one root-relative metadata or payload path with containment."""
    safe = audit_bundle.safe_logical_path(relative_path, "bundle file")
    candidate = (root / safe).resolve()
    contained_path(root, candidate, "bundle file")
    reject_symlink_components(root, candidate)
    return candidate


def regular_bytes(root: Path, relative_path: str) -> bytes:
    """Read only a non-symlink regular file inside the frozen bundle."""
    path = bundle_file(root, relative_path)
    if path.is_symlink() or not path.exists():
        raise ReplayError(f"missing regular bundle file: {relative_path}")
    if not stat.S_ISREG(path.lstat().st_mode):
        raise ReplayError(f"bundle file is not regular: {relative_path}")
    return path.read_bytes()


def declared_bundle_digest(root: Path) -> str:
    """Hash the sorted declared path/size/content identities, not a location."""
    manifest = audit_bundle.read_bundle_json(root, "audit-manifest.json")
    rows = manifest.get("files", [])
    if not isinstance(rows, list):
        raise ReplayError("audit manifest files must be an array")
    digest = hashlib.sha256()
    for row in sorted(rows, key=lambda item: item.get("bundle_path", "")):
        safe = audit_bundle.safe_logical_path(row["bundle_path"], "bundle path")
        declared = f"{safe}\0{row['bytes']}\0{row['sha256']}\n".encode("ascii")
        digest.update(declared)
    return digest.hexdigest()


def verify_manifest_totals(manifest: dict, rows: list[dict]) -> None:
    """Cross-check declared counts and bytes before any payload is trusted."""
    if manifest.get("regular_file_count") != len(rows):
        raise ReplayError("audit manifest regular_file_count differs from files")
    total = sum(row["bytes"] for row in rows)
    if manifest.get("total_bytes") != total:
        raise ReplayError("audit manifest total_bytes differs from files")
    if len({row["bundle_path"] for row in rows}) != len(rows):
        raise ReplayError("duplicate bundle path in audit manifest")


def verified_row(root: Path, row: dict) -> None:
    """Require declared byte count and canonical digest for one payload."""
    relative_path = row["bundle_path"]
    data = regular_bytes(root, relative_path)
    if not isinstance(row.get("bytes"), int) or row["bytes"] < 0:
        raise ReplayError(f"invalid declared byte count: {relative_path}")
    if len(data) != row["bytes"]:
        raise ReplayError(f"bundle byte count differs: {relative_path}")
    if content_digest_bytes(data) != row["sha256"]:
        raise ReplayError(f"bundle content digest differs: {relative_path}")


def source_counts(rows: list[dict]) -> dict[str, int]:
    """Return explicit declared-bundle payload counts for the replay record."""
    sources = [row for row in rows if row["kind"] == "source"]
    return {
        "declared_payload_files": len(rows),
        "declared_payload_bytes": sum(row["bytes"] for row in rows),
        "declared_source_blobs": len(sources),
        "head_source_blobs": sum(row["mode"] == "head" for row in sources),
        "working_source_blobs": sum(row["mode"] == "working" for row in sources),
        "symlinks": 0,
    }


def verify_bundle(root: Path) -> dict:
    """Verify all metadata and declared blobs before loading any checker."""
    bundle_root = Path(root).resolve()
    resolver = BundlePathResolver(bundle_root)
    for relative_path in METADATA_PATHS:
        regular_bytes(bundle_root, relative_path)
    manifest = audit_bundle.read_bundle_json(bundle_root, "audit-manifest.json")
    declared_rows = manifest.get("files", [])
    rows = audit_bundle.prevalidate_records(declared_rows)
    raw_by_path = {row["bundle_path"]: row for row in declared_rows}
    for row in rows:
        row["bytes"] = raw_by_path[row["bundle_path"]].get("bytes")
    verify_manifest_totals(manifest, rows)
    for row in rows:
        verified_row(bundle_root, row)
    verification = source_counts(rows)
    verification["bundle_digest"] = declared_bundle_digest(bundle_root)
    verification["logical_roots"] = sorted(resolver.logical_roots)
    return verification


def expanded_command(template: dict, bundle_root: Path) -> list[str]:
    """Expand only {bundle}; reject unresolved placeholders and external roots."""
    argv = [str(item).replace("{bundle}", str(bundle_root)) for item in template["argv"]]
    if any("{" in item or "}" in item for item in argv):
        raise ReplayError(f"unresolved replay command placeholder: {template['id']}")
    for item in argv[1:]:
        if item.startswith("/"):
            contained_path(bundle_root, Path(item).resolve(), "replay command argument")
    return argv


def replay_environment(resolver: BundlePathResolver) -> dict[str, str]:
    """Build a minimal deterministic environment rooted in frozen instruments."""
    python_paths = [str(item) for item in resolver.python_paths]
    return {
        "LC_ALL": "C", "LANG": "C", "TZ": "UTC",
        "PATH": os.pathsep.join([str(resolver.resolve("bin")), "/usr/bin", "/bin"]),
        "PYTHONPATH": os.pathsep.join(python_paths),
        "PYTHONDONTWRITEBYTECODE": "1", "PYTHONNOUSERSITE": "1",
    }


def output_record(bundle_root: Path, relative_path: str) -> dict:
    """Hash and parse one expected command output, never invent an empty result."""
    try:
        data = regular_bytes(bundle_root, relative_path)
    except ReplayError as exc:
        return {"path": str(bundle_root / relative_path), "error": str(exc)}
    record = {
        "path": str(bundle_root / relative_path),
        "bytes": len(data), "sha256": content_digest_bytes(data),
    }
    if PurePosixPath(relative_path).suffix == ".json":
        record["payload"] = json.loads(data.decode("utf-8"))
    return record


def run_step(template: dict, resolver: BundlePathResolver) -> dict:
    """Execute one fully frozen command and capture its logs and outputs."""
    bundle_root = resolver.bundle_root
    argv = expanded_command(template, bundle_root)
    output_root = bundle_root / SUMMARY_RELATIVE_PATH
    output_root.parent.mkdir(parents=True, exist_ok=True)
    environment = replay_environment(resolver)
    completed = subprocess.run(
        argv, cwd=bundle_root, env=environment, check=False, capture_output=True,
    )
    return {
        "id": template["id"], "argv": argv,
        "template_argv": list(template["argv"]), "cwd": str(bundle_root),
        "environment": environment, "exit_code": completed.returncode,
        "stdout": completed.stdout.decode("utf-8", errors="replace"),
        "stderr": completed.stderr.decode("utf-8", errors="replace"),
        "stdout_sha256": hashlib.sha256(completed.stdout).hexdigest(),
        "stderr_sha256": hashlib.sha256(completed.stderr).hexdigest(),
        "outputs": [output_record(bundle_root, item) for item in template["outputs"]],
    }


def successful_command(command: dict) -> bool:
    """A zero process code is insufficient when a required output is absent."""
    return command["exit_code"] == VALID_EXIT and all(
        "error" not in output for output in command["outputs"]
    )


def replay_bundle(root: Path) -> dict:
    """Verify every frozen input, then run the declared mapping replay."""
    resolver = BundlePathResolver(root)
    verification = verify_bundle(resolver.bundle_root)
    commands = [run_step(template, resolver) for template in COMMAND_TEMPLATES]
    passed = all(successful_command(command) for command in commands)
    coverage = {name: value for name, value in verification.items()
                if name not in {"bundle_digest", "logical_roots"}}
    coverage.update({
        "scope": DECLARED_BUNDLE_SCOPE,
        "domain_gate_scope": DOMAIN_GATE_SCOPE,
        "full_corpus_replay": False,
        "full_corpus_status": "not-ascertained",
    })
    return {
        "contract_version": CONTRACT_VERSION,
        "status": "pass" if passed else "fail",
        "exit_code": VALID_EXIT if passed else MEASURED_FAILURE_EXIT,
        "bundle_digest": verification["bundle_digest"],
        "isolated_root": str(resolver.bundle_root),
        "coverage": coverage, "commands": commands,
        "external_fallback_detected": False,
    }


def failure_record(root: Path, error: Exception) -> dict:
    """Close a negative replay with its exact failing input and no empty pass."""
    bundle_root = Path(root).resolve()
    try:
        digest = declared_bundle_digest(bundle_root)
    except (ReplayError, OSError, ValueError, KeyError, TypeError, json.JSONDecodeError):
        digest = "unavailable"
    return {
        "contract_version": CONTRACT_VERSION, "status": "error", "exit_code": REPLAY_ERROR_EXIT,
        "bundle_digest": digest, "isolated_root": str(bundle_root),
        "coverage": {"scope": DECLARED_BUNDLE_SCOPE, "full_corpus_replay": False,
                     "full_corpus_status": "not-ascertained"},
        "commands": [], "error": {"type": type(error).__name__, "message": str(error)},
        "external_fallback_detected": False,
    }


def write_record(path: Path, record: dict) -> None:
    """Persist the closed replay record at the explicitly requested location."""
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(record, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def main(argv: list[str] | None = None) -> int:
    """Return zero only for verified commands and two for unsafe/missing input."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--bundle", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args(argv)
    try:
        record = replay_bundle(args.bundle)
    except (ReplayError, audit_bundle.AuditSourceError, OSError, ValueError,
            KeyError, TypeError, json.JSONDecodeError) as exc:
        record = failure_record(args.bundle, exc)
    write_record(args.output, record)
    print(f"replay_status={record['status']}; replay_exit={record['exit_code']}")
    if "error" in record:
        print(f"replay_error={record['error']['message']}", file=sys.stderr)
    return record["exit_code"]


if __name__ == "__main__":
    raise SystemExit(main())
