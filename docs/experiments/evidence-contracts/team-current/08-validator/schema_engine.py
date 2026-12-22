"""Full JSON Schema validation for the cell: metaschemas AND instances.
Local references only; any remote retrieval is refused deterministically.
"""

from __future__ import annotations

from dataclasses import dataclass
import hashlib
import importlib.metadata
import json
from pathlib import Path
import re
from urllib.parse import urldefrag, urljoin

SCHEMA_ENGINE_NAME = "jsonschema"
SCHEMA_ENGINE_MIN = "4.18"
DRAFT7 = "http://json-schema.org/draft-07/schema#"
DRAFT202012 = "https://json-schema.org/draft/2020-12/schema"
SUPPORTED_DRAFTS = frozenset((DRAFT7, DRAFT202012))
ADDITIONAL_FIELD = re.compile(r"'([^']+)'")


class SchemaEngineError(ValueError):
    """Invalid engine input or an impermissible local-schema operation."""


class RemoteRefRefused(SchemaEngineError):
    """A reference outside the declared local package was refused."""


@dataclass(frozen=True)
class EngineResult:
    """Separated metaschema and instance outcomes with input provenance."""

    valid: bool
    metaschema_errors: tuple[str, ...]
    instance_errors: tuple[str, ...]
    draft: str
    engine: str
    schema_sha256: str
    instance_sha256: str | None


class _LocalSchema(dict):
    """A schema object carrying source-byte and package provenance."""

    def __init__(self, payload: dict, source_path: Path, permitted_roots: tuple[Path, ...]) -> None:
        super().__init__(payload)
        self.source_path = source_path
        self.permitted_roots = permitted_roots
        self.source_sha256 = ""


def _engine_version() -> str:
    return f"{SCHEMA_ENGINE_NAME} {importlib.metadata.version(SCHEMA_ENGINE_NAME)}"


def _validator_class(draft: str):
    """Import the engine only for callers that actually validate a document."""
    import jsonschema

    classes = {DRAFT7: jsonschema.Draft7Validator, DRAFT202012: jsonschema.Draft202012Validator}
    return classes[draft]


def draft_for(schema: dict) -> str:
    """Return the declared draft, rejecting absent or unsupported declarations."""
    if not isinstance(schema, dict) or not isinstance(schema.get("$schema"), str):
        raise SchemaEngineError("schema must be an object with a declared $schema draft")
    draft = schema["$schema"]
    if draft not in SUPPORTED_DRAFTS:
        raise SchemaEngineError(f"unsupported JSON Schema draft: {draft!r}")
    return draft


def _canonical_schema_bytes(schema: dict) -> bytes:
    try:
        text = json.dumps(schema, ensure_ascii=False, allow_nan=False, sort_keys=True)
    except (TypeError, ValueError) as exc:
        raise SchemaEngineError(f"schema is not JSON-serializable: {exc}") from exc
    return text.encode("utf-8")


def _schema_sha256(schema: dict) -> str:
    recorded = getattr(schema, "source_sha256", "")
    if recorded:
        return recorded
    return hashlib.sha256(_canonical_schema_bytes(schema)).hexdigest()


def _error_sort_key(error: jsonschema.ValidationError) -> tuple[str, str]:
    return error.json_path, error.message


def _result(schema: dict, metaschema_errors: tuple[str, ...], instance_errors: tuple[str, ...],
            instance_sha256: str | None) -> EngineResult:
    errors = () if metaschema_errors else instance_errors
    return EngineResult(
        valid=not metaschema_errors and not instance_errors,
        metaschema_errors=metaschema_errors,
        instance_errors=errors,
        draft=draft_for(schema),
        engine=_engine_version(),
        schema_sha256=_schema_sha256(schema),
        instance_sha256=instance_sha256,
    )


