"""Behavioral tests for measured, self-contained audit source bundles."""

from __future__ import annotations

from copy import deepcopy
import hashlib
import json
from pathlib import Path
import sys

import pytest

CELL_ROOT = Path(__file__).resolve().parents[1]
VALIDATOR_ROOT = CELL_ROOT / "08-validator"
if str(VALIDATOR_ROOT) not in sys.path:
    sys.path.insert(0, str(VALIDATOR_ROOT))

import audit_bundle
from content_identity import content_digest_bytes
import validator


REVISION = "a" * 40
HEAD_DATA = b"first\nexpected_symbol(value);\n"
WORKING_DATA = b"poisoned working bytes\n"
WORKING_ID = "evidence:tupi:working-itpheader-minmax"


def source_record(**updates: object) -> dict:
    """Create one valid source declaration with explicit immutable provenance."""
    record = {
        "id": "evidence:itp:example",
        "kind": "source",
        "source_root": "itp",
        "source_revision": REVISION,
        "path": "Fontes/example.c",
        "mode": "head",
        "sha256": content_digest_bytes(HEAD_DATA),
    }
    record.update(updates)
    return record


def measured_single(**updates: object) -> list[audit_bundle.MeasuredBlob]:
    """Measure one HEAD record through an instrumented reader boundary."""
    calls = []

    def head_reader(checkout: str, path: str, revision: str) -> bytes:
        calls.append((checkout, path, revision))
        return HEAD_DATA

    def working_reader(checkout: str, path: str, revision: str) -> bytes:
        raise AssertionError("HEAD must never read the working tree")

    measured = audit_bundle.measure_sources([source_record(**updates)], head_reader, working_reader)
    assert calls == [("itp", "Fontes/example.c", REVISION)]
    return measured


def build_single(tmp_path: Path) -> tuple[Path, dict]:
    """Build one minimal valid bundle for reader and contract tests."""
    output = tmp_path / "bundle"
    manifest = audit_bundle.build_audit_bundle(measured_single(), output, byte_budget=4096)
    return output, manifest


def schema_errors(schema_name: str, payload: dict) -> list[str]:
    """Validate a complete example with the cell's supported schema subset."""
    schema = json.loads((CELL_ROOT / "05-contracts" / schema_name).read_text(encoding="utf-8"))
    return validator.validate_data_text(json.dumps(payload), schema, schema_name)


def test_head_measurement_reads_revision_bytes_instead_of_poisoned_worktree() -> None:
    """HEAD content comes only from the Git-object boundary at its declared revision."""
    measured = measured_single()

    assert len(measured) == 1
    assert measured[0].data == HEAD_DATA
    assert measured[0].data != WORKING_DATA
    assert measured[0].identity["mode"] == "head"
    assert measured[0].identity["source_revision"] == REVISION


def test_missing_head_blob_does_not_fall_back_to_working_bytes() -> None:
    """A failed HEAD lookup is an error even when working content is available."""
    def head_reader(checkout: str, path: str, revision: str) -> bytes:
        raise audit_bundle.AuditSourceError("missing revision:path")

    with pytest.raises(audit_bundle.AuditSourceError, match="missing revision:path"):
        audit_bundle.measure_sources(
            [source_record()], head_reader, lambda checkout, path, revision: WORKING_DATA
        )


def test_allowlisted_working_source_keeps_base_revision_and_separate_digest() -> None:
    """The sole declared working evidence records its base HEAD and actual bytes."""
    record = source_record(
        id=WORKING_ID,
        source_root="tupi",
        path="Fontes/itpheader.h",
        mode="working",
        sha256=content_digest_bytes(WORKING_DATA),
    )

    measured = audit_bundle.measure_sources(
        [record],
        lambda checkout, path, revision: HEAD_DATA,
        lambda checkout, path, revision: WORKING_DATA,
    )

    assert measured[0].data == WORKING_DATA
    assert measured[0].identity["mode"] == "working"
    assert measured[0].identity["source_revision"] == REVISION
    assert measured[0].identity["sha256"] == content_digest_bytes(WORKING_DATA)


