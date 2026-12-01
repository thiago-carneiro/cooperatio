# Mapa arquitetural: ent_itp

Canon: [02-canon.json](../../../production-cell-mapeamento/02-canon.json)

Mapa JSON correspondente: [ent_itp.map.json](ent_itp.map.json).

## Identity and coverage

- [fato observado] Projeto `ent_itp`, checkout `ent_itp`, branch `feature/parallel-index-feed`, HEAD `39d7a20c239ac1f5d8ec7c1092705655b65ee0ad` e root commit `79a490cb8a33cc09c0be7a711467fbce249dc773`.
- [fato observado] `git status --short --branch` não mostrou modificações, staged changes nem untracked; working tree e HEAD coincidem no escopo lido.
- Cobertura: quatro headers Comum, quatro fontes C Comum, três arquivos C/H do frontend, 8 módulos e quatro camadas. Testes e documentos não ampliam a public API.

## Layers and responsibilities

- A shared contract expõe grid, time window, trace filter e helpers inline; sua ABI referencia tipos de tupi/grid (`evidence:ent_itp:grid:header`, `evidence:ent_itp:time:type`).
- O frontend obtém parâmetros, abre input, seleciona traces, monta grid/layout e grava output. Há caminhos headers-only, sequencial e indexado (`evidence:ent_itp:flow:headers-only`, `evidence:ent_itp:flow:indexed-read`, `evidence:ent_itp:flow:sequential-read`).
- Parallel index é uma camada interna do frontend, não uma API de `libent_itp`; itera records em rounds e usa uitp_indexer_feed_* (`evidence:ent_itp:feed:begin`, `evidence:ent_itp:feed:round-end`).

## Public API

- Contagem mecânica do mapa: **35 entradas** — 22 functions, 6 types, 6 constants, 1 binding entry point, todos C.
- Os 34 itens C compartilhados vêm de `itp_grid.h`, `itp_time_window.h`, `itp_trace_filter.h` e `min_max.h`; `FUNCAO_WS` é listado separadamente como binding do frontend (`evidence:ent_itp:grid:header`, `evidence:ent_itp:time:header`, `evidence:ent_itp:filter:header`, `evidence:ent_itp:minmax:header`, `evidence:ent_itp:entry`).
- A separação considera consumo real pelos frontends/testes e build estático. Globais tgproj sem header e funções sem declaração compartilhada não viram public API (`evidence:ent_itp:metadata:globals`, `evidence:ent_itp:build:sources`).
- `crit_test_parm_grid_manual` e `mod_obt_parm_grid_manual` aparecem no header de grid mas são definidos no adaptador WebSintesi (`evidence:ent_itp:params:grid-defs`, `evidence:ent_itp:params:grid-obt-def`).
- `min`/`max` são declarações inline; o mapa não afirma exportação de uma definição externa pela biblioteca estática (`evidence:ent_itp:minmax:header`).

## Internal modules

- `input-parameters` concentra o contrato WS e parâmetros compostos; `input-orchestration` mantém o fluxo e os handles externos (`evidence:ent_itp:params:read`, `evidence:ent_itp:entry`).
- `trace-filter` aplica AND entre words e OR entre ranges; segment usa headers min/max para descarte antes da leitura completa (`evidence:ent_itp:filter:segment`, `evidence:ent_itp:flow:sequential-read`).
- `parallel-index-feed` separa contagem da partition, execução do round e finalização; seus helpers são static ou internos ao frontend (`evidence:ent_itp:feed:helper`).

## Dependencies

