# Task Report: A2-T18 — Live domain mutants for every d-gate

Status: DONE — 6/6 executable gates, 16/16 mandatory live mutants caught, pending list empty.

## Result matrix

| Gate | Caught/declared | Escaped | Wrong defect | Checker mismatch | Instrument failure |
| --- | ---: | ---: | ---: | ---: | ---: |
| d-citation-resolution | 2/2 | 0 | 0 | 0 | 0 |
| d-coverage | 4/4 | 0 | 0 | 0 | 0 |
| d-dependency-evidence | 5/5 | 0 | 0 | 0 | 0 |
| d-diagram-consistency | 1/1 | 0 | 0 | 0 | 0 |
| d-review-findings | 1/1 | 0 | 0 | 0 | 0 |
| d-schema-validation | 3/3 | 0 | 0 | 0 | 0 |

Every one of the 16 baselines returned exit 0, `result:"pass"` and `defect:"none"` immediately
before its mutation. Each mutation then returned the documented exact exit/result/defect channel.
No d-gate premise was found non-executable, so there is no pending gate to report.

## Negative controls and evidence

- False-accept/no-op: escaped, exit 1. Wrong specific defect: escaped/`wrong-defect`, exit 1.
  Checker mismatch: escaped/`checker-mismatch`, exit 1. Forced mutation failure: instrument
  failure, exit 2. None was accepted as a catch or used to make the matrix green.
- Independent Draft-07/subset validation: zero errors and zero unsupported keywords. The
  independent check recomputed manifest, source, baseline, mutation, log and output hashes, and
  verified baseline → mutation → checker ordering. Report SHA-256:
  `b13458e639dcd4a56ecc089ffdf6d97d1aeed1f1480eebae056b2b248b899b79`.
- RED was observed first (`ModuleNotFoundError: domain_mutations`). The initial live matrix caught
  13/16 and exposed three real setup/detector defects; focused GREEN is now 12/12 tests. The 32
  documentary perturbations were not counted as live domain runs.
- Primary evidence:
  [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/checks/domain-sensitivity.json](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/checks/domain-sensitivity.json)
- Independent report:
  [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/sensitivity/A2-T18-independent.json](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/sensitivity/A2-T18-independent.json)
- Full verification index:
  [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A2-T18-checks.log](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A2-T18-checks.log)

## Regression and process checks

- Focused: 12 passed. Full real cell: 277 passed. Current core + root evaluation: 380 passed.
  Scaffold: 44 passed. Frozen legacy: 240 + 40 = 280 passed. Digest corpus: 7 passed.
- Enforcer: three files checked, zero violations. Evidence:
  [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A2-T18-enforcer.json](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A2-T18-enforcer.json)
- Diff and immutable fixture digest inventory:
  [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A2-T18.diff](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A2-T18.diff)
- Final residual-process scan returned `residual_processes=[]`.
- A2-T19 was not executed; no D review was written; no commit, push, tag or remote operation ran.
