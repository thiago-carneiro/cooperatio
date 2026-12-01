#!/usr/bin/env python3
"""Measure old and canonical content identities over the frozen corpus."""

from __future__ import annotations

import argparse
import importlib.util
import json
import subprocess
import sys
import tempfile
from pathlib import Path
from typing import Callable

IDENTITY_FIELDS = ("checkout", "revision", "mode", "path")
EXTERNAL_CHECKOUTS = {"adaptador_itp", "BaseGeof", "grid", "LibEngine", "cctools-7.4"}
EVALUATION_ROOT = Path(__file__).resolve().parent
DEFAULT_SNAPSHOTS = Path(
    "/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/"
    "baseline-v1/map/evidencias/source-snapshots.json"
)
DEFAULT_HISTORICAL = Path(
    "/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/verify-r2/corpus-hashes.json"
)
DEFAULT_OLD_MAPPING = Path(
    "/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/"
    "baseline-v1/cell/08-validator/check_mapping.py"
)
CELL_ROOT = (EVALUATION_ROOT.parents[2] / "production-cell-mapeamento-v2").resolve()
DEFAULT_VALIDATOR_ROOT = CELL_ROOT / "08-validator"
DEFAULT_ENGINE_ROOT = CELL_ROOT / "09-engine"
DEFAULT_OUTPUT = EVALUATION_ROOT / "baseline/digest-corpus-a2.json"
DEFAULT_WORK_ROOT = Path("/tgdesenv/src/proj0/u4w7/home2/tmp")


def source_identity(source: dict) -> dict:
    """Return the stable identity of one recorded source."""
    return {key: source[key] for key in IDENTITY_FIELDS}


def source_label(source: dict) -> str:
    """Return a checkout-qualified literal source path."""
    return f"{source['checkout']}:{source['path']}"


def checkout_root(checkout: str, tree_root: Path, external_checkout_root: Path) -> Path:
    """Route external checkouts exactly as the original corpus probe did."""
    if checkout in EXTERNAL_CHECKOUTS:
        return external_checkout_root / checkout
    return tree_root / checkout


def read_snapshot(source: dict, tree_root: Path, external_checkout_root: Path) -> bytes:
    """Read HEAD through git show, or bytes only for recorded working mode."""
    root = checkout_root(source["checkout"], tree_root, external_checkout_root)
    if source["mode"] == "working-tree":
        return (root / source["path"]).read_bytes()
    completed = subprocess.run(
        [
            "git",
            "-c",
            f"safe.directory={root}",
            "-C",
            str(root),
            "show",
            f"{source['revision']}:{source['path']}",
        ],
        check=False,
        capture_output=True,
    )
    if completed.returncode != 0:
        raise RuntimeError(completed.stderr.decode("utf-8", errors="replace").strip())
    return completed.stdout


def load_old_policy(path: Path) -> Callable[[bytes], str]:
    """Load the frozen Latin-1 mapping policy without altering its source."""
    sys.path.insert(0, str(path.parent))
    try:
        specification = importlib.util.spec_from_file_location("a1_t06_old_mapping", path)
        if specification is None or specification.loader is None:
            raise RuntimeError(f"cannot import old mapping policy: {path}")
        module = importlib.util.module_from_spec(specification)
        sys.modules[specification.name] = module
        specification.loader.exec_module(module)
        return module.source_digest
    finally:
        sys.path.remove(str(path.parent))


def load_current_consumers(validator_root: Path, engine_root: Path) -> dict:
    """Load all three real v2 adapters and their shared canonical module."""
    sys.path.insert(0, str(engine_root))
    sys.path.insert(0, str(validator_root))
    try:
        import assembly
        import check_mapping
        import content_identity
        import validator

        modules = {
            "canonical": content_identity,
            "mapping": check_mapping,
            "validator": validator,
            "assembly": assembly,
        }
        return {
            "new_digest": content_identity.content_digest_bytes,
            "mapping_adapter": check_mapping.source_digest,
            "validator_adapter": validator.content_digest,
            "assembly_adapter": assembly.file_sha256,
            "policy_id": content_identity.CONTENT_IDENTITY_POLICY,
            "shared": (
                check_mapping.content_digest_bytes is content_identity.content_digest_bytes
                and assembly.content_digest is content_identity.content_digest
            ),
            "module_paths": {
                name: str(Path(module.__file__).resolve()) for name, module in modules.items()
            },
        }
    finally:
        sys.path.remove(str(validator_root))
        sys.path.remove(str(engine_root))


