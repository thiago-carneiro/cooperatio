#!/usr/bin/env python3
"""Compare mapping and validator hashes on the recorded source revisions."""

from __future__ import annotations

import hashlib
import json
import subprocess
import sys
from pathlib import Path

sys.dont_write_bytecode = True

from verify_round2 import CELL_ROOT, MAP_ROOT, check_mapping

TREE_ROOT = Path("/tgdesenv/src/proj0/u4w7/src/itp")
OUTPUT = Path("/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/verify-r2/corpus-hashes.json")


def validator_policy_digest(data: bytes) -> str:
    try:
        text = data.decode("utf-8-sig")
    except UnicodeDecodeError:
        return hashlib.sha256(data).hexdigest()
    normalized = text.replace("\r\n", "\n").replace("\r", "\n")
    return hashlib.sha256(normalized.encode("utf-8")).hexdigest()


def checkout_root(checkout: str) -> Path:
    if checkout in check_mapping.EXTERNAL_CHECKOUTS:
        return check_mapping.EXTERNAL_CHECKOUT_ROOT / checkout
    return TREE_ROOT / checkout


def read_snapshot(source: dict) -> bytes:
    root = checkout_root(source["checkout"])
    if source["mode"] == "working-tree":
        return (root / source["path"]).read_bytes()
    completed = subprocess.run(
        ["git", "-c", f"safe.directory={root}", "-C", str(root), "show",
         f"{source['revision']}:{source['path']}"],
        check=False, capture_output=True,
    )
    if completed.returncode != 0:
        raise RuntimeError(completed.stderr.decode("utf-8", errors="replace").strip())
    return completed.stdout


def main() -> int:
    sources = json.loads((MAP_ROOT / "evidencias/source-snapshots.json").read_text(encoding="utf-8"))["sources"]
    result = {
        "recorded_total": len(sources),
        "read_total": 0,
        "non_utf8_total": 0,
        "stored_source_digest_mismatches": [],
        "validator_policy_divergences": [],
        "read_errors": [],
        "cell": str(CELL_ROOT),
    }
    for source in sources:
        identity = {key: source[key] for key in ("checkout", "revision", "mode", "path")}
        try:
            data = read_snapshot(source)
        except (OSError, RuntimeError) as exc:
            result["read_errors"].append({**identity, "error": str(exc)})
            continue
        result["read_total"] += 1
        try:
            data.decode("utf-8-sig")
        except UnicodeDecodeError:
            result["non_utf8_total"] += 1
        mapping_digest = check_mapping.source_digest(data)
        validator_digest = validator_policy_digest(data)
        if mapping_digest != source["sha256"]:
            result["stored_source_digest_mismatches"].append(identity)
        if mapping_digest != validator_digest:
            result["validator_policy_divergences"].append({
                **identity,
                "mapping_source_digest": mapping_digest,
                "validator_policy_digest": validator_digest,
                "stored_sha256": source["sha256"],
            })
    OUTPUT.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
