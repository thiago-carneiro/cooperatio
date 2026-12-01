"""Behavior and closed-contract tests for bounded finalization."""

from __future__ import annotations

import copy
import dataclasses
import json
from pathlib import Path

import jsonschema
import pytest

import finalization as fz
import validator

SCHEMA_PATH = Path(__file__).parents[1] / "05-contracts" / "finalization.schema.json"


class FinalizationHarness:
    """Small deterministic producer/validator state machine."""

    def __init__(self, tokens: list[str], domain_writes: list[bool] | None = None,
                 manifest_writes: list[bool] | None = None,
                 exit_codes: list[int] | None = None) -> None:
        self.tokens = tokens
        self.domain_writes = domain_writes or [False] * len(tokens)
        self.manifest_writes = manifest_writes or [False] * len(tokens)
        self.exit_codes = exit_codes or [0] * len(tokens)
        self.events: list[str] = []
        self.freshness_history = ["stale"]
        self.freshness = "stale"

    def _position(self) -> int:
        return len(self.events) // 4

    def rebuild_domains(self) -> bool:
        position = self._position()
        self.events.append("domains")
        return self.domain_writes[position]

    def refresh_manifest(self) -> bool:
        position = self._position()
        self.events.append("manifest")
        self.freshness = "current"
        self.freshness_history.append("current")
        return self.manifest_writes[position]

    def run_validator(self) -> int:
        position = self._position()
        self.events.append("validator")
        return self.exit_codes[position]

    def fingerprint(self, exit_code: int) -> dict[str, str]:
        position = self._position()
        self.events.append("fingerprint")
        token = self.tokens[position]
        return {"domain_results": f"domains-{token}", "manifest": f"manifest-{token}",
                "report": f"report-{token}", "exit_code": str(exit_code)}


def run_machine(harness: FinalizationHarness, max_iterations: int = 3) -> fz.FinalizationResult:
    """Run the public interface against one deterministic harness."""
    return fz.run_finalization(harness.rebuild_domains, harness.refresh_manifest,
                               harness.run_validator, harness.fingerprint, max_iterations)


def audit_dimensions(freshness: str = "current", measurement: str = "pass") -> dict:
    """Return four intentionally disjoint dimensions of a proposed artifact."""
    return {"existence": {"artifact": "present"}, "freshness": {"artifact": freshness},
            "promotion": {"artifact": "proposed"}, "measurement": {"artifact": measurement}}


def complete_record(result: fz.FinalizationResult, dimensions: dict | None = None) -> dict:
    """Attach adapter-owned audit dimensions and build the public JSON record."""
    supplied = audit_dimensions() if dimensions is None else dimensions
    return fz.finalization_record(dataclasses.replace(result, dimensions=supplied))


def load_schema() -> dict:
    return json.loads(SCHEMA_PATH.read_text(encoding="utf-8"))


def validation_hits(record: dict) -> tuple[list, list]:
    """Validate through both Draft-07 and the existing supported subset."""
    schema = load_schema()
    draft_hits = list(jsonschema.Draft7Validator(schema).iter_errors(record))
    subset_hits = validator.check_against_schema(record, schema, "$finalization")
    assert validator.unsupported_keywords(schema) == []
    return draft_hits, subset_hits


def test_refresh_then_revalidation_converges_after_two_cycles() -> None:
    harness = FinalizationHarness(["A", "A"], [True, False], [True, False])
    result = run_machine(harness)
    assert result.converged is True
    assert result.reason == "converged"
    assert result.exit_code == 0
    assert len(result.cycles) == 2
    assert result.cycles[0]["domain_wrote"] is True
    assert result.cycles[0]["manifest_wrote"] is True
    assert result.cycles[1]["domain_wrote"] is False
    assert result.cycles[1]["manifest_wrote"] is False
    assert result.cycles[0]["fingerprint"] == result.cycles[1]["fingerprint"]
    assert harness.events == ["domains", "manifest", "validator", "fingerprint"] * 2
    assert harness.freshness_history == ["stale", "current", "current"]
    assert complete_record(result)["max_iterations"] == 3


