"""Behavioral tests for deterministic, local-only JSON Schema validation."""

from __future__ import annotations

from dataclasses import FrozenInstanceError
import hashlib
import importlib.metadata
import json
from pathlib import Path
import socket

import pytest

import schema_engine


DRAFT7 = "http://json-schema.org/draft-07/schema#"
DRAFT202012 = "https://json-schema.org/draft/2020-12/schema"


def write_schema(path: Path, payload: dict, *, trailing: str = "\n") -> Path:
    """Write schema bytes exactly as the hash assertion will consume them."""
    path.write_text(json.dumps(payload, indent=2) + trailing, encoding="utf-8")
    return path


def test_engine_records_real_version_and_supported_drafts() -> None:
    """The engine reports the installed implementation and both required drafts."""
    assert schema_engine.SCHEMA_ENGINE_NAME == "jsonschema"
    assert schema_engine.SCHEMA_ENGINE_MIN == "4.18"
    assert importlib.metadata.version("jsonschema") == "4.26.0"
    assert schema_engine.draft_for({"$schema": DRAFT7}) == DRAFT7
    assert schema_engine.draft_for({"$schema": DRAFT202012}) == DRAFT202012


@pytest.mark.parametrize("schema", [{}, {"$schema": "https://example.invalid/draft"}])
def test_missing_or_unsupported_draft_is_an_input_error(schema: dict) -> None:
    """A schema is never silently validated under an assumed draft."""
    with pytest.raises(schema_engine.SchemaEngineError, match="schema|draft"):
        schema_engine.draft_for(schema)


def test_metaschema_and_instance_errors_are_separate() -> None:
    """Malformed schemas are not used, while valid schemas report only instance errors."""
    malformed = {"$schema": DRAFT7, "type": 7, "required": "name"}
    malformed_result = schema_engine.check_metaschema(malformed)
    reused_result = schema_engine.validate_instance('{"name": 3}', malformed, "malformed")
    valid_result = schema_engine.validate_instance(
        '{"name": 3}', {"$schema": DRAFT7, "required": ["name"]}, "valid"
    )

    assert not malformed_result.valid
    assert len(malformed_result.metaschema_errors) == 2
    assert malformed_result.instance_errors == ()
    assert reused_result.metaschema_errors == malformed_result.metaschema_errors
    assert reused_result.instance_errors == ()
    assert valid_result.metaschema_errors == ()
    assert valid_result.instance_errors == ()


def test_unknown_keyword_does_not_invalidate_the_metaschema() -> None:
    """An extension keyword is not a schema error and must not crash validation."""
    result = schema_engine.check_metaschema(
        {"$schema": DRAFT7, "x-cell-note": "informational", "type": "object"}
    )

    assert result.valid
    assert result.metaschema_errors == ()


def test_definitions_refs_and_constraints_validate_instances() -> None:
    """Draft-7 local definitions and value constraints have their standard meaning."""
    schema = {
        "$schema": DRAFT7,
        "definitions": {"positive": {"type": "integer", "minimum": 1}},
        "properties": {
            "value": {"$ref": "#/definitions/positive"},
            "labels": {"type": "array", "uniqueItems": True, "minItems": 2},
            "name": {"type": "string", "minLength": 2},
        },
    }
    valid = '{"value": 1, "labels": ["a", "b"], "name": "ok"}'
    invalid = '{"value": "no", "labels": ["a", "a"], "name": "x"}'

    assert schema_engine.validate_instance(valid, schema, "constraints").valid
    result = schema_engine.validate_instance(invalid, schema, "constraints")
    assert not result.valid
    assert len(result.instance_errors) == 3


def test_defs_ref_uses_the_documents_202012_draft() -> None:
    """Draft 2020-12 resolves $defs without substituting the Draft-7 validator."""
    schema = {
        "$schema": DRAFT202012,
        "$defs": {"identifier": {"type": "string", "minLength": 2}},
        "$ref": "#/$defs/identifier",
    }

    result = schema_engine.validate_instance('"x"', schema, "defs")

    assert result.draft == DRAFT202012
    assert result.metaschema_errors == ()
    assert len(result.instance_errors) == 1


