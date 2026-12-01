# Evidence Contracts Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use orquestra:specialist-pipeline (recommended) or orquestra:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Implement Option A “Integrity Pack” with mechanically structured evidence, canonical identity, safe external inputs, convergent finalization, a replayable mapping cell v2 and a measured old/new comparison.

**Architecture:** Evolve the generic Cooperatio material through small modules imported by the validator and copied by the existing scaffold. Generate the mapping cell only at `/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/production-cell-mapeamento-v2/`; its checkers write structured version-2 results and evidence artifacts only under `/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/`. Preserve the old-skill snapshot for the old experimental arm, then evaluate two scenarios before allowing full production, independent D/high review and owner acceptance.

**Tech Stack:** Python 3.9+ standard library, pytest, JSON/JSON Schema draft-07 subset interpreted by the existing validator, Git read-only commands (`show`, `rev-parse`, `diff`, `status`), SHA-256, and the Orquestra Python enforcer.

## Global Constraints

- Normative specification: `/tgdesenv/src/proj0/u4w7/src/cooperatio/docs/specs/2026-11-28-evidence-contracts-design.md`, especially §§3–13. No implementation or experimental result is claimed by this plan.
- Existing implementation under `/tgdesenv/src/proj0/u4w7/src/cooperatio/` is the new-core work area. The baseline starts at Cooperatio 0.7.2.
- The frozen old arm is `/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/old-skill/cooperatio/`; never edit it. Never edit `/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/baseline-v1/`, the v1 cell, or v1 map outputs.
- Create production v2 files only below `/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/production-cell-mapeamento-v2/` and v2 outputs, evaluation records and review evidence only below `/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/`.
- Use the already loaded interpreter `/u/u4w7/.venv/bin/python` (Python 3.12.1 in the inspected environment), with code compatible with the declared Python 3.9 floor. Use only the standard library at runtime. Retain `from __future__ import annotations` in every new/modified Python module and avoid match statements, `type` aliases and other post-3.9 syntax.
- Run pytest as `/u/u4w7/.venv/bin/python -B -m pytest -p no:cacheprovider`. Put pytest scratch below `/tgdesenv/src/proj0/u4w7/home2/tmp/` and preserve before/after logs below `/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/`.
- A red test counts only when it fails for the behavior named in its step. A missing new module is an acceptable red only for the task introducing that module; a typo, invalid fixture, or unrelated import error invalidates the cycle.
- A task closes with: focused before/after tests, the neighboring and legacy suites, enforcer on every changed Python file, a `git diff` limited to its files, and an independent reviewer record. There are no version-control write or remote steps. For core changes use `git -C /tgdesenv/src/proj0/u4w7/src/cooperatio diff`; current inspection has no nested repository at `src/itp`, so v2 path diffs use `git -C /tgdesenv/src/proj0/u4w7 diff`. Re-resolve the innermost repository if that layout changes before execution. Record `git status --short` and, for untracked new files, for untracked new files append `git diff --no-index /dev/null /tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/evaluate.py` output (repeat with each actual new file in the task) to the task diff log; exit 1 from `--no-index` is expected and an empty diff never counts as review evidence.
- For each changed Python file invoke `orquestra-enforcer_enforcer_check_file` with `file_path` set to that task's actual absolute file from the Files block. Expected: `status: "checked"` and `violations: []`. “not_verified” never counts as passing.
- Exit-code contract: 0 measured success; 1 high/blocking finding; 2 tool failure, non-convergence, oscillation, invalid schema or instrument failure; 4 unaccepted pending. Stable fail/pending states survive convergence.
- Legacy `contract_version: "1"` domain results remain accepted through `contradiction_hits`, are reported as `legacy-textual`, and receive none of the structured guarantees. Version-2 files use `format_version: "2"`; malformed v2 never falls back to textual magnitude. New v2 JSON readers reject duplicate object keys with `object_pairs_hook`; legacy readers keep their existing behavior and are not rewritten solely for stricter key handling.
- Canonical policy id: `cooperatio-sha256-utf8-sig-lf-or-raw-v1`. UTF-8 valid text loses one initial BOM and normalizes CRLF/CR to LF; non-UTF-8 bytes are hashed raw. Historical v1 hashes remain unchanged; exactly eight source snapshot digests are expected to change in v2. Legacy readers may encounter v1 `mode:"working-tree"`; all v2 evidence manifests use distinct `mode:"head"` and `mode:"working"` values without silent conversion of v1 data.
- The finalization default is exactly `3`, recorded as `finalization-max-iterations` and in every finalization record. A repeated non-convergent fingerprint or exhaustion is exit 2.
- Experiment: 20 new processes/runs (2 scenarios × 2 arms × 5 repetitions), order `old,new` on odd repetitions and `new,old` on even repetitions. Inputs are immutable and outputs are never reused or deleted. Invalid runs remain visible; replacements carry `replacement_of`.
- Missing token or cost telemetry is the JSON string `unknown`, never numeric zero. Report duration/token median, range and descriptive sample variance where computable; make no speed or speedup claim.
- Full production is blocked until the mechanical old/new pilot verdict demonstrates all target improvements with no structural regression. More prose, APIs, evidence rows or findings is not improvement.
- Do not claim runtime correctness, ABI/concurrency/performance behavior, dynamic consumer completeness, global blast radius or elimination of reviewer/model bias. Do not run a consumer census outside the declared roots or retroactively populate v1 review/acceptance state.
- Review: producers are family S/high; the independent reviewer is a different family D/high, with stable family/effort and `reviewer_relation` recorded. The reviewer reads raw artifacts and the frozen rubric, not producer rationale. Owner acceptance is a separate user decision.
- Rollback preserves logs and rejected v2 outputs. Apply a small inverse patch or restore only an affected new-core file from its identified pre-task snapshot, rerun legacy tests/enforcer, and record cause/files/state. Never erase the old arm, baseline, run history, v1 trees or rejected v2 evidence.

## File and Module Boundaries

| Area | Responsibility |
| --- | --- |
| `/tgdesenv/src/proj0/u4w7/src/cooperatio/02-reflexive-application/80-validator/content_identity.py` | Sole byte/file digest implementation and policy id. |
| `/tgdesenv/src/proj0/u4w7/src/cooperatio/02-reflexive-application/80-validator/domain_results.py` | Structured measurements, external assertions, derived text and dual-version helpers. |
| `/tgdesenv/src/proj0/u4w7/src/cooperatio/02-reflexive-application/80-validator/path_resolution.py` | Declared-root literal/glob expansion and containment. |
| `/tgdesenv/src/proj0/u4w7/src/cooperatio/02-reflexive-application/80-validator/finalization.py` | Generic convergent loop with cycle/fingerprint records. |
| `/tgdesenv/src/proj0/u4w7/src/cooperatio/02-reflexive-application/80-validator/domain_sensitivity.py` | Baseline-first live-mutant runner and structured report. |
| `/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/production-cell-mapeamento-v2/08-validator/` | Mapping-local package, handoff, graph, coverage, provenance, schema and review checkers. |
| `/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/production-cell-mapeamento-v2/09-engine/` | Integrator-owned projections, finalization adapter, audit freezing and replay. |
| `/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/` | Frozen protocol, baseline manifests, corpus probes, 20-run evidence, pilot verdict and factual comparison inputs. |

Every review record uses this field contract; the following is the required A0-T01 instance. Other tasks substitute their real id, logs, changed files and assigned independent reviewer id:

```json
{
  "task": "A0-T01",
  "before_log": "/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A0-T01-before.log",
  "after_log": "/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A0-T01-after.log",
  "diff_log": "/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A0-T01.diff",
  "enforcer": [{"file": "/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/evaluate.py", "status": "checked", "violations": 0}],
  "reviewer": "independent-reviewer-assigned-at-execution",
  "verdict": "approved",
  "findings": []
}
```

The only other accepted verdict is `changes-required`; missing enforcer results or an unassigned reviewer makes the record invalid.

`changes-required` blocks the next task. Fix findings in a new red/green cycle under the same task; do not rewrite its before log.

---

## Phase A0 — Baseline, frozen protocol and harness

**Entry:** the normative sources and real files listed above have been inspected; both v2 destination roots are absent or empty; no core patch has been applied.

**Exit:** baseline 118/118 verified; independent old-skill and new-core pre-change manifests recorded; prediction, metadata, grader, scenarios, answer key, schedule and environment identity frozen; selected old controls reproduce the defects; harness tests and reviews pass.

### Task A0-T01: Freeze prediction, grading and alternating schedule

**Files:**
- Create: `/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/evaluate.py`
- Create: `/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/test_evaluate.py`
- Create: `/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/answer-key.json`

**Interfaces:**
- Consumes: prediction text from specification §7 and old/v2 fixture observations.
- Produces: `PREDICTION: str`, `EVAL_METADATA: dict`, `GRADER: dict`, `build_schedule() -> list[RunRequest]`, and `grade_observation(scenario: int, arm: str, observed: dict) -> list[str]`.

- [ ] **Step 1: Write the failing header/grader tests**

```python
import re
from pathlib import Path
import pytest
import evaluate

SPEC = Path("/tgdesenv/src/proj0/u4w7/src/cooperatio/docs/specs/2026-11-28-evidence-contracts-design.md")

def test_prediction_is_verbatim_and_precedes_imports() -> None:
    blocks = re.findall(r"```text\n(PREDICTION integrity-pack-v2-2026-11-28\n.*?)```", SPEC.read_text(), re.S)
    assert evaluate.PREDICTION == blocks[0]
    assert evaluate.PREDICTION in evaluate.__doc__

def test_schedule_has_twenty_new_runs_and_alternates() -> None:
    runs = evaluate.build_schedule()
    assert len(runs) == 20
    assert len({run.run_id for run in runs}) == 20
    for run in runs:
        expected = ("old", "new") if run.repetition % 2 else ("new", "old")
        assert run.order == expected

def test_grading_keeps_old_defect_observation_distinct_from_new_capture() -> None:
    assert evaluate.grade_observation(1, "old", {"digest_divergences": 8}) == []
    assert "P2 old defect absent" in evaluate.grade_observation(1, "old", {"digest_divergences": 0})
    assert evaluate.grade_observation(1, "new", {"digest_divergences": 0}) == []

def test_cost_policy_is_descriptive_only() -> None:
    assert EVAL := evaluate.EVAL_METADATA
    assert EVAL["tokens_unavailable"] == "unknown"
    assert EVAL["speed_claim"] is False
    assert evaluate.GRADER["manual_flags"] == ["false-import-match", "false-citation-match", "scope-misclassification"]
```

- [ ] **Step 2: Verify the intended red**

Run and save the output:

```bash
/u/u4w7/.venv/bin/python -B -m pytest -p no:cacheprovider \
  /tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/test_evaluate.py -q \
  --basetemp=/tgdesenv/src/proj0/u4w7/home2/tmp/integrity-A0-T01-before \
  > /tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A0-T01-before.log 2>&1
```

Expected: collection/red because `evaluate.py` and its metadata/grader do not exist. Confirm the log names the missing new harness, not a syntax error in the test.

- [ ] **Step 3: Implement the frozen header and minimum grader**

Start `evaluate.py` with the following docstring before any import; the ellipsis is not permitted in the file—insert specification §7 verbatim between `PREDICTION BEGIN` and `PREDICTION END` by including the complete text lines shown there, including P1–P8 and `REJECT`, `DURATION/TOKENS`.

```python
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

import json
import sys
from dataclasses import dataclass
from typing import Callable

PREDICTION = __doc__.removeprefix("PREDICTION BEGIN\n").removesuffix("\nPREDICTION END") + "\n"
EVAL_METADATA = {
    "prediction_id": "integrity-pack-v2-2026-11-28",
    "scenarios": (1, 2), "arms": ("old", "new"), "repetitions": 5,
    "tokens_unavailable": "unknown", "speed_claim": False,
    "full_domain_regression": "once-per-patch-manifest-linked-to-every-run",
}
GRADER = {
    "manual_flags": ["false-import-match", "false-citation-match", "scope-misclassification"],
    "run_pass": "no answer-key violations and valid controls pass",
    "pilot_pass": "P1-P8 all supported; zero structural regressions",
}

@dataclass(frozen=True)
class RunRequest:
    run_id: str
    scenario: int
    arm: str
    repetition: int
    order: tuple[str, str]

def build_schedule() -> list[RunRequest]:
    return [RunRequest(f"s{s}-r{r:02d}-{arm}", s, arm, r,
                       ("old", "new") if r % 2 else ("new", "old"))
            for s in (1, 2) for r in range(1, 6) for arm in
            (("old", "new") if r % 2 else ("new", "old"))]

def grade_observation(scenario: int, arm: str, observed: dict) -> list[str]:
    if scenario == 1 and "digest_divergences" in observed:
        expected = 8 if arm == "old" else 0
        value = observed["digest_divergences"]
        return [] if value == expected else [f"P2 {arm} defect absent" if arm == "old"
                                             else f"P2 new divergence {value}"]
    return []

def main(argv: list[str] | None = None) -> int:
    if argv != ["--self-test"]:
        raise SystemExit("usage: evaluate.py --self-test")
    assert len(build_schedule()) == 20
    assert EVAL_METADATA["prediction_id"] in PREDICTION
    print("schedule=20; prediction=integrity-pack-v2-2026-11-28; grader=frozen")
    return 0

if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
```

Write `answer-key.json` with one record per P1–P8 for both arms, plus `valid_control: "must-pass"`. Old expected records are `defect-present`; new records are `defect-caught` and `valid-control-preserved`, never `old-must-fail-everything`. Add their hashes to A0-T02's baseline record.

- [ ] **Step 4: Run focused, self-consistency and enforcer checks**

Run the Step-2 command with `A0-T01-after.log`; expected: 4 passed. Also run:

```bash
/u/u4w7/.venv/bin/python -B /tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/evaluate.py --self-test
```

Expected: exit 0 and `schedule=20; prediction=integrity-pack-v2-2026-11-28; grader=frozen`. Implement `--self-test` to call `build_schedule`, validate the prediction id and emit exactly that line. Run enforcer on both new Python files; expected zero violations.

- [ ] **Step 5: Diff and independent review**

```bash
git -C /tgdesenv/src/proj0/u4w7 diff -- src/itp/docs/arquitetura/mapeamento/v2/evaluation/evaluate.py src/itp/docs/arquitetura/mapeamento/v2/evaluation/test_evaluate.py src/itp/docs/arquitetura/mapeamento/v2/evaluation/answer-key.json > /tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A0-T01.diff
```

The reviewer compares the prediction byte-for-byte with specification §7, confirms all P1–P8 answer-key entries and rejects any numeric token default or speed claim. Save the verdict as `A0-T01-review.json` using the global shape.

### Task A0-T02: Prove baseline preservation and record independent old-skill identity

**Files:**
- Create: `/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/capture_baseline.py`
- Create: `/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/test_capture_baseline.py`
- Create on execution: `/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/baseline/old-skill-manifest.json`
- Create on execution: `/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/baseline/preflight.json`
- Create on execution: `/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/baseline/new-core-prechange/` and `new-core-manifest.json`
- Read-only: `/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/baseline-v1/snapshot-sha256.txt`
- Read-only: `/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/old-skill/cooperatio/`