def check_metaschema(schema: dict) -> EngineResult:
    """Check the complete schema document against its declared metaschema."""
    validator_class = _validator_class(draft_for(schema))
    meta_validator = validator_class(validator_class.META_SCHEMA)
    errors = sorted(meta_validator.iter_errors(schema), key=_error_sort_key)
    messages = tuple(f"{error.json_path}: {error.message}" for error in errors)
    return _result(schema, messages, (), None)


def _single_object(pairs: list[tuple[str, object]]) -> dict:
    payload = {}
    for key, value in pairs:
        if key in payload:
            raise SchemaEngineError(f"duplicate JSON object key {key!r}")
        payload[key] = value
    return payload


def _permitted_path(path: Path, permitted_roots: tuple[Path, ...]) -> Path:
    resolved = path.resolve()
    roots = tuple(root.resolve() for root in permitted_roots)
    if not any(resolved == root or root in resolved.parents for root in roots):
        raise SchemaEngineError(f"schema path {resolved} is outside the permitted roots")
    if not resolved.is_file():
        raise SchemaEngineError(f"local schema is not a regular file: {resolved}")
    return resolved


def load_local_schema(path: Path, permitted_roots: tuple[Path, ...]) -> dict:
    """Load one schema under permitted roots while retaining its exact byte hash."""
    resolved = _permitted_path(path, permitted_roots)
    try:
        schema_bytes = resolved.read_bytes()
        payload = json.loads(schema_bytes.decode("utf-8-sig"), object_pairs_hook=_single_object)
    except (OSError, UnicodeDecodeError, json.JSONDecodeError) as exc:
        raise SchemaEngineError(f"cannot load local schema {resolved}: {exc}") from exc
    if not isinstance(payload, dict):
        raise SchemaEngineError(f"local schema must be a JSON object: {resolved}")
    draft_for(payload)
    document = _LocalSchema(payload, resolved, tuple(root.resolve() for root in permitted_roots))
    document.source_sha256 = hashlib.sha256(schema_bytes).hexdigest()
    return document


def _schema_location(schema: dict, origin: str) -> tuple[Path | None, tuple[Path, ...]]:
    source = getattr(schema, "source_path", None)
    roots = getattr(schema, "permitted_roots", ())
    if source is None:
        candidate = Path(origin)
        if candidate.is_file():
            source = candidate.resolve()
            roots = (source.parent,)
    return source, tuple(roots)


def _package_documents(schema: dict, source: Path | None, roots: tuple[Path, ...]) -> list[dict]:
    documents = [schema]
    loaded_paths = {source} if source is not None else set()
    for root in roots:
        for candidate in sorted(root.rglob("*.schema.json")):
            resolved = candidate.resolve()
            if resolved not in loaded_paths:
                documents.append(load_local_schema(resolved, roots))
                loaded_paths.add(resolved)
    return documents


def _aliases(document: dict) -> set[str]:
    aliases = set()
    identifier = document.get("$id")
    if isinstance(identifier, str) and identifier:
        aliases.add(identifier)
    source = getattr(document, "source_path", None)
    if source is not None:
        aliases.update((source.name, source.as_posix(), source.as_uri()))
    return aliases


def _resource_aliases(documents: list[dict]) -> dict[str, dict]:
    aliases: dict[str, dict] = {}
    for document in documents:
        for alias in _aliases(document):
            previous = aliases.setdefault(alias, document)
            if previous is not document:
                raise SchemaEngineError(f"ambiguous local schema identifier: {alias}")
    return aliases


def _walk_schema(node: object, base: str):
    if isinstance(node, dict):
        local_base = urljoin(base, node["$id"]) if isinstance(node.get("$id"), str) else base
        yield node, local_base
        for value in node.values():
            yield from _walk_schema(value, local_base)
    elif isinstance(node, list):
        for value in node:
            yield from _walk_schema(value, base)


