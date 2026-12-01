# A3-T23 — Scaffold regeneration and scoped P8 calibration

Status: DONE for scaffold regeneration and authorization of a calibration candidate only.
A4 acceptance, improvement, full-map production and independent D/high review were not executed.

## Scope and owner decision

- Added a safe, optional `version-label` to the generic scaffold; existing destinations remain
  refused before staging.
- Objective authorization lives outside the frozen runner/grader. It requires P1–P8 support,
  complete matrix, zero structural disagreements, green legacy evidence and fresh regeneration.
- [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/production-cell-mapeamento-v2/state/owner-decisions.jsonl](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/production-cell-mapeamento-v2/state/owner-decisions.jsonl)
  records `calibration-production-for-p8`, `decided`, as the ledger's genesis record. Its
  `covers` contains only `mapeamento/v2/checks/coverage.json` and
  `mapeamento/v2/checks/citation-resolution.json`; record and ledger SHA-256 are
  `f665d6d9853b2f3c0984007df8f051b8b3f015b5f36c9705f0b7014f505b1bf2`.
- The closed schema has no `id`, `scope` or `metadata`; existing `name`, `blocks`, `covers` and
  `summary` fields carry the decision. `final-round-budget` and `production-exclusions` were not
  closed or restated.

## Regenerated and authorization artifacts

- [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/scaffold-regeneration/manifest.json](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/scaffold-regeneration/manifest.json):
  `status=pass`, v2 first run exit 0, second run exit 2 with unchanged bytes, six of six common
  instruments byte-identical and unchanged v1/baseline/final-v2 roots. SHA-256:
  `68cb754b458ae9a3f00eccadd6fb9b1e5bcc1291d3d918f5c153d779a161d55f`.
- [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/production-authorization.json](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/production-authorization.json):
  `status=blocked`, `A4_allowed=false`; P8 and the antecedent NO-GO still block objective A4.
- [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/calibration-authorization.json](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/calibration-authorization.json):
  candidate production is allowed solely for calibration. `A4_allowed=false`,
  `acceptance_allowed=false`, and full candidate stages remain required before
  `coverage-summary` measures the two authorized check results.
- [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/pilot/verdict.json](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/pilot/verdict.json):
  unchanged SHA-256 `fb92ba088da7434efa62b33e0cf79485cbceaba5141fe2dc4d0a103a07b2cd76`,
  with `status=blocked` and `A4_allowed=false`.

## Verification evidence

| Evidence | Measured result |
| --- | --- |
| [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A3-T23-before.log](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A3-T23-before.log) | RED: missing version option and absent authorization module |
| [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A3-T23-core.log](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A3-T23-core.log) | 406 passed, including determinism and generic scaffold |
| [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A3-T23-evaluation-focused.log](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A3-T23-evaluation-focused.log) | 60 passed, including authorization and real 370-source digest behavior |
| [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A3-T23-v2-cell.log](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A3-T23-v2-cell.log) | 309 passed; existing role/handoff/sensitive/review wiring retained |
| [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A3-T23-legacy-selected.log](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A3-T23-legacy-selected.log) | 279 passed, 1 A0-scoped deselection |
| [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A3-T23-self-tests.log](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A3-T23-self-tests.log) | Prediction schedule and 185 validator checks pass |
| [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A3-T23-closure-checks.log](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A3-T23-closure-checks.log) | ALL_CHECKS=PASS; missing evidence blocks without output |
| [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A3-T23-enforcer.json](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A3-T23-enforcer.json) | Four changed Python files, all rules including TEST-01, zero violations |
| [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A3-T23.diff](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A3-T23.diff) | Task-scoped source/artifact diff |
| [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A3-T23-process-cleanup.txt](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A3-T23-process-cleanup.txt) | `residual_processes=[]` |

## Limits and next gate

The candidate authorization does not convert the earlier NO-GO into PASS. Coverage and citations
must be produced by the separately authorized candidate run, measured again, and reviewed by an
independent D/high reviewer before any improvement or acceptance claim. No A4-T24/full-map run,
coverage/citation output, independent review, commit, push, tag or remote action occurred here.