**Interfaces:**
- Consumes: 118 baseline manifest rows, frozen old-skill files, current checkout HEAD/dirty records.
- Produces: `parse_sha256_manifest(text: str) -> dict[str, str]`, `verify_baseline(root: Path, manifest: Path) -> dict`, `snapshot_tree(root: Path) -> dict`, and `main(argv: list[str] | None = None) -> int`.

- [ ] **Step 1: Write failing manifest and immutability tests**

```python
import hashlib
from pathlib import Path
import pytest
import capture_baseline as cb

def test_manifest_detects_missing_changed_and_extra_files(tmp_path: Path) -> None:
    (tmp_path / "cell").mkdir()
    path = tmp_path / "cell/a.md"
    path.write_text("a\n")
    sha = hashlib.sha256(b"a\n").hexdigest()
    manifest = tmp_path / "sha.txt"
    manifest.write_text(f"{sha}  cell/a.md\n")
    assert cb.verify_baseline(tmp_path, manifest)["verified"] == 1
    path.write_text("changed\n")
    with pytest.raises(cb.BaselineError, match="digest mismatch"):
        cb.verify_baseline(tmp_path, manifest)
    path.unlink()
    with pytest.raises(cb.BaselineError, match="missing"):
        cb.verify_baseline(tmp_path, manifest)

def test_snapshot_records_every_regular_file_without_symlinks(tmp_path: Path) -> None:
    (tmp_path / "p").write_bytes(b"\xff\r\n")
    (tmp_path / "link").symlink_to(tmp_path / "p")
    with pytest.raises(cb.BaselineError, match="symlink"):
        cb.snapshot_tree(tmp_path)
```

- [ ] **Step 2: Verify red**

Run the new test file, saving `A0-T02-before.log` with the same pytest options as A0-T01 and base temp `/tgdesenv/src/proj0/u4w7/home2/tmp/integrity-A0-T02-before`. Expected: red because `capture_baseline` does not exist. Do not accept a fixture-created symlink error as the collection failure.

- [ ] **Step 3: Implement strict baseline capture**

```python
import hashlib
from pathlib import Path

class BaselineError(RuntimeError):
    pass

def parse_sha256_manifest(text: str) -> dict[str, str]:
    records = {}
    for line in text.splitlines():
        sha, relative = line.split("  ", 1)
        if relative in records:
            raise BaselineError(f"duplicate manifest path: {relative}")
        records[relative] = sha
    return records

def snapshot_tree(root: Path) -> dict:
    files = []
    for path in sorted(root.rglob("*")):
        if path.is_symlink():
            raise BaselineError(f"symlink is not frozen regular content: {path}")
        if path.is_file():
            data = path.read_bytes()
            files.append({"path": path.relative_to(root).as_posix(),
                          "bytes": len(data), "sha256": hashlib.sha256(data).hexdigest()})
    return {"root": str(root.resolve()), "file_total": len(files), "files": files}

def verify_baseline(root: Path, manifest: Path) -> dict:
    expected = parse_sha256_manifest(manifest.read_text())
    actual_files = {p.relative_to(root).as_posix(): p for p in root.rglob("*") if p.is_file()}
    for relative, sha in expected.items():
        path = actual_files.get(relative)
        if path is None:
            raise BaselineError(f"missing: {relative}")
        observed = hashlib.sha256(path.read_bytes()).hexdigest()
        if observed != sha:
            raise BaselineError(f"digest mismatch: {relative}")
    extra = sorted(set(actual_files) - set(expected))
    if extra:
        raise BaselineError(f"unexpected baseline files: {extra}")
    return {"verified": len(expected), "cell": sum(p.startswith("cell/") for p in expected),
            "map": sum(p.startswith("map/") for p in expected)}
```

The CLI writes the new manifests only below `evaluation/baseline/`. Before any core patch it also byte-copies the current `validator.py`, `test_validator.py`, `scaffold.py`, `test_scaffold.py` and `domain-result.schema.json` into `baseline/new-core-prechange/`, records their paths/digests in `new-core-manifest.json` and uses that copy—not memory or repository rewriting—for any inverse restoration. New files introduced by later tasks are never treated as pre-change copies; rollback retains them as rejected evidence under the task log while removing their registrations through a reviewed inverse diff.

`preflight.json` records `baseline_file_total`, old-skill manifest hash, new-core manifest hash, current source HEADs/dirty deltas, Python version, `LC_ALL=C`, declared checkout identities and answer-key hash. It exits 2 without writing `preflight.json` if a required HEAD is unavailable, a declared revision differs, locale is not C, or a frozen digest diverges. It never normalizes checkout dirt.

- [ ] **Step 4: Execute frozen checks and legacy suites**

```bash
/u/u4w7/.venv/bin/python -B /tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/capture_baseline.py \
  --baseline-root /tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/baseline-v1 \
  --old-skill-root /tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/old-skill/cooperatio \
  --core-root /tgdesenv/src/proj0/u4w7/src/cooperatio \
  --output-root /tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/baseline
```

Expected exit 0 and `baseline=118; cell=78; map=40; old_skill_independent=true`. Also implement and run the read-only `--record-old-controls` option. It imports `/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/verify-r2/verify_round2.py` but calls only `run_magnitude_probes`, `run_declared_probes`, `run_coverage_probes` and `run_sensitivity_probes` (never `main` or `run_hash_probes`, which writes fixtures). The option writes `/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/baseline/old-controls.json`, asserting the two contradictory textual outcomes plus missed `reversed=7`, two invalid owner-exclusion passes, zero-open valid pass, false pending on ten external maps and zero `d-*` documentary perturbations. It compares these outcomes with `/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/verify-r2/results.json`; a different result stops the experiment as an environment/instrument mismatch rather than upgrading the old baseline.

Run focused tests plus old suites:

```bash
/u/u4w7/.venv/bin/python -B -m pytest -p no:cacheprovider \
  /tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/old-skill/cooperatio/02-reflexive-application/80-validator/test_validator.py \
  /tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/old-skill/cooperatio/skills/cooperatio-teamwork/scripts/test_scaffold.py -q \
  -k 'not test_the_validator_of_the_cell_004_runs_only_as_a_record' \
  --basetemp=/tgdesenv/src/proj0/u4w7/home2/tmp/integrity-A0-T02-old-suite
```

Expected: every selected old test passes without changed frozen files. The sole exclusion is recorded in `preflight.json` as `external-fixture-not-in-old-skill`: inspection shows the test needs `/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/old-skill/cooperatio/instances/004-adoption-guide/`, which the deliberately scoped old-skill snapshot does not contain. This is not silently counted as an old regression or a passing test; the full current-core suite, whose real `instances/` tree exists, remains mandatory on every core patch. Re-run the capture after the suite and require byte-identical manifests. Enforce both new Python files.

- [ ] **Step 5: Diff and review**

Produce `A0-T02.diff` for the three new source/test files and generated manifests. Reviewer verifies that old-skill file count is independent from 118, checks before/after baseline hashes, confirms environment and dirty deltas are not conflated, and approves only with zero old-suite regressions and zero enforcer violations.

### Task A0-T03: Implement independent run execution with complete run.json records

**Files:**
- Modify: `/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/evaluate.py`
- Modify: `/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/test_evaluate.py`

**Interfaces:**
- Consumes: `RunRequest`, immutable answer-key and immutable fixture manifest.
- Produces: `run_one(request: RunRequest, runner: Callable[[RunRequest, Path], dict], output_root: Path) -> dict`, `validate_run_record(record: dict) -> list[str]`, and refusal of an existing run directory.

- [ ] **Step 1: Add failing isolation and telemetry tests**

```python
def test_run_one_refuses_reuse_and_preserves_unknown_tokens(tmp_path: Path) -> None:
    request = evaluate.build_schedule()[0]
    def runner(req: evaluate.RunRequest, output: Path) -> dict:
        return {"fixtures": {}, "tokens": {"input": None, "output": 11, "reasoning": None},
                "duration_ms": 12, "exit_code": 0}
    record = evaluate.run_one(request, runner, tmp_path)
    assert record["tokens"] == {"input": "unknown", "output": 11, "reasoning": "unknown"}
    assert record["order"] == list(request.order)
    assert (tmp_path / request.run_id / "run.json").is_file()
    with pytest.raises(evaluate.RunError, match="refusing to reuse"):
        evaluate.run_one(request, runner, tmp_path)

def test_run_record_requires_provenance_and_hashes(tmp_path: Path) -> None:
    record = {"run_id": "x"}
    hits = evaluate.validate_run_record(record)
    for required in ("input_manifest_sha256", "answer_key_sha256", "command_manifest",
                     "locale", "code_snapshot", "manual_inspection"):
        assert required in hits
```

- [ ] **Step 2: Verify red**

Run the two tests and save `A0-T03-before.log`. Expected: `AttributeError`/`RunError` because `run_one` and validation are absent; no existing run directory is created.

- [ ] **Step 3: Implement subprocess-safe per-run capture**

Extend `evaluate.py` with:

```python
class RunError(RuntimeError):
    pass

REQUIRED_RUN_FIELDS = (
    "run_id", "scenario", "arm", "repetition", "order", "parent_snapshot",
    "code_snapshot", "skill_content_sha256", "input_manifest_sha256", "answer_key_sha256",
    "command_manifest", "environment", "locale", "fixtures", "domain_mutants",
    "digests", "external_nodes", "external_edges", "coverage", "finalization",
    "replay", "tokens", "cost_usd", "duration_ms", "logs", "manual_inspection",
)

def run_one(request: RunRequest, runner: Callable[[RunRequest, Path], dict], output_root: Path) -> dict:
    run_dir = output_root / request.run_id
    if run_dir.exists():
        raise RunError(f"refusing to reuse {run_dir}")
    run_dir.mkdir(parents=True)
    observed = runner(request, run_dir)
    tokens = {name: (observed.get("tokens", {}).get(name) if observed.get("tokens", {}).get(name) is not None
                     else "unknown") for name in ("input", "output", "reasoning")}
    record = {**observed, "run_id": request.run_id, "scenario": request.scenario,
              "arm": request.arm, "repetition": request.repetition,
              "order": list(request.order), "tokens": tokens,
              "cost_usd": (observed["cost_usd"] if observed.get("cost_usd") is not None else "unknown"),
              "manual_inspection": observed.get("manual_inspection", "pending")}
    (run_dir / "run.json").write_text(json.dumps(record, indent=2, sort_keys=True) + "\n")
    return record

def validate_run_record(record: dict) -> list[str]:
    return [field for field in REQUIRED_RUN_FIELDS if field not in record]
```

The A3 subprocess adapter must create one new process per request, set cwd to the new run directory and `LC_ALL=C`, hash inputs before/after, store commands/logs as relative paths with their digests, and honor replacement requests only through a new id carrying `replacement_of`. No previous `run.json` is deleted.

- [ ] **Step 4: Run focused plus A0 suite and enforcer**

Rerun `/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/test_evaluate.py` and `/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/test_capture_baseline.py`; expected all pass. Execute two fake runner calls through separate subprocesses in the integration test and assert distinct process ids in the records. Enforcer on `evaluate.py` and `test_evaluate.py`; expected zero violations.

- [ ] **Step 5: Diff and review**

Save `A0-T03.diff` and review record. Reviewer verifies 20 unique paths, process independence, non-reuse, locale/provenance fields, `unknown` telemetry, replacement traceability and preservation of every output.

---

## Phase A1 — Core integrity

**Entry:** A0 exit green; old controls and harness identities are frozen; current core pre-task snapshots are recorded in `evaluation/baseline/preflight.json`.

**Exit:** structured v2 and legacy dual path, canonical 370/370 policy convergence, safe external glob resolution, convergent finalization and generic domain-mutant runner all pass focused and legacy suites/enforcer.

### Task A1-T04: Introduce structured domain-result v2 without weakening legacy v1

**Files:**
- Create: `/tgdesenv/src/proj0/u4w7/src/cooperatio/02-reflexive-application/80-validator/domain_results.py`
- Create: `/tgdesenv/src/proj0/u4w7/src/cooperatio/02-reflexive-application/80-validator/test_domain_results.py`
- Create: `/tgdesenv/src/proj0/u4w7/src/cooperatio/02-reflexive-application/05-contracts/domain-assertions.schema.json`
- Create: `/tgdesenv/src/proj0/u4w7/src/cooperatio/02-reflexive-application/05-contracts/domain-assertions.json`
- Modify: `/tgdesenv/src/proj0/u4w7/src/cooperatio/02-reflexive-application/05-contracts/domain-result.schema.json`
- Modify: `/tgdesenv/src/proj0/u4w7/src/cooperatio/02-reflexive-application/80-validator/validator.py:193-214, 2761-2860, 3727-3773`
- Modify: `/tgdesenv/src/proj0/u4w7/src/cooperatio/02-reflexive-application/80-validator/test_validator.py:2733-2865`

**Interfaces:**
- Consumes: existing `check_against_schema`, `contradiction_hits`, layout `domain-results`, and per-gate assertions external to the result.
- Produces: `GateAssertion`, `domain_result_mode(result) -> str`, `evaluate_measurements(measurements, assertions) -> str`, `load_assertion_config(payload: dict) -> dict[str, tuple[GateAssertion, ...]]`, `build_domain_result(gate, measurements, assertions, inputs) -> dict`, and `structured_result_hits(result, assertions) -> list[str]`.

- [ ] **Step 1: Write contract tests for scope/failure precedence and legacy**

Use `GateAssertion("supported_edges", "declared-static-dependencies", "edge", "eq", 99)` and analogous unsupported/reversed assertions with `lte:0`. Cover at least this executable matrix (add one test per row, not a prose-only reference):

| Case | Expected |
| --- | --- |
| Informational `scope_summary=99` precedes all three valid assertions | `pass`; informational number never substitutes unsupported/reversed. |
| `unsupported=0`, `reversed=7`, informational last | `fail`; reversing list changes nothing. |
| Required name at another scope | `DomainResultError` naming missing `(name, scope)`. |
| Only one of three required measures | `DomainResultError` naming both absences; no magnitude fallback. |
| `value=0, lte=0`; then `value=1` | `pass`; then `fail`. |
| `value` or comparison bound is bool, NaN, inf, string or null | `DomainResultError` of schema/number. |
| Duplicate `(name, scope)`, wrong unit, missing comparison, wrong comparison | `DomainResultError`; no first/last-wins. |
| Empty external assertion list, including a result with only informational measurements | `DomainResultError`; informational data can never make a gate green. |
| Human `magnitude`/`limit` edited in an otherwise consistent v2 | verdict unchanged. |
| Builder derives text from measurements | `result`, magnitude and limit reflect data; no caller-supplied verdict. |
| Legacy contract v1 | accepted by `domain_result_mode == "legacy-textual"` and original textual contradiction rules. |
| V2 missing measurements or malformed schema | `InputError`/exit 2; never interpreted as legacy. |

The core test helper is:

