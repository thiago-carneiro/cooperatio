
## A4-T24 — controlled close: incomplete calibration candidate

- Finish state: `FAILED_INCOMPLETE_PENDING`; production A4 not accepted; `acceptance_allowed=false`; no final improvement proof.
- Actual production: 0/10 maps, 0/10 guides and 0/10 catalogs. All ten targets remain unfinished. No `production/preflight.json`, coverage or citation-resolution result was created.
- Real partial code evidence: [production_preflight.py](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/production_preflight.py) plus [tests](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/test_production_preflight.py), 6 passed. Mapper provenance work is not complete: 31 passed/3 failed in [log](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A4-T24-mapper-provenance-tests.log).
- Budget: additional cap 60000 tokens; `consumed_additional_tokens=unknown` because per-source input+output telemetry was unavailable. `stopped_by_token_budget=false`; close was owner-requested before measured exhaustion.
- Current team state manifest: [calibration-candidate.json](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/calibration-candidate.json), 197 files, sha256 `fef732070952c15a02894ed9ff3fdeff16a85637314aa3274484510a8885d61a`; complete/consistent=false.
- Entry document: [README.md](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/README.md). Closure: [A4-T24-closure.json](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A4-T24-closure.json). Readonly evidence: [status](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A4-T24-status.log) and [diff](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A4-T24.diff).
- Residual producer processes: zero; no kills. Old blocked pilot verdict preserved unchanged. No commit/push/tag/remote and no A4-T25/A4-T26.
