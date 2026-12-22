"""Behavioral fixtures for every JSON Schema used by the production cell."""

from __future__ import annotations

from copy import deepcopy
import importlib.util
import json
from pathlib import Path
import sys

import pytest

CELL_ROOT = Path(__file__).resolve().parents[1]
VALIDATOR_PATH = CELL_ROOT / "08-validator" / "validator.py"
EXAMPLES_PATH = CELL_ROOT / "05-contracts" / "contract-examples.json"
DRAFT7 = "http://json-schema.org/draft-07/schema#"


def load_validator_module():
    """Load the distributed validator without importing the source checkout."""
    specification = importlib.util.spec_from_file_location("cell_contract_validator", VALIDATOR_PATH)
    if specification is None or specification.loader is None:
        raise RuntimeError(f"Cannot load validator module from {VALIDATOR_PATH}")
    module = importlib.util.module_from_spec(specification)
    sys.modules[specification.name] = module
    specification.loader.exec_module(module)
    return module


def load_contract_examples() -> list[dict[str, object]]:
    """Read the valid and ambiguous examples declared next to the schemas."""
    examples = json.loads(EXAMPLES_PATH.read_text(encoding="utf-8"))
    if not isinstance(examples, list) or not examples:
        raise ValueError("The contract example catalog must be a non-empty list")
    return examples


def schema_violations(example: dict[str, object], payload: object) -> list[str]:
    """Return the full list of contract violations instead of the first one."""
    validator = load_validator_module()
    schema_name = str(example["schema"])
    schema_path = CELL_ROOT / "05-contracts" / schema_name
    schema = json.loads(schema_path.read_text(encoding="utf-8"))
    serialized = json.dumps(payload, ensure_ascii=False)
    return validator.validate_data_text(serialized, schema, schema_name)


def schema_census_hits(schema: dict) -> list[str]:
    """Run only the schema-document side of p-contract-shape."""
    validator = load_validator_module()
    gate = object.__new__(validator.ContractGates)
    records: list[list[str]] = []
    gate.record = lambda doc, name, magnitude, limit, hits: records.append(hits)
    gate.check_schema_census("probe.schema.json", json.dumps(schema))
    assert len(records) == 1
    return records[0]


EXAMPLES = load_contract_examples()
EXAMPLE_IDS = [str(example["schema"]) for example in EXAMPLES]


@pytest.mark.parametrize("example", EXAMPLES, ids=EXAMPLE_IDS)
def test_schema_accepts_valid_example(example: dict[str, object]) -> None:
    """A documented valid example must produce no schema violations."""
    violations = schema_violations(example, example["valid"])
    assert violations == []


@pytest.mark.parametrize("example", EXAMPLES, ids=EXAMPLE_IDS)
def test_schema_rejects_ambiguous_example(example: dict[str, object]) -> None:
    """An ambiguous or semantically invalid example must be rejected."""
    violations = schema_violations(example, example["invalid"])
    assert violations != []


@pytest.mark.parametrize("example", EXAMPLES, ids=EXAMPLE_IDS)
def test_schema_rejects_unknown_field(example: dict[str, object]) -> None:
    """Unknown fields must not pass silently at any artifact boundary."""
    payload = deepcopy(example["valid"])
    target = payload[0] if isinstance(payload, list) else payload
    target["unexpected_field"] = True
    violations = schema_violations(example, payload)
    assert any("unknown field 'unexpected_field'" in message for message in violations)


def test_shipped_v2_layout_uses_only_supported_artifact_keys() -> None:
    """The complete validator accepts the evaluation roots already used by the engine."""
    validator = load_validator_module()
    layout = json.loads((CELL_ROOT / "layout.json").read_text(encoding="utf-8"))

    merged = validator.merge_layout(validator.DEFAULT_LAYOUT, layout)

    assert set(layout["artifacts"]) <= set(merged["artifacts"])
    assert merged["version-label"] == "v2"


def test_contract_census_accepts_local_definitions_ref() -> None:
    """The schema census recognizes standard local refs instead of flagging them."""
    schema = {
        "$schema": DRAFT7,
        "contract_version": "1",
        "definitions": {"positive": {"type": "integer", "minimum": 1}},
        "$ref": "#/definitions/positive",
    }

    assert schema_census_hits(schema) == []


