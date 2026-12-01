# Relatório — A2-T11B

Status: DONE

## Escopo entregue

- Os emitters `d-citation-resolution`, `d-schema-validation`, `d-coverage`, `d-diagram-consistency`, `d-review-findings` e o writer inventory-local de schema agora constroem exclusivamente `format_version: "2"` via `build_domain_result`; nenhum deles retorna `contract_version` ou decide pelo texto `magnitude`/`limit`.
- As assertions externas em [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/production-cell-mapeamento-v2/05-contracts/domain-assertions.json](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/production-cell-mapeamento-v2/05-contracts/domain-assertions.json) fixam, para todas essas gates, escopo `declared-static-mapping`, nomes, units, operador `lte` e bound 0. O arquivo integra os inputs medidos com sha256; o schema do arquivo foi validado sem violações.
- Mapping, inventory e diagramas reutilizam os mesmos accessors de assertions/measurements. Denominadores (`eligible_identities`, `accounted_identities`, `citations_observed`, `schema_documents`, `graph_nodes`, `graph_edges`) são informacionais, sem comparison, e não podem substituir falhas obrigatórias.
- O novo checker em [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/production-cell-mapeamento-v2/08-validator/check_review_findings.py](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/production-cell-mapeamento-v2/08-validator/check_review_findings.py) lê última linha por nota/decisão, cobertura exata `notes:<n>`, e mede somente `high|blocking` abertas sem `decided`. Arquivo malformado, ledger ausente ou status high ausente é exit 2; uma falha medida é exit 1 com o count preservado.
- `d-dependency-evidence` não tem emitter nesta tarefa e permanece para A2-T13; a extensão semântica de coverage/completed packages permanece para A2-T12/A2-T14. O censo AST encontrou apenas os emitters cobertos e o novo review; nenhum emitter adicional ficou silenciosamente de fora.
- Compatibilidade Python 3.9: `zip(strict=...)` foi substituído após a checagem de comprimento idêntica em mapping, e writes que usavam `Path.write_text(newline=...)` passaram a `path.open(..., newline=...)` em `check_diagrams`/`assembly`. São mudanças mecânicas sem alteração de conteúdo, necessárias para as suites vizinhas exigidas em Python 3.9.

## Medidas exemplares e contrato

- Citação: `unresolved_citations` (citation), `failed_claims` (claim), `missing_guides` (guide). Fixture falha = 1/1/1 e `result=fail`.
- Schema: `invalid_documents` (document), `unknown_fields` (field). Mapping falha = 3/1; inventory falha = 1/2.
- Coverage: `unexplained_eligible` (identity), `incomplete_packages` (package), `invalid_owner_exclusions` (exclusion). Fixture falha = 1/2/3.
- Diagramas: `divergent_ids` (id), `divergent_edges` (edge), `stale_images` (image). Fixture falha = 1/1/1; review `uncovered_open_high_blocking` (note) = 1.
- Fixtures legadas v1 de todas as cinco famílias continuam aceitas como `legacy-textual`, sem `format_version` e sem measurements. Reversão estrutural e edição de magnitude/limit não mudam verdict nem freshness em v2; remoção de duas medidas dispara `DomainResultError`, cuja conversão a exit 2 da fronteira também continua coberta pela suíte A1.

## Evidência RED/GREEN

- RED: [A2-T11B-before.log](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A2-T11B-before.log) = 5 failed, 4 passed, 14 errors; review collector ausente em [A2-T11B-review-before.log](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A2-T11B-review-before.log). O snapshot anterior confirma cinco resultados `contract_version=1`, sem measurements, e review ausente em [A2-T11B-old-format-before.log](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A2-T11B-old-format-before.log).
- GREEN focado: [A2-T11B-after.log](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A2-T11B-after.log) = 24 passed; [A2-T11B-review-after.log](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A2-T11B-review-after.log) = 11 passed. Célula completa: [A2-T11B-cell-validator.log](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A2-T11B-cell-validator.log) = 123 passed e [A2-T11B-cell-engine.log](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A2-T11B-cell-engine.log) = 12 passed.
- Shared/A1/scaffold/avaliação: [A2-T11B-current.log](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A2-T11B-current.log) = 438 passed, incluindo os testes correntes de scaffold e os 19 de avaliação. Legada: [A2-T11B-legacy.log](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A2-T11B-legacy.log) = 293 passed, 1 deselected (o registro histórico C004, mesmo protocolo prévio). Self-tests: [A2-T11B-self-test.log](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A2-T11B-self-test.log) = 185 checks no core e 185 na célula.
- Corpus hash: [A2-T11B-corpus.log](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A2-T11B-corpus.log) = 1 passed; recorded/read 370/370, non-UTF-8 8, old divergences 8, three-way 0, historical changes 8, read/validation errors 0.
- Todas as execuções pytest finais usaram Python 3.9.18, `LC_ALL=C` e `--basetemp` sob `/tgdesenv/src/proj0/u4w7/home2/tmp`.

## Verificações e diff

- Enforcer completo, incluindo TEST-01: [A2-T11B-enforcer.json](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A2-T11B-enforcer.json), dez arquivos Python, zero violações.
- Diff limitado a onze arquivos: [A2-T11B.diff](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A2-T11B.diff). Reverse-apply dry run exit 0 em [A2-T11B-diff-checks.log](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A2-T11B-diff-checks.log).
- Frozen e censo: [A2-T11B-checks.log](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A2-T11B-checks.log), 118 arquivos v1 e 44 old-skill sem alterações; hashes-chave antes/depois idênticos em [A2-T11B-frozen-before.txt](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A2-T11B-frozen-before.txt) e [A2-T11B-frozen-after.txt](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A2-T11B-frozen-after.txt).
- Não houve rerun do mapper completo nem emissão demo fake: o material de mapeamento continua confinado a `evaluation/`; fixtures reais exercitaram cada emitter e ausência de ledger é exit 2. Não foram escritos resultados em checkouts/células congelados.

Nenhum commit, push, tag, acesso remoto ou revisão D foi realizado. Nenhum processo de teste ficou em background.
