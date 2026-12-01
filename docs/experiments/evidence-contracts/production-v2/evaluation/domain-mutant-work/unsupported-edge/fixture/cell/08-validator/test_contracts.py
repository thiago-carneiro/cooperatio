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
