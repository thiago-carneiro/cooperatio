# Task A2-T19 Report

Status: DONE

## Scope and destination

Implemented only the measured audit freezer, contracts, SourceReader working-mode normalization and A2 small-fixture freeze. No replay was executed; A2-T20 remains separate. No commit, push, tag or remote operation was performed.

- Bundle: [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/audit-bundle/audit-manifest.json](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/audit-bundle/audit-manifest.json)
- Preflight: [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/audit-preflight.json](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/audit-preflight.json)

## Files changed

- Created [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/production-cell-mapeamento-v2/09-engine/audit_bundle.py](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/production-cell-mapeamento-v2/09-engine/audit_bundle.py): two-phase measure-then-write, canonical digests, HEAD/working separation, regular-file freezer, logical roots and `BundleSourceReader`.
- Created [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/production-cell-mapeamento-v2/09-engine/test_audit_bundle.py](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/production-cell-mapeamento-v2/09-engine/test_audit_bundle.py): 19 behavior tests covering HEAD isolation, missing blobs, allowlist, budget, duplicates, raw bytes, symlink output, reader and schemas plus real-fixture preflight.
- Created [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/production-cell-mapeamento-v2/05-contracts/audit-manifest.schema.json](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/production-cell-mapeamento-v2/05-contracts/audit-manifest.schema.json) and [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/production-cell-mapeamento-v2/05-contracts/bundle-roots.schema.json](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/production-cell-mapeamento-v2/05-contracts/bundle-roots.schema.json): closed manifests and bundle-relative auxiliaries.
- Modified [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/production-cell-mapeamento-v2/08-validator/check_mapping.py](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/production-cell-mapeamento-v2/08-validator/check_mapping.py) and its test: v2 working records use `mode="working"` with the immutable base HEAD revision.
- Modified [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/production-cell-mapeamento-v2/02-canon.json](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/production-cell-mapeamento-v2/02-canon.json) and [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/production-cell-mapeamento-v2/05-contracts/02-canon.schema.json](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/production-cell-mapeamento-v2/05-contracts/02-canon.schema.json): configured `audit_bundle_byte_budget=268435456`; it is never increased implicitly.

## Measured result

- Pre-copy payload: **94 regular files, 857489 bytes**, fully measured before the bundle write; budget 268435456 bytes, no truncation and errors `[]`.
- Completed bundle: **97 regular files, 929563 bytes**, including `audit-manifest.json`, `audit-manifest.schema.json` and `bundle-roots.json`; symlinks: **0**.
- HEAD: **2 sources, 93 bytes**, read at `306c1e7bed9851f319a0b9cf348a6791d6e54cc6:pyitp.py` and `fc30525a444f9dd385e93e9f855d6ae06e85eeff:Include/api.h`; independent frozen-byte comparison found 0 errors.
- Working: **92 auxiliary/config/map-input files, 857396 bytes**, explicitly declared, revision metadata preserved as `unknown`. Working evidence sources: **0** in this small fixture. No whole checkout, cache, build or scratch tree was copied.
- Per-file closed schema: `id,kind,source_root,source_revision,path,bundle_path,mode,sha256,bytes`; `instrument_digests` and `working_deltas` are grouped separately. Valid examples pass; fabricated all-zero revision, missing required field and unknown field fail. Unknown instrument versions remain `unknown`.

## Verification evidence

- RED: [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A2-T19-before.log](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A2-T19-before.log) — missing `audit_bundle` and old `working-tree` mode failed for the intended reasons.
- AFTER: [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A2-T19-after.log](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A2-T19-after.log) — 50 focused/source tests passed; full production-cell suite **296 passed in 333.25s**.
- Python 3.9: [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A2-T19-python39.log](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A2-T19-python39.log) — compile/import smoke passed. The installed Python 3.9 has no pytest (`No module named pytest`), so the required `/u/u4w7/.venv/bin/python -B -m pytest -p no:cacheprovider` suites ran with LC_ALL=C on the available pytest environment (3.12.1).
- Independent checks: [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A2-T19-checks.log](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A2-T19-checks.log) — schemas, exact bytes/counts, HEAD mirrors, regular files and declared payloads PASS; all **118 baseline-v1** records and **44 old-skill originals** match their frozen SHA manifests. A separate probe found only 9 generated cache additions in the old-skill tree, with 0 original changes and 0 non-cache additions: [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A2-T19-checks-initial-old-skill-cache.log](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A2-T19-checks-initial-old-skill-cache.log).
- Enforcer: [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A2-T19-enforcer.json](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A2-T19-enforcer.json) — all four changed Python files checked with all rules including TEST-01, **0 violations**.
- Task-only diff and review: [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A2-T19.diff](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A2-T19.diff) and [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A2-T19-diff-checks.log](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A2-T19-diff-checks.log).
