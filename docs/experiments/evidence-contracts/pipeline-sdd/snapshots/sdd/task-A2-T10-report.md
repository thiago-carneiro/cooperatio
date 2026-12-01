# Relatório — A2-T10

Status: DONE

## Escopo entregue

- Célula criada somente em `/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/production-cell-mapeamento-v2`.
- O scaffold passou a distribuir os cinco helpers A1, cinco contratos associados e as chaves `domain-assertions` e `finalization-max-iterations`.
- Qualquer destino preexistente, inclusive vazio, é recusado antes do staging. A suíte de falha durante build continua verde e não deixa célula parcial ou staging residual.
- O validator recebeu apenas a integração da chave `finalization-max-iterations`, exigida para que o layout emitido passe no seu próprio teste de chaves conhecidas.
- A célula v2 foi especializada a partir da v1, com seis roles, schemas especializados, raiz `../mapeamento/{version}`, `version-label: v2` e seis domain-results explícitos.

## Evidência RED/GREEN

- RED: `/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A2-T10-before.log` — 2 falhas esperadas: helpers/layout ausentes e diretório vazio aceito; exit 1.
- GREEN atual: `A2-T10-after.log` — 361 passed; exit 0.
- Scaffold: `A2-T10-scaffold-tests.log` — 44 passed; exit 0.
- Célula v2: `A2-T10-v2-tests.log` — 98 passed; exit 0.
- Legada: `A2-T10-legacy.log` — 279 passed, 1 deselected; exit 0.
- Self-tests core e v2: `A2-T10-self-test.log` — 185 checks em cada; exit 0.
- Enforcer: `A2-T10-enforcer.json` — três arquivos, TEST-01 ativa, zero violações.

## Verificações finais

- A célula contém 62 arquivos, sem cache de teste. Helpers e schemas A1 têm bytes idênticos ao core e imports isolados passam.
- Segunda execução do scaffold: exit 2; SHA-256 de todos os arquivos inalterado; nenhum staging residual (`A2-T10-no-overwrite.log`).
- Os 29 artifacts têm schemas declarados presentes e todos os paths/globs resolvem sob as safe roots; `mapeamento/v2` continua contendo somente `evaluation/`.
- O manifesto atual de v1 coincide com A0: 118 arquivos (78 célula, 40 mapa). O old-skill coincide com A0: 44 arquivos.
- Nenhum mapa, resultado de check, revisão ou acceptance foi gerado em `mapeamento/v2`; nenhuma produção A3 foi executada.
- v1, map v1, baseline-v1 e old-skill não foram alterados. Não houve commit, push, tag ou acesso remoto.
- Diff: `/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A2-T10.diff`.
- Revisão D não foi escrita, conforme instruído.
