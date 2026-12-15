# ent_itp — mapa de arquitetura

Canon: [production-cell-mapeamento-v2/02-canon.json](../../../production-cell-mapeamento-v2/02-canon.json)

## Identity and coverage

ent_itp tem root `79a490cb8a33cc09c0be7a711467fbce249dc773` e HEAD `39d7a20c239ac1f5d8ec7c1092705655b65ee0ad`. O worktree auxiliar não adiciona identidade.

A cobertura estrutural reúne itp_grid, itp_time_window e itp_trace_filter, todos relidos no HEAD por git show.

## Layers and responsibilities

grid-mapping trata projeção e palavras de grid; trace-selection separa janela temporal e filtros.

Essa divisão segue os headers e implementações, não a proximidade de diretórios.

## Public API

Seis APIs HEAD e zero working_delta foram registradas: duas de grid, duas de janela e duas de filtro.

As assinaturas são transcritas das declarações; a de time_window_write permanece resumida porque ocupa várias linhas.

## Internal modules

itp_grid.c implementa compute_grid e acesso às words; itp_time_window.c inicializa state e índices; itp_trace_filter.c define filtros.

Funções auxiliares não promovidas a API continuam representadas apenas como implementação.

## Dependencies

Comum/itp_grid.c:2 inclui tupi/tupi.h no consumer ent_itp; o handoff declara a aresta consumer → provider para tupi.

Nenhuma aresta foi inferida de grid_prototipos.h sem resolver o provider no grafo da fase própria.

## Ownership and lifetime

TIME_WINDOW pertence ao caller e passa por setup antes da escrita. TRACE_FILTER usa ponteiro para ponteiro na configuração e limpeza.

Não foi criado destruidor para TIME_WINDOW por analogia com o filtro; o contrato registra null quando não há evidência.

## State and concurrency

Os campos temporais e os índices configurados determinam a seleção; o filtro guarda identificação e ranges.

Não há evidência suficiente para declarar thread safety ou compartilhamento entre threads.

## Coupling and invariants

As assinaturas acoplam os módulos aos tipos tupi, e a configuração deve preceder o uso do state.

A limpeza do filtro deve usar o mesmo ponteiro organizado por define_trace_filter.

## Evidence and limitations

As contagens são head=6, working_delta=0 e total=6. Fontes non-UTF-8 de build não foram convertidas por Latin-1.

A tabela contém 13 evidências mapper; o handoff acrescenta uma evidência de include sem criar grafo global.

| evidence_id | library_id | checkout | root_commit | citation | symbol | source_kind | revision | mode | sha256 | digest_policy | scope | consumers |

| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |

| `evidence:ent_itp:grid-types` | `ent_itp` | `ent_itp` | `79a490cb8a33cc09c0be7a711467fbce249dc773` | `Comum/itp_grid.h:14` | `PARM_DEFGRID` | `code-header` | `39d7a20c239ac1f5d8ec7c1092705655b65ee0ad` | `head` | `32b780db7c4eae2aa2e921733ddc02475528e9420867cf74fec3ed00705b44ac` | `cooperatio-sha256-utf8-sig-lf-or-raw-v1` | `declared-static-mapping` | `guide,map` |

| `evidence:ent_itp:grid-compute-declaration` | `ent_itp` | `ent_itp` | `79a490cb8a33cc09c0be7a711467fbce249dc773` | `Comum/itp_grid.h:62` | `compute_grid` | `code-header` | `39d7a20c239ac1f5d8ec7c1092705655b65ee0ad` | `head` | `32b780db7c4eae2aa2e921733ddc02475528e9420867cf74fec3ed00705b44ac` | `cooperatio-sha256-utf8-sig-lf-or-raw-v1` | `declared-static-mapping` | `guide,map` |

| `evidence:ent_itp:grid-init-declaration` | `ent_itp` | `ent_itp` | `79a490cb8a33cc09c0be7a711467fbce249dc773` | `Comum/itp_grid.h:63` | `compute_grid_init` | `code-header` | `39d7a20c239ac1f5d8ec7c1092705655b65ee0ad` | `head` | `32b780db7c4eae2aa2e921733ddc02475528e9420867cf74fec3ed00705b44ac` | `cooperatio-sha256-utf8-sig-lf-or-raw-v1` | `declared-static-mapping` | `guide,map` |

| `evidence:ent_itp:grid-compute-implementation` | `ent_itp` | `ent_itp` | `79a490cb8a33cc09c0be7a711467fbce249dc773` | `Comum/itp_grid.c:71` | `compute_grid` | `code-source` | `39d7a20c239ac1f5d8ec7c1092705655b65ee0ad` | `head` | `b3cc231ac43d060c9cf29dea1255a0337829b459eb3389208161d0ab57b35b8c` | `cooperatio-sha256-utf8-sig-lf-or-raw-v1` | `declared-static-mapping` | `guide,map` |