def read_records(sources: list[dict], tree_root: Path, external_root: Path) -> list[dict]:
    """Read every source once and retain failures as structured measurements."""
    records = []
    for source in sources:
        record = dict(source)
        try:
            record["data"] = read_snapshot(source, tree_root, external_root)
        except (OSError, RuntimeError) as exc:
            record["error"] = str(exc)
        records.append(record)
    return records


def attach_consumer_digests(records: list[dict], adapters: dict[str, Callable], work_root: Path) -> None:
    """Run all real Path and bytes adapters on the same original source bytes."""
    with tempfile.TemporaryDirectory(prefix="a2-t11-adapters-", dir=work_root) as temp_dir:
        fixture = Path(temp_dir) / "source.bytes"
        for record in records:
            if "data" not in record:
                continue
            fixture.write_bytes(record["data"])
            record["mapping_digest"] = adapters["mapping"](record["data"])
            record["validator_digest"] = adapters["validator"](fixture)
            record["assembly_digest"] = adapters["assembly"](fixture)


def measure_source(record: dict, old_digest: Callable, new_digest: Callable) -> dict:
    """Compute all digest arms for one successfully read source."""
    data = record["data"]
    if not isinstance(data, bytes):
        raise TypeError(f"source data must be bytes: {source_label(record)}")
    try:
        data.decode("utf-8-sig")
        non_utf8 = False
    except UnicodeDecodeError:
        non_utf8 = True
    return {
        **source_identity(record),
        "sha256": record["sha256"],
        "old_policy_digest": old_digest(data),
        "canonical_digest": new_digest(data),
        "mapping_digest": record["mapping_digest"],
        "validator_digest": record["validator_digest"],
        "assembly_digest": record["assembly_digest"],
        "non_utf8": non_utf8,
    }


def empty_summary(recorded_total: int) -> dict:
    """Create the complete structured result before reading measurements."""
    return {
        "recorded_total": recorded_total,
        "read_total": 0,
        "non_utf8_total": 0,
        "old_policy_divergences": 0,
        "old_policy_agreements": 0,
        "canonical_validator_divergences": 0,
        "canonical_validator_agreements": 0,
        "old_policy_divergence_paths": [],
        "old_policy_divergence_records": [],
        "canonical_validator_divergence_records": [],
        "mapping_policy_divergence_records": [],
        "assembly_policy_divergence_records": [],
        "three_consumer_divergence_records": [],
        "mapping_policy_divergences": 0,
        "assembly_policy_divergences": 0,
        "three_consumer_divergences": 0,
        "three_consumer_agreements": 0,
        "historical_snapshot_changes": 0,
        "changed_snapshot_identities": [],
        "changed_snapshot_records": [],
        "stored_source_digest_mismatches": [],
        "read_errors": [],
        "sources": [],
    }