def test_working_source_outside_allowlist_fails_before_read() -> None:
    """A working mode declaration outside the evidence allowlist is never consumed."""
    record = source_record(mode="working", sha256=content_digest_bytes(WORKING_DATA))

    with pytest.raises(audit_bundle.AuditSourceError, match="not allowlisted"):
        audit_bundle.measure_sources(
            [record],
            lambda checkout, path, revision: HEAD_DATA,
            lambda checkout, path, revision: (_ for _ in ()).throw(AssertionError("read")),
        )


def test_budget_is_enforced_after_measurement_and_before_any_output_write(tmp_path: Path) -> None:
    """A one-byte deficit rejects the complete measured set and creates no directory."""
    measured = measured_single()
    total_bytes = sum(len(blob.data) for blob in measured)
    output = tmp_path / "must-not-exist"

    with pytest.raises(audit_bundle.AuditBudgetExceeded) as caught:
        audit_bundle.build_audit_bundle(measured, output, byte_budget=total_bytes - 1)

    assert caught.value.measured_bytes == len(HEAD_DATA)
    assert caught.value.byte_budget == len(HEAD_DATA) - 1
    assert not output.exists()


def test_duplicate_identity_fails_before_output_write(tmp_path: Path) -> None:
    """Duplicate logical evidence ids cannot be silently first-wins."""
    blob = measured_single()[0]
    duplicate = audit_bundle.MeasuredBlob(b"other", "other/path.c", dict(blob.identity))
    output = tmp_path / "duplicate-id"

    with pytest.raises(audit_bundle.AuditSourceError, match="duplicate identity"):
        audit_bundle.build_audit_bundle([blob, duplicate], output, byte_budget=4096)

    assert not output.exists()


def test_duplicate_bundle_path_fails_before_output_write(tmp_path: Path) -> None:
    """Two identities cannot overwrite the same bundle payload path."""
    blob = measured_single()[0]
    other_identity = dict(blob.identity)
    other_identity["id"] = "evidence:itp:other"
    duplicate = audit_bundle.MeasuredBlob(b"other", blob.bundle_path, other_identity)
    output = tmp_path / "duplicate-path"

    with pytest.raises(audit_bundle.AuditSourceError, match="duplicate bundle path"):
        audit_bundle.build_audit_bundle([blob, duplicate], output, byte_budget=4096)

    assert not output.exists()


def test_declared_digest_mismatch_fails_before_output_write(tmp_path: Path) -> None:
    """A stale declaration cannot freeze different bytes under its old hash."""
    output = tmp_path / "bad-digest"

    with pytest.raises(audit_bundle.AuditDigestMismatch, match="digest mismatch"):
        measured_single(sha256="0" * 64)

    assert not output.exists()


def test_raw_non_utf8_policy_rejects_latin1_reencoding_digest() -> None:
    """The canonical raw-byte fallback is not confused with legacy Latin-1 hashing."""
    raw = b"\xff\r\x00"
    legacy = hashlib.sha256(raw.decode("latin-1").encode("utf-8")).hexdigest()
    record = source_record(sha256=legacy)

    with pytest.raises(audit_bundle.AuditDigestMismatch):
        audit_bundle.measure_sources(
            [record], lambda checkout, path, revision: raw, lambda checkout, path, revision: raw
        )
    assert content_digest_bytes(raw) == hashlib.sha256(raw).hexdigest()


def test_symlink_output_root_is_rejected_without_writing_through(tmp_path: Path) -> None:
    """Output is never redirected through a symlink into an external tree."""
    external = tmp_path / "external"
    external.mkdir()
    output = tmp_path / "bundle-link"
    output.symlink_to(external, target_is_directory=True)

    with pytest.raises(audit_bundle.AuditSourceError, match="symlink"):
        audit_bundle.build_audit_bundle(measured_single(), output, byte_budget=4096)

    assert list(external.iterdir()) == []


