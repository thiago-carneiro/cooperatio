"""Structured measurements and external assertions for domain-result v2.

Version 2 is decided only by ``(name, scope)`` measurements and numeric
comparisons. Human-readable magnitude and limit fields are derived output and
are never parsed back into a verdict.
"""

from __future__ import annotations

import json
import math
import operator
import re
from dataclasses import dataclass
from typing import Sequence


@dataclass(frozen=True)
class GateAssertion:
    """One externally declared numeric requirement of a domain gate."""

    name: str
    scope: str
    unit: str
    operator: str
    value: int | float


class DomainResultError(ValueError):
    """Raised when a structured domain result or assertion is untrustworthy."""


OPERATORS = {"eq": operator.eq, "ne": operator.ne, "lt": operator.lt,
             "lte": operator.le, "gt": operator.gt, "gte": operator.ge}
GATE_ID = re.compile(r"d-[a-z0-9][a-z0-9-]*")
ASSERTION_FIELDS = frozenset(("name", "scope", "unit", "operator", "value"))
CONFIG_FIELDS = frozenset(("contract_version", "gates"))


def finite_number(value: object) -> bool:
    """Return whether value is a JSON-compatible finite number, never a bool."""
    return isinstance(value, (int, float)) and not isinstance(value, bool) and math.isfinite(value)


def domain_result_mode(result: dict) -> str:
    """Identify the compatibility path without inferring one format from the other."""
    if result.get("format_version") == "2":
        return "structured-v2"
    if result.get("contract_version") == "1":
        return "legacy-textual"
    raise DomainResultError("domain result has no supported version discriminator")


def _validate_assertions(assertions: Sequence[GateAssertion]) -> tuple[GateAssertion, ...]:
    expected = tuple(assertions)
    if not expected:
        raise DomainResultError("structured gate declares no required assertions")
    seen = set()
    for assertion in expected:
        key = (assertion.name, assertion.scope)
        if key in seen:
            raise DomainResultError(f"duplicate gate assertion {key}")
        seen.add(key)
        if not all(isinstance(text, str) and text for text in
                   (assertion.name, assertion.scope, assertion.unit)):
            raise DomainResultError(f"invalid gate assertion identity {key}")
        if assertion.operator not in OPERATORS or not finite_number(assertion.value):
            raise DomainResultError(f"invalid gate assertion comparison {key}")
    return expected


def _measurement_index(measurements: list[dict]) -> dict[tuple[str, str], dict]:
    by_key = {}
    for row in measurements:
        if not isinstance(row, dict) or not all(isinstance(row.get(field), str) and row[field]
                                                for field in ("name", "scope", "unit")):
            raise DomainResultError("invalid measurement identity")
        key = (row["name"], row["scope"])
        if key in by_key:
            raise DomainResultError(f"duplicate measurement {key}")
        if not finite_number(row.get("value")):
            raise DomainResultError(f"invalid measurement {key}: value is not a finite number")
        comparison = row.get("comparison")
        if comparison is not None and (not isinstance(comparison, dict)
                                       or not finite_number(comparison.get("value"))):
            raise DomainResultError(f"invalid measurement comparison {key}")
        by_key[key] = row
    return by_key


def _measurement_outcome(row: dict, expected: GateAssertion) -> bool:
    key = (expected.name, expected.scope)
    if row["unit"] != expected.unit:
        raise DomainResultError(f"invalid measurement {key}: wrong unit")
    comparison = row.get("comparison")
    if comparison is None:
        raise DomainResultError(f"missing comparison for required measurement {key}")
    if (comparison.get("operator") != expected.operator
            or comparison["value"] != expected.value):
        raise DomainResultError(f"comparison differs from gate assertion {key}")
    return OPERATORS[expected.operator](row["value"], comparison["value"])


