"""Regression tests for coherent historical and current preservation manifests."""

from __future__ import annotations

import copy
import json
from pathlib import Path

import jsonschema
import pytest

VERIFICATION_ROOT = Path(__file__).resolve().parent
PACKAGE_ROOT = VERIFICATION_ROOT.parent
SCHEMA_PATH = PACKAGE_ROOT / "manifest.schema.json"
FIXTURE_ROOT = VERIFICATION_ROOT / "fixtures"
HISTORICAL_FIXTURE = FIXTURE_ROOT / "manifest-v1-historical.json"
CURRENT_FIXTURE = FIXTURE_ROOT / "manifest-v1-current-p8.json"
HISTORICAL_STATUS = "PRESERVED_INCOMPLETE_P8_UNMEASURED"
CURRENT_STATUS = "PRESERVED_CURRENT_P8_MEASURED_TECHNICAL_GO_OWNER_PENDING"


def load_json(path: Path) -> dict:
    """Load one JSON object fixture without changing its source bytes."""
    value = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(value, dict):
        raise TypeError(f"manifest fixture must be an object: {path}")
    return value


def validation_errors(manifest: dict) -> list[str]:
    """Return deterministic validation messages for the root manifest schema."""
    schema = load_json(SCHEMA_PATH)
    validator = jsonschema.Draft202012Validator(schema)
    return [error.message for error in validator.iter_errors(manifest)]


def fixture_with_p8(status: str, coverage: str, citations: str, state: str) -> dict:
    """Build a complete manifest for profile and false-acceptance checks."""
    manifest = load_json(HISTORICAL_FIXTURE)
    manifest["status"] = status
    manifest["p8"] = {
        "coverage": coverage,
        "citation_resolution": citations,
        "state": state,
    }
    return manifest


def current_fixture_with_p8_field(field: str, value: str) -> dict:
    """Change one current P8 field while retaining the current status."""
    manifest = load_json(CURRENT_FIXTURE)
    manifest["p8"][field] = value
    return manifest


def test_manifest_schema_is_valid_draft_2020_12() -> None:
    """The extended contract itself must satisfy its declared metaschema."""
    jsonschema.Draft202012Validator.check_schema(load_json(SCHEMA_PATH))


@pytest.mark.parametrize(
    "fixture_path",
    [HISTORICAL_FIXTURE, CURRENT_FIXTURE],
    ids=["historical", "current-p8"],
)
def test_supported_manifest_profile_is_valid(fixture_path: Path) -> None:
    """Both the frozen historical document and measured current state are supported."""
    assert validation_errors(load_json(fixture_path)) == []


def test_root_manifest_is_valid() -> None:
    """The package's actual root document must use a supported coherent profile."""
    assert validation_errors(load_json(PACKAGE_ROOT / "manifest.json")) == []


def test_historical_manifest_without_optional_p8_remains_valid() -> None:
    """The extension must not retroactively require P8 in old schema-version-1 documents."""
    manifest = load_json(HISTORICAL_FIXTURE)
    del manifest["p8"]
    assert validation_errors(manifest) == []


@pytest.mark.parametrize(
    ("field", "invalid_value"),
    [
        ("status", "PRESERVED_ACCEPTED"),
        ("coverage", "100 percent"),
        ("citation_resolution", "all citations"),
        ("state", "owner_accepted"),
    ],
)
def test_unknown_state_tokens_are_rejected(field: str, invalid_value: str) -> None:
    """Arbitrary measurements and acceptance claims must not become schema-valid."""
    manifest = load_json(CURRENT_FIXTURE)
    target = manifest if field == "status" else manifest["p8"]
    target[field] = invalid_value
    assert validation_errors(manifest) != []


@pytest.mark.parametrize(
    "manifest",
    [
        fixture_with_p8(CURRENT_STATUS, "unmeasured", "unmeasured", "pending"),
        fixture_with_p8(
            HISTORICAL_STATUS,
            "10/10 measured",
            "183/183 measured",
            "independent_approved_GO_owner_pending",
        ),
        current_fixture_with_p8_field("coverage", "unmeasured"),
        current_fixture_with_p8_field("citation_resolution", "unmeasured"),
        current_fixture_with_p8_field("state", "pending"),
    ],
    ids=[
        "current-status-historical-p8",
        "historical-status-current-p8",
        "mixed-coverage",
        "mixed-citations",
        "mixed-state",
    ],
)
def test_mixed_historical_current_profiles_are_rejected(manifest: dict) -> None:
    """Independently valid tokens cannot form an incoherent package state."""
    assert validation_errors(manifest) != []


def test_current_status_without_p8_is_rejected() -> None:
    """A current measured status cannot omit the evidence-bearing P8 profile."""
    manifest = load_json(CURRENT_FIXTURE)
    del manifest["p8"]
    assert validation_errors(manifest) != []


@pytest.mark.parametrize("field", ["complete_consistent", "improvement_proven"])
def test_unproven_boolean_guards_remain_closed(field: str) -> None:
    """The schema correction cannot promote residual consistency or global improvement."""
    manifest = load_json(CURRENT_FIXTURE)
    manifest[field] = True
    assert validation_errors(manifest) != []


@pytest.mark.parametrize("field", ["global_digest_match", "per_file_content_match"])
def test_copy_identity_guards_remain_closed(field: str) -> None:
    """Copy identity checks stay mandatory even though current source equality is separate."""
    manifest = copy.deepcopy(load_json(CURRENT_FIXTURE))
    manifest["copies"][0][field] = False
    assert validation_errors(manifest) != []