def test_bundle_writes_regular_files_and_closed_per_file_manifest(tmp_path: Path) -> None:
    """The frozen bytes, measured count, provenance and canonical hashes all agree."""
    output, manifest = build_single(tmp_path)
    payload = output / manifest["files"][0]["bundle_path"]
    identity = manifest["files"][0]

    assert manifest["regular_file_count"] == 1
    assert manifest["total_bytes"] == len(HEAD_DATA)
    assert manifest["byte_budget"] == 4096
    assert manifest["digest_policy"] == audit_bundle.CONTENT_IDENTITY_POLICY
    assert set(identity) == {
        "id", "kind", "source_root", "source_revision", "path", "bundle_path", "mode", "sha256", "bytes"
    }
    assert payload.lstat().st_mode & 0o170000 == 0o100000
    assert not payload.is_symlink()
    assert payload.read_bytes() == HEAD_DATA
    assert identity["sha256"] == content_digest_bytes(HEAD_DATA)
    assert identity["bytes"] == len(HEAD_DATA)
    assert (output / "audit-manifest.schema.json").is_file()
    assert (output / "bundle-roots.json").is_file()


def test_bundle_source_reader_uses_only_declared_head_payload(tmp_path: Path) -> None:
    """The bundled SourceReader never substitutes the original dirty checkout."""
    output, manifest = build_single(tmp_path)
    reader = audit_bundle.BundleSourceReader(output)
    identity = manifest["files"][0]

    source = reader.read_path(
        identity["source_root"], identity["path"], identity["mode"], identity["source_revision"]
    )

    assert source.text == HEAD_DATA.decode("utf-8")
    assert source.sha256 == content_digest_bytes(HEAD_DATA)
    assert source.mode == "head"
    assert source.revision == REVISION
    assert source.relative_path == identity["path"]


def test_bundle_source_reader_rejects_unknown_revision(tmp_path: Path) -> None:
    """Another revision cannot silently read the one frozen HEAD blob."""
    output, _ = build_single(tmp_path)
    reader = audit_bundle.BundleSourceReader(output)

    with pytest.raises(audit_bundle.AuditSourceError, match="not declared"):
        reader.read_path("itp", "Fontes/example.c", "head", "b" * 40)


def test_audit_manifest_schema_accepts_valid_full_example(tmp_path: Path) -> None:
    """The generated complete manifest satisfies its closed schema."""
    _, manifest = build_single(tmp_path)

    assert schema_errors("audit-manifest.schema.json", manifest) == []


def test_audit_manifest_schema_rejects_ambiguous_revision(tmp_path: Path) -> None:
    """A symbolic or fabricated all-zero revision is not immutable provenance."""
    _, manifest = build_single(tmp_path)
    ambiguous = deepcopy(manifest)
    ambiguous["files"][0]["source_revision"] = "0" * 40

    assert schema_errors("audit-manifest.schema.json", ambiguous) != []


def test_audit_manifest_schema_rejects_missing_required_field(tmp_path: Path) -> None:
    """Omitting one provenance field invalidates the entire manifest."""
    _, manifest = build_single(tmp_path)
    del manifest["files"][0]["mode"]

    assert schema_errors("audit-manifest.schema.json", manifest) != []


def test_audit_manifest_schema_rejects_unknown_field(tmp_path: Path) -> None:
    """Uncontracted per-file metadata cannot smuggle ambiguous provenance."""
    _, manifest = build_single(tmp_path)
    manifest["files"][0]["version"] = 0

    assert schema_errors("audit-manifest.schema.json", manifest) != []


def test_bundle_roots_schema_validates_and_rejects_unknown_fields(tmp_path: Path) -> None:
    """Logical root mappings are closed, relative and free of original roots."""
    output, _ = build_single(tmp_path)
    roots = json.loads((output / "bundle-roots.json").read_text(encoding="utf-8"))

    assert schema_errors("bundle-roots.schema.json", roots) == []
    invalid = deepcopy(roots)
    invalid["roots"]["original-checkout"] = "/outside"
    assert schema_errors("bundle-roots.schema.json", invalid) != []