@pytest.mark.parametrize("exit_code,measurement", [(1, "fail"), (4, "pending")])
def test_stable_exit_and_previous_audit_state_survive_identical_hashes(
        exit_code: int, measurement: str) -> None:
    harness = FinalizationHarness(["same", "same"], exit_codes=[exit_code, exit_code])
    dimensions = audit_dimensions(freshness="stale", measurement=measurement)
    previous_dimensions = copy.deepcopy(dimensions)
    result = run_machine(harness)
    record = complete_record(result, dimensions)
    assert result.converged is True
    assert result.exit_code == exit_code
    assert len(result.cycles) == 2
    assert record["dimensions"] == previous_dimensions
    assert dimensions == previous_dimensions
    assert record["dimensions"]["freshness"] == {"artifact": "stale"}
    assert record["dimensions"]["promotion"] == {"artifact": "proposed"}


def test_changing_inputs_stop_after_exactly_three_cycles_with_exit_two() -> None:
    harness = FinalizationHarness(["A", "B", "C"], [True] * 3, [True] * 3)
    result = run_machine(harness)
    assert result.converged is False
    assert result.reason == "iteration-limit"
    assert result.exit_code == 2
    assert len(result.cycles) == 3
    assert result.max_iterations == 3
    assert harness.events.count("validator") == 3
    assert result.final_fingerprint["domain_results"] == "domains-C"


def test_fingerprint_aba_is_oscillation_not_a_selected_best_cycle() -> None:
    harness = FinalizationHarness(["A", "B", "A"], [True] * 3, [False] * 3)
    result = run_machine(harness, max_iterations=5)
    assert result.converged is False
    assert result.reason == "oscillation"
    assert result.exit_code == 2
    assert len(result.cycles) == 3
    assert [cycle["fingerprint"]["manifest"] for cycle in result.cycles] == [
        "manifest-A", "manifest-B", "manifest-A"]
    assert result.final_fingerprint == result.cycles[-1]["fingerprint"]


def test_one_round_limit_is_honored_and_recorded() -> None:
    harness = FinalizationHarness(["only"])
    result = run_machine(harness, max_iterations=1)
    record = complete_record(result)
    assert result.exit_code == 2
    assert result.reason == "iteration-limit"
    assert len(result.cycles) == 1
    assert record["max_iterations"] == 1
    assert harness.events == ["domains", "manifest", "validator", "fingerprint"]


@pytest.mark.parametrize("limit", [0, -1, 1.5, "3", True, None])
def test_invalid_limit_fails_before_any_callback(limit: object) -> None:
    harness = FinalizationHarness(["unused"])
    with pytest.raises(fz.FinalizationError, match="max_iterations"):
        run_machine(harness, max_iterations=limit)
    assert harness.events == []


def test_schema_accepts_a_complete_closed_record() -> None:
    result = run_machine(FinalizationHarness(["A", "A"]))
    draft_hits, subset_hits = validation_hits(complete_record(result))
    assert draft_hits == []
    assert subset_hits == []


def test_schema_rejects_a_record_without_cycles() -> None:
    record = complete_record(run_machine(FinalizationHarness(["A", "A"])))
    del record["cycles"]
    draft_hits, subset_hits = validation_hits(record)
    assert draft_hits
    assert subset_hits


def test_schema_rejects_nonconvergence_mislabeled_as_converged() -> None:
    result = run_machine(FinalizationHarness(["A", "B", "A"]))
    record = complete_record(result)
    record["converged"] = True
    draft_hits, subset_hits = validation_hits(record)
    assert draft_hits
    assert subset_hits


def test_schema_rejects_an_unknown_record_field() -> None:
    record = complete_record(run_machine(FinalizationHarness(["A", "A"])))
    record["accepted"] = True
    draft_hits, subset_hits = validation_hits(record)
    assert draft_hits
    assert subset_hits


def test_record_requires_exactly_the_four_adapter_dimensions() -> None:
    result = run_machine(FinalizationHarness(["A", "A"]))
    with pytest.raises(fz.FinalizationError, match="dimensions"):
        fz.finalization_record(result)
    with pytest.raises(fz.FinalizationError, match="dimensions"):
        complete_record(result, {"existence": {}, "freshness": {}, "promotion": {}})
