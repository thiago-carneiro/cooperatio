# Task A1-T04 — structured domain-result v2

Status: DONE. Escopo limitado a A1-T04; A1-T05 não foi iniciada. Nenhum commit, push, tag ou operação remota ocorreu.

## TDD e verificação

- RED: `domain_results` ausente (`ModuleNotFoundError`) e sete integrações falharam pelos comportamentos v2/compatibilidade ausentes, incluindo `domain-assertions` desconhecido; a oitava passou pelo motivo antigo esperado. Evidência: [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A1-T04-before.log](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A1-T04-before.log).
- GREEN focused: 48 passed. Evidência: [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A1-T04-focused.log](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A1-T04-focused.log).
- GREEN current: 327 passed em domain results, validator e scaffold. Evidência: [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A1-T04-after.log](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A1-T04-after.log).
- GREEN frozen old-skill: 279 passed, 1 deselected (fixture externa já contratada). Evidência: [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A1-T04-old-skill.log](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A1-T04-old-skill.log).
- Self-test do validator: 185 checks, preservando ordem e contagem após decomposição FUNC-01. Evidência: [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A1-T04-self-test.log](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A1-T04-self-test.log).

## Contrato implementado

- `format_version: "2"`, sete campos fechados obrigatórios, measurements por `(name, scope)`, unidade, operadores `eq/ne/lt/lte/gt/gte` e limites numéricos finitos; bool, NaN e infinito são rejeitados.
- Assertions externas por gate, sem lista vazia, duplicatas, chaves JSON repetidas ou fallback textual; mudança da configuração torna o resultado stale por digest.
- Avaliação scope-first/failure-first, ausências agregadas, duplicatas sem first/last-wins, texto humano derivado e builder sem veredito fornecido pelo caller.
- Relatório com `structured-v2` e `legacy-textual`; v1 conserva exatamente a função `contradiction_hits`, sua parametrização de testes e o ramo v1 do schema.

## Arquivos da task

- [/tgdesenv/src/proj0/u4w7/src/cooperatio/02-reflexive-application/80-validator/domain_results.py](/tgdesenv/src/proj0/u4w7/src/cooperatio/02-reflexive-application/80-validator/domain_results.py): novo módulo de measurements, assertions, builder, modos e JSON estrito.
- [/tgdesenv/src/proj0/u4w7/src/cooperatio/02-reflexive-application/80-validator/test_domain_results.py](/tgdesenv/src/proj0/u4w7/src/cooperatio/02-reflexive-application/80-validator/test_domain_results.py): matriz executável dos contratos §3.2.
- [/tgdesenv/src/proj0/u4w7/src/cooperatio/02-reflexive-application/05-contracts/domain-assertions.schema.json](/tgdesenv/src/proj0/u4w7/src/cooperatio/02-reflexive-application/05-contracts/domain-assertions.schema.json): contrato externo fechado.
- [/tgdesenv/src/proj0/u4w7/src/cooperatio/02-reflexive-application/05-contracts/domain-assertions.json](/tgdesenv/src/proj0/u4w7/src/cooperatio/02-reflexive-application/05-contracts/domain-assertions.json): exemplo válido com três assertions.
- [/tgdesenv/src/proj0/u4w7/src/cooperatio/02-reflexive-application/05-contracts/domain-result.schema.json](/tgdesenv/src/proj0/u4w7/src/cooperatio/02-reflexive-application/05-contracts/domain-result.schema.json): dual version com `oneOf` e ramos fechados.
- [/tgdesenv/src/proj0/u4w7/src/cooperatio/02-reflexive-application/80-validator/validator.py](/tgdesenv/src/proj0/u4w7/src/cooperatio/02-reflexive-application/80-validator/validator.py): loading dual, freshness, relatório, duplicatas e mini-schema; dívidas FUNC-01 decompostas sem alterar comportamento.
- [/tgdesenv/src/proj0/u4w7/src/cooperatio/02-reflexive-application/80-validator/test_validator.py](/tgdesenv/src/proj0/u4w7/src/cooperatio/02-reflexive-application/80-validator/test_validator.py): integração v2/v1, duplicatas, stale e malformed exit 2.

## Evidência final

- Enforcer: quatro arquivos Python `checked`, zero violações. [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A1-T04-enforcer.json](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A1-T04-enforcer.json).
- Diff de 61.559 bytes, sete arquivos e quatro blocos `--no-index` não vazios: [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A1-T04.diff](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A1-T04.diff).
- Checks finais com identidade v1, contagens e contratos: [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A1-T04-checks.log](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A1-T04-checks.log).
- Status limitado aos arquivos da task mais docs preexistentes: [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A1-T04-status.log](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A1-T04-status.log).
- Nenhum `A1-T04-review.json` foi produzido: a revisão independente permanece para revisor externo, não para o produtor.
