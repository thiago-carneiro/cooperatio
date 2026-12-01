"""Run full producer/validator cycles until a repeated, write-free state."""

from __future__ import annotations

import copy
from dataclasses import dataclass
from typing import Callable

DEFAULT_MAX_ITERATIONS = 3
FINGERPRINT_KEYS = frozenset(("domain_results", "manifest", "report", "exit_code"))
DIMENSION_KEYS = frozenset(("existence", "freshness", "promotion", "measurement"))
TOOL_FAILURE_EXIT = 2


class FinalizationError(ValueError):
    """Raised when the iteration bound or reporting adapter is invalid."""


@dataclass(frozen=True)
class FinalizationResult:
    """Complete finalization history, including the adapter's separate states."""

    max_iterations: int
    cycles: list[dict[str, object]]
    converged: bool
    reason: str
    exit_code: int
    final_fingerprint: dict[str, str]
    dimensions: dict[str, dict[str, str]] | None = None


def validate_max_iterations(max_iterations: int) -> None:
    """Reject an unusable bound before any producer can mutate state."""
    if isinstance(max_iterations, bool) or not isinstance(max_iterations, int):
        raise FinalizationError("max_iterations must be a positive integer")
    if max_iterations < 1:
        raise FinalizationError("max_iterations must be a positive integer")


def validated_fingerprint(value: dict[str, str]) -> dict[str, str]:
    """Require all four components so exits and content cannot diverge unseen."""
    if not isinstance(value, dict) or set(value) != FINGERPRINT_KEYS:
        raise FinalizationError("fingerprint must contain exactly its four components")
    if not all(isinstance(component, str) for component in value.values()):
        raise FinalizationError("every fingerprint component must be a string")
    return dict(value)


def run_cycle(rebuild_domains: Callable[[], bool], refresh_manifest: Callable[[], bool],
              run_validator: Callable[[], int], fingerprint: Callable[[int], dict[str, str]],
              iteration: int) -> tuple[dict[str, object], dict[str, str]]:
    """Rebuild domains before the manifest, then fully revalidate and hash."""
    domain_wrote = rebuild_domains()
    manifest_wrote = refresh_manifest()
    validator_exit = run_validator()
    current = validated_fingerprint(fingerprint(validator_exit))
    cycle = {"iteration": iteration, "domain_wrote": domain_wrote,
             "manifest_wrote": manifest_wrote, "validator_exit": validator_exit,
             "fingerprint": current}
    return cycle, current


def build_result(max_iterations: int, cycles: list[dict[str, object]], converged: bool,
                 reason: str, exit_code: int) -> FinalizationResult:
    """Return the actual last cycle; never select an earlier best attempt."""
    return FinalizationResult(max_iterations, cycles, converged, reason, exit_code,
                              dict(cycles[-1]["fingerprint"]))


def run_finalization(rebuild_domains: Callable[[], bool], refresh_manifest: Callable[[], bool],
                     run_validator: Callable[[], int],
                     fingerprint: Callable[[int], dict[str, str]],
                     max_iterations: int = DEFAULT_MAX_ITERATIONS) -> FinalizationResult:
    """Repeat only writes or changed fingerprints, with deterministic failures."""
    validate_max_iterations(max_iterations)
    cycles: list[dict[str, object]] = []
    seen = set()
    previous: dict[str, str] | None = None
    for iteration in range(1, max_iterations + 1):
        cycle, current = run_cycle(rebuild_domains, refresh_manifest, run_validator,
                                   fingerprint, iteration)
        cycles.append(cycle)
        quiet = not cycle["domain_wrote"] and not cycle["manifest_wrote"]
        if current == previous and quiet:
            return build_result(max_iterations, cycles, True, "converged", cycle["validator_exit"])
        identity = tuple(sorted(current.items()))
        if current != previous and identity in seen:
            return build_result(max_iterations, cycles, False, "oscillation", TOOL_FAILURE_EXIT)
        seen.add(identity)
        previous = current
    return build_result(max_iterations, cycles, False, "iteration-limit", TOOL_FAILURE_EXIT)


def validated_dimensions(dimensions: dict[str, dict[str, str]] | None) -> dict:
    """Keep existence, freshness, promotion and measurement independent."""
    if not isinstance(dimensions, dict) or set(dimensions) != DIMENSION_KEYS:
        raise FinalizationError("dimensions must contain exactly the four audit dimensions")
    if not all(isinstance(states, dict) for states in dimensions.values()):
        raise FinalizationError("every dimensions entry must be an object")
    return copy.deepcopy(dimensions)


def finalization_record(result: FinalizationResult) -> dict:
    """Serialize every attempt and the final state without claiming acceptance."""
    dimensions = validated_dimensions(result.dimensions)
    return {"contract_version": "1", "max_iterations": result.max_iterations,
            "cycles": copy.deepcopy(result.cycles), "converged": result.converged,
            "reason": result.reason, "exit_code": result.exit_code,
            "final_fingerprint": dict(result.final_fingerprint), "dimensions": dimensions}