```python
def measurement(name: str, value: object, *, scope: str = "declared-static-dependencies",
                operator: str | None = "lte", bound: object = 0) -> dict:
    row = {"name": name, "value": value, "unit": "edge", "scope": scope}
    if operator is not None:
        row["comparison"] = {"operator": operator, "value": bound}
    return row

def test_scope_and_order_do_not_change_verdict() -> None:
    rows = [measurement("unsupported_edges", 0), measurement("reversed_edges", 7),
            {"name": "scope_summary", "value": 99, "unit": "edge", "scope": "informational"}]
    assert dr.evaluate_measurements(rows, ASSERTIONS) == "fail"
    assert dr.evaluate_measurements(list(reversed(rows)), ASSERTIONS) == "fail"
```

Also add a validator integration fixture using `format_version: "2"` and `domain-assertions`; assert `legacy-textual` appears for a v1 report and malformed v2 exits 2. Add two result files for the same gate and require `InputError` naming the duplicate gate instead of silently accepting the last file. Change the external assertion/bound after result emission and require failure: its file is a required measured input whose changed digest makes the result stale, even if the embedded measurement has not changed.

- [ ] **Step 2: Verify red for the intended missing behavior**

Run `test_domain_results.py::test_scope_and_order_do_not_change_verdict` and the legacy integration tests; save `A1-T04-before.log`. Expected: the new module is missing; legacy integration fails because `format_version` and `domain-assertions` are unknown. Do not proceed if the failure is merely the temporary test fixture lacking a required old document.

- [ ] **Step 3: Implement external assertions and dual-version loading**

Implement in `domain_results.py` (imports shown so the public signatures are complete on Python 3.9+):

```python
import math
import operator
from dataclasses import dataclass
from typing import Sequence

@dataclass(frozen=True)
class GateAssertion:
    name: str
    scope: str
    unit: str
    operator: str
    value: int | float

class DomainResultError(ValueError):
    pass

OPERATORS = {"eq": operator.eq, "ne": operator.ne, "lt": operator.lt,
             "lte": operator.le, "gt": operator.gt, "gte": operator.ge}

def finite_number(value: object) -> bool:
    return isinstance(value, (int, float)) and not isinstance(value, bool) and math.isfinite(value)

def evaluate_measurements(measurements: list[dict], assertions: Sequence[GateAssertion]) -> str:
    if not assertions:
        raise DomainResultError("structured gate declares no required assertions")
    by_key = {}
    for row in measurements:
        key = (row["name"], row["scope"])
        if key in by_key:
            raise DomainResultError(f"duplicate measurement {key}")
        by_key[key] = row
    outcomes = []
    for expected in assertions:
        key = (expected.name, expected.scope)
        if key not in by_key:
            raise DomainResultError(f"missing required measurement {key}")
        row = by_key[key]
        comparison = row.get("comparison")
        if row["unit"] != expected.unit or not finite_number(row["value"]):
            raise DomainResultError(f"invalid measurement {key}")
        if comparison is None:
            raise DomainResultError(f"missing comparison for required measurement {key}")
        if (comparison["operator"] != expected.operator
                or not finite_number(comparison["value"])
                or comparison["value"] != expected.value):
            raise DomainResultError(f"comparison differs from gate assertion {key}")
        outcomes.append(OPERATORS[expected.operator](row["value"], comparison["value"]))
    return "pass" if all(outcomes) else "fail"

def structured_result_hits(result: dict, assertions: Sequence[GateAssertion]) -> list[str]:
    measured = evaluate_measurements(result["measurements"], assertions)
    return [] if measured == result["result"] else [
        f"structured result says {result['result']} but measurements say {measured}"]

def domain_result_mode(result: dict) -> str:
    if result.get("format_version") == "2":
        return "structured-v2"
    if result.get("contract_version") == "1":
        return "legacy-textual"
    raise DomainResultError("domain result has no supported version discriminator")
```

`build_domain_result` calls the same evaluator, sorts rendered measurements by `(name, scope)`, derives `magnitude`/`limit` from the structured objects and emits `format_version`, `gate`, `measurements`, `result`, `inputs` plus derived text. It never reads numbers back from that text.

Make the shipped schema a `oneOf` with two closed objects: the existing v1 object and the v2 object whose required keys are `format_version`, `gate`, `magnitude`, `limit`, `measurements`, `result`, `inputs`. Add `oneOf` to `SUPPORTED_KEYWORDS`; `check_against_schema` accepts only exactly one branch and returns branch/path errors otherwise. JSON parsing rejects non-finite constants. `domain-assertions.json` is externally owned by the cell, with `contract_version: "1"` and `gates` mapping gate ids to arrays of `{name, scope, unit, operator, value}`. `load_assertion_config` rejects an empty gate list, duplicate `(name,scope)` assertions and non-finite limits; parse new JSON through an `object_pairs_hook` that raises on a duplicate object key rather than silently keeping the last. Add `domain-assertions` to `LAYOUT_TOP_KEYS`.

In `DomainGates.check_domain_results`, reject a second result for a gate already in `seen` with `InputError(f"duplicate domain result for gate '{gate}'")`. In `DomainGates.domain_result_hits`, v2 resolves its gate's external assertions through the layout and calls `structured_result_hits`; v1 calls the untouched legacy `contradiction_hits`. Add the resolved `domain-assertions` path to the v2 result's required measured files and require its canonical digest in `inputs`, alongside every gate artifact; changed assertions are therefore stale by the existing freshness check. Convert `DomainResultError` to the validator's existing `InputError` at the loading boundary (exit 2), not to a domain note/fallback. Schema failure, absent config, missing measurement, stale input or freshness failure precedes pass. Store per-result modes and render a `Domain result compatibility` report section containing `legacy-textual` or `structured-v2`; do not alter v1 textual comparison semantics.

- [ ] **Step 4: Run full domain and legacy suites plus enforcer**

Run all seven specification §3.2.2 tests, new schema valid/ambiguous/missing-field examples, `test_validator.py`, `test_scaffold.py`, and `test_domain_results.py`; expected all pass. Specifically execute the old textual contradiction parametrization unchanged. Enforce `domain_results.py`, `validator.py`, `test_domain_results.py`, `test_validator.py`; expected zero violations.

- [ ] **Step 5: Diff and review**

Save `A1-T04.diff`. Reviewer traces each §3.2.1–3.2.3 requirement to code/tests, checks scope-first/failure-first, confirms no textual regex participates in v2, verifies external assertions and legacy labels, and rejects fallback or duplicate silent-wins.

### Task A1-T05: Unify canonical content identity for text and non-UTF-8 bytes

**Files:**
- Create: `/tgdesenv/src/proj0/u4w7/src/cooperatio/02-reflexive-application/80-validator/content_identity.py`
- Create: `/tgdesenv/src/proj0/u4w7/src/cooperatio/02-reflexive-application/80-validator/test_content_identity.py`
- Modify: `/tgdesenv/src/proj0/u4w7/src/cooperatio/02-reflexive-application/80-validator/validator.py:2792-2801`

**Interfaces:**
- Produces: `CONTENT_IDENTITY_POLICY: str`, `content_digest_bytes(data: bytes) -> str`, `content_digest(path: Path) -> str`; validator re-exports `content_digest` for legacy consumers.

- [ ] **Step 1: Write failing byte-level fixtures**

```python
@pytest.mark.parametrize("data", [
    b"alpha\n", b"\xef\xbb\xbfalpha\r\n", b"\xef\xbb\xbfalpha\r",
    b"alpha\r\nbeta\rgamma\n", "café\n".encode(),
])
def test_utf8_variants_have_lf_bom_normalized_identity(data: bytes) -> None:
    decoded = data.decode("utf-8-sig").replace("\r\n", "\n").replace("\r", "\n")
    assert ci.content_digest_bytes(data) == hashlib.sha256(decoded.encode()).hexdigest()

def test_non_utf8_uses_raw_bytes_not_latin1_roundtrip() -> None:
    data = b"caf\xe9\r\n\xff\r"
    assert ci.content_digest_bytes(data) == hashlib.sha256(data).hexdigest()
    assert ci.content_digest_bytes(data) != hashlib.sha256(data.decode("latin-1").encode()).hexdigest()
```

Add a `Path` file test for the wrapper and a policy-id exact assertion `cooperatio-sha256-utf8-sig-lf-or-raw-v1`.

- [ ] **Step 2: Verify red**

Run the new test and save `A1-T05-before.log`. Expected: missing `content_identity`.

- [ ] **Step 3: Implement the sole policy and a compatibility wrapper**

```python
import hashlib
from pathlib import Path

CONTENT_IDENTITY_POLICY = "cooperatio-sha256-utf8-sig-lf-or-raw-v1"

def content_digest_bytes(data: bytes) -> str:
    try:
        text = data.decode("utf-8-sig")
    except UnicodeDecodeError:
        return hashlib.sha256(data).hexdigest()
    normalized = text.replace("\r\n", "\n").replace("\r", "\n")
    return hashlib.sha256(normalized.encode("utf-8")).hexdigest()

def content_digest(path: Path) -> str:
    return content_digest_bytes(path.read_bytes())
```

In `validator.py`, import the policy and functions from `content_identity`; retain a wrapper that converts `OSError` to the existing `InputError` so current callers and tests retain their error contract. Do not add another digest implementation elsewhere.

- [ ] **Step 4: Run focused, CRLF and legacy suites plus enforcer**

Expected: new fixtures and old `test_a_crlf_checkout_keeps_every_pin`, `test_a_stale_domain_result_is_blocking`, validator/scaffold suites pass. Enforce the three changed Python files.

- [ ] **Step 5: Diff and review**

Save `A1-T05.diff`. Reviewer independently computes all fixture values, verifies raw non-UTF-8 (including CR/BOM-like bytes) and confirms there is one policy implementation, not copied near-equivalents.

### Task A1-T06: Prove old 8/370 divergence and new 370/370 canonical convergence

**Files:**
- Create: `/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/digest_corpus_probe.py`
- Create: `/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/test_digest_corpus_probe.py`
- Create on execution: `/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/baseline/digest-corpus-a1.json`
- Read-only: `/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/baseline-v1/map/evidencias/source-snapshots.json`
- Read-only: `/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/verify-r2/corpus-hashes.json`

**Interfaces:**
- Consumes: 370 recorded source identities; HEAD via `git show f"{revision}:{relative_path}"` and working bytes only when recorded as working.
- Produces: `corpus_summary(records: list[dict], old_digest: Callable[[bytes], str], new_digest: Callable[[bytes], str]) -> dict` and real-checkout CLI. A1 validates the policy and its validator adapter; A2-T11 separately proves all three real consumers.

- [ ] **Step 1: Write failing corpus identity tests**

Fixture records must include the exact eight divergences listed in `corpus-hashes.json`: LibEngine `Fontes/mod_Paralelismo_c.f90`; ent_itp `Comum/Makefile`, `Comum/tgmake_usr_fs_set_ambiente.sh`, `Comum/tgmake_usr_gera.sh`, `Websintesi/Fontes/Makefile`; itp-external `libuitp_indexer/uitp_indexer.c`; sai_itp `Comum/Makefile` and `Comum/tgmake_usr_gera.sh`.

```python
def test_real_corpus_has_8_old_divergences_and_370_canonical_agreements() -> None:
    summary = json.loads((BASELINE / "digest-corpus-a1.json").read_text())
    assert summary["recorded_total"] == summary["read_total"] == 370
    assert summary["non_utf8_total"] == 8
    assert summary["old_policy_divergences"] == 8
    assert summary["canonical_validator_divergences"] == 0
    assert set(summary["unexpected_changed_snapshot_identities"]) == set()
    assert summary["read_errors"] == []
```

`unexpected_changed_snapshot_identities` compares new policy against the eight allowed historical changes and fails on any ninth changed identity.

- [ ] **Step 2: Verify red**

Run the real probe before its implementation, saving `A1-T06-before.log`. Expected: probe/result missing. Then run the old-policy calculation implemented read-only in a test helper and record the confirmed `old_policy_divergences=8`; this establishes the before behavior rather than treating a missing file as the old defect.

- [ ] **Step 3: Implement byte-preserving corpus probe**

Port `checkout_root` and `read_snapshot` semantics from `/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/verify-r2/corpus_hash_probe.py:29-46`, changing only roots to explicit CLI arguments. Use `subprocess.run(["git", "-c", f"safe.directory={root}", "-C", str(root), "show", f"{source['revision']}:{source['path']}"], check=False, capture_output=True)` and never a working-tree fallback for `mode: "head"`. Old digest is the frozen mapping policy imported from `/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/old-skill/cooperatio/`; new digest is `content_identity.content_digest_bytes`; validator adapter is the updated `validator.content_digest` applied to a temporary byte fixture or a `content_digest_bytes` re-export wrapper.

Write identities `(checkout, revision, mode, path)`, `sha256`, `non_utf8_total`, divergences and errors. Do not copy sources in A1 and do not rewrite baseline hashes.

- [ ] **Step 4: Execute real corpus and checks**

Run the probe to `/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/baseline/digest-corpus-a1.json`; expected 370 read, 8 non-UTF-8, 8 old divergences, 0 canonical validator divergences and exactly the allowed 8 changed snapshot hashes. Run focused/new core tests and enforcer on both probe files.

- [ ] **Step 5: Diff and review**

Save `A1-T06.diff`. Reviewer compares the eight identities to `corpus-hashes.json`, confirms HEAD objects were used and that no false stale claim is made, distinguishes this A1 policy proof from A2-T11's three-consumer proof, and rejects any rewritten historical hash.

### Task A1-T07: Resolve declared external literals/globs without false pending or escape

**Files:**
- Create: `/tgdesenv/src/proj0/u4w7/src/cooperatio/02-reflexive-application/80-validator/path_resolution.py`
- Create: `/tgdesenv/src/proj0/u4w7/src/cooperatio/02-reflexive-application/80-validator/test_path_resolution.py`
- Modify: `/tgdesenv/src/proj0/u4w7/src/cooperatio/02-reflexive-application/80-validator/validator.py:279-280, 2309-2330, 3465-3519, 3727-3773, 3795-3922`

**Interfaces:**
- Consumes: artifact-declared paths only and layout `external-roots` mapping logical ids to relative/absolute declared roots.
- Produces: `PathResolutionError`, `declared_external_roots(folder, layout) -> dict[str, Path] | None`, and `resolve_patterns(folder, patterns, external_roots=None, version_label=None) -> list[str]`. `None` preserves legacy parent-literal behavior; a supplied mapping enables the secure mode.

- [ ] **Step 1: Add false-pending and containment tests**

Create a cell beside `mapeamento/v2` with 10 `.map.json` and 10 `.md` files. Assert both external globs return ten stable POSIX ids; a literal existing file resolves; an absent literal and absent glob return `[]` for pending handling. Parameterize: absolute undeclared path, parent escape, undeclared root, symlink escaping a root, `**` recursive pattern, absolute contracted literal, and directory matches. Expected: contracted absolute literal resolves; directory/non-file results vanish; recursive or escaping patterns raise `PathResolutionError`; all matches are files, deduplicated and sorted.

