"""Behavior tests for the complete frozen source-digest corpus."""

from __future__ import annotations

import importlib.util
import json
import subprocess
import sys
import tempfile
from pathlib import Path

import pytest

EVALUATION_ROOT = Path(__file__).resolve().parent
RESULT_PATH = EVALUATION_ROOT / "baseline/digest-corpus-a2.json"
A1_RESULT_PATH = EVALUATION_ROOT / "baseline/digest-corpus-a1.json"
CELL_ROOT = (
    EVALUATION_ROOT.parents[2] / "production-cell-mapeamento-v2"
).resolve()
SNAPSHOTS_PATH = Path(
    "/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/"
    "baseline-v1/map/evidencias/source-snapshots.json"
)
HISTORICAL_PATH = Path(
    "/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/"
    "verify-r2/corpus-hashes.json"
)
OLD_MAPPING_PATH = Path(
    "/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/"
    "baseline-v1/cell/08-validator/check_mapping.py"
)
TREE_ROOT = Path("/tgdesenv/src/proj0/u4w7/src/itp")
EXTERNAL_ROOT = Path("/tgdesenv/src/proj0/up21")
EXTERNAL_CHECKOUTS = {"adaptador_itp", "BaseGeof", "grid", "LibEngine", "cctools-7.4"}
EXPECTED_OLD_PATHS = [
    "LibEngine:Fontes/mod_Paralelismo_c.f90",
    "ent_itp:Comum/Makefile",
    "ent_itp:Comum/tgmake_usr_fs_set_ambiente.sh",
    "ent_itp:Comum/tgmake_usr_gera.sh",
    "ent_itp:Websintesi/Fontes/Makefile",
    "itp-external:libuitp_indexer/uitp_indexer.c",
    "sai_itp:Comum/Makefile",
    "sai_itp:Comum/tgmake_usr_gera.sh",
]


def source_label(source: dict) -> str:
    return f"{source['checkout']}:{source['path']}"


def load_old_policy():
    validator_root = Path(
        "/tgdesenv/src/proj0/u4w7/src/cooperatio/02-reflexive-application/80-validator"
    )
    sys.path.insert(0, str(validator_root))
    sys.path.insert(0, str(OLD_MAPPING_PATH.parent))
    try:
        from content_identity import content_digest_bytes

        specification = importlib.util.spec_from_file_location(
            "a1_t06_old_check_mapping", OLD_MAPPING_PATH
        )
        module = importlib.util.module_from_spec(specification)
        sys.modules[specification.name] = module
        specification.loader.exec_module(module)
        return module.source_digest, content_digest_bytes
    finally:
        sys.path.remove(str(OLD_MAPPING_PATH.parent))
        sys.path.remove(str(validator_root))


def read_original_snapshot(source: dict) -> bytes:
    root = (
        EXTERNAL_ROOT / source["checkout"]
        if source["checkout"] in EXTERNAL_CHECKOUTS
        else TREE_ROOT / source["checkout"]
    )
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


def test_old_policy_reproduces_the_eight_real_divergences(capsys) -> None:
    old_digest, canonical_digest = load_old_policy()
    sources = json.loads(SNAPSHOTS_PATH.read_text(encoding="utf-8"))["sources"]
    divergences = []
    stored_mismatches = []
    non_utf8_total = 0
    for source in sources:
        data = read_original_snapshot(source)
        old_value = old_digest(data)
        if old_value != source["sha256"]:
            stored_mismatches.append(source_label(source))
        if old_value != canonical_digest(data):
            divergences.append(source_label(source))
        try:
            data.decode("utf-8-sig")
        except UnicodeDecodeError:
            non_utf8_total += 1
    print(f"old_policy_divergences={len(divergences)}/{len(sources)}")
    print(f"non_utf8_total={non_utf8_total}")
    assert len(sources) == 370
    assert non_utf8_total == 8
    assert stored_mismatches == []
    assert divergences == EXPECTED_OLD_PATHS