def test_audit_bundle_main_measures_real_small_fixture_before_freezing(tmp_path: Path) -> None:
    """The small A2 fixture produces measured source and instrument totals, not estimates."""
    fixture = CELL_ROOT / "08-validator" / "domain-fixtures" / "valid"
    output = tmp_path / "audit-bundle"
    preflight = tmp_path / "audit-preflight.json"

    code = audit_bundle.main([
        "--cell-root", str(CELL_ROOT),
        "--mapping-root", str(fixture / "mapping"),
        "--tree-root", str(fixture / "tree"),
        "--auxiliary-root", str(fixture / "aux"),
        "--git-executable", str(fixture / "bin" / "git"),
        "--output-root", str(output),
        "--preflight-output", str(preflight),
        "--byte-budget", "268435456",
    ])

    assert code == 0
    summary = json.loads(preflight.read_text(encoding="utf-8"))
    assert summary["pre_copy"]["regular_file_count"] > 0
    assert summary["pre_copy"]["total_bytes"] > 0
    assert summary["pre_copy"]["by_mode"]["head"]["regular_file_count"] == 2
    assert summary["pre_copy"]["errors"] == []
    assert summary["pre_copy"]["total_bytes"] <= 268435456
    assert (output / "audit-manifest.json").is_file()


def test_cell_collection_freezes_relevant_regression_test_materials() -> None:
    """Independent review receives the tests for every corrected replay contract."""
    records = audit_bundle.collect_cell_records(CELL_ROOT)

    paths = {record["path"] for record in records}

    assert {
        "08-validator/test_check_mapping.py",
        "09-engine/test_audit_bundle.py",
        "09-engine/test_replay.py",
    } <= paths


def test_snapshot_collection_keeps_only_immutable_head_rows(tmp_path: Path) -> None:
    """Inventory owns working inputs; a duplicate snapshot cannot invent provenance."""
    snapshot = tmp_path / "source-snapshots.json"
    rows = [
        {"checkout": "itp", "revision": REVISION, "mode": "head",
         "path": "Fontes/example.c", "sha256": content_digest_bytes(HEAD_DATA)},
        {"checkout": "itp", "revision": "working-tree", "mode": "working-tree",
         "path": "CMakeLists.txt", "sha256": content_digest_bytes(WORKING_DATA)},
    ]
    snapshot.write_text(json.dumps({"sources": rows}), encoding="utf-8")

    records = audit_bundle.source_records_from_json(snapshot)

    assert [(row["mode"], row["path"]) for row in records] == [("head", "Fontes/example.c")]


def test_head_and_working_versions_of_one_path_replay_separately(tmp_path: Path) -> None:
    """A working delta never overwrites or changes the identity of its BASE bytes."""
    common = {"source_revision": REVISION, "path": "Fontes/itpheader.h"}
    head = audit_bundle.evidence_source_record({
        "evidence_id": "evidence:tupi:head-example", "mode": "head", "revision": REVISION,
        "citation": "Fontes/itpheader.h:1", "sha256": content_digest_bytes(HEAD_DATA),
    }, "tupi")
    working = audit_bundle.evidence_source_record({
        "evidence_id": WORKING_ID, "mode": "working-tree", "revision": REVISION,
        "citation": "Fontes/itpheader.h:2", "sha256": content_digest_bytes(WORKING_DATA),
    }, "tupi")

    records = audit_bundle.merge_source_records([head, working])
    measured = audit_bundle.measure_sources(
        records,
        lambda checkout, path, revision: HEAD_DATA,
        lambda checkout, path, revision: WORKING_DATA,
    )
    output = tmp_path / "bundle"
    audit_bundle.build_audit_bundle(measured, output, byte_budget=4096)
    reader = audit_bundle.BundleSourceReader(output)

    assert len(records) == 2
    assert len({row["bundle_path"] for row in records}) == 2
    assert reader.read_path("tupi", common["path"], "head", REVISION).text == HEAD_DATA.decode()
    assert reader.read_path("tupi", common["path"], "working", REVISION).text == WORKING_DATA.decode()