Also test `{version}` substitution, zero accepted pending for existing proposed artifacts, and `external_roots=None` preserving the old parent-literal test.

- [ ] **Step 2: Verify red**

Run new tests and save `A1-T07-before.log`. Expected: new module missing and old `resolve_patterns` rejects the `external_roots` keyword as unsupported. Independently run the original two-pattern probe from `/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/verificacao-round2.md:199-230`, expecting `[]` despite 20 existing files, and preserve that as the old-arm evidence.

- [ ] **Step 3: Implement one declared-root resolver**

Implement the secure mode with lexical normalization before I/O and `Path.resolve` containment after each match:

```python
def authorized_root(candidate: Path, folder: Path, roots: Mapping[str, Path]) -> Path:
    for root in sorted(roots.values(), key=lambda p: len(p.parts), reverse=True):
        try:
            candidate.relative_to(root)
            return root
        except ValueError:
            continue
    raise PathResolutionError(f"path is outside declared roots: {candidate}")

def resolve_files(candidate: Path, *, magic: bool) -> list[Path]:
    rows = glob.glob(str(candidate), recursive=False) if magic else [str(candidate)]
    return [Path(row) for row in rows if Path(row).is_file()]
```

Before expansion, substitute `{version}` (requiring a nonempty label), reject `**`, select a declared root, and require the authorized root to contain the candidate. After expansion, reject escaping symlink targets, deduplicate by resolved identity, and return `os.path.relpath(match, folder)` as POSIX sorted strings. Only artifact/canon/domain/layout paths already supplied to this function are expanded; no project discovery is added.

`CheckerCore` computes `self.external_roots = declared_external_roots(folder, layout)` once, prefers a local `self.resolve(patterns)` wrapper and passes roots through `gate_map_pairs` and the seven existing call sites. Existing layouts without `external-roots` use legacy mode; scaffolded v2 declares the mapping explicitly. Add `external-roots` to `LAYOUT_TOP_KEYS`.

- [ ] **Step 4: Run path, p-declared, domain-result and legacy tests**

Expected: both 10-file globs resolve, missing literal stays pending, proposed existing is not called missing, escapes tool-fail, and every old validator/scaffold test passes. Enforce the changed Python files.

- [ ] **Step 5: Diff and review**

Save `A1-T07.diff`. Reviewer checks that no broad parent root is introduced, existence is not promoted to acceptance, pending semantics are unchanged for truly absent inputs and every external match is contained.

### Task A1-T08: Make finalization convergent, bounded and state-preserving

**Files:**
- Create: `/tgdesenv/src/proj0/u4w7/src/cooperatio/02-reflexive-application/80-validator/finalization.py`
- Create: `/tgdesenv/src/proj0/u4w7/src/cooperatio/02-reflexive-application/80-validator/test_finalization.py`
- Create: `/tgdesenv/src/proj0/u4w7/src/cooperatio/02-reflexive-application/05-contracts/finalization.schema.json`

**Interfaces:**
- Produces: `FinalizationResult`, `run_finalization(rebuild_domains, refresh_manifest, run_validator, fingerprint, max_iterations=3) -> FinalizationResult`, and `finalization_record(result) -> dict` including effective limit, every write flag/fingerprint, convergence state and validator exit.

- [ ] **Step 1: Write behavior tests for convergence, exits, limit and oscillation**

Use small state-machine fixtures:

1. cycle 1 emits a domain result, cycle 1 refreshes manifest, cycle 2 writes nothing and has identical fingerprint → converged exit 0 after 2 cycles;
2. stable valid manifest with validator exit 4 → converged exit 4, never converted to 0;
3. stable high finding → converged exit 1;
4. generator changes each cycle → exit 2 after exactly 3 attempts, with `reason="iteration-limit"`;
5. fingerprints A→B→A → exit 2 with `reason="oscillation"` and both cycle records;
6. max 1 is honored and recorded; zero/negative/non-integer limits raise `FinalizationError` before callbacks.

Each fake `fingerprint(exit_code)` includes domain-result, manifest and report hashes and exit code, matching the actual adapter contract.

- [ ] **Step 2: Verify red**

Run the six behaviors and save `A1-T08-before.log`. Expected missing `finalization`.

- [ ] **Step 3: Implement the generic explicit loop**

Use callbacks `Callable[[], bool]` for domain and manifest writes, `Callable[[], int]` for full validation and `Callable[[int], dict[str, str]]` for the four-component fingerprint. After every full cycle append a cycle record. Converge only when the fingerprint equals the previous one **and both generators wrote nothing**. If a different fingerprint is already in `seen`, return oscillation exit 2; otherwise store it. If the effective maximum is reached without convergence return exit 2. Do not select a “best” cycle.

`finalization_record` adds `contract_version: "1"`, `max_iterations`, `cycles`, `converged`, `reason`, `exit_code`, and `final_fingerprint`; it also requires `dimensions` supplied by the adapter with exactly `existence`, `freshness`, `promotion`, `measurement` keys so proposed/current/pending are never merged into acceptance.

- [ ] **Step 4: Run all new and legacy tests plus enforcer**

Expected six behaviors pass and no documentation-gate behavior changes. Validate a complete record against `finalization.schema.json`, reject a record missing `cycles`, reject an oscillation/limit record represented as converged, and reject an unknown field. Enforce both new Python files.

- [ ] **Step 5: Diff and review**

Save `A1-T08.diff`. Reviewer follows every fingerprint transition, verifies full validator rerun precedes convergence, exit preservation and high tool failure at limit/repetition, and checks the four reporting dimensions stay separate.

### Task A1-T09: Build baseline-first domain sensitivity runner and closed report

**Files:**
- Create: `/tgdesenv/src/proj0/u4w7/src/cooperatio/02-reflexive-application/80-validator/domain_sensitivity.py`
- Create: `/tgdesenv/src/proj0/u4w7/src/cooperatio/02-reflexive-application/80-validator/test_domain_sensitivity.py`
- Create: `/tgdesenv/src/proj0/u4w7/src/cooperatio/02-reflexive-application/05-contracts/domain-sensitivity.schema.json`

**Interfaces:**
- Consumes: immutable per-mutant fixture directory, declared d-gates, command arrays with `{work}` substitution, expected result/exit.
- Produces: `run_domain_sensitivity(manifest: dict, work_root: Path, runner=subprocess.run) -> dict` with baseline-before-mutation, observed evidence and gate coverage; CLI returns 0 all caught, 1 escaped/uncovered, 2 instrument failure.

- [ ] **Step 1: Write failing runner tests**

Create a tiny checker that exits 0 when file `bad` is absent and 1 when present. Cover:

```python
def test_one_mutant_is_caught_only_after_a_valid_baseline(tmp_path: Path) -> None:
    report = ds.run_domain_sensitivity(manifest_with_one("d-example"), tmp_path / "work")
    assert report["summary"]["baseline_failed"] == 0
    assert report["mutants"][0]["observed"]["result"] == "caught"
    assert report["mutants"][0]["baseline"]["exit_code"] == 0
    assert report["mutants"][0]["source_sha256"] != report["mutants"][0]["mutated_sha256"]

def test_escaped_uncovered_and_instrument_failure_are_distinct(tmp_path: Path) -> None:
    assert ds.run_domain_sensitivity(escaped_manifest, tmp_path / "a")["summary"]["escaped"] == 1
    assert ds.run_domain_sensitivity(uncovered_manifest, tmp_path / "b")["summary"]["uncovered_gates"] == ["d-other"]
    broken = ds.run_domain_sensitivity(bad_baseline_manifest, tmp_path / "c")
    assert broken["summary"]["instrument_failure"] == 1
```

Assert report records id, gate, source fixture/hash, alteration, checker argv, expected/observed exit and result, evidence paths/hashes and baseline record; unknown fields fail its schema. Add an invalid-duplicate-id case.

- [ ] **Step 2: Verify red**

Run tests and save `A1-T09-before.log`; expected missing runner.

- [ ] **Step 3: Implement immutable copy, baseline gate and evidence capture**

For each entry, copy its declared fixture into the unique path formed by `work_root / mutant["id"]` (refuse reuse), substitute `{work}` only in individual argv elements, run the baseline command first and require its declared valid result. Only then execute the mutation argv and full checker command. Hash every output and command log with `content_identity`; result classification is exactly `caught`, `escaped`, or `instrument-failure`. Missing required gate, escaped mutant, baseline failure, missing checker output or mutation failure can never produce a sensitivity pass. Duplicate mutant ids and duplicate paths fail before execution.

The report carries `contract_version: "1"`, manifest hash, all mutant records and summary counts `executed`, `caught`, `escaped`, `instrument_failure`, `uncovered_gates`. Its command uses only explicit argv lists and `env={**os.environ, "LC_ALL": "C"}`.

- [ ] **Step 4: Run runner/schema tests and old sensitivity suite**

Run the new tests plus `/tgdesenv/src/proj0/u4w7/src/cooperatio/02-reflexive-application/80-validator/test_validator.py` sensitivity cases; expected all pass and the existing documentary 32-mutant model remains separate. Enforce changed Python files.

- [ ] **Step 5: Diff and review**

Save `A1-T09.diff`. Reviewer checks baseline is immediately before every mutation, expected/observed results and hashes are complete, no generic documentary perturbation counts as a domain mutant, and every declared d-gate missing coverage blocks acceptance.

---

## Phase A2 — Mapping cell v2, domain contracts and isolated replay

**Entry:** A1 exit green; final production cell destination has not been created; generic scaffold still refuses any existing destination after this phase's first task.

**Exit:** all cell contracts and real checkers produce v2 results; three actual digest consumers converge on 370/370; mapper/graph/coverage/handoff/provenance defects are caught; every declared d-gate has a caught live mutant; bundle replay and removal control pass outside original roots.

### Task A2-T10: Generate only the v2 cell through a hard no-overwrite scaffold

**Files:**
- Modify: `/tgdesenv/src/proj0/u4w7/src/cooperatio/skills/cooperatio-teamwork/scripts/scaffold.py:89-105, 250-271, 440-470`
- Modify: `/tgdesenv/src/proj0/u4w7/src/cooperatio/skills/cooperatio-teamwork/scripts/test_scaffold.py:125-138, 248-269, 427-442`
- Create via scaffold: `/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/production-cell-mapeamento-v2/`
- Create: `/tgdesenv/src/proj0/u4w7/src/cooperatio/02-reflexive-application/05-contracts/domain-assertions.json`

**Interfaces:**
- Consumes: A1 modules in `CORPUS_COPIES`, roles `inventory-cartographer library-mapper dependency-analyst evidence-verifier integrator independent-reviewer`.
- Produces: v2 layout with `version-label: "v2"`, `domain-assertions: "05-contracts/domain-assertions.json"`, `external-roots.mapping: "../mapeamento/{version}"`, `finalization-max-iterations: 3`, and explicit `domain-results` entries for `citation-resolution.json`, `coverage.json`, `dependency-evidence.json`, `schema-validation.json`, `diagram-consistency.json` and `review-findings.json`, all under `../mapeamento/{version}/checks/`. Do not use a wildcard that would read `domain-sensitivity.json` as a domain-result.

- [ ] **Step 1: Add failing distribution and existing-destination tests**

```python
def test_integrity_modules_and_layout_keys_are_distributed(tmp_path: Path) -> None:
    out = tmp_path / "cell"
    scaffold.scaffold("Demo", ["writer"], out)
    names = {relative for _, relative in scaffold.CORPUS_COPIES}
    assert names >= {
        "08-validator/content_identity.py", "08-validator/domain_results.py",
        "08-validator/path_resolution.py", "08-validator/finalization.py",
        "08-validator/domain_sensitivity.py",
        "05-contracts/domain-sensitivity.schema.json",
    }
    layout = json.loads((out / "layout.json").read_text())
    assert layout["finalization-max-iterations"] == 3
    assert "domain-assertions" in layout

def test_any_existing_destination_is_refused_before_build(tmp_path: Path) -> None:
    out = tmp_path / "cell"
    out.mkdir()
    with pytest.raises(scaffold.ScaffoldError, match="already exists"):
        scaffold.scaffold("Demo", ["writer"], out)
    assert list(out.iterdir()) == []
    assert not (tmp_path / "02-canon.json").exists()
```

Replace the old empty-directory-replacement expectation with this stricter contract because specification §4.1 requires any existing destination to fail before writing.

- [ ] **Step 2: Verify red**

Run both tests and save `A2-T10-before.log`. Expected: copies/keys missing and empty destination accepted by old code.

- [ ] **Step 3: Update scaffold and generate v2**

Append the five A1 Python modules, their new schemas and `domain-result`/`domain-assertions` files to `CORPUS_COPIES`; add the layout keys. Change `scaffold` to reject `out.exists()` before creating staging. Then execute:

```bash
test ! -e /tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/production-cell-mapeamento-v2
/u/u4w7/.venv/bin/python -B /tgdesenv/src/proj0/u4w7/src/cooperatio/skills/cooperatio-teamwork/scripts/scaffold.py \
  --target "Integrity Pack static architecture map v2" \
  --roles inventory-cartographer library-mapper dependency-analyst evidence-verifier integrator independent-reviewer \
  --out /tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/production-cell-mapeamento-v2
```

Seed specialization from v1 without changing v1: copy v1 `00-brief.md`, `01-sources-of-truth.md`, `02-canon.json`, `03-artifacts.json`, `06-gates.md`, `07-rubric.md`, `07-rubric.sha256`, `priors.json`, `04-roles/*.md`, all v1 `08-validator/*.py` and `09-engine/*.{py,md}`, and specialized schemas, allowing replacement only inside the new v2 cell. Set all hard-coded default mapping roots/version strings in v2 to v2 and replace `layout.json` paths with the `{version}` forms. Do not copy any v1 check result, review, acceptance record or generated map into `mapeamento/v2` in this task.

Run the scaffold a second time to the same destination; expected exit 2, no writes.

- [ ] **Step 4: Run scaffold/core suites and verify isolation**

Expected all old/new scaffold and validator tests pass. Compare a fresh SHA-256 manifest of v1 and old-skill with A0 and require no changes. Enforce `scaffold.py` and `test_scaffold.py`.

- [ ] **Step 5: Diff and review**

Save `A2-T10.diff` limited to scaffold/test and the newly generated v2 tree. Reviewer verifies the v2 destination, v2 label, copied A1 instruments, no-overwrite behavior, no v1 format-2 output and zero writes outside authorized v2 roots.

### Task A2-T11: Wire the three real consumers to canonical identity and rerun 370/370

**Files:**
- Modify: `/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/production-cell-mapeamento-v2/08-validator/check_mapping.py:256-266, 1087-1092`
- Modify: `/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/production-cell-mapeamento-v2/09-engine/assembly.py:73-90, 818-827`
- Modify: `/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/production-cell-mapeamento-v2/09-engine/test_assembly.py:254-276`
- Modify: `/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/production-cell-mapeamento-v2/08-validator/test_check_mapping.py:130-142`
- Modify: `/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/digest_corpus_probe.py`
- Modify: `/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/test_digest_corpus_probe.py`
- Create on execution: `/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/baseline/digest-corpus-a2.json`

