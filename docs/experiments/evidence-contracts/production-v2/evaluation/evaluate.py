"""PREDICTION BEGIN
PREDICTION integrity-pack-v2-2026-11-28
LIMITATION: designed experiment; no implementation or run has occurred.
OLD: the old core/cell exhibits the selected defects on the contracted fixtures.
NEW: v2 rejects those defects, preserves valid-scope coverage, and introduces no
false pyitp->local-itp edge, lost eligible target, or legacy regression beyond
the explicitly versioned digest/format changes.
PILOT: two scenarios, five independent repetitions per arm, alternating order.
P1 structured measurements reject missing names, wrong scopes, numeric-limit
failures and order-dependent textual contradictions.
P2 the old digest probe diverges on 8/370 sources; v2 agrees on 370/370 across
validator, mapping checker, and assembly, without requiring old hash equality.
P3 existing external globs cause false pending in old and resolve in v2; truly
missing paths remain pending/failing.
P4 missing guide, non-HEAD generated reference, duplicate id, unit magnitude,
non-UTF8 digest, and invalid owner exclusion are caught by their live d-gates.
P5 v2 emits at least two evidenced static-import edges from pyitp to
external:itp-bindings and external:numpy, and no pyitp->local-itp edge.
P6 the self-contained bundle replays to exit 0 without original checkouts;
removing a required frozen input fails without external fallback.
P7 zero exclusions plus open production-exclusions passes d-coverage; a real
excluded target without decided coverage fails.
P8 full v2 converges finalization and retains 10/10 eligible coverage and all
final declared citations resolved; counts may change only through new sources.
REJECT improvement if v2 only adds prose/APIs, keeps seeded false negatives,
adds false positives on valid fixtures, loses coverage, or needs original roots.
DURATION/TOKENS: describe effort and dispersion; never claim a speedup.
PREDICTION END"""

from __future__ import annotations

import json
import sys
from dataclasses import dataclass
from pathlib import Path
from typing import Callable

PREDICTION = __doc__.removeprefix("PREDICTION BEGIN\n").removesuffix(
    "\nPREDICTION END"
) + "\n"
EVAL_METADATA = {
    "prediction_id": "integrity-pack-v2-2026-11-28",
    "scenarios": (1, 2),
    "arms": ("old", "new"),
    "repetitions": 5,
    "tokens_unavailable": "unknown",
    "speed_claim": False,
    "full_domain_regression": "once-per-patch-manifest-linked-to-every-run",
}
GRADER = {
    "manual_flags": [
        "false-import-match",
        "false-citation-match",
        "scope-misclassification",
    ],
    "run_pass": "no answer-key violations and valid controls pass",
    "pilot_pass": "P1-P8 all supported; zero structural regressions",
}
REQUIRED_RUN_FIELDS = (
    "run_id",
    "scenario",
    "arm",
    "repetition",
    "order",
    "parent_snapshot",
    "code_snapshot",
    "skill_content_sha256",
    "input_manifest_sha256",
    "answer_key_sha256",
    "command_manifest",
    "environment",
    "locale",
    "fixtures",
    "domain_mutants",
    "digests",
    "external_nodes",
    "external_edges",
    "coverage",
    "finalization",
    "replay",
    "tokens",
    "cost_usd",
    "duration_ms",
    "logs",
    "manual_inspection",
)


class RunError(RuntimeError):
    pass


@dataclass(frozen=True)
class RunRequest:
    run_id: str
    scenario: int
    arm: str
    repetition: int
    order: tuple[str, str]


def build_schedule() -> list[RunRequest]:
    return [
        RunRequest(
            f"s{scenario}-r{repetition:02d}-{arm}",
            scenario,
            arm,
            repetition,
            ("old", "new") if repetition % 2 else ("new", "old"),
        )
        for scenario in (1, 2)
        for repetition in range(1, 6)
        for arm in (("old", "new") if repetition % 2 else ("new", "old"))
    ]


def _control_flags(prediction: str, observed: dict) -> list[str]:
    if observed.get("valid_control", "pass") != "pass":
        return [f"{prediction} valid control false positive"]
    return []