| `evidence:ent_itp:grid-tupi-include` | `ent_itp` | `ent_itp` | `79a490cb8a33cc09c0be7a711467fbce249dc773` | `Comum/itp_grid.c:2` | `tupi/tupi.h` | `code-header` | `39d7a20c239ac1f5d8ec7c1092705655b65ee0ad` | `head` | `b3cc231ac43d060c9cf29dea1255a0337829b459eb3389208161d0ab57b35b8c` | `cooperatio-sha256-utf8-sig-lf-or-raw-v1` | `declared-static-mapping` | `guide,map` |

| `evidence:ent_itp:window-type` | `ent_itp` | `ent_itp` | `79a490cb8a33cc09c0be7a711467fbce249dc773` | `Comum/itp_time_window.h:10` | `TIME_WINDOW` | `code-header` | `39d7a20c239ac1f5d8ec7c1092705655b65ee0ad` | `head` | `45a23f0f09ef2adf9900831c0244ecb9d456038696a438e408a3576e07b85b9b` | `cooperatio-sha256-utf8-sig-lf-or-raw-v1` | `declared-static-mapping` | `guide,map` |

| `evidence:ent_itp:window-setup-declaration` | `ent_itp` | `ent_itp` | `79a490cb8a33cc09c0be7a711467fbce249dc773` | `Comum/itp_time_window.h:22` | `setup_time_window` | `code-header` | `39d7a20c239ac1f5d8ec7c1092705655b65ee0ad` | `head` | `45a23f0f09ef2adf9900831c0244ecb9d456038696a438e408a3576e07b85b9b` | `cooperatio-sha256-utf8-sig-lf-or-raw-v1` | `declared-static-mapping` | `guide,map` |

| `evidence:ent_itp:window-write-declaration` | `ent_itp` | `ent_itp` | `79a490cb8a33cc09c0be7a711467fbce249dc773` | `Comum/itp_time_window.h:24` | `time_window_write` | `code-header` | `39d7a20c239ac1f5d8ec7c1092705655b65ee0ad` | `head` | `45a23f0f09ef2adf9900831c0244ecb9d456038696a438e408a3576e07b85b9b` | `cooperatio-sha256-utf8-sig-lf-or-raw-v1` | `declared-static-mapping` | `guide,map` |

| `evidence:ent_itp:window-setup-implementation` | `ent_itp` | `ent_itp` | `79a490cb8a33cc09c0be7a711467fbce249dc773` | `Comum/itp_time_window.c:10` | `setup_time_window` | `code-source` | `39d7a20c239ac1f5d8ec7c1092705655b65ee0ad` | `head` | `34020fd220d6e036df6945bfb8d724e8b05302a0edd2caef99058395c0a1df8c` | `cooperatio-sha256-utf8-sig-lf-or-raw-v1` | `declared-static-mapping` | `guide,map` |

| `evidence:ent_itp:filter-type` | `ent_itp` | `ent_itp` | `79a490cb8a33cc09c0be7a711467fbce249dc773` | `Comum/itp_trace_filter.h:22` | `TRACE_FILTER` | `code-header` | `39d7a20c239ac1f5d8ec7c1092705655b65ee0ad` | `head` | `f72a0e0bdbb8c2d0665e0542bf1e52594f62e9e38ded23e28e32719e6bfc8de6` | `cooperatio-sha256-utf8-sig-lf-or-raw-v1` | `declared-static-mapping` | `guide,map` |

| `evidence:ent_itp:filter-define-declaration` | `ent_itp` | `ent_itp` | `79a490cb8a33cc09c0be7a711467fbce249dc773` | `Comum/itp_trace_filter.h:36` | `define_trace_filter` | `code-header` | `39d7a20c239ac1f5d8ec7c1092705655b65ee0ad` | `head` | `f72a0e0bdbb8c2d0665e0542bf1e52594f62e9e38ded23e28e32719e6bfc8de6` | `cooperatio-sha256-utf8-sig-lf-or-raw-v1` | `declared-static-mapping` | `guide,map` |

| `evidence:ent_itp:filter-clean-declaration` | `ent_itp` | `ent_itp` | `79a490cb8a33cc09c0be7a711467fbce249dc773` | `Comum/itp_trace_filter.h:39` | `clean_trace_filter` | `code-header` | `39d7a20c239ac1f5d8ec7c1092705655b65ee0ad` | `head` | `f72a0e0bdbb8c2d0665e0542bf1e52594f62e9e38ded23e28e32719e6bfc8de6` | `cooperatio-sha256-utf8-sig-lf-or-raw-v1` | `declared-static-mapping` | `guide,map` |

| `evidence:ent_itp:filter-define-implementation` | `ent_itp` | `ent_itp` | `79a490cb8a33cc09c0be7a711467fbce249dc773` | `Comum/itp_trace_filter.c:97` | `define_trace_filter` | `code-source` | `39d7a20c239ac1f5d8ec7c1092705655b65ee0ad` | `head` | `b84e0b2b2a9393be3472096a7a4c4e8039163649ff6234eb678983efe6ec59ed` | `cooperatio-sha256-utf8-sig-lf-or-raw-v1` | `declared-static-mapping` | `guide,map` |