**Interfaces:**
- Consumes: `content_identity.content_digest_bytes` and `CONTENT_IDENTITY_POLICY`.
- Produces: `check_mapping.source_digest(data) -> str`, `assembly.file_sha256(path) -> str`, `validator.content_digest(path) -> str` sharing exactly one implementation; policy id in source snapshots and assembly manifest.

- [ ] **Step 1: Strengthen real consumer test**

Require for every one of 370 sources that `validator.content_digest`, `check_mapping.source_digest` and `assembly.file_sha256` agree by identity and value. Assert total 370, non-UTF-8 8, old divergences 8, new three-way divergences 0 and exactly eight `historical_snapshot_changes`. Also assert policy id is present and the old baseline source digest values remain unchanged.

- [ ] **Step 2: Verify red against real v2 modules**

Run strengthened `test_digest_corpus_probe.py::test_three_real_consumers_converge_on_all_sources`. Expected: new mapping policy diverges on exactly 8 non-UTF-8 while validator and assembly agree; assertions on shared module/policy also fail. Save `A2-T11-before.log`.

- [ ] **Step 3: Replace wrappers, not algorithms**

In mapping call `return content_digest_bytes(data)`. In assembly call `return content_digest(path)`. Remove obsolete local hashing bodies/imports. Add source-snapshot `digest_policy` to each record and assembly top-level `digest_policy`; bump only v2 schemas requiring those fields to `contract_version: "2"`. Keep `normalized_text` for text decoding; it is not a digest policy.

Change the probe to load the real v2 modules and compute `git show` HEAD bytes or explicitly allowed working bytes; all sources are read before writing its report.

- [ ] **Step 4: Execute corpus and v1/v2 neighboring suites**

Expected: 370 read, 8 old divergences, 0 three-way divergences, exactly 8 intended historical digest changes and all encoding tests green. Run v2 `test_check_mapping.py`, `test_assembly.py`, A1 content tests and enforcer on every changed Python file.

- [ ] **Step 5: Diff and review**

Save `A2-T11.diff`. Reviewer checks module identity/import provenance, exact eight changed identities, manifest policy ids and that no additional implementation was copied into checkers/engine.

### Task A2-T11B: Convert every cell emitter to structured domain-result v2

**Files:**
- Modify: `/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/production-cell-mapeamento-v2/08-validator/check_mapping.py:1013-1069, 1373-1386`
- Modify: `/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/production-cell-mapeamento-v2/08-validator/check_inventory.py:342-373`
- Modify: `/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/production-cell-mapeamento-v2/09-engine/check_diagrams.py:160-176`
- Modify: `/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/production-cell-mapeamento-v2/08-validator/test_check_mapping.py:245-264`
- Create: `/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/production-cell-mapeamento-v2/08-validator/test_domain_result_emission.py`
- Create: `/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/production-cell-mapeamento-v2/08-validator/check_review_findings.py`
- Create: `/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/production-cell-mapeamento-v2/08-validator/test_check_review_findings.py`
- Modify: `/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/production-cell-mapeamento-v2/05-contracts/domain-assertions.json`

**Interfaces:**
- Consumes: A1 `build_domain_result` and external gate assertions, `gate_result`, mapping/report measurements and `check_diagrams.failure_counts`.
- Produces: only `format_version:"2"` for citation, schema, coverage, diagram and review outputs; `check_review_findings.review_result(notes, statuses, decisions, inputs) -> dict`.

- [ ] **Step 1: Assert no v1 result remains and textual order has no effect**

Generate one valid result per emitter and require `format_version=="2"`, nonempty `measurements`, generated `magnitude`/`limit`, and no `contract_version`. Assert every required `(name,scope)` is present exactly once and `validator.load_domain_result` accepts fresh input records. Reverse the `measurements` list and replace both human text fields: verdict and freshness do not change. Remove two required measures and require tool-failure exit 2 rather than v1 fallback.

Use these actual metric families: citation `unresolved_citations`, `failed_claims`, `missing_guides`; schema `invalid_documents`, `unknown_fields`; coverage `unexplained_eligible`, `incomplete_packages`, `invalid_owner_exclusions`; diagram `divergent_ids`, `divergent_edges`, `stale_images`; review `uncovered_open_high_blocking`. Failing observations must emit `result:"fail"` with measurements intact, not delete failed counts.

- [ ] **Step 2: Verify red against v1 emitters**

Run the valid-emission and missing-measure tests. Expected existing functions return `contract_version:"1"`, schema-only strings and order-sensitive textual contradictions. Save `A2-T11B-before.log`.

- [ ] **Step 3: Route all result construction through the core builder**

Replace mapping `domain_result`, inventory `domain_result`, diagram `domain_result` and the new review checker with calls to `build_domain_result(gate, measurements, assertions_for(gate), inputs)`, where `inputs` is the measured record list produced by each emitter's existing input helper. Put every expected unit/operator/bound in `05-contracts/domain-assertions.json`, scope `declared-static-mapping`, and cite that file as input to the validator. The builder computes pass/fail from the observed measurements; no emitter reads its old magnitude back. Apply the same change to dependency results in A2-T13 and the coverage extension in A2-T14 rather than creating parallel result formats.

`check_review_findings` reads latest state/status/decision entries, counts only `high|blocking` notes still `open` and without an exact decided cover such as `notes:1` for the first ledger note, and returns a v2 result. Missing required ledger/input is an `InputError`/exit 2, not a fabricated zero.

- [ ] **Step 4: Validate all emitters, legacy compatibility and suites**

Expected v2 results validate on permutations and edited prose, v1 baseline result fixtures still validate as `legacy-textual`, missing measures exit 2, and all five emitter families plus review fail paths preserve their counts. Run v2 mapping/inventory/assembly/review tests, A1 domain suite and enforcer on every changed Python file.

- [ ] **Step 5: Diff and review**

Save `A2-T11B.diff`. Reviewer inspects each emitter, confirms no v1 output is generated by v2 code, no prose decides a verdict, external assertions are complete and the validator never confuses the domain-sensitivity report with a domain-result.

### Task A2-T12: Gate mapper done on map + complete guide + local evidence catalog and early handoff

**Files:**
- Create: `/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/production-cell-mapeamento-v2/08-validator/check_mapper.py`
- Create: `/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/production-cell-mapeamento-v2/08-validator/test_check_mapper.py`
- Create: `/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/production-cell-mapeamento-v2/05-contracts/mapper-evidence-catalog.schema.json`
- Create: `/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/production-cell-mapeamento-v2/05-contracts/mapper-completion.schema.json`
- Modify: `/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/production-cell-mapeamento-v2/09-engine/assembly.py:21-31`
- Modify: `/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/production-cell-mapeamento-v2/03-artifacts.json`
- Modify: `/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/production-cell-mapeamento-v2/04-roles/library-mapper.md`

**Interfaces:**
- Consumes: structured map, guide and local catalog under `../mapeamento/v2/bibliotecas/` and `../mapeamento/v2/evidencias/catalogs/`.
- Produces: `MapperCheck(library_id, status, errors, measured)`, `check_mapper_package(map_path, guide_path, catalog_path) -> MapperCheck`, `write_mapper_completion(check, mapping_root) -> Path`; no shared projection writes.

- [ ] **Step 1: Write complete-package tests**

Build one valid v2 map containing all required fields, guide with all ten headings currently in `assembly.MANDATORY_GUIDE_SECTIONS`, and three records in `mapper-evidence-catalog.json`. Valid package returns `status="done"`. Independently remove guide, remove each mandatory heading, remove catalog, remove one map evidence id, remove one guide id, change a citation/hash/revision/mode, duplicate an id, and mismatch library_id/root_commit. Each returns `failed` or `pending` with a named error; `done` is never inferred from one saved JSON map.

Assert calling the checker twice writes only the per-target completion JSON in the `handoffs/` directory (for example `handoffs/itp.completion.json`), with `status`, `errors` and canonical measured inputs, and does not create `apis/`, `estado/`, `dependencias/` or `assembly-manifest.json`.

- [ ] **Step 2: Verify red**

Run valid and missing-guide cases; expected `check_mapper` missing and `library-maps`/`library-map-guides`/`mapper-evidence-catalogs` do not yet form a package. Save `A2-T12-before.log`.

- [ ] **Step 3: Implement early checker and artifact sequencing**

Move `MANDATORY_GUIDE_SECTIONS` to `check_mapper.REQUIRED_GUIDE_SECTIONS` and import it in assembly to retain one canon. Recursively gather every `evidence_refs` list from the map, use existing `check_mapping.evidence_ids_in_text` for guide text, and compare exact symmetric sets against the catalog ids. Reject duplicate catalog records and unknown fields via closed schemas. Compare every record's `library_id`, `citation`, `symbol`, `revision`, `mode`, `sha256`, `digest_policy`, `scope` and declared `consumers` against the identity under test.

`write_mapper_completion` emits one local JSON; it never merges handoffs or writes another role's outputs. Add per-library `mapper-evidence-catalogs` and `mapper-completions` artifacts. Make `dependency-analysis` depend on early completions, and dependency/global integration depend on the contracted handoffs. Role card outputs are map+guide+catalog+early completion only, with global projections explicitly removed.

- [ ] **Step 4: Run all package tests and owner-boundary checks**

Expected valid done, every incomplete/amended case rejected, no global files created by early checker, no-ops stable, schema examples pass/fail correctly and artifact graph remains acyclic. Enforce `check_mapper.py`, tests and assembly.

- [ ] **Step 5: Diff and review**

Save `A2-T12.diff`. Reviewer verifies early handoff precedes dependency/integrator, all evidence attributes reconcile and no early global projection is needed for local done.

### Task A2-T13: Model external packages honestly and derive real pyitp static-import edges

**Files:**
- Create: `/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/production-cell-mapeamento-v2/08-validator/dependency_contracts.py`
- Create: `/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/production-cell-mapeamento-v2/08-validator/test_dependency_contracts.py`
- Modify: `/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/production-cell-mapeamento-v2/05-contracts/dependency-graph.schema.json`
- Create: `/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/production-cell-mapeamento-v2/05-contracts/evidence-handoff.schema.json`
- Modify: `/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/production-cell-mapeamento-v2/03-artifacts.json`
- Modify: `/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/production-cell-mapeamento-v2/09-engine/assembly.py`
- Modify: `/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/production-cell-mapeamento-v2/09-engine/test_assembly.py`
- Modify: `/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/production-cell-mapeamento-v2/08-validator/test_check_mapping.py`

**Interfaces:**
- Produces: `validate_graph(graph, handoffs) -> list[str]` and `build_python_import_edges(sources: Mapping[str, bytes], root_commit: str, checkout="pyitp") -> tuple[list[dict], list[dict]]`.

- [ ] **Step 1: Add identity, scope and AST tests**

Valid graph contains `pyitp` identity `{kind:"project", project_id, library_id, root_commit}` and external nodes `{kind:"external_package", package_id, package_version:"unknown", version_evidence:"unknown"}`. Tests must reject external `root_commit` (including 40 zeros), all-zero/short project commit, package fields on a project, guessed version and missing analysis scope.

Python source containing `import itp` and `import numpy as np` must produce exactly consumer→provider edges to `external:itp-bindings` and `external:numpy`, kind `import`, scope `external`, with real file:line evidence and canonical digest. Dynamic `__import__`, unrelated imports and name similarity produce no edges. Inject `pyitp → itp` or a wrong provider for imported module `itp` and require graph validation failure. Duplicate ids and an edge to an undeclared provider also fail.

- [ ] **Step 2: Verify red**

Run the tests against old schema and missing helper: fake/zero root commits are the only way to represent the external packages, and `kind:"import"` is rejected. Save `A2-T13-before.log`.

- [ ] **Step 3: Implement discriminated identities and static scanner**

Extend the graph contract to `contract_version: "2"` with closed `identity.oneOf` project/external_package variants, `analysis_scope` (`roots`, `artifacts`, `import_classes`, `dynamic_complete:false`, `consumer_census:"not-run"`) and edge kinds `include|link|symbol|import`. Use `ast.parse` plus `ast.Import`/`ast.ImportFrom`, root-module mapping exactly `{ "itp": "external:itp-bindings", "numpy": "external:numpy" }`, sorted evidence ids and explicit argv/no shell.

Handoff evidence records retain the consumer project's checkout/base revision, mode, line/symbol and imported module. Validator resolves evidence refs bidirectionally, verifies provider equality for each import root, recomputes fan-in/fan-out and rejects unsupported/reversed records whose `consumer` differs from the edge consumer. It makes no dynamic or global consumer-completeness claim. Update assembly graph readers and all assembly/mapping graph fixtures from the old flat `root_commit` form to the discriminated `identity` form, using a closed display-label helper based on `node_id` plus project `library_id` or external `package_id`; do not teach projections to invent a missing commit.

- [ ] **Step 4: Run graph/schema and evidence tests**

Expected two honest pyitp edges, zero pyitp-local-itp edges, valid unknown versions, no fake hashes, unsupported/reversed/duplicate cases rejected and schema valid/ambiguous/missing-field examples correct. Enforce new/modified Python files.

- [ ] **Step 5: Diff and review**

Save `A2-T13.diff`. Reviewer independently reads the AST-derived citations and confirms static scope, unknowns, at least two evidenced edges and no invented local dependency or external version.

### Task A2-T14: Enforce owner coverage in both required arms and mapper completeness

**Files:**
- Create: `/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/production-cell-mapeamento-v2/08-validator/owner_coverage.py`
- Create: `/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/production-cell-mapeamento-v2/08-validator/test_owner_coverage.py`
- Modify: `/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/production-cell-mapeamento-v2/08-validator/check_mapping.py:949-983, 1312-1342`
- Modify: `/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/production-cell-mapeamento-v2/08-validator/test_check_mapping.py:182-214`

**Interfaces:**
- Consumes: latest JSONL decision per `name`, mapper completion statuses and inventory.
- Produces: `latest_owner_decisions(lines: Iterable[str]) -> dict[str, dict]`, `owner_exclusion_errors(projects, decisions) -> dict[str, str]`; `measure_coverage(report: MappingReport, inventory: dict, maps: dict[str, dict], mapping_root: Path, completed_library_ids: set[str], owner_decisions: dict[str, dict]) -> None`.

- [ ] **Step 1: Add the distinct coverage cases**

```python
@pytest.mark.parametrize("status,decision,expected", [
    ("open", None, "fail"),
    ("open", {"status": "open", "covers": []}, "fail"),
    ("open", {"status": "decided", "covers": []}, "fail"),
    ("open", {"status": "decided", "covers": ["other"]}, "fail"),
    ("open", {"status": "decided", "covers": ["lib"]}, "pass"),
])
def test_real_exclusion_requires_decided_exact_cover(status, decision, expected) -> None:
    errors = oc.owner_exclusion_errors([eligible_excluded_lib()], decision_rows("production-exclusions", decision))
    assert (not errors) == (expected == "pass")

def test_zero_exclusions_with_open_decision_still_passes() -> None:
    assert oc.owner_exclusion_errors([mapped_lib()], decision_rows("production-exclusions", None)) == {}
```

