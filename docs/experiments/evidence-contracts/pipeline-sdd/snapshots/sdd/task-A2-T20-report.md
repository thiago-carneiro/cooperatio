# Task A2-T20 Report

Status: DONE

## Scope and destination

Implemented and executed only isolated small-fixture replay and negative controls. Added no A3 work, no D review, no commit, push, tag or remote operation, and regenerated no domain baseline. The A2-T19 bundle was preserved at [/tgdesenv/src/proj0/u4w7/home2/tmp/A2-T20-A2-T19-audit-bundle/audit-manifest.json](/tgdesenv/src/proj0/u4w7/home2/tmp/A2-T20-A2-T19-audit-bundle/audit-manifest.json).

- Current small bundle: [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/audit-bundle/audit-manifest.json](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/audit-bundle/audit-manifest.json)
- Positive record: [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/replay/valid/replay.json](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/replay/valid/replay.json)
- Source-removal record: [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/replay/removed-input/replay.json](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/replay/removed-input/replay.json)
- Checker-removal record: [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/replay/removed-checker/replay.json](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/replay/removed-checker/replay.json)

## Files changed

- Created [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/production-cell-mapeamento-v2/09-engine/replay.py](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/production-cell-mapeamento-v2/09-engine/replay.py): `BundlePathResolver`, full manifest verification, scrubbed replay commands, closed logs, exit 0/1/2 and explicit small-fixture coverage.
- Created [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/production-cell-mapeamento-v2/09-engine/test_replay.py](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/production-cell-mapeamento-v2/09-engine/test_replay.py): 13 behavior tests for copy-only replay, missing blob/checker, absolute/parent/undeclared paths, symlink escape, metadata-only input and schema closure.
- Modified [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/production-cell-mapeamento-v2/09-engine/audit_bundle.py](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/production-cell-mapeamento-v2/09-engine/audit_bundle.py): froze the two inventory-working sources required by the checker and completed the bundle-backed `SourceReader` interface without Git or original-tree fallback.
- Modified [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/production-cell-mapeamento-v2/08-validator/check_mapping.py](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/production-cell-mapeamento-v2/08-validator/check_mapping.py): added explicit `--source-bundle` selection and restored the inventory `working-tree` alias.
- Modified [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/production-cell-mapeamento-v2/05-contracts/assembly-manifest.schema.json](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/production-cell-mapeamento-v2/05-contracts/assembly-manifest.schema.json): rejected absolute and parent-escaping input paths.

## Exact replay results and counts

- Positive copy-only replay: **exit 0**, checker **exit 0**, `external_fallback_detected:false`; **7/7 citations verified**, **0 invalid documents across 6 schemas**, **1/1 eligible identity**, **0 findings**. Summary SHA-256: `1a68ffe9a95e6a7853f7a74ac71b945cd4b6ed578ccd75bbedd77da37299fdee`.
- Required-source removal: **exit 2**, `missing regular bundle file: sources/tupi/Include/api.h`, `commands:[]`; original trees remained available but could not supply the missing bytes.
- Checker removal: **exit 2**, `missing regular bundle file: cell/08-validator/check_mapping.py`, `commands:[]`.
- Shared declared `bundle_digest` in all three records: `0f85b0b42c799be1c04bf310b89508ea7ca52439e693a891cb7a1b7632bd4bdc`.
- Payload: **97 files, 876880 bytes** = 4 sources (2 HEAD + 2 working) + 93 working instruments/contracts/map inputs. Complete bundle: **100 files, 951093 bytes**, **0 symlinks**. Scope is explicitly `small-fixture`; full corpus replay is `not-ascertained`, never a 370/370 replay claim.

## Verification evidence

- RED and metadata-only controls: [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A2-T20-before.log](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A2-T20-before.log) and [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A2-T20-metadata-only-after.log](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A2-T20-metadata-only-after.log); the metadata-only shape fails explicitly with exit 2.
- Real execution: [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A2-T20-replay-execution.log](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A2-T20-replay-execution.log) — positive 0, source removal 2, checker removal 2.
- Focused suite: [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A2-T20-focused.log](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A2-T20-focused.log) — **63 passed**. Full top-level cell suite: [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A2-T20-after.log](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A2-T20-after.log) — **309 passed**. A0–A1 suites: [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A2-T20-a0-a1.log](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A2-T20-a0-a1.log) — **311 passed**. An initial overscope directory collection hit fixture-module name collisions, so the final explicit top-level invocation excluded fixture copies rather than changing tests.
- Python 3.9: [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A2-T20-python39.log](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A2-T20-python39.log) — AST/import and a real isolated replay both **exit 0** on Python 3.9.18.
- Independent regression: [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A2-T20-regression.json](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A2-T20-regression.json) — all assertions PASS and old-skill **44/44** frozen files match; SHA-256 `d374bba8f61678966a3f7c95d1dc6d18471803a6357efbc7069e25e519e52bb0`.
- Record checksums: valid `b5a50a8313db0d964bb2108ba975e6006a6e8feb0c45794b9cc60516b33d13d9`; source removal `77b56323534b5c6fac6c91f7ba9a4054e3f1e63088bd204c5017be11832389e5`; checker removal `a2f26da1b1ebf54c80166a9dee16b7b8967d6e9c4e592746cd42d0afeac9cf49`.
- Enforcer: [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A2-T20-enforcer.json](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A2-T20-enforcer.json) — all rules including TEST-01, **0 violations** on all four changed Python files.
- Task-only diff and implementation self-check: [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A2-T20.diff](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A2-T20.diff) and [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A2-T20-diff-checks.log](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A2-T20-diff-checks.log). No D review was written.
