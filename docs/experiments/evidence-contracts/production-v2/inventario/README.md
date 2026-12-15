# Inventário de bibliotecas

Canon: [production-cell-mapeamento-v2/02-canon.json](../../../production-cell-mapeamento-v2/02-canon.json)

## Escopo e identidade

O universo contém 13 project identities e 26 checkouts. A identidade é o commit-raiz resolvido no checkout; o nome do diretório não cria identidade. Os 12 checkouts com sufixo `_worktree` são auxiliares, e o contêiner `worktrees/` não entra no denominador. `ent_geovation` e `sai_geovation` compartilham o commit-raiz `cb2d1f381149185d0062da14b1bc5a54a68f85ab` e, portanto, formam uma única identidade com dois perfis de checkout.

Há 10 targets elegíveis e três projetos classificados como `not-library`. Todos os dez targets elegíveis possuem mapa e guia reais e `coverage_status=mapped`. Não há exclusão de target elegível pelo owner. A decisão `production-exclusions` permanece aberta e não há exclusão pendente de autorização.

## Classificação e evidência

| Project identity | Checkouts representados | Classe | Posição do mapa | Evidência primária |
| --- | --- | --- | --- | --- |
| `docs` | `docs` | `not-library`: repositório documental, sem superfície de biblioteca a mapear | nenhuma | `README.md:1` |
| `ent_geovation_sai_geovation` | `ent_geovation`, `sai_geovation` | elegível; uma identidade, dois perfis | `bibliotecas/ent_geovation_sai_geovation.map.json` | `Websintesi/Fontes/ent_geovation.h:1` |
| `ent_itp` | `ent_itp`, `ent_itp__ent_itp-opaque-feed_worktree` | elegível | `bibliotecas/ent_itp.map.json` | `Comum/itp_grid.h:1` |
| `itp` | `itp`, `itp__itp_base_wt_worktree`, `itp__itp_fix_worktree_worktree`, `itp__itp-pr77-preserve-assert_worktree` | elegível; produz `libitp` | `bibliotecas/itp.map.json` | `CMakeLists.txt:3` |
| `itp-cli-tools` | `itp-cli-tools` | `not-library`: conjunto de ferramentas de linha de comando | nenhuma | `Makefile:39` |
| `itp-external` | `itp-external` | elegível; proveniência externa deve permanecer explícita | `bibliotecas/itp-external.map.json` | `README.md:1` |
| `makeover` | `makeover` | `not-library`: aplicação e fixture de comparação de backends, não biblioteca do escopo | nenhuma | `CMakeLists.txt:41` |
| `pyitp` | `pyitp` | elegível; binding Python | `bibliotecas/pyitp.map.json` | `pyitp.py:30` |
| `sai_itp` | `sai_itp`, `sai_itp__sai_itp-opaque-feed_worktree` | elegível | `bibliotecas/sai_itp.map.json` | `Comum/sai_itp.h:1` |
| `templates` | `templates` | elegível; biblioteca de templates com build próprio | `bibliotecas/templates.map.json` | `src/Makefile:97` |
| `tupi` | `tupi`, `tupi__tupi-pr28-lote_worktree` | elegível | `bibliotecas/tupi.map.json` | `CMakeLists.txt:3` |
| `uitp_indexer` | `uitp_indexer`, `uitp_indexer__uitp_indexer-bench_worktree`, `uitp_indexer__uitp_indexer-dev_worktree`, `uitp_indexer__uitp_indexer-master-medicao_worktree`, `uitp_indexer__uitp_indexer-pr28_worktree` | elegível | `bibliotecas/uitp_indexer.map.json` | `CMakeLists.txt:6` |
| `xtplib_c` | `xtplib_c`, `xtplib_c__xtplib_c-bench-ef1dc33_worktree`, `xtplib_c__xtplib_c-pr11_worktree` | elegível; XTP é o formato de índice | `bibliotecas/xtplib_c.map.json` | `CMakeLists.txt:6` |

## Seleção e limites

A seleção para leitura usa o checkout sem sufixo de worktree. Para `ent_geovation_sai_geovation`, `ent_geovation` é o checkout selecionado no inventário e `sai_geovation` permanece registrado como segundo perfil da mesma identidade. Essa seleção não elimina evidência do segundo checkout nos artefatos do target.

A cobertura semântica não é inferida deste inventário. Dependências exigem evidência tipada de include, link, symbol ou import e direção consumer → provider. Em particular, a presença de `import itp` em `pyitp.py:30` identifica o binding externo `itp-bindings`; não autoriza uma aresta `pyitp → itp` para a project identity local.
