# Validator sensitivity

validator sha256: 7c8e358acea1b13230d445829d875a449127d66dc7c441bb138b634a4740432e
gates sha256: 018b8ddbb1d2d415c19a563260cc07aa347e90bc249b272f31783ee0748e2c6a
canon sha256: 236bfbef17a6c2473ccffa24f2206d36e8e9866a4f17c877bcbfad32c32ddd75
map sha256: d28a2f324fe9713f03f93907af5e36d9319d94ebb9d2996168ac6865c36231ac
perturbations: 32 (forbidden-word inserted, absolute-path inserted, html-comment inserted, unbacked-efficacy inserted, brief-canon-link broken, inventory-decides deleted, mapper-decides deleted, dependency-decides deleted, verifier-decides deleted, integrator-decides deleted, reviewer-decides deleted, inventory-canon broken, mapper-canon broken, dependency-canon broken, verifier-canon broken, integrator-canon broken, reviewer-canon broken, inventory-html inserted, mapper-html inserted, dependency-html inserted, verifier-html inserted, integrator-html inserted, reviewer-html inserted, engine-forbidden-word inserted, engine-html inserted, missing-command-path inserted, gate-map-divergence inserted, unjustified-limit inserted, schema-version broken, artifact-ownership duplicated, rubric-changed after-freeze, untracked-note-state inserted)
case sha256: none

Generated artifact (summary, not a new `sensitivity.py` execution).
Generic source: `/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/production-cell-mapeamento/08-validator/sensitivity.md`
Generic source sha256: f63937ccb632ce974b92db243beeb82626db178d9878243496995183c4bd2e20
Generic source validator sha256: 30ec719ed250cd70922f6e99284add165f715e1d106f73410c1ab0f4b46cb32f
Generic source git revision: not recorded in the preserved report.
The 32 generic rows below are preserved verbatim from that source. The current validator,
gates, canon and map identities in the header were recomputed for compatibility; they do
not assert that the current validator executed the generic matrix.

| Perturbation | Document | Expected gate | Result |
| --- | --- | --- | --- |
| forbidden-word inserted | `00-brief.md` | `p-terms` | caught |
| absolute-path inserted | `00-brief.md` | `p-anonymity` | caught |
| html-comment inserted | `00-brief.md` | `p-form` | caught |
| unbacked-efficacy inserted | `00-brief.md` | `p-efficacy-mark` | caught |
| brief-canon-link broken | `00-brief.md` | `p-canon-link` | caught |
| inventory-decides deleted | `04-roles/inventory-cartographer.md` | `p-card` | caught |
| mapper-decides deleted | `04-roles/library-mapper.md` | `p-card` | caught |
| dependency-decides deleted | `04-roles/dependency-analyst.md` | `p-card` | caught |
| verifier-decides deleted | `04-roles/evidence-verifier.md` | `p-card` | caught |
| integrator-decides deleted | `04-roles/integrator.md` | `p-card` | caught |
| reviewer-decides deleted | `04-roles/independent-reviewer.md` | `p-card` | caught |
| inventory-canon broken | `04-roles/inventory-cartographer.md` | `p-canon-link` | caught |
| mapper-canon broken | `04-roles/library-mapper.md` | `p-canon-link` | caught |
| dependency-canon broken | `04-roles/dependency-analyst.md` | `p-canon-link` | caught |
| verifier-canon broken | `04-roles/evidence-verifier.md` | `p-canon-link` | caught |
| integrator-canon broken | `04-roles/integrator.md` | `p-canon-link` | caught |
| reviewer-canon broken | `04-roles/independent-reviewer.md` | `p-canon-link` | caught |
| inventory-html inserted | `04-roles/inventory-cartographer.md` | `p-form` | caught |
| mapper-html inserted | `04-roles/library-mapper.md` | `p-form` | caught |
| dependency-html inserted | `04-roles/dependency-analyst.md` | `p-form` | caught |
| verifier-html inserted | `04-roles/evidence-verifier.md` | `p-form` | caught |
| integrator-html inserted | `04-roles/integrator.md` | `p-form` | caught |
| reviewer-html inserted | `04-roles/independent-reviewer.md` | `p-form` | caught |
| engine-forbidden-word inserted | `09-engine/README.md` | `p-terms` | caught |
| engine-html inserted | `09-engine/README.md` | `p-form` | caught |
| missing-command-path inserted | `03-artifacts.json` | `p-references` | caught |
| gate-map-divergence inserted | `06-gates.md` | `p-references` | caught |
| unjustified-limit inserted | `06-gates.md` | `p-limit` | caught |
| schema-version broken | `05-contracts/acceptance-record.schema.json` | `p-contract-shape` | caught |
| artifact-ownership duplicated | `03-artifacts.json` | `p-declared` | caught |
| rubric-changed after-freeze | `07-rubric.md` | `p-frozen-rubric` | caught |
| untracked-note-state inserted | `state/notes-status.jsonl` | `p-notes` | caught |