def load_real_v2_consumers():
    """Import the three distributed v2 consumers and their one policy module."""
    validator_root = CELL_ROOT / "08-validator"
    engine_root = CELL_ROOT / "09-engine"
    sys.path.insert(0, str(engine_root))
    sys.path.insert(0, str(validator_root))
    try:
        import assembly
        import check_mapping
        import content_identity
        import validator

        return content_identity, check_mapping, validator, assembly
    finally:
        sys.path.remove(str(validator_root))
        sys.path.remove(str(engine_root))


def measure_real_consumers(records: list[dict], old_digest, consumers, work_root: Path) -> list[dict]:
    """Measure every consumer against exactly the same original snapshot bytes."""
    canonical, mapping, validator_adapter, engine = consumers
    measurements = []
    with tempfile.TemporaryDirectory(prefix="a2-t11-red-", dir=work_root) as temp_dir:
        fixture = Path(temp_dir) / "source.bytes"
        for record in records:
            data = record["data"]
            fixture.write_bytes(data)
            measurements.append({
                **{key: record[key] for key in ("checkout", "revision", "mode", "path")},
                "sha256": record["sha256"],
                "old": old_digest(data),
                "canonical": canonical.content_digest_bytes(data),
                "mapping": mapping.source_digest(data),
                "validator": validator_adapter.content_digest(fixture),
                "assembly": engine.file_sha256(fixture),
                "non_utf8": _is_non_utf8(data),
            })
    return measurements


def _is_non_utf8(data: bytes) -> bool:
    """Classify bytes under the canonical policy without decoding a fallback."""
    try:
        data.decode("utf-8-sig")
    except UnicodeDecodeError:
        return True
    return False


def test_three_real_consumers_converge_on_all_sources() -> None:
    """The real mapping, validator and engine share identity on the whole corpus."""
    import digest_corpus_probe as probe

    consumers = load_real_v2_consumers()
    canonical, mapping, _validator_adapter, engine = consumers
    sources = json.loads(SNAPSHOTS_PATH.read_text(encoding="utf-8"))["sources"]
    records = probe.read_records(sources, TREE_ROOT, EXTERNAL_ROOT)
    old_digest = probe.load_old_policy(OLD_MAPPING_PATH)
    measurements = measure_real_consumers(records, old_digest, consumers, probe.DEFAULT_WORK_ROOT)
    old_paths = [source_label(row) for row in measurements if row["old"] != row["canonical"]]
    new_paths = [
        source_label(row) for row in measurements
        if len({row["canonical"], row["mapping"], row["validator"], row["assembly"]}) > 1
    ]
    historical_changes = [row for row in measurements if row["canonical"] != row["sha256"]]
    shared_imports = (
        getattr(mapping, "content_digest_bytes", None) is canonical.content_digest_bytes
        and getattr(engine, "content_digest", None) is canonical.content_digest
    )
    previous = json.loads(A1_RESULT_PATH.read_text(encoding="utf-8"))["sources"]
    previous_by_identity = {
        tuple(row[key] for key in ("checkout", "revision", "mode", "path")): row
        for row in previous
    }
    old_identity_mismatches = [
        source_label(row) for row in measurements
        if row["sha256"] != previous_by_identity[
            tuple(row[key] for key in ("checkout", "revision", "mode", "path"))
        ]["sha256"]
    ]
    print(f"three_way_divergences={len(new_paths)}/{len(measurements)}")
    print(f"mapping_shared_imports={shared_imports}")
    assert len(records) == len(measurements) == 370
    assert sum(row["non_utf8"] for row in measurements) == 8
    assert old_paths == EXPECTED_OLD_PATHS
    assert len(historical_changes) == 8
    assert old_identity_mismatches == []
    assert (new_paths, shared_imports) == ([], True)


