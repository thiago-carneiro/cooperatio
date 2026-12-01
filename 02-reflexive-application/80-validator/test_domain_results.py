"""Contract tests for structured version-2 domain measurement results."""

from __future__ import annotations

import json
from pathlib import Path

import pytest

import domain_results as dr
import validator

SCOPE = "declared-static-dependencies"
ASSERTIONS = (
    dr.GateAssertion("supported_edges", SCOPE, "edge", "eq", 99),
    dr.GateAssertion("unsupported_edges", SCOPE, "edge", "lte", 0),
    dr.GateAssertion("reversed_edges", SCOPE, "edge", "lte", 0),
)
CONTRACTS = Path(__file__).resolve().parents[1] / "05-contracts"


def measurement(name: str, value: object, *, scope: str = SCOPE,
                operator: str | None = "lte", bound: object = 0) -> dict:
    """Build one measurement with an optional structured comparison."""
    row = {"name": name, "value": value, "unit": "edge", "scope": scope}
    if operator is not None:
        row["comparison"] = {"operator": operator, "value": bound}
    return row


def valid_measurements() -> list[dict]:
    """Return the three required measurements in a passing state."""
    return [
        measurement("supported_edges", 99, operator="eq", bound=99),
        measurement("unsupported_edges", 0),
        measurement("reversed_edges", 0),
    ]


def replace_measurement(rows: list[dict], name: str, value: object) -> list[dict]:
    """Replace one named value while retaining the other measurements."""
    return [dict(row, value=value) if row["name"] == name else row for row in rows]


def test_informational_scope_summary_never_substitutes_required_measurements() -> None:
    rows = [{"name": "scope_summary", "value": 99, "unit": "edge", "scope": "informational"}]
    rows += valid_measurements()
    assert dr.evaluate_measurements(rows, ASSERTIONS) == "pass"


def test_scope_and_order_do_not_change_verdict() -> None:
    rows = [measurement("supported_edges", 99, operator="eq", bound=99),
            measurement("unsupported_edges", 0), measurement("reversed_edges", 7),
            {"name": "scope_summary", "value": 99, "unit": "edge", "scope": "informational"}]
    assert dr.evaluate_measurements(rows, ASSERTIONS) == "fail"
    assert dr.evaluate_measurements(list(reversed(rows)), ASSERTIONS) == "fail"


def test_required_name_at_another_scope_is_a_tool_failure() -> None:
    rows = valid_measurements()
    rows[1] = measurement("unsupported_edges", 0, scope="another-scope")
    with pytest.raises(dr.DomainResultError, match="unsupported_edges.*declared-static-dependencies"):
        dr.evaluate_measurements(rows, ASSERTIONS)


def test_one_of_three_required_measurements_names_both_absences() -> None:
    with pytest.raises(dr.DomainResultError) as caught:
        dr.evaluate_measurements([valid_measurements()[0]], ASSERTIONS)
    assert "unsupported_edges" in str(caught.value)
    assert "reversed_edges" in str(caught.value)


@pytest.mark.parametrize("value,expected", [(0, "pass"), (1, "fail")])
def test_lte_zero_boundary_uses_the_numeric_value(value: int, expected: str) -> None:
    rows = replace_measurement(valid_measurements(), "reversed_edges", value)
    assert dr.evaluate_measurements(rows, ASSERTIONS) == expected


@pytest.mark.parametrize("invalid", [True, False, float("nan"), float("inf"), "0", None])
@pytest.mark.parametrize("part", ["value", "bound"])
def test_non_finite_or_non_numeric_limits_are_tool_failures(part: str, invalid: object) -> None:
    rows = valid_measurements()
    if part == "value":
        rows[1]["value"] = invalid
    else:
        rows[1]["comparison"]["value"] = invalid
    with pytest.raises(dr.DomainResultError, match="invalid measurement|comparison differs"):
        dr.evaluate_measurements(rows, ASSERTIONS)


def test_duplicate_name_and_scope_has_no_first_or_last_wins() -> None:
    rows = valid_measurements() + [measurement("reversed_edges", 7)]
    with pytest.raises(dr.DomainResultError, match="duplicate measurement"):
        dr.evaluate_measurements(rows, ASSERTIONS)


def test_wrong_unit_is_a_tool_failure() -> None:
    rows = valid_measurements()
    rows[0]["unit"] = "identity"
    with pytest.raises(dr.DomainResultError, match="invalid measurement"):
        dr.evaluate_measurements(rows, ASSERTIONS)


def test_missing_required_comparison_is_a_tool_failure() -> None:
    rows = valid_measurements()
    del rows[1]["comparison"]
    with pytest.raises(dr.DomainResultError, match="missing comparison"):
        dr.evaluate_measurements(rows, ASSERTIONS)


@pytest.mark.parametrize("operator,bound", [("gte", 0), ("lte", 1)])
def test_comparison_must_match_the_external_assertion(operator: str, bound: int) -> None:
    rows = valid_measurements()
    rows[1]["comparison"] = {"operator": operator, "value": bound}
    with pytest.raises(dr.DomainResultError, match="comparison differs"):
        dr.evaluate_measurements(rows, ASSERTIONS)