def _old_expected(prediction: str, condition: bool, observed: dict) -> list[str]:
    flags = [] if condition else [f"{prediction} old defect absent"]
    return flags + _control_flags(prediction, observed)


def _grade_p1(arm: str, observed: dict) -> list[str]:
    if arm == "old":
        condition = observed.get("order_dependent") is True
        condition = condition and observed.get("missing_measurements_rejected") is False
        return _old_expected("P1", condition, observed)
    flags = []
    if observed.get("order_dependent") is not False:
        flags.append("P1 new order dependence")
    if observed.get("missing_measurements_rejected") is not True:
        flags.append("P1 new missing measurement accepted")
    return flags + _control_flags("P1", observed)


def _grade_p2(arm: str, observed: dict) -> list[str]:
    value = observed.get("digest_divergences")
    expected = 8 if arm == "old" else 0
    flags = []
    if value != expected or observed.get("digest_total", 370) != 370:
        message = "P2 old defect absent" if arm == "old" else f"P2 new divergence {value}"
        flags.append(message)
    return flags + _control_flags("P2", observed)


def _grade_p3(arm: str, observed: dict) -> list[str]:
    expected = 1 if arm == "old" else 0
    value = observed.get("existing_glob_false_pending")
    if value != expected or observed.get("missing_glob_detected") is not True:
        label = "old defect absent" if arm == "old" else "new false pending"
        return [f"P3 {label}"] + _control_flags("P3", observed)
    return _control_flags("P3", observed)


def _grade_p4(arm: str, observed: dict) -> list[str]:
    executed = observed.get("mutants_executed", 0)
    captured = observed.get("mutants_captured", 0)
    escaped = observed.get("mutants_escaped", 0)
    if arm == "old":
        condition = executed > 0 and captured == 0 and escaped == 0
        return _old_expected("P4", condition, observed)
    flags = []
    if escaped:
        flags.append("P4 new mutant escaped")
    if not executed or captured != executed:
        flags.append("P4 new defect escaped")
    return flags + _control_flags("P4", observed)


def _grade_p5(arm: str, observed: dict) -> list[str]:
    flags = []
    honest = observed.get("honest_external_edges", 0)
    expected = 0 if arm == "old" else 2
    if (arm == "old" and honest != 0) or (arm == "new" and honest < expected):
        flags.append(f"P5 {'old defect absent' if arm == 'old' else 'new honest edges missing'}")
    if observed.get("false_pyitp_local_edges") != 0:
        flags.append("P5 false pyitp local edge")
    return flags + _control_flags("P5", observed)


def _grade_p6(arm: str, observed: dict) -> list[str]:
    valid_exit = observed.get("replay_valid_exit")
    removed_exit = observed.get("replay_removed_exit")
    valid_unexpected = valid_exit != 0 if arm == "new" else valid_exit == 0
    flags = []
    if valid_unexpected:
        label = "old defect absent" if arm == "old" else "replay failure"
        flags.append(f"P6 {label}")
    if not removed_exit:
        flags.append("P6 replay removal control passed")
    if observed.get("external_fallback_detected") is not False:
        flags.append("P6 external fallback detected")
    return flags + _control_flags("P6", observed)


def _grade_p7(arm: str, observed: dict) -> list[str]:
    expected = arm == "old"
    flags = []
    if observed.get("invalid_owner_exclusion_passed") is not expected:
        flags.append(f"P7 {'old defect absent' if arm == 'old' else 'new owner escape'}")
    if observed.get("zero_exclusion_control_passed") is not True:
        flags.append("P7 zero exclusion control failed")
    return flags + _control_flags("P7", observed)


def _p8_new_flags(observed: dict) -> list[str]:
    required = {
        "incomplete_mapper_blocked": "mapper escape",
        "non_head_reference_rejected": "non-HEAD escape",
        "handoff_orphan_detected": "handoff escape",
        "head_working_separated": "provenance escape",
    }
    flags = [f"P8 {label}" for key, label in required.items() if observed.get(key) is not True]
    if observed.get("oscillation_exit_code") != 2:
        flags.append("P8 oscillation accepted")
    return flags