def test_real_corpus_has_8_old_divergences_and_370_canonical_agreements() -> None:
    summary = json.loads(RESULT_PATH.read_text(encoding="utf-8"))
    assert summary["recorded_total"] == summary["read_total"] == 370
    assert summary["non_utf8_total"] == 8
    assert summary["old_policy_divergences"] == 8
    assert summary["old_policy_divergence_paths"] == EXPECTED_OLD_PATHS
    assert summary["canonical_validator_agreements"] == 370
    assert summary["canonical_validator_divergences"] == 0
    assert summary["mapping_policy_divergences"] == 0
    assert summary["assembly_policy_divergences"] == 0
    assert summary["three_consumer_agreements"] == 370
    assert summary["three_consumer_divergences"] == 0
    assert summary["historical_snapshot_changes"] == 8
    assert summary["content_identity_policy"] == "cooperatio-sha256-utf8-sig-lf-or-raw-v1"
    assert summary["shared_content_identity"] is True
    assert Path(summary["consumer_module_paths"]["canonical"]) == (
        CELL_ROOT / "08-validator/content_identity.py"
    )
    previous = json.loads(A1_RESULT_PATH.read_text(encoding="utf-8"))
    identity_keys = ("checkout", "revision", "mode", "path", "sha256")
    assert [
        tuple(row[key] for key in identity_keys) for row in summary["sources"]
    ] == [tuple(row[key] for key in identity_keys) for row in previous["sources"]]
    assert set(summary["unexpected_changed_snapshot_identities"]) == set()
    assert summary["missing_changed_snapshot_identities"] == []
    assert summary["stored_source_digest_mismatches"] == []
    assert summary["read_errors"] == []


def test_corpus_summary_separates_old_defect_from_validator_agreement(tmp_path: Path) -> None:
    import digest_corpus_probe as probe

    old_digest, canonical_digest = load_old_policy()
    invalid_utf8 = b"caf\xe9\r\n"
    source = {
        "checkout": "example",
        "revision": "a" * 40,
        "mode": "head",
        "path": "legacy.f90",
        "sha256": old_digest(invalid_utf8),
        "data": invalid_utf8,
        "validator_digest": canonical_digest(invalid_utf8),
        "mapping_digest": canonical_digest(invalid_utf8),
        "assembly_digest": canonical_digest(invalid_utf8),
    }
    summary = probe.corpus_summary([source], old_digest, canonical_digest)
    assert summary["old_policy_divergences"] == 1
    assert summary["canonical_validator_divergences"] == 0
    assert summary["three_consumer_divergences"] == 0
    assert summary["non_utf8_total"] == 1
    assert summary["sources"][0]["canonical_digest"] != source["sha256"]


def test_corpus_summary_preserves_read_errors_without_counting_them() -> None:
    import digest_corpus_probe as probe

    record = {
        "checkout": "example",
        "revision": "working-tree",
        "mode": "working-tree",
        "path": "missing.c",
        "sha256": "0" * 64,
        "error": "missing",
    }
    summary = probe.corpus_summary([record], bytes.hex, bytes.hex)
    assert summary["recorded_total"] == 1
    assert summary["read_total"] == 0
    assert summary["read_errors"][0]["path"] == "missing.c"


def test_head_snapshot_uses_git_show_and_never_working_bytes(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    import digest_corpus_probe as probe

    root = tmp_path / "checkout"
    root.mkdir()
    (root / "source.c").write_bytes(b"working")
    source = {
        "checkout": "checkout",
        "revision": "b" * 40,
        "mode": "head",
        "path": "source.c",
    }

    class Completed:
        returncode = 0
        stdout = b"recorded"
        stderr = b""

    calls = []

    def fake_run(command, **kwargs):
        calls.append(command)
        return Completed()

    monkeypatch.setattr(probe.subprocess, "run", fake_run)
    assert probe.read_snapshot(source, tmp_path, tmp_path / "external") == b"recorded"
    assert calls[0][-1] == f"{source['revision']}:source.c"


def test_working_snapshot_reads_only_the_recorded_relative_path(tmp_path: Path) -> None:
    import digest_corpus_probe as probe

    root = tmp_path / "checkout"
    root.mkdir()
    (root / "source.c").write_bytes(b"working")
    source = {
        "checkout": "checkout",
        "revision": "working-tree",
        "mode": "working-tree",
        "path": "source.c",
    }
    assert probe.read_snapshot(source, tmp_path, tmp_path / "external") == b"working"