- **ent_itp → tupi**: includes públicos e chamadas para dados, traces, words e I/O; o link também declara `-ltupi` (`evidence:ent_itp:grid:tupi-include`, `evidence:ent_itp:flow:input`, `evidence:ent_itp:build:web-libs`).
- **ent_itp → uitp_indexer**: `uitp_indexed_iterator_*`, `uitp_indexer_*` e feed symbols, com `-luitp_indexer` no link (`evidence:ent_itp:index:init`, `evidence:ent_itp:feed:begin`, `evidence:ent_itp:build:web-libs`).
- **ent_itp → xtplib_c**: `XTP_Data`, configuração de spill, abertura/leitura do índice e `-lxtplib_c` (`evidence:ent_itp:spill:global`, `evidence:ent_itp:index:layout`, `evidence:ent_itp:build:web-libs`).
- **ent_itp → itp**: `itp_value_t` surge na ABI por tupi_types e o frontend liga `-litp`; não se infere uma include edge independente adicional (`evidence:ent_itp:grid:words`, `evidence:ent_itp:build:web-libs`).
- **ent_itp → grid/mod_GeradorGrid/CONVPROJCOOR/mod_Define_proj_coord**: headers e symbols de grid/projeção, com suas flags de link agrupadas (`evidence:ent_itp:grid:grid-include`, `evidence:ent_itp:grid:generator-include`, `evidence:ent_itp:grid:proj-include`, `evidence:ent_itp:grid:header`, `evidence:ent_itp:build:web-libs`).
- **ent_itp → WebSintesi e demais TG libs**: `FUNCAO_WS`, `WS_*` e a lista de link do frontend. BaseGeof aparece por link; este mapa não lhe atribui symbol edge sem prova (`evidence:ent_itp:entry`, `evidence:ent_itp:params:grid-defs`, `evidence:ent_itp:build:web-libs`).
- **ent_itp → OpenMP/POSIX/shell**: pragmas e runtime OpenMP, `access`, e comandos de cópia/remoção no frontend (`evidence:ent_itp:build:openmp`, `evidence:ent_itp:system:shell-copy`, `evidence:ent_itp:system:shell-remove`).

## Ownership and lifetime

- Tipos de grid/time window são valores do caller. `grid_words` guarda descritores e valores por cópia, não handles possuídos (`evidence:ent_itp:grid:words`, `evidence:ent_itp:time:type`).
- O filtro é uma lista possuída pelo caller: extract usa malloc/strdup; clean percorre ranges e strings. O ponteiro externo não é zerado e não deve ser reutilizado sem nova inicialização (`evidence:ent_itp:filter:extract`, `evidence:ent_itp:filter:clean`).
- `uitp_indexer`, dados tupi, iterators e traces pertencem ao fluxo que os inicializa; parallel feed toma esses objetos por referência sem alterar seu par init/finish (`evidence:ent_itp:index:init`, `evidence:ent_itp:index:finish`).
- No parallel feed, cada worker tem `tupi_data` e `tupi_trace_header` próprios, destruídos antes de liberar os arrays do workspace (`evidence:ent_itp:feed:handles`, `evidence:ent_itp:feed:cleanup`).

## State and concurrency

- O estado funcional inclui parâmetros, janela calculada, listas de filtro, layout, iterators e configuração de índice (`evidence:ent_itp:params:type`, `evidence:ent_itp:time:setup`, `evidence:ent_itp:index:layout`).
- Cada round usa slots por k e reduction para filtrados; um erro é publicado por atomic write e aborta antes de feed_round_end (`evidence:ent_itp:feed:loop`, `evidence:ent_itp:feed:round-end`).
- Apesar dos handles por worker, `filter_trace` altera `word.index` no filtro compartilhado. Portanto a implementação não sustenta uma declaração geral de thread safety (`evidence:ent_itp:filter:mutation`, `evidence:ent_itp:feed:trace`).
- `perc_maior_que_100` é global mutável e `xtp_set_spill_buffer_bytes` altera estado global do provider. Não há restauração nem disciplina de concorrência local para a configuração (`evidence:ent_itp:progress:global`, `evidence:ent_itp:spill:global`).
- Não há execução paralela por partitions no parallel feed analisado: o caminho abre partition 1. `num_threads(n_threads)` registra um pedido ao runtime, não a equipe efetivamente concedida (`evidence:ent_itp:feed:handles`, `evidence:ent_itp:feed:loop`).

## Coupling and invariants

- A posição de indexação é base 1 e o slot pertence ao round, não ao tid; isso preserva a relação entre posição lógica e índice mesmo com scheduling static (`evidence:ent_itp:feed:position`, `evidence:ent_itp:feed:trace`).
- O build precisa habilitar OpenMP no fonte e no link; apenas ligar o runtime não ativa o pragma. Nenhum resultado local mede os workers concedidos (`evidence:ent_itp:build:openmp`, `evidence:ent_itp:feed:loop`).
- A shared ABI expõe tipos não opacos de outros projetos, e duas funções cruzam a fronteira Comum/frontend. Isso acopla consumidores ao layout dos tipos e à composição final do executável (`evidence:ent_itp:grid:types`, `evidence:ent_itp:params:grid-defs`).
- Como consequência da forma de cleanup, `clean_trace_filter` não é um reset reutilizável do ponteiro; o caller permanece responsável por não ler o head liberado (`evidence:ent_itp:filter:clean`).

## Evidence and limitations