def test_empty_assertions_cannot_turn_informational_data_green() -> None:
    rows = [{"name": "scope_summary", "value": 99, "unit": "edge", "scope": "informational"}]
    with pytest.raises(dr.DomainResultError, match="no required assertions"):
        dr.evaluate_measurements(rows, [])
    with pytest.raises(dr.DomainResultError, match="no required assertions|at least one"):
        dr.load_assertion_config({"contract_version": "1", "gates": {"d-x": []}})


def test_human_text_edits_do_not_change_structured_verdict() -> None:
    result = {"format_version": "2", "magnitude": "human edit", "limit": "another edit",
              "measurements": valid_measurements(), "result": "pass"}
    assert dr.structured_result_hits(result, ASSERTIONS) == []
    result["result"] = "fail"
    assert "measurements say pass" in dr.structured_result_hits(result, ASSERTIONS)[0]


def test_builder_derives_text_and_verdict_from_sorted_measurements() -> None:
    inputs = [{"path": "graph.json", "sha256": "0" * 64}]
    result = dr.build_domain_result("d-dependency-evidence", reversed(valid_measurements()),
                                    ASSERTIONS, inputs)
    assert result["result"] == "pass"
    assert result["format_version"] == "2"
    assert [row["name"] for row in result["measurements"]] == sorted(
        row["name"] for row in valid_measurements())
    assert "supported_edges=99 edge" in result["magnitude"]
    assert "reversed_edges lte 0 edge" in result["limit"]
    assert result["inputs"] == inputs


def test_version_discriminator_never_falls_back_between_formats() -> None:
    assert dr.domain_result_mode({"contract_version": "1"}) == "legacy-textual"
    assert dr.domain_result_mode({"format_version": "2"}) == "structured-v2"
    with pytest.raises(dr.DomainResultError, match="supported version"):
        dr.domain_result_mode({"gate": "d-x"})


def assertion_rows() -> list[dict]:
    """Return the shipped assertion shape as JSON-compatible dictionaries."""
    return [{"name": row.name, "scope": row.scope, "unit": row.unit,
             "operator": row.operator, "value": row.value} for row in ASSERTIONS]


def test_assertion_config_loads_closed_typed_gate_tuples() -> None:
    payload = {"contract_version": "1", "gates": {"d-dependency-evidence": assertion_rows()}}
    loaded = dr.load_assertion_config(payload)
    assert loaded == {"d-dependency-evidence": ASSERTIONS}


@pytest.mark.parametrize("rows", [
    [assertion_rows()[0], assertion_rows()[0]],
    [dict(assertion_rows()[0], value="99")],
    [dict(assertion_rows()[0], operator="unknown")],
    [dict(assertion_rows()[0], value=float("nan"))],
])
def test_assertion_config_rejects_duplicate_or_invalid_assertions(rows: list[dict]) -> None:
    with pytest.raises(dr.DomainResultError):
        dr.load_assertion_config({"contract_version": "1", "gates": {"d-x": rows}})


@pytest.mark.parametrize("text", [
    '{"contract_version":"1","contract_version":"1","gates":{}}',
    '{"contract_version":"1","gates":NaN}',
])
def test_new_assertion_json_rejects_duplicate_keys_and_non_finite_constants(text: str) -> None:
    with pytest.raises(dr.DomainResultError):
        dr.strict_json_loads(text)


def test_one_of_schema_requires_exactly_one_matching_branch() -> None:
    schema = {"oneOf": [{"type": "number"}, {"type": "integer"}]}
    assert "exactly one" in validator.check_against_schema(1, schema, "$")[0]
    misses = validator.check_against_schema("x", schema, "$")
    assert any("oneOf[0]" in hit for hit in misses)
    assert any("oneOf[1]" in hit for hit in misses)


def test_shipped_schemas_accept_valid_examples_and_reject_missing_fields() -> None:
    result_schema = json.loads((CONTRACTS / "domain-result.schema.json").read_text())
    assertion_schema = json.loads((CONTRACTS / "domain-assertions.schema.json").read_text())
    example = dr.build_domain_result("d-dependency-evidence", valid_measurements(), ASSERTIONS, [])
    assert validator.check_against_schema(example, result_schema, "$") == []
    assert validator.check_against_schema({"format_version": "2"}, result_schema, "$")
    assertion_config = json.loads((CONTRACTS / "domain-assertions.json").read_text())
    assert validator.check_against_schema(assertion_config, assertion_schema, "$") == []
    assert validator.check_against_schema({"contract_version": "1"}, assertion_schema, "$")
    assert validator.unsupported_keywords(result_schema) == []
    assert validator.unsupported_keywords(assertion_schema) == []


@pytest.mark.parametrize("value", [float("nan"), float("inf"), True])
def test_schema_number_type_rejects_non_finite_and_boolean_values(value: object) -> None:
    assert validator.check_against_schema(value, {"type": "number"}, "$")