def update_summary(summary: dict, measurement: dict) -> None:
    """Fold one measurement into old, new, snapshot and adapter comparisons."""
    summary["read_total"] += 1
    summary["non_utf8_total"] += int(measurement["non_utf8"])
    summary["sources"].append(measurement)
    if measurement["old_policy_digest"] != measurement["sha256"]:
        summary["stored_source_digest_mismatches"].append(measurement)
    if measurement["old_policy_digest"] != measurement["canonical_digest"]:
        summary["old_policy_divergence_records"].append(measurement)
        summary["old_policy_divergence_paths"].append(source_label(measurement))
    if measurement["canonical_digest"] != measurement["validator_digest"]:
        summary["canonical_validator_divergence_records"].append(measurement)
    if measurement["canonical_digest"] != measurement["mapping_digest"]:
        summary["mapping_policy_divergence_records"].append(measurement)
    if measurement["canonical_digest"] != measurement["assembly_digest"]:
        summary["assembly_policy_divergence_records"].append(measurement)
    digests = {
        measurement["canonical_digest"], measurement["mapping_digest"],
        measurement["validator_digest"], measurement["assembly_digest"],
    }
    if len(digests) > 1:
        summary["three_consumer_divergence_records"].append(measurement)
    if measurement["canonical_digest"] != measurement["sha256"]:
        summary["changed_snapshot_identities"].append(source_identity(measurement))
        summary["changed_snapshot_records"].append(measurement)


def corpus_summary(
    records: list[dict],
    old_digest: Callable[[bytes], str],
    new_digest: Callable[[bytes], str],
) -> dict:
    """Compare the old defect with all three current real consumers."""
    summary = empty_summary(len(records))
    for record in records:
        if "error" in record:
            summary["read_errors"].append({**source_identity(record), "error": record["error"]})
            continue
        update_summary(summary, measure_source(record, old_digest, new_digest))
    summary["old_policy_divergences"] = len(summary["old_policy_divergence_records"])
    summary["old_policy_agreements"] = summary["read_total"] - summary["old_policy_divergences"]
    canonical_divergences = len(summary["canonical_validator_divergence_records"])
    summary["canonical_validator_divergences"] = canonical_divergences
    summary["canonical_validator_agreements"] = summary["read_total"] - canonical_divergences
    summary["mapping_policy_divergences"] = len(summary["mapping_policy_divergence_records"])
    summary["assembly_policy_divergences"] = len(summary["assembly_policy_divergence_records"])
    three_divergences = len(summary["three_consumer_divergence_records"])
    summary["three_consumer_divergences"] = three_divergences
    summary["three_consumer_agreements"] = summary["read_total"] - three_divergences
    summary["historical_snapshot_changes"] = len(summary["changed_snapshot_records"])
    return summary


def add_historical_comparison(summary: dict, historical: dict) -> None:
    """Allow only the eight historical changes, never a ninth identity change."""
    expected = {source_label(row) for row in historical["validator_policy_divergences"]}
    changed = {source_label(row) for row in summary["changed_snapshot_identities"]}
    old_paths = set(summary["old_policy_divergence_paths"])
    summary["unexpected_changed_snapshot_identities"] = sorted(changed - expected)
    summary["missing_changed_snapshot_identities"] = sorted(expected - changed)
    summary["unexpected_old_policy_divergences"] = sorted(old_paths - expected)
    summary["missing_old_policy_divergences"] = sorted(expected - old_paths)
    summary["historical_old_policy_divergences"] = len(expected)


def validation_errors(summary: dict, historical: dict) -> list[str]:
    """Return every failed corpus gate; no mismatch is converted to zero."""
    checks = {
        "recorded total differs from frozen history": (
            summary["recorded_total"] == historical["recorded_total"]
        ),
        "not every source was read": summary["read_total"] == summary["recorded_total"],
        "source read errors": not summary["read_errors"],
        "stored SHA-256 does not validate under old policy": not summary[
            "stored_source_digest_mismatches"
        ],
        "old divergence set differs from frozen history": not summary[
            "unexpected_old_policy_divergences"
        ]
        and not summary["missing_old_policy_divergences"],
        "canonical/validator divergence": summary["canonical_validator_divergences"] == 0,
        "three-consumer divergence": summary["three_consumer_divergences"] == 0,
        "consumers do not import one content_identity module": summary["shared_content_identity"],
        "unexpected or missing canonical snapshot identity": not summary[
            "unexpected_changed_snapshot_identities"
        ]
        and not summary["missing_changed_snapshot_identities"],
        "non-UTF-8 total differs from frozen history": summary["non_utf8_total"]
        == historical["non_utf8_total"],
    }
    return [message for message, passed in checks.items() if not passed]