Add a real map without guide/catalog/completion: `accounted_total=0`, d-coverage fail. Keep a valid `not-library` exclusion separate from owner decisions. Append two versions of the same named decision and verify only the last controls status/covers.

- [ ] **Step 2: Verify red against old checker**

Run owner exclusions with open and decided-without-covers. Expected both old cases return pass, proving the defect; complete-package and zero-open control added to the same old function produce their documented outcomes. Save `A2-T14-before.log`.

- [ ] **Step 3: Parse decisions semantically and require completed maps**

Load the ledger once in `validate_mapping` from `CELL_ROOT/state/owner-decisions.jsonl`, retaining last entries by name rather than merely hashing it. `owner_exclusion_errors` ignores non-owner/not-library categories, and for each `coverage_status=="excluded-by-owner"` requires `owner_decision=="production-exclusions"`, latest status `decided` and exact `library_id` in `covers`. Compute `mapped` only from real, early-completed maps with matching root commit. Publish `valid_owner_excluded_total`, `invalid_owner_excluded_total` and `incomplete_package_total` separately from unexplained and not-library totals.

Emit v2 coverage measurements via `build_domain_result`: `unexplained_eligible lte 0`, `incomplete_packages lte 0`, `invalid_owner_exclusions lte 0`; include `accounted_identities` and `eligible_identities` as separate informational measurements (without comparison), with all supported scopes explicit. Textual magnitude is generated output only.

- [ ] **Step 4: Run both arms and all v2 mapping/coverage tests**

Expected zero-exclusion/open stays green; open/missing/uncovered exclusion fails; exact decided cover valid; `not-library` unchanged; missing guide/package blocks done and d-coverage. Enforce all changed Python files.

- [ ] **Step 5: Diff and review**

Save `A2-T14.diff`. Reviewer confirms the decision is read semantically, covers uses exact `library_id`, the zero-exclusion control did not regress and early completion participates in coverage.

### Task A2-T15: Reconcile mapper ↔ JSON handoff ↔ graph in both directions

**Files:**
- Modify: `/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/production-cell-mapeamento-v2/08-validator/check_mapper.py`
- Create: `/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/production-cell-mapeamento-v2/08-validator/evidence_handoff.py`
- Create: `/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/production-cell-mapeamento-v2/08-validator/test_evidence_handoff.py`
- Modify: `/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/production-cell-mapeamento-v2/05-contracts/evidence-handoff.schema.json`
- Modify: `/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/production-cell-mapeamento-v2/03-artifacts.json`
- Modify: `/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/production-cell-mapeamento-v2/layout.json`

**Interfaces:**
- Consumes: one local catalog/handoff per mapper, early completion, graph and canonical digests.
- Produces: `reconcile_mapper_handoff(catalog, handoff) -> list[str]`, `reconcile_handoff_graph(handoffs, graph) -> list[str]`; output only under `../mapeamento/v2/handoffs/`.

- [ ] **Step 1: Write both-direction mutation tests**

Start with one valid catalog+handoff record and one graph edge consuming it. Independently remove the record from handoff, add an orphan handoff record, change hash/citation/revision/mode, invent graph evidence, remove graph attribution without `unused_reason`, duplicate evidence id, and replace an artifact consumer with an undeclared one. Each must produce a named reconciliation finding. Require `consumers=[]` plus nonempty `unused_reason` as the only accepted unused form. Verify not every auxiliary id is required in a map's root `evidence_refs`; reconciliation uses the catalog's actual declared sets.

- [ ] **Step 2: Verify red**

Run valid control and each mutation; expected missing helper and old Python lateral-data path has no schema or mapper/handoff/graph set comparison. Save `A2-T15-before.log`.

- [ ] **Step 3: Implement closed JSON handoff and set reconciler**

Require handoff-level `contract_version:"2"`, `library_id`, discriminated checkout/external identity, and per-record `evidence_id`, `citation`, `symbol`, `source_kind`, `revision`, `mode`, `sha256`, `digest_policy`, `scope`, `consumers`, `unused_reason`. `reconcile_mapper_handoff` compares full attributes and catalog/handoff symmetric differences. `reconcile_handoff_graph` joins handoffs by id without duplicate silent-wins, checks every graph custom ref and verifies each consumer id or explicit unused classification. The handoff JSON, not a Python data module, is the role boundary.

Declare the artifact, schema, domain inputs and manifest entries. Replace v2 `DEPENDENCY_DATA` loading with handoff JSON and carry its per-record origin; no `/tgdesenv/src/proj0/u4w7/home2/tmp/mapeamento-arquitetural/dependency-analyst/dependency_graph_data.py` fallback remains.

- [ ] **Step 4: Run reconciliation, schema and legacy neighboring tests**

Expected valid control green, every mutation fails in the relevant direction, no invented graph record passes, and the 32 historical custom-evidence ids have a deterministic migration path to handoff records without mandatory root-map duplication. Enforce changed Python files.

- [ ] **Step 5: Diff and review**

Save `A2-T15.diff`. Reviewer verifies artifact/layout/domain-input/manifest wiring and full two-way attribution, tests an orphan and an invented graph ref, and rejects any out-of-cell helper dependency.

### Task A2-T16: Separate HEAD and working API metrics and recompute the tupi reference

**Files:**
- Create: `/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/production-cell-mapeamento-v2/08-validator/api_provenance.py`
- Create: `/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/production-cell-mapeamento-v2/08-validator/test_api_provenance.py`
- Modify: `/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/production-cell-mapeamento-v2/05-contracts/public-api-catalog.schema.json`
- Modify: `/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/production-cell-mapeamento-v2/05-contracts/library-map.schema.json`
- Modify: `/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/production-cell-mapeamento-v2/09-engine/assembly.py:317-336`
- Modify: `/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/production-cell-mapeamento-v2/09-engine/test_assembly.py`
- Modify: `/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/production-cell-mapeamento-v2/08-validator/test_check_mapping.py`
- Create on execution: `/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/baseline/api-provenance-reference.json`

**Interfaces:**
- Produces: `ProvenanceSummary(head, working_delta, errors)`, `measure_api_provenance(apis, evidence, allowlisted_working) -> ProvenanceSummary`, `validate_api_provenance(payload, evidence, allowlisted_working) -> list[str]`; per-target and global `provenance:{head,working_delta}`.

- [ ] **Step 1: Add separated-count and rejection tests**

Three APIs with two HEAD-only evidence refs and one explicitly working ref must yield `{head:2,working_delta:1}` and optionally generator-derived `combined_head_and_working:3`, never `head:3`. Unknown evidence, an unlisted working id, missing base revision, or HEAD/working mixed without explicit records returns an error. A global projection is the sum of per-target counts and checker recomputation rejects altered summary fields.

- [ ] **Step 2: Verify red**

Run count tests against old payload; only one combined total exists and no helper rejects unlisted working. Save `A2-T16-before.log`.

- [ ] **Step 3: Implement provenance classification and projection fields**

Uses modes exactly `head` and `working`. Working means at least one allowlisted working evidence id; `revision` remains the base HEAD and the working digest remains separate. Do not promote working refs to HEAD. Add required per-target/global `provenance` blocks in `contract_version:"2"` catalogs; remove no existing API identity fields. Update the assembly/mapping fixtures to include evidence-backed provenance summaries, preserving the distinct external snapshot row test. `build_api_catalog` and the mapping checker consume the same handoff evidence index, so numbers cannot be manually updated independently.

- [ ] **Step 4: Recompute the historical reference without forcing current counts**

Classify the frozen tupi map/evidence with its one allowed working source id and two working APIs. Expected reference: tupi `{head:258,working_delta:2}` and global `{head:1753,working_delta:2}` (historic combined 260/1755 only as a derived comparison). Write `api-provenance-reference.json` with labels `baseline-frozen-reference`, input hashes and no assertion that current v2 revisions must have the same totals. Run new tests, mapping/assembly suites and enforcer.

- [ ] **Step 5: Diff and review**

Save `A2-T16.diff`. Reviewer independently sums the reference, checks working allowlist/base revision and rejects any source generator that folds working into HEAD or treats old combined totals as a mandatory current target.

### Task A2-T17: Make integrator sole global owner and adapt the convergent engine

**Files:**
- Create: `/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/production-cell-mapeamento-v2/09-engine/finalize.py`
- Create: `/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/production-cell-mapeamento-v2/09-engine/test_finalize.py`
- Modify: `/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/production-cell-mapeamento-v2/03-artifacts.json`
- Modify: `/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/production-cell-mapeamento-v2/04-roles/integrator.md`
- Modify: `/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/production-cell-mapeamento-v2/04-roles/dependency-analyst.md`
- Modify: `/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/production-cell-mapeamento-v2/09-engine/assembly.py`

**Interfaces:**
- Produces: `finalize_mapping(mapping_root: Path, max_iterations=3) -> FinalizationResult`, integrator-only owners for public API/state/dependency graph/diagrams/consolidated/manifest, and four-dimension `final-summary.json`.

- [ ] **Step 1: Add ownership and oscillating-engine tests**

Read artifact graph and assert these global names have exactly owner `integrator`: `public-api-catalog`, `state-ownership-analysis`, `dependency-graph`, `architecture-diagrams`, `consolidated-map`, `assembly-manifest`. Assert `dependency-analyst` owns only `dependency-analysis` and contracted analysis handoffs, while early completions precede it. Monkeypatch domain rebuilding first to a stable `pass` result and then an oscillating A/B input; expected converged 0 in the first and finalizer exit 2 with cycle/file detail in the second. Also cover stable exit 1 and 4.

Assert `final-summary.json` has four disjoint objects `existence`, `freshness`, `promotion`, `measurement`; a proposed existing file is `present`+`proposed`, not `missing` or `accepted`.

- [ ] **Step 2: Verify red**

Old ownership puts graph/catalog under mapper/dependency analyst and `assembly.main` performs only one sequence with no stabilization loop. Save `A2-T17-before.log`.

- [ ] **Step 3: Implement explicit callbacks and ownership**

`finalize_mapping` wires: rerun stale domain results; rebuild integrator projections/manifest; rerun complete validator with rubric/notes; fingerprint domain results, manifest, report and validator exit; then repeat through A1's generic loop. All writes use `write_if_changed`; record actual effective max and each cycle. `final-summary` maps filesystem existence, manifest freshness, artifact proposed status and validator/domain measurement independently. Dependency analyst emits analysis, never a competing global graph.

- [ ] **Step 4: Run ownership, engine and full legacy assembly tests**

Expected stable convergence and preserved notes/pending, oscillation exit 2, a second no-change validation pass and no duplicate owners. Enforce all changed Python files.

- [ ] **Step 5: Diff and review**

Save `A2-T17.diff`. Reviewer follows callback order, sole ownership and output state, and checks stable fail/pending is never “fixed” by the loop.

### Task A2-T18: Execute live domain mutants for every d-gate

**Files:**
- Create: `/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/production-cell-mapeamento-v2/08-validator/domain-mutants.json`
- Create: `/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/production-cell-mapeamento-v2/08-validator/domain_mutations.py`
- Create: `/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/production-cell-mapeamento-v2/08-validator/domain-fixtures/`
- Create: `/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/production-cell-mapeamento-v2/08-validator/test_domain_mutations.py`
- Create on execution: `/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/checks/domain-sensitivity.json`
- Modify: `/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/production-cell-mapeamento-v2/03-artifacts.json`

**Interfaces:**
- Consumes: A1 runner, actual cell commands and small valid fixture set.
- Produces: one caught live mutation for every declared d-gate plus the mandatory variants, with baseline evidence and no claim from documentary perturbations.

- [ ] **Step 1: Require the complete mutant matrix and escaped-mutant failure**

The manifest must include:

| Mutant id | Expected |
| --- | --- |
| `guide-missing` | d-coverage fail and mapper not done |
| `generated-reference-outside-head` | d-citation-resolution fail; working allowlist control distinct |
| `duplicate-api-id` | d-schema-validation fail, no first-wins |
| `unitary-magnitude` | structured domain result tool-failure for two missing assertions |
| `nonutf8-digest-divergence` | stale/failing input freshness; canonical valid control converges |
| `owner-exclusion-open`, `owner-exclusion-no-cover` | d-coverage fail while zero-open control passes |
| `unsupported-edge`, `reversed-edge`, `pyitp-local-false-edge` | d-dependency-evidence fail |
| `diagram-node-missing` | d-diagram-consistency fail |
| `review-high-open` | d-review-findings fail |
| `schema-unknown-field` | d-schema-validation fail |
| `handoff-orphan`, `handoff-graph-invented` | reconciliation fail |
| `working-outside-allowlist` | citation/provenance fail |

`test_manifest_covers_every_declared_domain_gate_and_mandatory_case` parses `06-gates.md` and schema; `test_escaped_control_blocks_report` substitutes a no-op mutant and expects escaped status and no acceptance.

- [ ] **Step 2: Verify red before live execution**

Run matrix tests; expected domain-mutant artifact and per-gate live results absent. Execute the current valid control once and require all underlying checkers green before accepting that baseline. Save `A2-T18-before.log`.

- [ ] **Step 3: Implement explicit mutations without touching real production fixtures**

Each entry references a small immutable fixture in `domain-fixtures`, baseline/checker command arrays, `domain_mutations.py` mutation kind, expected defect/exit/result and output files. Mutations edit only copied work directories: delete guide, redirect citation to generated file absent from HEAD, duplicate id, remove two measurements, replace a digest with old Latin-1 policy value, open/uncover exclusion, remove/reverse/misdirect edge, delete diagram node, open high note and add unknown field. Return nonzero on a mutation that cannot apply exactly one declared change.

- [ ] **Step 4: Execute runner and verify report/schema**

```bash
/u/u4w7/.venv/bin/python -B /tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/production-cell-mapeamento-v2/08-validator/domain_sensitivity.py \
  --manifest /tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/production-cell-mapeamento-v2/08-validator/domain-mutants.json \
  --work /tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/domain-mutant-work \
  --output /tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/checks/domain-sensitivity.json
```

Expected exit 0, baseline failures 0, instrument failures 0, escaped 0, uncovered gates `[]`, at least one caught per `d-*`. Replace one checker with its valid control through a test-only manifest and require escaped/exit 1. Enforce all new Python files.

- [ ] **Step 5: Diff and review**

Save `A2-T18.diff`. Reviewer checks actual command logs and baseline timestamps/order, asserts all mandatory rows and d-gates caught, distinguishes the existing 32 documentary perturbations, and rejects no-op/instrument-failure passes.

### Task A2-T19: Freeze a measured, regular-file audit bundle with explicit HEAD/working provenance

**Files:**
- Create: `/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/production-cell-mapeamento-v2/09-engine/audit_bundle.py`
- Create: `/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/production-cell-mapeamento-v2/05-contracts/audit-manifest.schema.json`
- Create: `/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/production-cell-mapeamento-v2/05-contracts/bundle-roots.schema.json`
- Create: `/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/production-cell-mapeamento-v2/09-engine/test_audit_bundle.py`
- Create on execution: `/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/audit-preflight.json`
- Modify: `/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/production-cell-mapeamento-v2/08-validator/check_mapping.py:164-246`

