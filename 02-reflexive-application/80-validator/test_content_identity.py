"""Byte-level fixtures for the canonical content identity policy."""

from __future__ import annotations

import hashlib
from pathlib import Path

import pytest

import content_identity as ci


@pytest.mark.parametrize("data", [
    b"alpha\n", b"\xef\xbb\xbfalpha\r\n", b"\xef\xbb\xbfalpha\r",
    b"alpha\r\nbeta\rgamma\n", "café\n".encode(),
])
def test_utf8_variants_have_lf_bom_normalized_identity(data: bytes) -> None:
    decoded = data.decode("utf-8-sig").replace("\r\n", "\n").replace("\r", "\n")
    assert ci.content_digest_bytes(data) == hashlib.sha256(decoded.encode()).hexdigest()


def test_non_utf8_uses_raw_bytes_not_latin1_roundtrip() -> None:
    data = b"caf\xe9\r\n\xff\r"
    assert ci.content_digest_bytes(data) == hashlib.sha256(data).hexdigest()
    assert ci.content_digest_bytes(data) != hashlib.sha256(data.decode("latin-1").encode()).hexdigest()


def test_path_wrapper_reads_the_file_bytes(tmp_path: Path) -> None:
    data = b"\xef\xbb\xbfalpha\r\nbeta\r"
    source = tmp_path / "source.txt"
    source.write_bytes(data)
    assert ci.content_digest(source) == ci.content_digest_bytes(data)


def test_policy_id_is_exact() -> None:
    assert ci.CONTENT_IDENTITY_POLICY == "cooperatio-sha256-utf8-sig-lf-or-raw-v1"
