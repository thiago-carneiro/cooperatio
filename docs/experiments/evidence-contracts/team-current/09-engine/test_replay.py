"""Behavioral tests for copy-only audit replay and negative controls."""

from __future__ import annotations

from copy import deepcopy
import json
from pathlib import Path
import shutil
import subprocess
import sys

import pytest

CELL_ROOT = Path(__file__).resolve().parents[1]
VALIDATOR_ROOT = CELL_ROOT / "08-validator"
if str(VALIDATOR_ROOT) not in sys.path:
    sys.path.insert(0, str(VALIDATOR_ROOT))

import audit_bundle
import replay
import validator


BYTE_BUDGET = 268435456
EXPECTED_CITATIONS = 7
EXPECTED_SCHEMA_DOCUMENTS = 9
EXPECTED_ELIGIBLE_IDENTITIES = 1


def build_small_bundle(tmp_path: Path) -> Path:
    """Freeze the small fixture, including all sources needed by the checker."""
    fixture = VALIDATOR_ROOT / "domain-fixtures" / "valid"
    output = tmp_path / "original" / "audit-bundle"
    output.parent.mkdir(parents=True)
    code = audit_bundle.main([
        "--cell-root", str(CELL_ROOT),
        "--mapping-root", str(fixture / "mapping"),
        "--tree-root", str(fixture / "tree"),
        "--auxiliary-root", str(fixture / "aux"),
        "--git-executable", str(fixture / "bin" / "git"),
        "--output-root", str(output),
        "--preflight-output", str(tmp_path / "original" / "preflight.json"),
        "--byte-budget", str(BYTE_BUDGET),
    ])
    assert code == 0
    return output


def copy_only_bundle(tmp_path: Path) -> Path:
    """Copy only frozen bytes to a distinct root, leaving originals available."""
    isolated = tmp_path / "isolated"
    shutil.copytree(build_small_bundle(tmp_path), isolated)
    return isolated


def read_record(tmp_path: Path, name: str = "replay.json") -> dict:
    """Load one execution record produced by the command-line boundary."""
    return json.loads((tmp_path / name).read_text(encoding="utf-8"))


def execute_replay(bundle: Path, output: Path) -> int:
    """Invoke the actual replay CLI with no original root arguments."""
    return replay.main(["--bundle", str(bundle), "--output", str(output)])


def test_copy_only_replay_recalculates_expected_small_measurements(tmp_path: Path) -> None:
    """The isolated checker succeeds using only copied blobs and instruments."""
    isolated = copy_only_bundle(tmp_path)
    output = tmp_path / "valid" / "replay.json"

    code = execute_replay(isolated, output)

    record = json.loads(output.read_text(encoding="utf-8"))
    summary = record["commands"][0]["outputs"][0]["payload"]
    assert code == 0
    assert record["status"] == "pass"
    assert record["external_fallback_detected"] is False
    assert record["coverage"]["scope"] == "declared-bundle"
    assert record["coverage"]["full_corpus_replay"] is False
    assert summary["findings_total"] == 0
    assert summary["citation_by_library"]["tupi"]["verified"] == 4
    assert summary["citation_by_library"]["pyitp"]["verified"] == 3
    verified = sum(item["verified"] for item in summary["citation_by_library"].values())
    assert verified == EXPECTED_CITATIONS
    assert f"across {EXPECTED_SCHEMA_DOCUMENTS} schema documents" in summary["schema_magnitude"]
    assert summary["coverage"]["eligible_total"] == EXPECTED_ELIGIBLE_IDENTITIES
    assert summary["manifest"] == {
        "current": 0, "stale": 0, "pending": 0, "stale_entries": [],
        "pending_entries": [], "false_current_mismatches": [],
    }
    assert all(str(isolated) in item for command in record["commands"]
               for item in command["argv"][1:] if item.startswith("/"))
    assert all(command["exit_code"] == 0 for command in record["commands"])
    assert all(command["stdout_sha256"] and command["stderr_sha256"]
               for command in record["commands"])


def test_replay_declares_executed_and_unexecuted_domain_gates(tmp_path: Path) -> None:
    """Generic replay scope never presents three mapping gates as all six."""
    isolated = copy_only_bundle(tmp_path)
    output = tmp_path / "scoped" / "replay.json"

    code = execute_replay(isolated, output)

    coverage = json.loads(output.read_text(encoding="utf-8"))["coverage"]
    assert code == 0
    assert coverage["scope"] == "declared-bundle"
    assert coverage["domain_gate_scope"] == {
        "executed": ["d-citation-resolution", "d-coverage", "d-schema-validation"],
        "not_executed": ["d-dependency-evidence", "d-diagram-consistency", "d-review-findings"],
        "declaration": "Replay and semantic equivalence cover only the three executed gates.",
    }


def test_inventory_and_module_sources_are_frozen_before_replay(tmp_path: Path) -> None:
    """The closed bundle contains every input that a valid replay consumes."""
    isolated = copy_only_bundle(tmp_path)

    verification = replay.verify_bundle(isolated)

    assert verification["declared_source_blobs"] == 4
    assert verification["declared_payload_files"] == 102
    assert verification["head_source_blobs"] == 2
    assert verification["working_source_blobs"] == 2
    assert verification["symlinks"] == 0


