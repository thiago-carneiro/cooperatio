# A3-T21 — Real old/new runners and objective aggregate grading

Status: DONE for implementation and verification only; the 20-run pilot, A3-T22, A4,
independent D review, owner acceptance and production authorization were not executed.

## Scope and implementation

- [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/run_arm.py](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/run_arm.py)
  selects only the immutable old-skill plus read-only v1 cell for `old`, or the current v2
  cell for `new`. Every observation is a fresh process with its own cwd, scrubbed `LC_ALL=C`
  environment, absolute argv, captured log/hash and process id.
- Real probes cover structured measurements, canonical digest, existing/missing globs,
  domain mutants, static imports, owner exclusion, HEAD/working provenance, finalization,
  mapper, handoff and isolated replay/removal. The domain behavior is re-executed with one
  live mutant per run; full-matrix totals use the A2 regression manifest permitted by §9.2.
- Run output refuses reuse and source-tree destinations. Inputs/code are hashed before and
  after execution. Timeouts kill the whole process group; malformed hook output and identity
  changes become recorded instrument failures, not silent passes. Tokens/cost remain
  `unknown` when unavailable.
- `evaluate.py execute --protocol ... --output-root ...` dispatches the frozen alternating
  schedule through `run_one`; no model run was performed in A3-T21.
- `pilot_gate.py` grades raw observations for every applicable P1–P8, recomputes run and
  aggregate flags instead of trusting self-reported passes, requires the exact 20-slot
  matrix, retains replacements/history, computes descriptive dispersion without speed
  ratios, and blocks every contracted structural regression.

## Objective flags

Implemented categories include `old-defect-absent`, `new-mutant-escaped`,
`false-pyitp-local-edge`, coverage/citation/handoff regression,
`valid-control-false-positive`, replay/fallback failure, legacy regression, instrument
failure, incomplete matrix/findings/inspection and structural manual flags
(`false-import-match`, `false-citation-match`, `scope-misclassification`).

## TDD evidence

- Initial RED: collection error for missing `pilot_gate` in
  [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A3-T21-before.log](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A3-T21-before.log).
- Additional observed RED cycles: execute adapter absent (1 failed), old structured probe
  wrong comparison (1 failed/5 passed), aggregate/template cases (3 failed/16 passed), full
  domain timeout (1 failed), and incomplete handoff fixture (1 failed). Each was fixed and
  re-executed; the before logs were not rewritten.
- Final evaluation suite: **50 passed in 86.81 s**, in
  [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A3-T21-after.log](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A3-T21-after.log).
- Current v2 suite: **309 passed in 404.28 s**, in
  [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A3-T21-v2-after.log](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A3-T21-v2-after.log).
- Current core + scaffold: **405 passed in 210.98 s**, in
  [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A3-T21-core-after.log](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A3-T21-core-after.log).
- Frozen old suite: first attempt **279 passed, 1 failed** solely because the deliberately
  scoped snapshot lacks external `instances/004`; A0's frozen exclusion then produced
  **279 passed, 1 deselected**, in
  [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A3-T21-old-after-selected.log](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A3-T21-old-after-selected.log).
- Real scenario 1 succeeds structurally for both arms. Real old scenario 2 reproduces its
  defects with valid controls preserved. New scenario 2 preserves valid controls and
  honestly remains `run_pass=false` while full v2 coverage/citations are `unknown`; this is
  not represented as a successful pilot.

## Aggregate proof (synthetic only)

- [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A3-T21-objective-summary-proof.json](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A3-T21-objective-summary-proof.json):
  order-insensitive 20-record aggregate, 5 passes per scenario/arm, unknown token statistics,
  min/median/max and sample variance, no speedup/ratio fields.
- [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A3-T21-verdict-proof.json](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A3-T21-verdict-proof.json):
  synthetic passing control only; not a pilot result.
- [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A3-T21-aggregate-proof.log](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A3-T21-aggregate-proof.log)
  identifies the source as `synthetic-fixtures-only`.

## Contracts and review evidence

- Updated `answer-key.json` metadata and created both frozen scenario manifests plus manual
  inspection template/schema and objective-summary schema under
  [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/).
- Added single-owner artifact records for protocol, old manifest, scenarios, runs, objective
  grading, manual inspection, comparison, rubric review, replay and log manifest in
  [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/production-cell-mapeamento-v2/03-artifacts.json](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/production-cell-mapeamento-v2/03-artifacts.json);
  evaluation roots/layout live in its sibling `layout.json`.
- Enforcer checked all six changed Python modules with zero violations; consolidated record:
  [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A3-T21-enforcer.json](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A3-T21-enforcer.json).
- Actual per-file untracked diff (3001 lines):
  [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A3-T21.diff](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A3-T21.diff).
  Repository/ignored-path status:
  [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A3-T21-status.txt](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A3-T21-status.txt).
- Process cleanup: `residual_processes=[]` in
  [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A3-T21-process-cleanup.txt](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A3-T21-process-cleanup.txt).

No A3-T21 review verdict was authored; independent D/high review remains external.
