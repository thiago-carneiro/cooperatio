"""Tests for frozen baseline capture and verification."""

from __future__ import annotations

import hashlib
from pathlib import Path

import pytest

import capture_baseline as cb


def test_manifest_detects_missing_changed_and_extra_files(tmp_path: Path) -> None:
    (tmp_path / "cell").mkdir()
    path = tmp_path / "cell/a.md"
    path.write_text("a\n")
    sha = hashlib.sha256(b"a\n").hexdigest()
    manifest = tmp_path / "sha.txt"
    manifest.write_text(f"{sha}  cell/a.md\n")
    assert cb.verify_baseline(tmp_path, manifest)["verified"] == 1
    path.write_text("changed\n")
    with pytest.raises(cb.BaselineError, match="digest mismatch"):
        cb.verify_baseline(tmp_path, manifest)
    path.unlink()
    with pytest.raises(cb.BaselineError, match="missing"):
        cb.verify_baseline(tmp_path, manifest)


def test_snapshot_records_every_regular_file_without_symlinks(tmp_path: Path) -> None:
    (tmp_path / "p").write_bytes(b"\xff\r\n")
    (tmp_path / "link").symlink_to(tmp_path / "p")
    with pytest.raises(cb.BaselineError, match="symlink"):
        cb.snapshot_tree(tmp_path)


def test_verify_baseline_rejects_unexpected_content_files(tmp_path: Path) -> None:
    (tmp_path / "cell").mkdir()
    path = tmp_path / "cell/a.md"
    path.write_bytes(b"a\n")
    sha = hashlib.sha256(b"a\n").hexdigest()
    manifest = tmp_path / "snapshot-sha256.txt"
    manifest.write_text(f"{sha}  cell/a.md\n")
    (tmp_path / "unexpected.md").write_text("extra\n")
    with pytest.raises(cb.BaselineError, match="unexpected baseline files"):
        cb.verify_baseline(tmp_path, manifest)


def test_parse_manifest_rejects_duplicate_paths() -> None:
    sha = hashlib.sha256(b"a\n").hexdigest()
    text = f"{sha}  cell/a.md\n{sha}  cell/a.md\n"
    with pytest.raises(cb.BaselineError, match="duplicate or unsafe"):
        cb.parse_sha256_manifest(text)


def test_snapshot_records_binary_bytes_and_real_root(tmp_path: Path) -> None:
    payload = b"\xff\r\n"
    (tmp_path / "payload.bin").write_bytes(payload)
    result = cb.snapshot_tree(tmp_path)
    assert result["root"] == str(tmp_path.resolve())
    assert result["file_total"] == 1
    assert result["files"] == [
        {
            "path": "payload.bin",
            "bytes": len(payload),
            "sha256": hashlib.sha256(payload).hexdigest(),
        }
    ]