def evaluate_measurements(measurements: list[dict], assertions: Sequence[GateAssertion]) -> str:
    """Evaluate every required named measurement, with scope and failure first."""
    expected = _validate_assertions(assertions)
    by_key = _measurement_index(measurements)
    missing = [(item.name, item.scope) for item in expected if (item.name, item.scope) not in by_key]
    if missing:
        names = ", ".join(repr(key) for key in missing)
        raise DomainResultError(f"missing required measurement(s): {names}")
    outcomes = [_measurement_outcome(by_key[(item.name, item.scope)], item) for item in expected]
    return "pass" if all(outcomes) else "fail"


def structured_result_hits(result: dict, assertions: Sequence[GateAssertion]) -> list[str]:
    """Compare the emitted verdict with the one recomputed from structured data."""
    measured = evaluate_measurements(result["measurements"], assertions)
    return [] if measured == result["result"] else [
        f"structured result says {result['result']} but measurements say {measured}"]


def _single_object(pairs: list[tuple[str, object]]) -> dict:
    result = {}
    for key, value in pairs:
        if key in result:
            raise DomainResultError(f"duplicate JSON object key {key!r}")
        result[key] = value
    return result


def _reject_json_constant(constant: str) -> object:
    raise DomainResultError(f"non-finite JSON number {constant!r}")


def strict_json_loads(text: str) -> object:
    """Parse new JSON without duplicate-key wins or NaN/Infinity extensions."""
    try:
        return json.loads(text, object_pairs_hook=_single_object,
                          parse_constant=_reject_json_constant)
    except json.JSONDecodeError as exc:
        raise DomainResultError(f"invalid JSON ({exc.msg}, line {exc.lineno})") from exc


def _assertion_from_row(row: object) -> GateAssertion:
    if not isinstance(row, dict) or set(row) != ASSERTION_FIELDS:
        raise DomainResultError("gate assertion fields are incomplete or unknown")
    return GateAssertion(row["name"], row["scope"], row["unit"], row["operator"], row["value"])


def load_assertion_config(payload: dict) -> dict[str, tuple[GateAssertion, ...]]:
    """Validate and index the cell-owned assertions for every declared gate."""
    if not isinstance(payload, dict) or set(payload) != CONFIG_FIELDS:
        raise DomainResultError("domain assertions have incomplete or unknown top-level fields")
    if payload["contract_version"] != "1" or not isinstance(payload["gates"], dict):
        raise DomainResultError("unsupported domain assertion contract")
    if not payload["gates"]:
        raise DomainResultError("domain assertion config declares no gates")
    loaded = {}
    for gate, rows in payload["gates"].items():
        if not isinstance(gate, str) or not GATE_ID.fullmatch(gate):
            raise DomainResultError(f"invalid domain gate id {gate!r}")
        if not isinstance(rows, list) or not rows:
            raise DomainResultError(f"structured gate {gate} declares no required assertions")
        loaded[gate] = _validate_assertions([_assertion_from_row(row) for row in rows])
    return loaded


def _render_magnitude(measurements: list[dict]) -> str:
    return "; ".join(f"{row['name']}={row['value']} {row['unit']}" for row in measurements)


def _render_limit(assertions: Sequence[GateAssertion]) -> str:
    return "; ".join(f"{item.name} {item.operator} {item.value} {item.unit}" for item in assertions)


def build_domain_result(gate: str, measurements: Sequence[dict],
                        assertions: Sequence[GateAssertion], inputs: Sequence[dict]) -> dict:
    """Build a v2 result whose text and verdict derive only from measurements."""
    rendered = sorted((dict(row) for row in measurements), key=lambda row: (row["name"], row["scope"]))
    expected = _validate_assertions(assertions)
    verdict = evaluate_measurements(rendered, expected)
    return {"format_version": "2", "gate": gate, "magnitude": _render_magnitude(rendered),
            "limit": _render_limit(expected), "measurements": rendered, "result": verdict,
            "inputs": list(inputs)}
