# Task A1-T08 — convergent, bounded, state-preserving finalization

Status: DONE. Escopo limitado a A1-T08; A1-T09 não foi iniciada e nenhuma revisão independente D foi criada. Nenhum commit, push, tag ou operação remota ocorreu.

## Arquivos e contrato

- Criado [/tgdesenv/src/proj0/u4w7/src/cooperatio/02-reflexive-application/80-validator/finalization.py](/tgdesenv/src/proj0/u4w7/src/cooperatio/02-reflexive-application/80-validator/finalization.py): `FinalizationResult`, `FinalizationError`, loop por callbacks, histórico completo e `finalization_record`.
- Criado [/tgdesenv/src/proj0/u4w7/src/cooperatio/02-reflexive-application/80-validator/test_finalization.py](/tgdesenv/src/proj0/u4w7/src/cooperatio/02-reflexive-application/80-validator/test_finalization.py): 17 comportamentos de ordem, convergência, exits, limite, oscilação, estado e schema fechado.
- Criado [/tgdesenv/src/proj0/u4w7/src/cooperatio/02-reflexive-application/05-contracts/finalization.schema.json](/tgdesenv/src/proj0/u4w7/src/cooperatio/02-reflexive-application/05-contracts/finalization.schema.json): contrato Draft-07 fechado, compatível com o subset do validator, incluindo quatro componentes de fingerprint e quatro dimensões separadas.

Cada ciclo executa exatamente `rebuild_domains → refresh_manifest → full validator → fingerprint(exit)`. Repete somente após escrita ou mudança de fingerprint e converge apenas com fingerprint idêntico ao ciclo anterior e ambos os generators sem escrita. Não escolhe melhor ciclo nem altera freshness, promoção ou pending do adaptador.

## Limites e comportamentos

- Emissão + refresh + estado estável: converge em **2 ciclos**, exit 0.
- Estados estáveis com hashes idênticos preservam exit 1/high e exit 4/pending, inclusive `stale`, `proposed` e as dimensões de auditoria anteriores.
- Inputs A/B/C com escrita em todos os ciclos: **exatamente 3 ciclos**, `reason="iteration-limit"`, exit 2.
- Fingerprints A→B→A: para no terceiro ciclo com `reason="oscillation"`, exit 2, sem escolher A anterior como melhor estado.
- `max_iterations=1`: um único ciclo completo e limite registrado; zero, negativo, bool, float, string e `None` falham antes de qualquer callback.
- O schema rejeita ausência de `cycles`, não convergência rotulada como convergente e campos desconhecidos. Não há métrica ou estado `unknown` inventado. Telemetria de tokens/custo não foi instrumentada nesta task: **unknown**, não zero.

## RED e GREEN

- RED esperado: `ModuleNotFoundError: No module named 'finalization'`, 0 testes coletados, exit 2. Evidência: [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A1-T08-before.log](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A1-T08-before.log).
- GREEN focado: **17 passed**, exit 0. [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A1-T08-focused.log](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A1-T08-focused.log).
- GREEN current/core: finalization + path resolution + domain results + content identity + validator: **341 passed**, exit 0. [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A1-T08-after.log](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A1-T08-after.log).
- GREEN scaffold: **42 passed**. [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A1-T08-scaffold.log](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A1-T08-scaffold.log). Evaluation: **18 passed**. [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A1-T08-evaluation.log](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A1-T08-evaluation.log).
- GREEN old-skill congelado: **279 passed, 1 deselected**. O primeiro run com os 280 testes falhou somente pela fixture C004 externa ausente, contratada em `OLD_SUITE_EXCLUSION`; a evidência foi preservada em [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A1-T08-legacy-external-fixture-red.log](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A1-T08-legacy-external-fixture-red.log). Rerun verde: [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A1-T08-legacy.log](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A1-T08-legacy.log).
- Self-test: **185 checks**, exit 0. [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A1-T08-self-test.log](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A1-T08-self-test.log). Smoke real em Python 3.9.18: 2 ciclos, exit 4 preservado. [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A1-T08-python39-smoke.log](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A1-T08-python39-smoke.log).

## Verificação final

- Enforcer completo nos dois Python, com `TEST-01`: ambos `checked`, **zero violações**. [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A1-T08-enforcer.json](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A1-T08-enforcer.json).
- Checks independentes: suites, schema, convergência, auditoria com hashes iguais, limite 3, enforcer, frozen old-skill 44/44 e baseline 118/118 inalterados, diff isolado e ausência de A1-T09; exit 0. [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A1-T08-checks.log](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A1-T08-checks.log). Uma falha inicial no predicado do próprio check (colisão de substring entre os nomes dos dois Python) foi preservada em [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A1-T08-checks-red.log](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A1-T08-checks-red.log); não houve alteração de produto.
- Diff dos três novos arquivos, cada um via `git diff --no-index` com conteúdo não vazio: [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A1-T08.diff](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A1-T08.diff). Status: [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A1-T08-status.log](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A1-T08-status.log).