Caught 32 of 32.
Noisy: 0 of 32.
Pairs covered: 38 of 190.
Pair accounting: 32 generic (document, gate) pairs plus 6 covered
domain-gate families, whose specific evidence is reported separately below.

## Domain sensitivity — separate existing evidence

Domain source: `/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/checks/domain-sensitivity.json`
Domain source sha256: b13458e639dcd4a56ecc089ffdf6d97d1aeed1f1480eebae056b2b248b899b79
Domain manifest sha256: e3dcd96e43c7bf11d2dff30fedae818dc852b6a8922baad053231e16d7e1e9e4
Domain source git revision: not recorded in the domain result.
Every observed result below retains the source result `caught` and reason
`specific-defect-observed`; the summary uses "captured" to keep it separate from the 32
generic rows counted above.

| Mutant | Expected gate | Specific defect | Result |
| --- | --- | --- | --- |
| guide-missing | `d-coverage` | `guide-missing` | captured |
| generated-reference-outside-head | `d-citation-resolution` | `generated-reference-outside-head` | captured |
| duplicate-api-id | `d-schema-validation` | `duplicate-api-id` | captured |
| unitary-magnitude | `d-coverage` | `two-missing-required-measurements` | captured |
| nonutf8-digest-divergence | `d-citation-resolution` | `nonutf8-digest-divergence` | captured |
| owner-exclusion-open | `d-coverage` | `owner-exclusion-open` | captured |
| owner-exclusion-no-cover | `d-coverage` | `owner-exclusion-no-cover` | captured |
| unsupported-edge | `d-dependency-evidence` | `unsupported-edge` | captured |
| reversed-edge | `d-dependency-evidence` | `reversed-edge` | captured |
| pyitp-local-false-edge | `d-dependency-evidence` | `pyitp-local-false-edge` | captured |
| diagram-node-missing | `d-diagram-consistency` | `diagram-node-missing` | captured |
| review-high-open | `d-review-findings` | `review-high-open` | captured |
| schema-unknown-field | `d-schema-validation` | `schema-unknown-field` | captured |
| handoff-orphan | `d-dependency-evidence` | `handoff-orphan` | captured |
| handoff-graph-invented | `d-dependency-evidence` | `handoff-graph-invented` | captured |
| working-outside-allowlist | `d-schema-validation` | `working-outside-allowlist` | captured |

Captured 16 of 16.
Escaped: 0; instrument failures: 0;
baseline failures: 0; uncovered gates: [].

## P8 semantics — deliberately not merged

| Evidence family | Ratio | Scope |
| --- | --- | --- |
| Historical pilot, scenario 2, new arm | 0/5 | Preserved blocked historical result; A4_allowed=false |
| Previous single current-candidate observation | 1/1 | One observation, not a five-run recalculation |
| Current recalculation, scenario 2, new arm | 5/5 | Five recorded repetitions with empty P8 flags |

P8 semantics source: `/tgdesenv/src/proj0/u4w7/home2/tmp/orquestra--cf7766d0/20261203-ses_dd16/onda-6/out/p8-recalculation-result.json`
P8 semantics source sha256: 0ea3debc87f00282f2839789ebb99b0a9d2bbb4045245c2e9a220b8b2e310d31
No final_GO_produced, complete_consistent or owner-acceptance claim is inferred.
The combined generic/domain pair coverage is 20%, below the 25% gate floor.