def test_removed_required_source_fails_before_checker_without_fallback(tmp_path: Path) -> None:
    """A missing frozen blob cannot be rescued by the available original tree."""
    isolated = copy_only_bundle(tmp_path)
    removed = isolated / "sources" / "tupi" / "Include" / "api.h"
    removed.unlink()
    output = tmp_path / "removed" / "replay.json"

    code = execute_replay(isolated, output)

    record = json.loads(output.read_text(encoding="utf-8"))
    assert code == 2
    assert record["status"] == "error"
    assert record["exit_code"] == 2
    assert "sources/tupi/Include/api.h" in record["error"]["message"]
    assert record["commands"] == []
    assert record["external_fallback_detected"] is False
    assert not (isolated / "replay-outputs" / "mapping-summary.json").exists()


def test_zero_exit_without_required_summary_cannot_pass(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch,
) -> None:
    """A fabricated zero exit with missing payload is a failed replay, never a pass."""
    isolated = copy_only_bundle(tmp_path)
    completed = subprocess.CompletedProcess([], 0, b"pass\n", b"")
    monkeypatch.setattr(replay.subprocess, "run", lambda *args, **kwargs: completed)

    record = replay.replay_bundle(isolated)

    assert record["status"] == "fail"
    assert record["exit_code"] == 1
    assert record["commands"][0]["exit_code"] == 0
    assert "missing regular bundle file" in record["commands"][0]["outputs"][0]["error"]


def test_changed_source_bytes_fail_digest_verification(tmp_path: Path) -> None:
    """Bytes present under the right name cannot replace the declared source hash."""
    isolated = copy_only_bundle(tmp_path)
    source = isolated / "sources" / "tupi" / "Include" / "api.h"
    source.write_bytes(b"different bytes\n")

    with pytest.raises(replay.ReplayError, match="byte count differs|content digest differs"):
        replay.verify_bundle(isolated)


def test_removed_checker_fails_before_any_command_runs(tmp_path: Path) -> None:
    """An absent instrument is an execution error, not an empty successful run."""
    isolated = copy_only_bundle(tmp_path)
    removed = isolated / "cell" / "08-validator" / "check_mapping.py"
    removed.unlink()
    output = tmp_path / "removed-checker" / "replay.json"

    code = execute_replay(isolated, output)

    record = json.loads(output.read_text(encoding="utf-8"))
    assert code == 2
    assert "cell/08-validator/check_mapping.py" in record["error"]["message"]
    assert record["commands"] == []


@pytest.mark.parametrize("logical,relative", [
    ("cell", "/absolute"),
    ("cell", "../escape"),
    ("original-checkout", "api.h"),
])
def test_resolver_rejects_external_or_undeclared_paths(
    tmp_path: Path, logical: str, relative: str,
) -> None:
    """Absolute, escaping and undeclared logical roots fail at resolution."""
    resolver = replay.BundlePathResolver(copy_only_bundle(tmp_path))

    with pytest.raises(replay.ReplayError):
        resolver.resolve(logical, relative)


def test_auxiliary_python_path_cannot_name_an_external_helper(tmp_path: Path) -> None:
    """Auxiliary interpreter paths obey the same closed root as source blobs."""
    isolated = copy_only_bundle(tmp_path)
    roots_path = isolated / "bundle-roots.json"
    payload = json.loads(roots_path.read_text(encoding="utf-8"))
    payload["auxiliary"]["python_path"] = ["/original/checkouts/helper"]
    roots_path.write_text(json.dumps(payload), encoding="utf-8")

    with pytest.raises(replay.ReplayError, match="unsafe|ambiguous"):
        replay.BundlePathResolver(isolated)


def test_symlink_escape_fails_verification_before_commands(tmp_path: Path) -> None:
    """A symlinked frozen source cannot redirect verification outside the bundle."""
    isolated = copy_only_bundle(tmp_path)
    external = tmp_path / "external.c"
    external.write_text("tupi\n", encoding="utf-8")
    source = isolated / "sources" / "tupi" / "Include" / "api.h"
    source.unlink()
    source.symlink_to(external)

    with pytest.raises(replay.ReplayError, match="symlink|outside"):
        replay.verify_bundle(isolated)


def test_metadata_only_shape_fails_instead_of_using_original_sources(tmp_path: Path) -> None:
    """Metadata with no declared file payload is not a replayable audit bundle."""
    metadata_only = tmp_path / "metadata-only"
    metadata_only.mkdir()
    (metadata_only / "source-snapshots.json").write_text(
        json.dumps({"contract_version": "2", "sources": []}), encoding="utf-8",
    )

    code = execute_replay(metadata_only, tmp_path / "before.json")

    record = read_record(tmp_path, "before.json")
    assert code == 2
    assert "bundle-roots.json" in record["error"]["message"]
    assert record["commands"] == []


def test_assembly_input_schema_rejects_absolute_and_parent_paths() -> None:
    """Assembly inputs obey the same relocatable path boundary as replay."""
    schema = json.loads(
        (CELL_ROOT / "05-contracts" / "assembly-manifest.schema.json").read_text(encoding="utf-8")
    )
    payload = {
        "contract_version": "2", "version": "v2",
        "digest_policy": "cooperatio-sha256-utf8-sig-lf-or-raw-v1",
        "topological_order": [], "entries": [{
            "artifact": "assembly-manifest", "path": "assembly-manifest.json",
            "position_key": "v2:assembly-manifest", "inputs": [],
            "output_sha256": None, "status": "pending",
        }],
    }

    for bad_path in ("/original/root.py", "../original/root.py"):
        candidate = deepcopy(payload)
        candidate["entries"][0]["inputs"] = [{"path": bad_path, "sha256": "a" * 64}]
        errors = validator.validate_data_text(json.dumps(candidate), schema, "assembly-manifest.json")
        assert errors