def write_json(path: Path, payload: dict) -> None:
    """Write deterministic evidence without changing any frozen input."""
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(
        json.dumps(payload, ensure_ascii=False, indent=2, sort_keys=True) + "\n",
        encoding="utf-8",
    )


def run_probe(arguments: argparse.Namespace) -> dict:
    """Execute the complete read-only corpus comparison."""
    sources = json.loads(arguments.snapshots.read_text(encoding="utf-8"))["sources"]
    historical = json.loads(arguments.historical.read_text(encoding="utf-8"))
    records = read_records(sources, arguments.tree_root, arguments.external_checkout_root)
    old_digest = load_old_policy(arguments.old_mapping)
    consumers = load_current_consumers(arguments.validator_root, arguments.engine_root)
    adapters = {
        "mapping": consumers["mapping_adapter"],
        "validator": consumers["validator_adapter"],
        "assembly": consumers["assembly_adapter"],
    }
    attach_consumer_digests(records, adapters, arguments.work_root)
    summary = corpus_summary(records, old_digest, consumers["new_digest"])
    add_historical_comparison(summary, historical)
    summary["content_identity_policy"] = consumers["policy_id"]
    summary["shared_content_identity"] = consumers["shared"]
    summary["consumer_module_paths"] = consumers["module_paths"]
    summary["head_read_policy"] = "git-show-only"
    summary["old_mapping_policy_path"] = str(arguments.old_mapping)
    summary["snapshots_path"] = str(arguments.snapshots)
    summary["validation_errors"] = validation_errors(summary, historical)
    write_json(arguments.output, summary)
    return summary


def compact_result(summary: dict) -> dict:
    """Select literal console evidence; full per-source digests stay in JSON."""
    keys = (
        "recorded_total",
        "read_total",
        "non_utf8_total",
        "old_policy_divergences",
        "old_policy_agreements",
        "old_policy_divergence_paths",
        "canonical_validator_divergences",
        "canonical_validator_agreements",
        "mapping_policy_divergences",
        "assembly_policy_divergences",
        "three_consumer_divergences",
        "three_consumer_agreements",
        "historical_snapshot_changes",
        "content_identity_policy",
        "shared_content_identity",
        "unexpected_changed_snapshot_identities",
        "missing_changed_snapshot_identities",
        "stored_source_digest_mismatches",
        "read_errors",
        "validation_errors",
    )
    return {key: summary[key] for key in keys}


def parse_arguments(argv: list[str] | None = None) -> argparse.Namespace:
    """Parse real checkout roots independently of the frozen historical data."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--snapshots", type=Path, default=DEFAULT_SNAPSHOTS)
    parser.add_argument("--historical", type=Path, default=DEFAULT_HISTORICAL)
    parser.add_argument("--old-mapping", type=Path, default=DEFAULT_OLD_MAPPING)
    parser.add_argument("--validator-root", type=Path, default=DEFAULT_VALIDATOR_ROOT)
    parser.add_argument("--engine-root", type=Path, default=DEFAULT_ENGINE_ROOT)
    parser.add_argument("--tree-root", type=Path, required=True)
    parser.add_argument("--external-checkout-root", type=Path, required=True)
    parser.add_argument("--work-root", type=Path, default=DEFAULT_WORK_ROOT)
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT)
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    """Return zero only for the exact old defect and complete new convergence."""
    arguments = parse_arguments(argv)
    try:
        summary = run_probe(arguments)
    except (OSError, RuntimeError, ValueError, TypeError, KeyError) as exc:
        print(json.dumps({"instrument_error": str(exc)}), file=sys.stderr)
        return 2
    print(json.dumps(compact_result(summary), ensure_ascii=False, indent=2))
    return 1 if summary["validation_errors"] else 0


if __name__ == "__main__":
    raise SystemExit(main())
