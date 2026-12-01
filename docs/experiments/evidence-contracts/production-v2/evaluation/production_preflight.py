#!/usr/bin/env python3
"""Preflight the owner-authorized P8 calibration candidate, never production A4."""

from __future__ import annotations

import argparse
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys

EVALUATION_ROOT = Path(__file__).resolve().parent
MAPPING_ROOT = EVALUATION_ROOT.parent
CELL_ROOT = MAPPING_ROOT.parents[1] / "production-cell-mapeamento-v2"
TREE_ROOT = CELL_ROOT.parents[2]
DEFAULT_AUTHORIZATION = EVALUATION_ROOT / "calibration-authorization.json"
DEFAULT_BASELINE = Path(
    "/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/baseline-v1/map"
)
EXPECTED_OUTPUTS = [
    "mapeamento/v2/checks/coverage.json",
    "mapeamento/v2/checks/citation-resolution.json",
]
WORKING_ALLOWLIST = {
    "tupi": [
        "Fontes/python/tupi.i",
        "Fontes/python/itp/itp.py",
    ]
}
INSTRUMENT_PREFIXES = (
    "docs/arquitetura/production-cell",
    "docs/arquitetura/mapeamento",
    ".orquestra/",
)


class PreflightError(ValueError):
    """A calibration input cannot be measured without guessing."""


def load_object(path: Path) -> dict:
    """Read one required JSON object with useful failure context."""
    try:
        payload = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, UnicodeError, json.JSONDecodeError) as exc:
        raise PreflightError(f"cannot read JSON {path}: {exc}") from exc
    if not isinstance(payload, dict):
        raise PreflightError(f"JSON is not an object: {path}")
    return payload


def sha256_file(path: Path) -> str:
    """Return the raw-byte identity used by the calibration authorization."""
    try:
        return hashlib.sha256(path.read_bytes()).hexdigest()
    except OSError as exc:
        raise PreflightError(f"cannot hash {path}: {exc}") from exc


def authorization_problems(authorization: dict) -> list[str]:
    """Require the narrow candidate authorization while preserving the NO-GO."""
    problems = []
    expected_flags = {
        "status": "authorized",
        "kind": "p8-calibration-candidate",
        "candidate_production_allowed": True,
        "calibration_only": True,
        "A4_allowed": False,
        "acceptance_allowed": False,
        "improvement_proven": False,
        "independent_review_complete": False,
        "authorized_outputs": EXPECTED_OUTPUTS,
    }
    for field, expected in expected_flags.items():
        if authorization.get(field) != expected:
            problems.append(f"authorization {field} differs from calibration contract")
    if authorization.get("reasons"):
        problems.append("authorization contains unresolved reasons")
    return problems


def verify_authorization_inputs(authorization: dict) -> list[str]:
    """Rehash every input bound to the owner-authorized candidate decision."""
    problems = []
    records = authorization.get("inputs", {})
    if not isinstance(records, dict) or not records:
        return ["authorization has no bound inputs"]
    for name, record in sorted(records.items()):
        if not isinstance(record, dict) or not isinstance(record.get("path"), str):
            problems.append(f"invalid authorization input record: {name}")
            continue
        path = Path(record["path"])
        if not path.is_file() or sha256_file(path) != record.get("sha256"):
            problems.append(f"authorization input missing or stale: {name}")
    return problems


def eligible_projects(inventory: dict) -> list[dict]:
    """Derive the eligible identities from the frozen v1 inventory."""
    projects = inventory.get("projects")
    if not isinstance(projects, list) or not projects:
        raise PreflightError("baseline inventory has no projects")
    eligible = [row for row in projects if row.get("eligibility") == "eligible"]
    identifiers = [row.get("library_id") for row in eligible]
    if len(eligible) != 10 or len(set(identifiers)) != 10 or None in identifiers:
        raise PreflightError(f"unexpected baseline eligible set: {identifiers}")
    return sorted(eligible, key=lambda row: row["library_id"])


def baseline_heads(baseline_root: Path) -> dict[str, list[str]]:
    """Recover historical HEAD candidates independently of current checkouts."""
    snapshot_path = baseline_root / "evidencias" / "source-snapshots.json"
    snapshots = load_object(snapshot_path)
    revisions: dict[str, set[str]] = {}
    for row in snapshots.get("sources", []):
        if row.get("mode") == "head":
            revisions.setdefault(row["checkout"], set()).add(row["revision"])
    return {name: sorted(values) for name, values in revisions.items()}


def git_text(checkout: Path, arguments: list[str]) -> str:
    """Run one read-only Git query with an explicit safe checkout."""
    command = ["git", "-c", f"safe.directory={checkout}", "-C", str(checkout)] + arguments
    completed = subprocess.run(command, check=False, capture_output=True, text=True)
    if completed.returncode:
        raise PreflightError(f"git failed for {checkout}: {completed.stderr.strip()}")
    return completed.stdout.strip()