def _assert_local_references(documents: list[dict], aliases: dict[str, dict]) -> None:
    for document in documents:
        for node, base in _walk_schema(document, ""):
            reference = node.get("$ref")
            if not isinstance(reference, str) or reference.startswith("#"):
                continue
            resolved = urldefrag(urljoin(base, reference))[0]
            if reference not in aliases and resolved not in aliases:
                raise RemoteRefRefused(
                    f"non-local or undeclared schema reference refused: {reference}"
                )


def _refuse_retrieval(uri: str) -> Resource:
    raise RemoteRefRefused(f"non-local schema retrieval refused: {uri}")


def _local_registry(schema: dict, origin: str) -> Registry:
    from referencing import Registry, Resource

    source, roots = _schema_location(schema, origin)
    documents = _package_documents(schema, source, roots)
    aliases = _resource_aliases(documents)
    _assert_local_references(documents, aliases)
    registry = Registry(retrieve=_refuse_retrieval)
    pairs = ((uri, Resource.from_contents(document)) for uri, document in aliases.items())
    return registry.with_resources(pairs)


def _parse_instance(instance_text: str, origin: str) -> tuple[object, list[str]]:
    repeated: list[str] = []

    def collect(pairs: list[tuple[str, object]]) -> dict:
        keys = [key for key, _ in pairs]
        repeated.extend(sorted({key for key in keys if keys.count(key) > 1}))
        return dict(pairs)

    try:
        data = json.loads(instance_text, object_pairs_hook=collect)
    except json.JSONDecodeError as exc:
        message = f"{origin}: not valid JSON ({exc.msg}, line {exc.lineno})"
        return None, [message]
    duplicates = [f"{origin}: key '{key}' appears twice in one object" for key in repeated]
    return data, duplicates


def _instance_path(error: jsonschema.ValidationError) -> str:
    suffix = "".join(f"[{part}]" if isinstance(part, int) else f".{part}"
                     for part in error.absolute_path)
    return f"${suffix}"


def _legacy_instance_message(error: jsonschema.ValidationError) -> str:
    path = _instance_path(error)
    if error.validator == "additionalProperties":
        names = ADDITIONAL_FIELD.findall(error.message)
        prefix = f"{path}: unknown field " if names else f"{path}: "
        return prefix + (", ".join(repr(name) for name in names) or error.message)
    if error.validator == "required":
        missing = ADDITIONAL_FIELD.findall(error.message)
        if missing:
            return f"{path}: required field '{missing[0]}' is missing"
    return f"{path}: {error.message}"


def _legacy_instance_messages(error: jsonschema.ValidationError) -> list[str]:
    messages = [_legacy_instance_message(error)]
    for context in error.context:
        messages += _legacy_instance_messages(context)
    return messages


def _raise_embedded_refusal(error: Exception) -> None:
    cause: BaseException | None = error
    while cause is not None:
        if isinstance(cause, RemoteRefRefused):
            raise cause
        cause = cause.__cause__
    raise SchemaEngineError(f"local schema resolution failed: {error}") from error


def validate_instance(instance_text: str, schema: dict, origin: str) -> EngineResult:
    """Validate one JSON instance with versioned, deterministic local references."""
    meta_result = check_metaschema(schema)
    instance_sha256 = hashlib.sha256(instance_text.encode("utf-8")).hexdigest()
    if meta_result.metaschema_errors:
        return _result(schema, meta_result.metaschema_errors, (), instance_sha256)
    data, parse_errors = _parse_instance(instance_text, origin)
    if parse_errors and data is None:
        return _result(schema, (), tuple(parse_errors), instance_sha256)
    validator_class = _validator_class(draft_for(schema))
    registry = _local_registry(schema, origin)
    import jsonschema

    try:
        errors = sorted(validator_class(schema, registry=registry).iter_errors(data),
                        key=_error_sort_key)
    except jsonschema.exceptions._WrappedReferencingError as exc:
        _raise_embedded_refusal(exc)
    messages = [f"{origin}: {message}" for error in errors
                for message in _legacy_instance_messages(error)]
    return _result(schema, (), tuple(parse_errors + messages), instance_sha256)