**Interfaces:**
- Produces: `measure_sources(records, head_reader, working_reader) -> list[MeasuredBlob]`, `build_audit_bundle(measured, output_root, byte_budget) -> dict`, `BundleSourceReader.read_path(checkout: str, relative_path: str, mode: str, revision: str) -> SourceText`; bytes are fully measured before the first output write.

- [ ] **Step 1: Add HEAD isolation, working allowlist, budget and manifest tests**

Use a fake Git runner with HEAD bytes different from poisoned working bytes; required output is exactly HEAD. An explicit allowlisted working record uses its working bytes with `mode:"working"` and base `revision`; the same ref outside allowlist fails. Budget one byte below total returns `AuditBudgetExceeded` and leaves `output_root` absent/nonexistent. Duplicate identity/path, digest mismatch, symlink output and raw non-UTF-8 mismatch fail. Manifest checks `bundle_path`, bytes, canonical digest/policy, revision/mode and regular files only.

- [ ] **Step 2: Verify red**

Run budget/HEAD/working tests; expected missing freezer and old v1 metadata has no blobs or measured budget. Save `A2-T19-before.log`.

- [ ] **Step 3: Implement two-phase measure-then-write and frozen source backend**

`measure_sources` reads every source before output: HEAD uses only `read_git_object(checkout, path, revision)`; working requires its evidence ids in the allowlist and records base revision/delta. Populate `MeasuredBlob(data, bundle_path, identity)` and sum `len(data)`; exceed budget → error before `mkdir`/copy. Classify `source`, `instrument`, `contract`, `map-input`; no cache, build, scratch or unreferenced checkout content.

`build_audit_bundle` writes bytes (never links) with no `..`/absolute bundle paths, then emits `audit-manifest.schema.json`, `audit-manifest.json` and `bundle-roots.json`. Manifest records actual total bytes, budget, revision/mode, raw canonical digest and instrument digests. Update v2 `SourceReader.read_evidence` and its tests to emit `SourceText.mode="working"` for the allowlisted branch while old frozen readers retain `working-tree`. `BundleSourceReader` implements the same `read_path` contract but resolves only the manifest path formed by `sources/`, the checkout and the declared source-relative path and never runs Git or falls back to working bytes for HEAD.

- [ ] **Step 4: Run freezing tests and record real preflight size**

Run all new tests plus SourceReader mapping tests. Validate `audit-manifest.schema.json` and `bundle-roots.schema.json` with a valid full example, an ambiguous identity/version example, a missing required field and an unknown field; require only the valid example to pass. Execute preflight on the small A2 replay fixture with configured `audit_bundle_byte_budget` from v2 canon (initial [hypothesis] 268435456 bytes); require measured total ≤ budget and record exact bytes before copying. Abort rather than truncating or raising the budget implicitly. Enforce changed Python files.

- [ ] **Step 5: Diff and review**

Save `A2-T19.diff`. Reviewer checks HEAD-by-revision, explicit working delta, measured-before-copy proof, canonical hashes and absence of whole-checkout/cache/build content and symlinks.

### Task A2-T20: Prove isolated replay and failure without external fallback

**Files:**
- Create: `/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/production-cell-mapeamento-v2/09-engine/replay.py`
- Create: `/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/production-cell-mapeamento-v2/09-engine/test_replay.py`
- Create on execution: `/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/replay/valid/replay.json`
- Create on execution: `/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/replay/removed-input/replay.json`
- Modify: `/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/production-cell-mapeamento-v2/09-engine/audit_bundle.py`
- Modify: `/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/production-cell-mapeamento-v2/08-validator/check_mapping.py` and `/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/production-cell-mapeamento-v2/05-contracts/assembly-manifest.schema.json`

**Interfaces:**
- Produces: `BundlePathResolver` rooted exclusively by `bundle-roots.json`, `verify_bundle(root) -> dict`, `replay_bundle(root) -> dict`; valid exit 0, removal/path escape exit 2 and no implicit original root.

- [ ] **Step 1: Add copy-only valid and removal-control tests**

Copy only the small bundle to `isolated/`, with original checkouts and helper paths still available so accidental fallback is observable. Run valid replay and require exit 0 with recalculated hashes/verdicts. Delete one required source and rerun: require exit 2 naming the missing bundle path; restoring it and deleting one checker produces the same class of failure. Assert absolute paths, `..`, symlink escapes and undeclared logical roots fail before commands run.

The replay log contains `bundle_digest`, `isolated_root`, complete command manifest, exit codes, output/log digests and `external_fallback_detected:false`; no `/tgdesenv/src/proj0/up21`, original checkout or auxiliary tmp root appears as a fallback candidate.

- [ ] **Step 2: Verify red**

Run replay against the metadata-only v1 source-snapshot shape. Expected missing blobs/instruments causes explicit failure, substantiating the old defect; do not count this as proof the historical pass was false. Save `A2-T20-before.log`.

- [ ] **Step 3: Implement root-only resolver and replay orchestration**

Resolve any logical path with `(bundle_root / declared_root / relative).resolve()`, reject absolute/`..` components and require containment in the same resolved logical root. Verify every manifest entry is a non-symlink regular file of declared bytes/digest before loading checkers. The manifest's command argv contains only `{bundle}` substitution, never original roots. Run each replay step in a scrubbed environment with `LC_ALL=C` and cwd inside the isolated bundle; pass `--source-bundle` to use `BundleSourceReader`. Store all commands and exit codes.

The negative control physically removes input from the copied bundle; no original tree can supply it. Do not use network, clone a checkout or copy another fallback into the isolated root.

- [ ] **Step 4: Execute valid/negative replay and full neighboring suites**

Expected valid replay exit 0 and identical measurements; source removal and checker removal both nonzero/exit 2 with no fallback. Run all v2 tests plus A0–A1 suites and enforcer on `replay.py`, `check_mapping.py`, tests.

- [ ] **Step 5: Diff and review**

Save `A2-T20.diff`. Reviewer inspects isolated-root logs and manifest inputs reproduces removal control, confirms exact same valid verdicts/hashes and refuses the claim if any external root or symlink was consulted.

---

## Phase A3 — Old/new pilot, five repetitions and production authorization

**Entry:** A2 review green, both scenario fixture sets and answer key frozen before production code changes, full domain regression manifest available.

**Exit:** 20 independent runs with complete records; mechanical and blind inspection agree or divergences are findings; objective gate passes or A4 remains blocked; regeneration and no-regression checks recorded.

### Task A3-T21: Implement real old/new runners and objective aggregate grading

**Files:**
- Create: `/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/run_arm.py`
- Create: `/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/pilot_gate.py`
- Create: `/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/test_pilot_gate.py`
- Modify: `/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/evaluate.py`
- Modify: `/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/answer-key.json`
- Modify: `/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/production-cell-mapeamento-v2/03-artifacts.json`
- Modify: `/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/production-cell-mapeamento-v2/layout.json`

**Interfaces:**
- Consumes: immutable fixture manifests and frozen old/new trees.
- Produces: `run_arm --scenario N --arm old|new --output DIR`, `aggregate_runs(run_records) -> dict`, `pilot_verdict(run_records, manual_records) -> dict`, and per-run complete `observations.json`.

- [ ] **Step 1: Add end-to-end answer-key and aggregation tests**

Scenario 1 observations include structured measurements, 8/370 vs 370/370 digest, existing/absent globs, external identities, pyitp edges and replay. Scenario 2 includes incomplete handoff/guide, non-HEAD generated reference, owner arms, provenance and oscillation. Test old expected `defect-present`, new expected `defect-caught` and valid controls green in both. Aggregate requires 20 distinct run ids, exact scenario/arm/repetition set and alternation.

`aggregate_runs` returns per-scenario/arm passes of 5, min/median/max duration, `statistics.median`, min/max and `statistics.variance` for numeric tokens/duration (or `unknown` if nonnumeric), discrete divergent cases and hashes of full-domain regression. It does not output ratio, speedup or “faster” verdict. Invalid old/new runs remain counted; replacements do not erase originals.

- [ ] **Step 2: Verify red against missing runner/grader**

Run two tiny run fixtures through old/new modules and aggregation; expected runner absent and incomplete aggregate errors. Save `A3-T21-before.log`.

- [ ] **Step 3: Implement the two actual arms**

`run_arm` chooses old modules only below `/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/old-skill/cooperatio/` and the read-only v1 baseline cell for old fixtures; new modules only below `/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/production-cell-mapeamento-v2/`. It executes each observation as a new process with unique cwd, records parent snapshot ids, old/new skill content hash, cell/core revision/dirty delta, input and answer-key hashes, full commands, locale and log hashes. Fixtures/results are the same types and denominators in both arms; full corpus regression can be attached by manifest but behavior is executed anew.

Implement production fields from specification §10.1 verbatim, including coverage/handoff/owner results, domain mutants, digest policy ids, external unknowns, finalization iterations, replay root/fallback, duration, tokens/cost unknown where absent and manual-inspection pending. `pilot_verdict` fails if any chosen old defect is not observed, any new mutant escapes, a false pyitp local edge appears, coverage/citations/handoffs are lost, valid control gains unexplained false positives, replay fails, legacy regression exceeds versioned changes, or manual inspection finds structural false matching.

Before executing runs, add artifact records with single owners for `evaluation-protocol` (`evaluation/evaluate.py`, `answer-key.json`), `old-skill-manifest`, `scenario-fixtures` (both manifests), `pilot-runs` (`evaluation/pilot/runs/*`), `objective-grading`, `manual-inspection`, `pilot-comparison`, `production-rubric-review`, `audit-replay` and their log manifests. Use `{version}` paths relative to the v2 cell and include each command/helper and input hash in the relevant record. All 20 run directories are matched by the declaration without replacing the explicit per-run `run.json` provenance, and no helper remains lateral to the graph.

- [ ] **Step 4: Run old/new fixture tests and aggregate checks**

Expected old controls reproduce documented defects; valid old controls do not invent extra failures; new catches all selected defects without false positive; 20 synthetic records aggregate correctly with unknown telemetry and descriptive dispersion. Enforce all changed Python files.

- [ ] **Step 5: Diff and review**

Save `A3-T21.diff`. Reviewer answers key against §§7 and 9 before observing results, verifies independent actual arm selection, complete run fields and absence of volume/speed grading.

### Task A3-T22: Execute 20 runs, blind inspection and mechanical go/no-go verdict

**Files:**
- Create on execution: 20 distinct run directories below `/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/pilot/runs/`, each with its own `run.json`
- Create on execution: `/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/pilot/objective-summary.json`
- Create on execution: `/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/pilot/blind-manifest.json`
- Create on execution: `/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/pilot/manual-inspection.json`
- Create on execution: `/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/pilot/verdict.json`
- Modify only if a defect is reproduced: the responsible implementation file through a new task-level red/green cycle before rerunning all affected runs.

**Interfaces:**
- Consumes: A3-T21 runner, objective and manual records.
- Produces: executable A4 authorization or explicit block; invalid runs and replacements retain full history.

- [ ] **Step 1: Fail the gate while evidence is incomplete**

Run `pilot_gate.py` without run records or with only 19. Expected exit 2 with `reason="incomplete-run-matrix"`; no `verdict.json` with pass can be created. Save `A3-T22-before.log`.

- [ ] **Step 2: Execute the frozen alternating matrix**

```bash
/u/u4w7/.venv/bin/python -B /tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/evaluate.py execute \
  --protocol /tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/answer-key.json \
  --output-root /tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/pilot/runs
```

Expected 20 new directories, each fresh process/session and five per scenario/arm; exact order per repetition. Never copy one response five times. If tool failure invalidates a run, retain it and assign a new id with `replacement_of` explaining the mechanical reason.

- [ ] **Step 3: Inspect flags blind and aggregate**

Generate `blind-manifest.json` containing only stable blind ids, fixture outputs and evidence paths, omitting `arm`. A fresh manual reviewer records per blind id `flags`, `finding`, `evidence_path` and `confidence` for false imports/citations and scope classification. After records are complete, unblind through run manifest; disagreements between checker and reading remain explicit findings and block the objective gate if structural.

Compute `objective-summary.json` with per-run passes, 5-run counts, token/duration min/median/max and sample variance where meaningful, no speed claim. `pilot_gate.py` writes `verdict.json` only with all §9.4 criteria and evidence hashes; otherwise `status:"blocked"` and `A4_allowed:false`.

- [ ] **Step 4: Verify run audit and rerun affected behavior only after a root fix**

Assert 20 valid records, required logs/hashes, one valid replay and one removal failure per scenario, old defect observations and new captures. Reexecute full domain regression after any patch and attach the new manifest; do not erase earlier results. Enforce any changed runner/gate Python.

- [ ] **Step 5: Diff and independent review of evidence, not only code**

Save `A3-T22.diff`/manifest rather than deleting run history. Reviewer independently recomputes the matrix count/order, pass conditions and dispersion fields, inspects blind-record consistency and approves A4 only with objective improvement and no structural regression.

### Task A3-T23: Regenerate scaffold artifacts and gate A4 on objective pilot success

**Files:**
- Create on execution: `/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/scaffold-regeneration/manifest.json`
- Create on execution: `/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/production-authorization.json`
- Modify: `/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/pilot_gate.py`
- Modify: `/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/test_pilot_gate.py`

**Interfaces:**
- Produces: `authorize_production(verdict_path, legacy_suite_log, regeneration_manifest) -> dict`; any missing objective criterion exits 2 and leaves authorization absent/blocked.

- [ ] **Step 1: Add blocked and successful gate tests**

Use `verdict.status="blocked"` for failures in old defect reproduction, escaped mutants, false local edge, lost coverage, new false positives, replay failure, legacy regression and structural manual finding. Each independently refuses A4. Only a full pass plus green legacy suite and successful regeneration returns `A4_allowed:true` with input hashes.

- [ ] **Step 2: Verify red**

Run gate cases, expected old implementation authorizes from mere counts/prose or cannot validate regeneration proof. Save `A3-T23-before.log`.

- [ ] **Step 3: Regenerate into evaluation-only output and compare common instruments**

Run the updated generic scaffold with one test role into `/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/scaffold-regeneration/cell/` (this is a test artifact, not another production cell). Assert it refuses a second run, `version-label` can be configured to v2 and copies of `content_identity.py`, `domain_results.py`, `path_resolution.py`, `finalization.py`, `domain_sensitivity.py`, `domain-result.schema.json` are byte-identical to the core versions used by the final v2 cell. Manifest lists paths, bytes, hashes and confirms v1/baseline/manifest unchanged. No actual v2 production files are overwritten by this regeneration probe.

Implement `authorize_production` to require verdict pass, all criteria and successful fresh regeneration, with input hashes.

- [ ] **Step 4: Run gate tests and generate final authorization**

Expected every negative criterion blocks; positive case emits `A4_allowed:true` and only then allow A4-T24 back to return 0. Enforce modified Python files.