def classify_status(lines: list[str]) -> dict:
    """Separate source, instrument and untracked deltas without merging them."""
    groups = {"source_changed": [], "instrument_changed": [], "untracked": [], "other_changed": []}
    for line in lines:
        relative = line[3:] if len(line) > 3 else ""
        if line.startswith("??"):
            groups["untracked"].append(line)
        elif relative.startswith(INSTRUMENT_PREFIXES):
            groups["instrument_changed"].append(line)
        elif relative:
            groups["source_changed"].append(line)
        else:
            groups["other_changed"].append(line)
    return groups


def checkout_profile(tree_root: Path, project: dict, checkout: dict, historical: dict) -> dict:
    """Re-read branch, HEAD, root and dirty state for one real checkout."""
    name = checkout["path"]
    path = tree_root / name
    head = git_text(path, ["rev-parse", "HEAD"])
    root = git_text(path, ["rev-list", "--max-parents=0", "HEAD"])
    status = git_text(path, ["status", "--short", "--untracked-files=all"]).splitlines()
    status = [line for line in status if line]
    old_heads = historical.get(name, [])
    return {
        "path": name,
        "selected": checkout["selected"],
        "worktree": checkout["worktree"],
        "branch": git_text(path, ["branch", "--show-current"]),
        "head": head,
        "root_commit": root,
        "root_matches_inventory": root == project["root_commit"],
        "baseline_head_candidates": old_heads,
        "head_changed_from_baseline": bool(old_heads) and head not in old_heads,
        "baseline_dirty_status": "unknown-not-machine-recorded",
        "dirty_status_separate_from_head": True,
        "status_short": status,
        "delta_classes": classify_status(status),
        "working_allowlist": WORKING_ALLOWLIST.get(project["library_id"], []),
        "revision_mode": "head-plus-explicit-working-allowlist",
    }


def build_preflight(authorization_path: Path, baseline_root: Path, tree_root: Path) -> dict:
    """Measure all required candidate inputs before any producer write."""
    authorization = load_object(authorization_path)
    problems = authorization_problems(authorization)
    problems += verify_authorization_inputs(authorization)
    inventory_path = baseline_root / "inventario" / "bibliotecas.json"
    inventory = load_object(inventory_path)
    eligible = eligible_projects(inventory)
    historical = baseline_heads(baseline_root)
    profiles = []
    for project in inventory["projects"]:
        for checkout in project["checkouts"]:
            if not checkout["worktree"]:
                profiles.append(checkout_profile(tree_root, project, checkout, historical))
    problems += [f"project identity drift: {row['path']}" for row in profiles
                 if not row["root_matches_inventory"]]
    if problems:
        raise PreflightError("; ".join(problems))
    return {
        "contract_version": "1",
        "kind": "p8-calibration-candidate-preflight",
        "evaluation_status": "calibration-candidate, not accepted",
        "A4_allowed": False,
        "acceptance_allowed": False,
        "improvement_proven": False,
        "authorization": authorization_path.resolve().as_posix(),
        "authorization_sha256": sha256_file(authorization_path),
        "baseline_inventory": inventory_path.resolve().as_posix(),
        "baseline_inventory_sha256": sha256_file(inventory_path),
        "eligible_library_ids": [row["library_id"] for row in eligible],
        "checkouts": profiles,
    }


def early_package_problems(mapping_root: Path, eligible_ids: list[str]) -> list[str]:
    """Block dependency analysis when any required mapper trio is incomplete."""
    problems = []
    for library_id in sorted(set(eligible_ids)):
        base = mapping_root / "bibliotecas" / f"{library_id}.map.json"
        guide = mapping_root / "bibliotecas" / f"{library_id}.md"
        catalog = mapping_root / "evidencias" / "catalogs" / f"{library_id}.mapper-evidence-catalog.json"
        completion = mapping_root / "handoffs" / f"{library_id}.completion.json"
        for path in (base, guide, catalog, completion):
            if not path.is_file():
                problems.append(f"missing early package: {library_id}: {path.name}")
        if completion.is_file() and load_object(completion).get("status") != "done":
            problems.append(f"incomplete early package: {library_id}")
    return problems


def write_json(path: Path, payload: dict) -> None:
    """Write deterministic candidate metadata below its declared output."""
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def main(argv: list[str] | None = None) -> int:
    """Authorize only candidate preflight output; every failure blocks writes."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--authorization", type=Path, default=DEFAULT_AUTHORIZATION)
    parser.add_argument("--baseline-inventory", type=Path)
    parser.add_argument("--tree-root", type=Path, default=TREE_ROOT)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args(argv)
    baseline_root = args.baseline_inventory.parent.parent if args.baseline_inventory else DEFAULT_BASELINE
    try:
        result = build_preflight(args.authorization, baseline_root, args.tree_root)
        write_json(args.output, result)
    except (PreflightError, OSError, KeyError, TypeError, ValueError) as exc:
        print(json.dumps({"status": "blocked", "reason": str(exc)}, sort_keys=True))
        return 2
    print(json.dumps({"status": "calibration-candidate", "eligible": 10,
                      "checkouts": len(result["checkouts"])}, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
