"""Canonical sha256 identity for UTF-8 text and arbitrary file bytes."""

from __future__ import annotations

import hashlib
from pathlib import Path

CONTENT_IDENTITY_POLICY = "cooperatio-sha256-utf8-sig-lf-or-raw-v1"


def content_digest_bytes(data: bytes) -> str:
    """Hash normalized UTF-8 text, or raw bytes when they are not UTF-8."""
    try:
        text = data.decode("utf-8-sig")
    except UnicodeDecodeError:
        return hashlib.sha256(data).hexdigest()
    normalized = text.replace("\r\n", "\n").replace("\r", "\n")
    return hashlib.sha256(normalized.encode("utf-8")).hexdigest()


def content_digest(path: Path) -> str:
    """Return the canonical content identity of one file."""
    return content_digest_bytes(path.read_bytes())