- **Fato observado**: as alegações estruturais apontam para o catálogo abaixo. **Inferência**: lifetimes de handles externos seguem os pares new/delete e o escopo dos chamadores locais.
- Não houve build, testes nem inspeção de um arquivo estático do HEAD. Exportação é conclusão de headers compartilhados + build, não medição de symbol table.
- Não se validou execução multi-partition do parallel feed, quantidade real de workers nem igualdade do índice. Comentários de sonda permanecem comentários, não medição deste mapa.
- Thread safety fica **not established** para filtros e objetos públicos em geral; o mapa registra a mutação compartilhada encontrada em vez de repetir a garantia do comentário (`evidence:ent_itp:filter:mutation`).

### Catálogo de evidências deste mapa

Root commit comum: `79a490cb8a33cc09c0be7a711467fbce249dc773`; checkout: `ent_itp`. Linhas e símbolos conforme o contrato `evidence.schema.json`.

| Evidence ID | Citation | Symbol | Source kind |
| --- | --- | --- | --- |
| `evidence:ent_itp:build:archive` | `Comum/Makefile:81` | `PRODUTO` | build |
| `evidence:ent_itp:build:sources` | `Comum/tgmake_usr_gera.sh:24` | `USR_SRC_CC` | build |
| `evidence:ent_itp:build:web` | `Websintesi/Fontes/Makefile:54` | `PRODUTO` | build |
| `evidence:ent_itp:build:web-libs` | `Websintesi/Fontes/tgmake_usr_set_ambiente.sh:18` | `USR_LIBS` | build |
| `evidence:ent_itp:build:openmp` | `Websintesi/Fontes/tgmake_usr_set_ambiente.sh:16` | `TGMAKE_CCFLAGS` | build |
| `evidence:ent_itp:grid:header` | `Comum/itp_grid.h:54` | `mod_ini_grid_manual` | code-header |
| `evidence:ent_itp:grid:grid-include` | `Comum/itp_grid.h:4` | null | code-header |
| `evidence:ent_itp:grid:generator-include` | `Comum/itp_grid.h:6` | null | code-header |
| `evidence:ent_itp:grid:proj-include` | `Comum/itp_grid.h:7` | null | code-header |
| `evidence:ent_itp:grid:tupi-include` | `Comum/itp_grid.h:8` | null | code-header |
| `evidence:ent_itp:grid:types` | `Comum/itp_grid.h:14` | `PARM_DEFGRID` | code-header |
| `evidence:ent_itp:grid:words` | `Comum/itp_grid.h:40` | `grid_words` | code-header |
| `evidence:ent_itp:grid:origin` | `Comum/itp_grid.h:34` | `GRID_ORIGEM` | code-header |
| `evidence:ent_itp:grid:info` | `Comum/itp_grid.c:26` | `grid_words_info` | code-source |
| `evidence:ent_itp:time:header` | `Comum/itp_time_window.h:22` | `setup_time_window` | code-header |
| `evidence:ent_itp:time:type` | `Comum/itp_time_window.h:10` | `TIME_WINDOW` | code-header |
| `evidence:ent_itp:time:setup` | `Comum/itp_time_window.c:10` | `setup_time_window` | code-source |
| `evidence:ent_itp:time:write` | `Comum/itp_time_window.c:85` | `time_window_write` | code-source |
| `evidence:ent_itp:filter:header` | `Comum/itp_trace_filter.h:33` | `is_value_in_filter_range` | code-header |
| `evidence:ent_itp:filter:types` | `Comum/itp_trace_filter.h:10` | `FILTER_RANGE` | code-header |
| `evidence:ent_itp:filter:extract` | `Comum/itp_trace_filter.c:34` | `extract_trace_filter` | code-source |
| `evidence:ent_itp:filter:segment` | `Comum/itp_trace_filter.c:174` | `filter_segment` | code-source |
| `evidence:ent_itp:filter:trace` | `Comum/itp_trace_filter.c:262` | `filter_trace` | code-source |
| `evidence:ent_itp:filter:mutation` | `Comum/itp_trace_filter.c:284` | `filter_trace` | code-source |
| `evidence:ent_itp:filter:clean` | `Comum/itp_trace_filter.c:319` | `clean_trace_filter` | code-source |
| `evidence:ent_itp:minmax:header` | `Comum/min_max.h:15` | `min` | code-header |
| `evidence:ent_itp:params:type` | `Websintesi/Fontes/entrada_itp_params.h:14` | `itp_entrada_params` | code-header |
| `evidence:ent_itp:params:read` | `Websintesi/Fontes/ent.c:427` | `itp_entrada_params` | code-source |
| `evidence:ent_itp:params:grid-defs` | `Websintesi/Fontes/entrada_itp_params.c:8` | `crit_test_parm_grid_manual` | code-source |
| `evidence:ent_itp:params:grid-obt-def` | `Websintesi/Fontes/entrada_itp_params.c:39` | `mod_obt_parm_grid_manual` | code-source |
| `evidence:ent_itp:entry` | `Websintesi/Fontes/ent.c:382` | `FUNCAO_WS` | code-source |
| `evidence:ent_itp:flow:input` | `Websintesi/Fontes/ent.c:469` | `tupi_new_data` | code-source |
| `evidence:ent_itp:flow:process` | `Websintesi/Fontes/ent.c:234` | `process` | code-source |
| `evidence:ent_itp:flow:indexed-read` | `Websintesi/Fontes/ent.c:258` | `uitp_indexed_iterator_init` | code-source |
| `evidence:ent_itp:flow:sequential-read` | `Websintesi/Fontes/ent.c:308` | `tupi_has_next_segment` | code-source |
| `evidence:ent_itp:flow:output` | `Websintesi/Fontes/ent.c:1109` | `tupi_new_data` | code-source |
| `evidence:ent_itp:flow:headers-only` | `Websintesi/Fontes/ent.c:477` | `flag_headers_only` | code-source |
| `evidence:ent_itp:index:init` | `Websintesi/Fontes/ent.c:780` | `uitp_indexer_init` | code-source |
| `evidence:ent_itp:index:finish` | `Websintesi/Fontes/ent.c:860` | `uitp_indexer_finish` | code-source |
| `evidence:ent_itp:index:layout` | `Websintesi/Fontes/ent.c:864` | `xtp_open` | code-source |
| `evidence:ent_itp:feed:helper` | `Websintesi/Fontes/ent.c:122` | `ent_itp_index_parallel` | code-source |
| `evidence:ent_itp:feed:begin` | `Websintesi/Fontes/ent.c:135` | `uitp_indexer_feed_begin` | code-source |
| `evidence:ent_itp:feed:handles` | `Websintesi/Fontes/ent.c:149` | `tupi_new_data` | code-source |
| `evidence:ent_itp:feed:loop` | `Websintesi/Fontes/ent.c:167` | null | code-source |
| `evidence:ent_itp:feed:position` | `Websintesi/Fontes/ent.c:171` | `reg` | code-source |
| `evidence:ent_itp:feed:trace` | `Websintesi/Fontes/ent.c:177` | `uitp_indexer_feed_trace` | code-source |
| `evidence:ent_itp:feed:round-end` | `Websintesi/Fontes/ent.c:194` | `uitp_indexer_feed_round_end` | code-source |
| `evidence:ent_itp:feed:end` | `Websintesi/Fontes/ent.c:201` | `uitp_indexer_feed_end` | code-source |
| `evidence:ent_itp:feed:cleanup` | `Websintesi/Fontes/ent.c:206` | `tupi_delete_trace_header` | code-source |
| `evidence:ent_itp:spill:global` | `Websintesi/Fontes/ent.c:776` | `xtp_set_spill_buffer_bytes` | code-source |
| `evidence:ent_itp:progress:global` | `Websintesi/Fontes/ent.c:38` | `perc_maior_que_100` | code-source |
| `evidence:ent_itp:metadata:globals` | `Comum/tgproj_constantes.c:12` | `tgproj_projeto` | code-source |
| `evidence:ent_itp:system:shell-copy` | `Websintesi/Fontes/ent.c:640` | `system` | code-source |
| `evidence:ent_itp:system:shell-remove` | `Websintesi/Fontes/ent.c:505` | `system` | code-source |
| `evidence:ent_itp:api:type-parm-defgrid` | `Comum/itp_grid.h:14` | `PARM_DEFGRID` | code-header |
| `evidence:ent_itp:api:type-grid-origem` | `Comum/itp_grid.h:34` | `GRID_ORIGEM` | code-header |
| `evidence:ent_itp:api:constant-grid-ausente` | `Comum/itp_grid.h:35` | `GRID_AUSENTE` | code-header |
| `evidence:ent_itp:api:constant-grid-projeto` | `Comum/itp_grid.h:35` | `GRID_PROJETO` | code-header |
| `evidence:ent_itp:api:constant-grid-dado` | `Comum/itp_grid.h:35` | `GRID_DADO` | code-header |
| `evidence:ent_itp:api:constant-grid-arquivo` | `Comum/itp_grid.h:35` | `GRID_ARQUIVO` | code-header |
| `evidence:ent_itp:api:constant-grid-manual` | `Comum/itp_grid.h:35` | `GRID_MANUAL` | code-header |
| `evidence:ent_itp:api:constant-grid-origem-str` | `Comum/itp_grid.h:38` | `GRID_ORIGEM_STR` | code-header |
| `evidence:ent_itp:api:type-grid-words` | `Comum/itp_grid.h:40` | `grid_words` | code-header |
| `evidence:ent_itp:api:function-mod-ini-grid-manual` | `Comum/itp_grid.h:54` | `mod_ini_grid_manual` | code-header |
| `evidence:ent_itp:api:function-test-parm-grid-manual` | `Comum/itp_grid.h:56` | `test_parm_grid_manual` | code-header |
| `evidence:ent_itp:api:function-crit-test-parm-grid-manual` | `Comum/itp_grid.h:58` | `crit_test_parm_grid_manual` | code-header |
| `evidence:ent_itp:api:function-mod-obt-parm-grid-manual` | `Comum/itp_grid.h:60` | `mod_obt_parm_grid_manual` | code-header |
| `evidence:ent_itp:api:function-compute-grid` | `Comum/itp_grid.h:62` | `compute_grid` | code-header |
| `evidence:ent_itp:api:function-compute-grid-init` | `Comum/itp_grid.h:63` | `compute_grid_init` | code-header |
| `evidence:ent_itp:api:function-grid-words-value` | `Comum/itp_grid.h:64` | `grid_words_value` | code-header |
| `evidence:ent_itp:api:function-grid-words-info` | `Comum/itp_grid.h:65` | `grid_words_info` | code-header |
| `evidence:ent_itp:api:function-compute-grid-finish` | `Comum/itp_grid.h:66` | `compute_grid_finish` | code-header |
| `evidence:ent_itp:api:type-time-window` | `Comum/itp_time_window.h:10` | `TIME_WINDOW` | code-header |
| `evidence:ent_itp:api:function-setup-time-window` | `Comum/itp_time_window.h:22` | `setup_time_window` | code-header |
| `evidence:ent_itp:api:function-time-window-write` | `Comum/itp_time_window.h:24` | `time_window_write` | code-header |
| `evidence:ent_itp:api:function-map-indices-to-range` | `Comum/itp_time_window.h:43` | `mapIndicesToRange` | code-header |
| `evidence:ent_itp:api:function-calculate-mapped-value-with-bounds` | `Comum/itp_time_window.h:61` | `calculateMappedValueWithBounds` | code-header |
| `evidence:ent_itp:api:type-filter-range` | `Comum/itp_trace_filter.h:10` | `FILTER_RANGE` | code-header |
| `evidence:ent_itp:api:type-trace-filter` | `Comum/itp_trace_filter.h:22` | `TRACE_FILTER` | code-header |
| `evidence:ent_itp:api:function-is-value-in-filter-range` | `Comum/itp_trace_filter.h:33` | `is_value_in_filter_range` | code-header |
| `evidence:ent_itp:api:function-is-value-in-range` | `Comum/itp_trace_filter.h:34` | `is_value_in_range` | code-header |
| `evidence:ent_itp:api:function-extract-trace-filter` | `Comum/itp_trace_filter.h:35` | `extract_trace_filter` | code-header |
| `evidence:ent_itp:api:function-define-trace-filter` | `Comum/itp_trace_filter.h:36` | `define_trace_filter` | code-header |
| `evidence:ent_itp:api:function-filter-segment` | `Comum/itp_trace_filter.h:37` | `filter_segment` | code-header |
| `evidence:ent_itp:api:function-filter-trace` | `Comum/itp_trace_filter.h:38` | `filter_trace` | code-header |
| `evidence:ent_itp:api:function-clean-trace-filter` | `Comum/itp_trace_filter.h:39` | `clean_trace_filter` | code-header |
| `evidence:ent_itp:api:function-min` | `Comum/min_max.h:15` | `min` | code-header |
| `evidence:ent_itp:api:function-max` | `Comum/min_max.h:20` | `max` | code-header |
| `evidence:ent_itp:api:binding-websintesi-entry` | `Websintesi/Fontes/ent.c:382` | `FUNCAO_WS` | code-source |
