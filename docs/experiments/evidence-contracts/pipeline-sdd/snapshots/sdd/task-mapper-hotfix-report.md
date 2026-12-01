# Hotfix do mapper gate v2 — proveniência da fixture

Status: **DONE_HOTFIX**. Não é acceptance, não conclui P8 e não inicia mapas.

## Prazo e escopo

- Início: 2026-11-30T16:45:03Z.
- Fim: 2026-11-30T16:58:03Z.
- Hard stop: 2026-12-01T04:45:03Z; prazo não excedido.
- Mapas iniciados: 0. P8 continua pendente/não medido.
- Commit, push, tag e operação remota: nenhum.

## O que mudou

Somente
[/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/production-cell-mapeamento-v2/08-validator/test_check_mapper.py](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/production-cell-mapeamento-v2/08-validator/test_check_mapper.py):

1. Uma fixture `autouse` injeta `lib: a*40` em `DECLARED_HEADS` por `monkeypatch.setitem`, com restauração após cada teste.
2. O teste working passa a reconciliar `map.evidence_refs` com o id working renomeado. A inconsistência ficou exposta depois da primeira injeção e foi confirmada como `map-only ids=['evidence:lib:item-1']`.

Não houve alteração em `check_mapper.py`, `check_mapping.py`, `DECLARED_HEADS`, allowlists, revision, root, projeto ou checkout sintético `lib`.

## Antes e depois

- Before literal: **0 passed / 3 failed**. Os dois primeiros asserts mediram `failed == done`; o completion mediu `payload.status=failed`.
- After: **3 passed / 0 failed**.
- Suíte completa: **34 passed / 0 failed**, saída 0.
- Enforcer completo, incluindo `TEST-01`: **0 violações**.

## Controles pós-fix

| Controle | Resultado medido |
|---|---|
| Checkout sintético declarado | `done` |
| Checkout `other` desconhecido | `failed`, divergência de HEAD declarado |
| Checkout declarado com revision incorreta | `failed`, divergência de HEAD declarado |
| Handoff com erro genuíno | `failed`, idempotente e owner-bounded |
| Working allowlisted | `done`; HEAD de `tupi` separado de `root_commit` |
| Tabela canônica fora da injeção | inalterada; `lib` ausente |

Evidências:

- [before.log](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/hotfix-mapper-provenance/before.log)
- [after.log](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/hotfix-mapper-provenance/after.log)
- [full-suite.log](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/hotfix-mapper-provenance/full-suite.log)
- [checks.log](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/hotfix-mapper-provenance/checks.log)
- [enforcer.json](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/hotfix-mapper-provenance/enforcer.json)
- [diff.patch](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/hotfix-mapper-provenance/diff.patch)
- [hotfix-result.json](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/hotfix-mapper-provenance/hotfix-result.json)

O alvo está sob `src/`, ignorada pelo git do workspace. O diff foi gerado por conteúdo; a reconstrução do antes reproduziu exatamente o SHA-256 `ea5a8b...ac490` do manifesto. Processos residuais ao fim: **0**.