- [ ] **Step 5: Diff and review**

Save `A3-T23.diff`. Reviewer validates the byte comparisons and hard dependency between pilot objective improvement and production authorization; non-positive/unreadable/missing evidence remains blocked.

---

## Phase A4 — Full v2 production, independent review and factual comparison

**Entry:** `production-authorization.json` has `A4_allowed:true` with valid pilot/regeneration hashes. If it is missing, stale or negative, A4 is blocked.

**Exit:** same eligible scope is fully mapped with converged d-gates, final bundle replay succeeds, D/high review ran on raw artifacts, comparison is evidence-backed, and acceptance is left explicitly to the user.

### Task A4-T24: Produce the full ten-target v2 map with separate checkout provenance

**Files:**
- Create: `/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/production_preflight.py`
- Create: `/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/test_production_preflight.py`
- Create: `/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/run_production.py`
- Create on execution: `/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/production/preflight.json`
- Create on execution: `/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/inventario/bibliotecas.json`
- Create on execution: `/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/bibliotecas/*.map.json` and guides
- Create on execution: `/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evidencias/catalogs/*.json`
- Create on execution: `/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/handoffs/*.json`
- Create on execution: `/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/apis/public-apis.json`, `/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/estado/state-ownership.json`, `/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/dependencias/dependency-graph.json`

**Interfaces:**
- Consumes: authorization and same baseline eligible `library_id` set/scope policy; raw v1 maps may be read as historical material, never accepted as current v2 evidence without regeneration.
- Produces: complete early packages, analysis handoffs and integrator-owned global inputs with per-checkout HEAD/dirty provenance.

- [ ] **Step 1: Block production on stale/missing gate and inventory drift**

`production_preflight.py` (create under `/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/`) first verifies the authorization hashes and returns 2 without writes on mismatch. It computes the baseline eligible set from `/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/baseline-v1/map/inventario/bibliotecas.json`, not an approximate hard-coded list. For each selected checkout records real `HEAD`, root commit, `git status --short` delta, revision/mode and selected working allowlist. Separately classify source changed vs instrument changed; do not force historical HEAD/dirt or old totals. Add tests where an invented eligible target and a missing early package both block production. The red test is explicit:

```python
def test_blocked_authorization_cannot_create_preflight(tmp_path: Path) -> None:
    auth = tmp_path / "auth.json"
    auth.write_text(json.dumps({"A4_allowed": False}))
    output = tmp_path / "preflight.json"
    code = production_preflight.main(["--authorization", str(auth), "--output", str(output)])
    assert code == 2
    assert not output.exists()
```

Before any producer write, run this command and require exit 0 plus a real hash/scope match; first run its negative test and save `A4-T24-before.log` proving exit 2 for `A4_allowed:false`:

```bash
/u/u4w7/.venv/bin/python -B /tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/production_preflight.py \
  --authorization /tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/production-authorization.json \
  --baseline-inventory /tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/baseline-v1/map/inventario/bibliotecas.json \
  --output /tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/production/preflight.json
```

- [ ] **Step 2: Run only authorized producer roles**

Family S/high mappers independently produce each map+complete guide+catalog and run `check_mapper.py` before dependency analysis. The dependency analyst writes analysis/handoffs with real AST/static evidence; integrator alone writes projections and graph. All outputs use format/contract v2 and canonical policy. No producer writes acceptance or independent review.

Record each producer's family/effort, code snapshot, commands and measured output hashes in `production/preflight.json` and `state/round-record.jsonl`; maintain the append-only `prev` chain. No producer rationale is supplied to the later reviewer as truth.

- [ ] **Step 3: Run global checkers and convergence**

Execute early packages, handoff reconciliation, external graph, owner coverage, API provenance and `finalize_mapping --max-iterations 3`. Expected: `10/10` eligible identities accounted, all final declared citations resolved, no pyitp-local-itp, head/working separated and a converged run or exit 2 with oscillating files. Block if every required domain result is not v2, current and measured.

Produce `production/metrics.json` with actual denominators and limitations, not a quota of APIs/evidence/text. The driver invokes the exact early checker, handoff reconciler, graph/coverage/provenance checkers and finalizer in that order, never an owner or reviewer action:

```bash
/u/u4w7/.venv/bin/python -B /tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/run_production.py \
  --cell-root /tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/production-cell-mapeamento-v2 \
  --mapping-root /tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2 \
  --preflight /tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/production/preflight.json \
  --metrics-output /tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/production/metrics.json
```

- [ ] **Step 4: Run full legacy and v2 suites plus enforcer on production generators**

Recheck v1/baseline snapshot hashes, all early and global checks, all schemas and all 370 three-consumer digests; expected no unexplained regression. Enforce every changed Python generator/checker and store diffs/logs with production provenance.

- [ ] **Step 5: Review raw production package before independent review**

An engineering reviewer checks that same eligible scope/scope policy was used, all early completions occurred before analysis/integration and global outputs have one owner. Findings return to their source package through append-only notes; do not mask stale/pending by finalizing again.

### Task A4-T25: Execute final mutants, full replay and independent D/high review

**Files:**
- Create on execution: `/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/checks/domain-sensitivity.json`
- Create on execution: `/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/audit-preflight.json`
- Create on execution: `/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/replay/full-valid/replay.json` and `/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/replay/full-removed-input/replay.json`
- Create on execution: `/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/revisao/independente.md`
- Create on execution: `/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/checks/review-findings.json`
- Create on execution: `/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/production-cell-mapeamento-v2/state/round-record.jsonl`

**Interfaces:**
- Consumes: full production artifacts and same frozen rubric/rubric hash, A1/A2 checkers.
- Produces: measured domain sensitivity, audit replay evidence and D/high findings with `reviewer_relation`, not owner acceptance.

- [ ] **Step 1: Fail acceptance controls before evidence**

Run domain sensitivity expecting complete caught coverage; refuse missing/escaped. Run full bundle preflight and record bytes before freeze. If removed input replay succeeds or original roots are used, block review with an instrument finding. Require reviewer identity absent initially: the checker's valid-review input rejects `reviewer_family:"S"` or missing `reviewer_relation`.

- [ ] **Step 2: Freeze full evidence and execute replay controls**

Freeze only referenced HEAD sources by root revision, explicitly allowed working deltas, actual inputs, all helpers/checkers/schemas/config and path resolver. Execute copy-only full replay valid exit 0 and source removal/instrument removal failures with no external fallback. Compute bundle digest and record all commands/logs/digests. Do not raise the byte budget after measuring; stop and report if the real corpus exceeds it. Use the concrete commands, each after its preceding command returned zero:

```bash
/u/u4w7/.venv/bin/python -B /tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/production-cell-mapeamento-v2/09-engine/audit_bundle.py \
  --cell-root /tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/production-cell-mapeamento-v2 \
  --mapping-root /tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2 \
  --preflight-output /tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/audit-preflight.json
/u/u4w7/.venv/bin/python -B /tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/production-cell-mapeamento-v2/09-engine/replay.py \
  --bundle /tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/audit-bundle \
  --output /tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/replay/full-valid/replay.json
/u/u4w7/.venv/bin/python -B /tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/production-cell-mapeamento-v2/09-engine/replay.py \
  --bundle /tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/replay/full-removed-input/bundle \
  --output /tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/replay/full-removed-input/replay.json
```

The first replay returns 0. Before the second, copy only that bundle and remove its manifest-designated source controlled by the test; the second returns 2 with no external fallback. Domain sensitivity uses the same A2-T18 command with full-production artifacts and preserves its result hash.

- [ ] **Step 3: Conduct independent D/high review and resolve mechanical findings**

Freeze the current rubric with validator `--freeze-rubric` only if this v2 cell has no existing real pin; replacing a real pin requires explicit owner reason, never automatic re-freeze. Reviewer family D/high receives raw maps, catalogs, graphs, manifests, run/pilot records and frozen rubric only. Record `reviewer_relation:"another family"` only after verifying route/family mapping, and record executor D/high in the round record.

The review produces findings and open notes against originating artifacts. `d-review-findings` emits v2 assertions for `uncovered_open_high_blocking lte 0`, with every open high/blocking note either addressed/fixed through new state lines or covered by a real owner decision. A stable open pending remains visible and blocks appropriate acceptance; it is never rewritten away.

- [ ] **Step 4: Rerun full finalization and all evidence checks after review**

Expected converged fingerprints, all domain mutants caught, valid/negative replay as above, all legacy/v2 tests/enforcer green. Before regenerating `/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/checks/domain-sensitivity.json` for full production, copy the A2 report to `/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/domain-sensitivity-history/A2.json` and append its digest and the full-production result digest to `/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/domain-sensitivity-history/index.jsonl`; never overwrite the only copy of an earlier report. If D finds a defect, fix at source through a new red/green mini-task and rerun review and replay; retain original review evidence.

- [ ] **Step 5: Independent closure review**

A separate engineering reviewer checks D/high identity/relation, rubric hash, raw-artifact basis, covered/open note semantics and final replay. No acceptance record is generated by reviewer, validator or producer.

### Task A4-T26: Generate factual comparison with baseline and keep owner acceptance separate

**Files:**
- Create: `/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/compare_results.py`
- Create: `/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/test_compare_results.py`
- Create on execution: `/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/production/comparison-data.json`
- Create on execution: `/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/comparison-v1-v2.md`
- User-owned only: `/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/owner/acceptance.json`

**Interfaces:**
- Consumes: frozen baseline metrics, 20 run records, production metrics, domain/replay/convergence records and independent review.
- Produces: mechanically sourced comparison with the ten sections required by specification §10.3 and explicit owner-acceptance state.

- [ ] **Step 1: Test fabricated/missing evidence rejection and source-linked comparison**

`compare_results.py` raises `ComparisonError` on missing prediction deviation explanation, 20-run matrix, required evidence path/hash, escaped mutant, unresolved final citation, lost eligible target, false pyitp edge or replay fallback. Positive fixture emits all ten sections; counts are read from evidence, not hard-coded as achieved. Historical raw rows 3 missing guides, 29 non-HEAD refs, 1250 initially missing global APIs, 1 duplicate id and 2 contradictory magnitudes remain explicitly `historical-raw` or `fixture/mutant`, never “baseline still broken”.

- [ ] **Step 2: Verify red against incomplete inputs**

Run comparison with baseline only. Expected failure saying structured run/production/review evidence is missing; no report with fake zeros. Save `A4-T26-before.log`.

- [ ] **Step 3: Implement evidence-linked comparison**

Write `production/comparison-data.json` linking each §9.6 row to baseline and actual artifact/hash. Generate `comparison-v1-v2.md` with: limitation/status, question and prediction id/deviations, arm/checkouts/provenance, 20-run table (pass/tokens/duration/exit/notes), aggregate per scenario/arm (passes of 5/min/median/max/sample variance), §9.6 criteria/evidence, false positives/manual divergence, controls/replay/mutants/convergence, D review and owner acceptance, mechanical verdict/limitations.

The report differentiates frozen baseline 10/10, 2422/2422, 1753+2 and eight old divergences from actual v2 denominators. It labels improvement defective→measured state, not “more is better”; token/cost gaps stay unknown and no speed claim appears. Owner acceptance is rendered `pending-user-decision` until the user independently creates the acceptance artifact; a validator exit zero does not change it. Generate only after the evidence validator accepts `comparison-data.json`:

```bash
/u/u4w7/.venv/bin/python -B /tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/compare_results.py \
  --baseline-metrics /tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/baseline-v1/metrics.json \
  --pilot-runs /tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/pilot/runs \
  --comparison-data /tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/production/comparison-data.json \
  --output /tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/comparison-v1-v2.md
```

- [ ] **Step 4: Validate report and final rollback-readiness**

Run `test_compare_results.py`, production suites and enforcer on the comparison script/test. Verify every local evidence link resolves to a real file with recorded digest and all acceptance checklist items point to executed records. Keep rollback snapshot/log list in `comparison-data.json`; rejected outputs remain `not-accepted` and no v1 content changes.

- [ ] **Step 5: Final review and handoff without automatic acceptance**

Final reviewer validates ten report sections, objective evidence per claim, exact scope/generalization and no fabricated result. Mechanical experiment success and owner acceptance are distinct; only the user may subsequently write `/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/owner/acceptance.json`. Save final diff and review verdict with no version-control write or remote operation.

---

## Self-review and coverage map

| Specification requirement | Implementing tasks |
| --- | --- |
| Structured measurements, dual legacy, scope/failure-first, numeric finite bounds, all v2 emitters | A1-T04, A2-T11B, A2-T13, A2-T14 |
| Single canonical policy; 8 old divergences and 370/370 new agreement | A1-T05, A1-T06, A2-T11 |
| External glob expansion, missing paths, containment, version substitution | A1-T07, A2-T10 |
| Convergence, default 3, oscillation, preserved exits and four dimensions | A1-T08, A2-T17 |
| Live domain mutants with valid baseline for every d-gate | A1-T09, A2-T18, A4-T25 |
| Scaffold v2, refusal to overwrite, v1 preservation | A2-T10, A3-T23 |
| Mapper done and early map/guide/catalog/handoff package | A2-T12, A2-T14 |
| External identity, static imports, no fake pyitp/local edge | A2-T13 |
| Zero-open coverage versus invalid real exclusion | A2-T14 |
| Bidirectional mapper/handoff/graph evidence attribution | A2-T15 |
| HEAD/working separation and tupi/global regression reference | A2-T16 |
| Integrator sole global owner and early handoff order | A2-T12, A2-T17 |
| Measured audit bundle, HEAD blobs, working allowlist, replay and removal | A2-T19, A2-T20, A4-T25 |
| 2 scenarios × 5 repetitions × 2 arms, metadata/grader/tokens/manual inspection | A0-T01, A0-T03, A3-T21, A3-T22 |
| Objective old/new gate before full production | A3-T23, A4-T24 |
| S/high production, D/high review, user-only acceptance and factual comparison | A4-T24, A4-T25, A4-T26 |
| Local reversible rollback with evidence and no repository write/remote operations | Global constraints plus every task closure |

## Plan-level final review checklist

- [ ] Every task has real file paths, producer/consumer interfaces, failing test reason and command, minimal implementation direction that names actual functions, pass/suite/enforcer checks, and diff+review closure.
- [ ] Every new schema gets a valid example, an ambiguous invalid example, missing-field test and closed unknown-field test; duplicates never silently select a winner.
- [ ] The numeric magnitudes 8/370, 370/370, 258+2, 1753+2, 10/10 are regression references and not universal current quotas; baseline raw metrics remain distinct from mutants and v2 measurements.
- [ ] Legacy v1 remains textual and accepted without new guarantees; only the eight intended content hashes change; no other fixture is updated to conceal regression.
- [ ] Audit replay includes source blobs by exact HEAD revision, explicit working deltas, instruments, resolver and manifest; no implicit fallback and measured bytes precede copies.
- [ ] No implementation task has a bare “add tests”, unnamed file, invented old function, unresolved dependency, incomplete action or hidden scope expansion.
- [ ] No step executes repository writes, remote publication or automatic owner acceptance.