def test_sibling_file_ref_resolves_only_inside_permitted_roots(tmp_path: Path) -> None:
    """A sibling schema is loaded locally and validates the referencing instance."""
    write_schema(tmp_path / "sibling.schema.json", {"$schema": DRAFT7, "type": "integer"})
    root_path = write_schema(
        tmp_path / "root.schema.json",
        {"$schema": DRAFT7, "$ref": "sibling.schema.json"},
    )
    schema = schema_engine.load_local_schema(root_path, (tmp_path,))

    valid = schema_engine.validate_instance("1", schema, str(root_path))
    invalid = schema_engine.validate_instance('"no"', schema, str(root_path))

    assert valid.valid
    assert not invalid.valid
    assert len(invalid.instance_errors) == 1


def test_declared_in_package_id_ref_is_local_not_remote(tmp_path: Path) -> None:
    """An absolute URI is local when a package schema declares it as its $id."""
    write_schema(
        tmp_path / "sibling.schema.json",
        {"$schema": DRAFT7, "$id": "https://cell.local/sibling.schema.json", "type": "integer"},
    )
    root_path = write_schema(
        tmp_path / "root.schema.json",
        {
            "$schema": DRAFT7,
            "$id": "https://cell.local/root.schema.json",
            "$ref": "https://cell.local/sibling.schema.json",
        },
    )
    schema = schema_engine.load_local_schema(root_path, (tmp_path,))

    result = schema_engine.validate_instance("1", schema, str(root_path))

    assert result.valid
    assert result.instance_errors == ()


def test_remote_ref_is_refused_without_socket_activity(monkeypatch: pytest.MonkeyPatch) -> None:
    """An undeclared remote reference fails before any socket can be created."""
    def forbidden_socket(*args: object, **kwargs: object) -> None:
        raise AssertionError("network socket activity is forbidden")

    monkeypatch.setattr(socket, "socket", forbidden_socket)
    schema = {"$schema": DRAFT7, "$ref": "https://remote.invalid/forbidden.schema.json"}

    with pytest.raises(schema_engine.RemoteRefRefused, match="remote|local"):
        schema_engine.validate_instance('"bad"', schema, "remote")


def test_local_schema_escaping_permitted_roots_is_rejected(tmp_path: Path) -> None:
    """The path boundary is enforced before a schema outside the package is loaded."""
    permitted = tmp_path / "permitted"
    permitted.mkdir()
    outside = write_schema(tmp_path / "outside.schema.json", {"$schema": DRAFT7})

    with pytest.raises(schema_engine.SchemaEngineError, match="outside|permitted"):
        schema_engine.load_local_schema(outside, (permitted,))


def test_hashes_cover_exact_schema_and_instance_bytes(tmp_path: Path) -> None:
    """Source hashes reflect actual bytes, including schema whitespace and instance text."""
    schema_path = write_schema(
        tmp_path / "root.schema.json", {"$schema": DRAFT7, "type": "integer"}, trailing="\n\n"
    )
    schema = schema_engine.load_local_schema(schema_path, (tmp_path,))
    instance_text = "1\n"

    result = schema_engine.validate_instance(instance_text, schema, str(schema_path))

    assert result.schema_sha256 == hashlib.sha256(schema_path.read_bytes()).hexdigest()
    assert result.instance_sha256 == hashlib.sha256(instance_text.encode("utf-8")).hexdigest()
    assert result.engine == "jsonschema 4.26.0"


def test_engine_result_is_frozen() -> None:
    """Consumers cannot rewrite a recorded validation verdict in place."""
    result = schema_engine.check_metaschema({"$schema": DRAFT7})

    with pytest.raises(FrozenInstanceError):
        result.valid = False