def test_local_definition_ref_rejects_nonconforming_instance() -> None:
    """A local ref applies its target rather than being silently ignored."""
    validator = load_validator_module()
    schema = {
        "$schema": DRAFT7,
        "definitions": {"positive": {"type": "integer", "minimum": 1}},
        "$ref": "#/definitions/positive",
    }

    violations = validator.validate_data_text('"not-an-integer"', schema, "local-ref")

    assert violations != []


@pytest.mark.parametrize(
    ("constraint", "instance_text"),
    [
        ({"uniqueItems": True}, "[1, 1]"),
        ({"minItems": 2}, "[1]"),
        ({"minLength": 2}, '"x"'),
    ],
)
def test_full_schema_constraints_reject_invalid_instances(
    constraint: dict[str, object], instance_text: str
) -> None:
    """Previously ignored constraints reject instances through the real engine."""
    validator = load_validator_module()
    schema = {"$schema": DRAFT7, **constraint}

    assert validator.validate_data_text(instance_text, schema, "constraint") != []


@pytest.mark.parametrize("malformation", [{"type": 7}, {"required": "name"}])
def test_invalid_schema_reports_metaschema_error(malformation: dict[str, object]) -> None:
    """Malformed keywords are schema errors, not instance-validation shortcuts."""
    schema = {"$schema": DRAFT7, "contract_version": "1", **malformation}

    hits = schema_census_hits(schema)

    assert any("metaschema" in hit for hit in hits)


def test_unknown_schema_keyword_is_not_an_unsupported_subset_error() -> None:
    """Extension keywords remain permissible annotations under the real metaschema."""
    hits = schema_census_hits(
        {"$schema": DRAFT7, "contract_version": "1", "x-cell-note": "informational"}
    )

    assert hits == []


def test_remote_ref_is_refused_by_instance_validation() -> None:
    """The production wrapper refuses non-local resolution deterministically."""
    validator = load_validator_module()
    schema = {"$schema": DRAFT7, "$ref": "https://remote.invalid/forbidden.schema.json"}

    with pytest.raises(ValueError, match="remote|local"):
        validator.validate_data_text('"bad"', schema, "remote")


def test_contract_versions_one_and_two_are_accepted_from_each_schema() -> None:
    """Version support includes v2 while missing and unknown versions remain findings."""
    v2_hits = schema_census_hits({"$schema": DRAFT7, "contract_version": "2"})
    missing_hits = schema_census_hits({"$schema": DRAFT7})
    unknown_hits = schema_census_hits({"$schema": DRAFT7, "contract_version": "3"})

    assert v2_hits == []
    assert any("contract_version None" in hit for hit in missing_hits)
    assert any("contract_version '3'" in hit for hit in unknown_hits)


def test_shipped_v2_contract_schema_has_no_version_or_keyword_finding() -> None:
    """The actual assembly contract passes the schema census that formerly rejected it."""
    schema_path = CELL_ROOT / "05-contracts" / "assembly-manifest.schema.json"
    schema = json.loads(schema_path.read_text(encoding="utf-8"))

    assert schema["contract_version"] == "2"
    assert schema_census_hits(schema) == []


def test_acceptance_record_contract_version_rejects_only_unsupported_three() -> None:
    """The schema-version perturbation must move from supported v2 to unsupported v3."""
    schema = json.loads(
        (CELL_ROOT / "05-contracts" / "acceptance-record.schema.json").read_text(encoding="utf-8")
    )
    perturbations = json.loads(
        (CELL_ROOT / "08-validator" / "perturbations.json").read_text(encoding="utf-8")
    )
    mutant = next(
        item for item in perturbations if item["name"] == "schema-version broken"
    )

    assert schema_census_hits(schema) == []
    assert schema_census_hits({**schema, "contract_version": "2"}) == []
    assert schema_census_hits({**schema, "contract_version": "3"}) == [
        "the contract declares contract_version '3'; this validator reads contract versions ['1', '2']"
    ]
    assert mutant["document"] == "05-contracts/acceptance-record.schema.json"
    assert mutant["old"] == '"contract_version": "1"'
    assert mutant["new"] == '"contract_version": "3"'