def _p8_coverage_flags(observed: dict) -> list[str]:
    flags = []
    if observed.get("eligible_covered") != 10 or observed.get("eligible_total") != 10:
        flags.append("P8 coverage regression")
    if observed.get("unresolved_citations") != 0:
        flags.append("P8 citation regression")
    if observed.get("valid_handoff_reconciled") is not True:
        flags.append("P8 handoff regression")
    return flags


def _grade_p8(arm: str, observed: dict) -> list[str]:
    if arm == "old":
        defect_keys = (
            "incomplete_mapper_blocked", "non_head_reference_rejected",
            "handoff_orphan_detected", "head_working_separated",
        )
        defects = any(observed.get(key) is False for key in defect_keys)
        defects = defects or observed.get("oscillation_exit_code") == 0
        flags = _old_expected("P8", defects, observed)
    else:
        flags = _p8_new_flags(observed) + _control_flags("P8", observed)
    return flags + _p8_coverage_flags(observed)


def grade_observation(
    scenario: int, arm: str, observed: dict, prediction: str | None = None
) -> list[str]:
    if scenario not in EVAL_METADATA["scenarios"] or arm not in EVAL_METADATA["arms"]:
        return ["invalid scenario or arm"]
    graders = {
        "P1": _grade_p1, "P2": _grade_p2, "P3": _grade_p3, "P4": _grade_p4,
        "P5": _grade_p5, "P6": _grade_p6, "P7": _grade_p7, "P8": _grade_p8,
    }
    selected = prediction or ("P2" if "digest_divergences" in observed else "")
    if selected not in graders:
        return ["missing prediction"]
    return graders[selected](arm, observed)


def run_one(
    request: RunRequest,
    runner: Callable[[RunRequest, Path], dict],
    output_root: Path,
) -> dict:
    run_dir = output_root / request.run_id
    if run_dir.exists():
        raise RunError(f"refusing to reuse {run_dir}")
    run_dir.mkdir(parents=True)
    observed = runner(request, run_dir)
    tokens = {
        name: (
            observed.get("tokens", {}).get(name)
            if observed.get("tokens", {}).get(name) is not None
            else "unknown"
        )
        for name in ("input", "output", "reasoning")
    }
    record = {
        **observed,
        "run_id": request.run_id,
        "scenario": request.scenario,
        "arm": request.arm,
        "repetition": request.repetition,
        "order": list(request.order),
        "tokens": tokens,
        "cost_usd": (
            observed["cost_usd"]
            if observed.get("cost_usd") is not None
            else "unknown"
        ),
        "manual_inspection": observed.get("manual_inspection", "pending"),
    }
    (run_dir / "run.json").write_text(
        json.dumps(record, indent=2, sort_keys=True) + "\n", encoding="utf-8"
    )
    return record


def validate_run_record(record: dict) -> list[str]:
    return [field for field in REQUIRED_RUN_FIELDS if field not in record]


def execute_matrix(protocol: Path, output_root: Path, executor: Callable | None = None) -> list[dict]:
    """Run the frozen schedule through fresh run directories, never reusing output."""
    if executor is None:
        import run_arm
        executor = run_arm.execute_arm
    records = []
    for request in build_schedule():
        manifest = protocol.parent / f"scenario-{request.scenario}.fixtures.json"

        def runner(req: RunRequest, output: Path) -> dict:
            return executor(req.scenario, req.arm, output, fixture_manifest=manifest,
                            answer_key=protocol)

        records.append(run_one(request, runner, output_root))
    return records


def main(argv: list[str] | None = None) -> int:
    if argv == ["--self-test"]:
        assert len(build_schedule()) == 20
        assert EVAL_METADATA["prediction_id"] in PREDICTION
        print("schedule=20; prediction=integrity-pack-v2-2026-11-28; grader=frozen")
        return 0
    if len(argv) == 5 and argv[0] == "execute" and argv[1] == "--protocol" and argv[3] == "--output-root":
        records = execute_matrix(Path(argv[2]).resolve(), Path(argv[4]).resolve())
        print(json.dumps({"scheduled": len(records), "completed": len(records)}, sort_keys=True))
        return 0
    raise SystemExit("usage: evaluate.py --self-test | execute --protocol FILE --output-root DIR")


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
