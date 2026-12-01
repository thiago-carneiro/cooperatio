# Mapa arquitetural: ent_geovation / sai_geovation

Canon: [02-canon.json](../../../production-cell-mapeamento/02-canon.json)

Mapa JSON correspondente: [ent_geovation_sai_geovation.map.json](ent_geovation_sai_geovation.map.json).

## Identity and coverage

- [fato observado] Uma única project identity, `ent_geovation_sai_geovation`, cobre dois checkouts e um root commit comum, `cb2d1f381149185d0062da14b1bc5a54a68f85ab`. Eles permanecem perfis distintos e não duas bibliotecas independentes.
- [fato observado] Perfil `ent_geovation`: branch `fix/missing-xtplib_c-link`, HEAD `0bfc01128c93ebb49053ce1fe99f2b3b7cc31554`, dirty status vazio. Perfil `sai_geovation`: branch `master`, HEAD `1a7c232897d552c26ab3df14c768d69e4f1de682`, dirty status vazio. Os dados vêm de consultas git locais read-only.
- [fato observado] O build configura um executável WebSintesi por perfil e uma static library de suporte por checkout. `libent_geovation.a` e `libsai_geovation.a` arquivam os objetos de `Comum`; os adapters são ligados diretamente aos executáveis (`evidence:geovation:ent:build-exe`, `evidence:geovation:sai:build-exe`, `evidence:geovation:ent:build-comum`, `evidence:geovation:sai:build-comum`).
- Cobertura de produção: entradas lidas `ent_geovation.c`, `trace_filter.c`, `sai_geovation.c`, quatro headers locais, fontes de metadados e regras tgproj/Makefile dos dois checkouts. O mapa contém **4 camadas, 8 módulos, 2 public APIs, 9 objetos de state, 8 acoplamentos e 59 referências de evidência**.
- A diferença de HEAD não foi convertida em defeito. Ela explica a dependência extra `xtplib_c` do perfil de entrada, enquanto o perfil de saída permanece com uma lista de link própria (`evidence:geovation:ent:link-core`, `evidence:geovation:sai:link-core`).

## Layers and responsibilities

- [fato observado] `entry-integration`: cada executável recebe o mesmo macro entrypoint `FUNCAO_WS`, mas com implementação e parâmetros próprios. O perfil de entrada configura metadata e saída tupi; o de saída prepara leitura sequencial tupi (`evidence:geovation:ent:entry`, `evidence:geovation:ent:open-output`, `evidence:geovation:sai:entry`, `evidence:geovation:sai:open-read`).
- [fato observado] `format-conversion`: entrada lê Geovation e grava tupi; saída lê tupi e grava Geovation. O descriptor do `tupi_data` é o contrato compartilhado com o backend Geovation (`evidence:geovation:ent:reader-init`, `evidence:geovation:ent:write`, `evidence:geovation:sai:writer-open`, `evidence:geovation:sai:write-batch`).
- [fato observado] `input-selection-and-geometry`: somente a entrada acrescenta seleção por palavras/ranges, opção somente-headers, metadata de aquisição, `TRC_TYPE`, header summary e conversão opcional de grid (`evidence:geovation:ent:filter-query`, `evidence:geovation:ent:header-only`, `evidence:geovation:ent:metadata`, `evidence:geovation:ent:grid-read`, `evidence:geovation:ent:summary`).
- [fato observado] `build-support`: os fontes `Comum/tgproj_constantes.c` fornecem metadados globais para tglog; as regras comuns não compilam os adapters para as static libraries (`evidence:geovation:ent:project-constants`, `evidence:geovation:sai:project-constants`, `evidence:geovation:ent:build-comum`, `evidence:geovation:sai:build-comum`).

## Public API

- A superfície externa comprovada contém **duas funções de integração**: `void FUNCAO_WS(void)` em `ent_geovation` e a mesma assinatura em `sai_geovation`. São entrypoints de executáveis separados, não dois métodos de uma única biblioteca C (`evidence:geovation:ent:entry`, `evidence:geovation:sai:entry`).
- **Zero public headers instalados/exportados foram evidenciados.** `ent_geovation.h` só contém include guard e `sai_geovation.h` está vazio. `trace_filter.h` declara tipos e duas operações locais de lifecycle, mas não possui regra de exportação (`evidence:geovation:ent:header`, `evidence:geovation:sai:header`, `evidence:geovation:ent:filter-types`, `evidence:geovation:ent:build-exe`, `evidence:geovation:sai:build-exe`).
- A inspeção read-only suplementar por `nm` dos objetos pré-existentes mostrou `funcao_ws_` nos dois objetos de adapter e símbolos globais para helpers como `set_global_word` e `extract_trace_filter`. Linkage global sem header/exportação não os promoveu a public API; esses binários não foram reconstruídos nesta análise (`evidence:geovation:ent:entry`, `evidence:geovation:sai:entry`, `evidence:geovation:ent:set-global-word`, `evidence:geovation:ent:filter-parse`).
- Fluxo de entrada: parâmetros WebSintesi → `tupi_new_data` → metadata/header-only/grid → `g2_reader_init` com query e descriptor → abertura pipe/disco → batches Geovation → `tupi_write` por trace → summary e cleanup (`evidence:geovation:ent:data-init`, `evidence:geovation:ent:reader-init`, `evidence:geovation:ent:open-output`, `evidence:geovation:ent:reader-batch`, `evidence:geovation:ent:write`, `evidence:geovation:ent:data-cleanup`).
- Fluxo de saída: parâmetros/mapfile → `tupi_new_data` → `tupi_open_read` → `g2_writer_open` com descriptor → batches de leitura tupi → `g2_writer_write` por batch → cleanup (`evidence:geovation:sai:data-init`, `evidence:geovation:sai:open-read`, `evidence:geovation:sai:writer-open`, `evidence:geovation:sai:read-batch`, `evidence:geovation:sai:write-batch`, `evidence:geovation:sai:data-cleanup`).

## Internal modules

- `ent-lifecycle` e `sai-lifecycle` concentram parâmetros, recursos e finalização em `FUNCAO_WS`; os headers homônimos não carregam interface reutilizável (`evidence:geovation:ent:entry`, `evidence:geovation:sai:entry`, `evidence:geovation:ent:header`, `evidence:geovation:sai:header`).
- `ent-conversion` reutiliza 100000 `tupi_trace` entre chamadas de `g2_reader_read`, chama `tupi_write` por trace e acumula valores de header para `ihs_print_summary` (`evidence:geovation:ent:batch-size`, `evidence:geovation:ent:batch-alloc`, `evidence:geovation:ent:reader-batch`, `evidence:geovation:ent:write`, `evidence:geovation:ent:summary`).
- `sai-conversion` reutiliza 1000 `tupi_trace`, interrompe o preenchimento no fim do dado e passa o tamanho real `i` do último batch a `g2_writer_write` (`evidence:geovation:sai:batch-size`, `evidence:geovation:sai:read-batch`, `evidence:geovation:sai:write-batch`).
- `ent-filter` agrupa cada entrada em conjuntos key/min/max/inc. Ranges da mesma chave viram `OR`; chaves diferentes viram `AND`. `delete_trace_filter` percorre as duas listas ligadas e libera strings, ranges e filtros (`evidence:geovation:ent:filter-parse`, `evidence:geovation:ent:filter-query`, `evidence:geovation:ent:filter-delete`).
- `ent-grid` executa `grid_LeGrid_geovation`, cria diretório com `mkdtemp`, grava com `grid_GravaGrid` e copia o path resultante para `itp_out.grid_path` (`evidence:geovation:ent:grid-read`, `evidence:geovation:ent:grid-temp`, `evidence:geovation:ent:grid-write`).
- `ent-build-support` e `sai-build-support` tratam compilação e deploy como perfis relacionados, porém separados: a entrada exclui `websintesi/linux64e7` do deploy e a saída não declara exceção (`evidence:geovation:ent:deploy`, `evidence:geovation:sai:deploy`).

## Dependencies

A direção é sempre **consumer → provider**. “Externo” abaixo significa externo à identidade compartilhada; tupi e os demais projetos do tree não foram absorvidos pelos adapters.

| Consumer | Provider | Evidência de include/símbolo | Evidência adicional de link |
| --- | --- | --- | --- |
| `ent-lifecycle` | WebSintesi / tglog | `WS_obtParamStr`, `WS_critRet` (`evidence:geovation:ent:params`) | `ws_pgm`, `tglog`, `ws_utils` (`evidence:geovation:ent:link-core`) |
| `ent-conversion` | `itp_geovation` / `g2_reader` | `g2_reader_init`, `g2_reader_read`, `g2_reader_close` (`evidence:geovation:ent:reader-init`, `evidence:geovation:ent:reader-batch`, `evidence:geovation:ent:reader-close`) | `itp_geovation` (`evidence:geovation:ent:link-core`) |
| `ent-conversion`, `ent-lifecycle` | tupi | `tupi_new_data`, `tupi_write`, `tupi_open_write*` (`evidence:geovation:ent:data-init`, `evidence:geovation:ent:write`, `evidence:geovation:ent:open-output`) | `tupi`, `itp` (`evidence:geovation:ent:link-core`) |
| `ent-grid` | grid | `grid_LeGrid_geovation`, `grid_GravaGrid` (`evidence:geovation:ent:include-grid`, `evidence:geovation:ent:grid-read`, `evidence:geovation:ent:grid-write`) | `grid`, `CONVPROJCOOR` (`evidence:geovation:ent:link-core`) |
| `ent-conversion` | `itp_header_summary_lib` | `ihs_append_trace_header_values` (`evidence:geovation:ent:include-summary`, `evidence:geovation:ent:summary`) | `itp_header_summary_lib`, `xtplib_c`; o último é evidência somente de link no adapter (`evidence:geovation:ent:link-core`) |
| `sai-conversion` | `itp_geovation` / `g2_writer` | `g2_writer_open`, `g2_writer_write`, `g2_writer_close` (`evidence:geovation:sai:writer-open`, `evidence:geovation:sai:write-batch`, `evidence:geovation:sai:writer-close`) | `itp_geovation` (`evidence:geovation:sai:link-core`) |
| `sai-conversion`, `sai-lifecycle` | tupi | `tupi_new_data`, `tupi_open_read`, `tupi_read`, `tupi_delete_data` (`evidence:geovation:sai:data-init`, `evidence:geovation:sai:open-read`, `evidence:geovation:sai:read-batch`, `evidence:geovation:sai:data-cleanup`) | `tupi`, `itp` (`evidence:geovation:sai:link-core`) |
| `ent-filter` | WebSintesi | `WS_aborta` para range min > max (`evidence:geovation:ent:filter-parse`) | Base comum de link (`evidence:geovation:ent:link-core`) |

- Ambos herdam o conjunto Geovation resolvido por `G2_INFO_LINK`, além de `BaseGeof`, `utilsc`, `utilsf`, `utilsf90` e runtime de compilação/link. Essas entradas são arestas de link; nem todas têm uso direto por include/símbolo nos adapters (`evidence:geovation:ent:link-core`, `evidence:geovation:sai:link-core`).
- C/POSIX fornece alocação, strings, streams, filesystem e `mkdtemp`. Não foi inferida dependência para outro projeto da mesma identidade: entrada não chama `sai_geovation.c` e saída não chama `ent_geovation.c` (`evidence:geovation:ent:grid-temp`, `evidence:geovation:ent:batch-alloc`, `evidence:geovation:sai:batch-alloc`).

## Ownership and lifetime

- Cada `tupi_data` é stack-allocated no respectivo `FUNCAO_WS`; `tupi_new_data` e `tupi_delete_data` delimitam os recursos associados. `g2_reader`/`g2_writer` têm pares explícitos de open/close, executados antes da destruição do dado (`evidence:geovation:ent:data-init`, `evidence:geovation:ent:reader-close`, `evidence:geovation:ent:data-cleanup`, `evidence:geovation:sai:data-init`, `evidence:geovation:sai:writer-close`, `evidence:geovation:sai:data-cleanup`).
- Os arrays de traces pertencem ao frame do adapter. Todos os elementos são inicializados antes do loop, destruídos individualmente e só então o array é liberado (`evidence:geovation:ent:batch-alloc`, `evidence:geovation:ent:batch-cleanup`, `evidence:geovation:sai:batch-alloc`, `evidence:geovation:sai:batch-cleanup`).
- `trace_filter` possui ownership recursivo local: a operação de delete libera as três strings de cada range antes dos nós. O caller a executa no fim quando `flagSelectTraces` está ativo (`evidence:geovation:ent:filter-delete`, `evidence:geovation:ent:filter-cleanup`).
- [questão aberta] Os `map_words` dos dois perfis são alocados e carregados pelo adapter, mas nenhuma operação local de destruição aparece no caminho lido. Não se presumiu free indireto no backend Geovation (`evidence:geovation:ent:mapfile`, `evidence:geovation:ent:end`, `evidence:geovation:sai:mapfile`, `evidence:geovation:sai:end`).
- [questão aberta] O diretório temporário do grid permanece sem cleanup visível no adapter; o responsável por sua remoção não ficou estabelecido (`evidence:geovation:ent:grid-temp`, `evidence:geovation:ent:grid-write`, `evidence:geovation:ent:end`).

## State and concurrency

- O estado explícito da entrada contém metadata, query, reader, trace buffer, `samples_size`, `grid_path`, `layout.num_traces` e dados do summary. O estado da saída contém leitura sequencial, writer, modo pipe/disco e trace buffer (`evidence:geovation:ent:metadata`, `evidence:geovation:ent:reader-batch`, `evidence:geovation:ent:grid-write`, `evidence:geovation:sai:pipe`, `evidence:geovation:sai:read-batch`).
- `set_global_word` não mantém global de processo: ele grava uma global word no objeto tupi recebido por ponteiro. Os metadados globais tgproj ficam em `Comum`, fora do estado mutável dos adapters (`evidence:geovation:ent:set-global-word`, `evidence:geovation:ent:project-constants`, `evidence:geovation:sai:project-constants`).
- [fato observado] A execução visível é sequencial nos dois perfis. Não há criação local de threads, fork, MPI ou região paralela nos fontes lidos; `g2_reader_read`, `tupi_read` e as escritas ocorrem em loops lineares (`evidence:geovation:ent:reader-batch`, `evidence:geovation:sai:read-batch`, `evidence:geovation:sai:write-batch`).
- [questão aberta] Thread safety e reentrância não foram estabelecidos para `FUNCAO_WS`, backend Geovation, tupi, mapfile ou summary. Flags de link/runtime não demonstram paralelismo útil nem segurança concorrente.

## Coupling and invariants

- O acoplamento central é semântico: o mesmo descriptor orienta o mapeamento de headers Geovation e tupi nos dois sentidos (`evidence:geovation:ent:reader-init`, `evidence:geovation:sai:writer-open`).
- Os tamanhos de batch não são intercambiáveis sem reavaliar memória e comportamento de backend. Entrada aloca 100000 traces e escreve individualmente; saída aloca 1000 e escreve o batch inteiro (`evidence:geovation:ent:batch-size`, `evidence:geovation:ent:write`, `evidence:geovation:sai:batch-size`, `evidence:geovation:sai:write-batch`).
- O modo pipe/disco da entrada é selecionado antes da abertura; o da saída é consultado após `tupi_open_read`. O nome `flag_use_pipe` declarado na saída não controla esse fluxo (`evidence:geovation:ent:open-output`, `evidence:geovation:sai:open-read`, `evidence:geovation:sai:pipe`).
- Parâmetros e falhas fatais dependem de `WS_critRet`/`WS_aborta`; helpers tupi também usam `tupi_hoe` ou `TUPI_SUCCESS`. `FUNCAO_WS` retorna `void`, portanto os call sites não formam uma C return-code API unificada (`evidence:geovation:ent:params`, `evidence:geovation:ent:set-global-word`, `evidence:geovation:sai:data-error`, `evidence:geovation:sai:read-error`).
- [questão aberta] `extract_query` tem retorno de contagem/erro e `tupi_write`/`g2_writer_write` têm efeitos externos, mas os retornos desses call sites não são verificados pelo adapter. Isso limita a descrição de propagação de erros; não foi classificado como bug sem execução ou contrato reaberto dos providers (`evidence:geovation:ent:filter-query`, `evidence:geovation:ent:filter-use`, `evidence:geovation:ent:write`, `evidence:geovation:sai:write-batch`).

## Evidence and limitations

### Classificação e método

- **Fato observado**: alegações acompanhadas por referências completas listadas no catálogo abaixo, resolvíveis no checkout indicado. **Questão aberta**: limitação explicitada sem inferir comportamento a partir de nome de função ou pasta.
- Não houve build, execução ou teste de dados. A leitura de símbolos dos objetos pré-existentes foi apenas uma checagem suplementar de exportação física; nenhuma evidência durável depende exclusivamente desses binários.
- A cobertura limitou-se ao código/build dos dois adapters. Não se inferiram lifetime, thread safety, error handling ou ownership interno de `g2_reader`, `g2_writer`, tupi e `itp_header_summary_lib` além dos call sites citados.
- Permanecem abertos: destruição de `map_words`, remoção do diretório temporário de grid, propagação ignorada de alguns retornos e comportamento concorrente. Nenhuma divergência entre os perfis foi tratada como defeito sem evidência adicional.

### Catálogo de evidências deste mapa

Root commit comum: `cb2d1f381149185d0062da14b1bc5a54a68f85ab`. Cada citação é relativa ao checkout declarado; símbolo `null` indica evidência estrutural ou de build.

| Evidence ID | Checkout | Citation | Symbol | Source kind |
| --- | --- | --- | --- | --- |
| `evidence:geovation:ent:entry` | ent_geovation | `Websintesi/Fontes/ent_geovation.c:31` | `FUNCAO_WS` | code-source |
| `evidence:geovation:sai:entry` | sai_geovation | `Websintesi/Fontes/sai_geovation.c:12` | `FUNCAO_WS` | code-source |
| `evidence:geovation:ent:params` | ent_geovation | `Websintesi/Fontes/ent_geovation.c:76` | `WS_obtParamStr` | code-source |
| `evidence:geovation:sai:params` | sai_geovation | `Websintesi/Fontes/sai_geovation.c:37` | `WS_obtParamStr` | code-source |
| `evidence:geovation:ent:metadata` | ent_geovation | `Websintesi/Fontes/ent_geovation.c:225` | `set_global_word` | code-source |
| `evidence:geovation:ent:open-output` | ent_geovation | `Websintesi/Fontes/ent_geovation.c:269` | `null` | code-source |
| `evidence:geovation:ent:data-init` | ent_geovation | `Websintesi/Fontes/ent_geovation.c:214` | `tupi_new_data` | code-source |
| `evidence:geovation:ent:data-cleanup` | ent_geovation | `Websintesi/Fontes/ent_geovation.c:318` | `tupi_delete_data` | code-source |
| `evidence:geovation:ent:header-only` | ent_geovation | `Websintesi/Fontes/ent_geovation.c:216` | `null` | code-source |
| `evidence:geovation:ent:reader-init` | ent_geovation | `Websintesi/Fontes/ent_geovation.c:261` | `g2_reader_init` | code-source |
| `evidence:geovation:ent:reader-batch` | ent_geovation | `Websintesi/Fontes/ent_geovation.c:292` | `g2_reader_read` | code-source |
| `evidence:geovation:ent:reader-close` | ent_geovation | `Websintesi/Fontes/ent_geovation.c:311` | `g2_reader_close` | code-source |
| `evidence:geovation:ent:write` | ent_geovation | `Websintesi/Fontes/ent_geovation.c:298` | `tupi_write` | code-source |
| `evidence:geovation:ent:summary` | ent_geovation | `Websintesi/Fontes/ent_geovation.c:299` | `ihs_append_trace_header_values` | code-source |
| `evidence:geovation:ent:grid-read` | ent_geovation | `Websintesi/Fontes/ent_geovation.c:238` | `grid_LeGrid_geovation` | code-source |
| `evidence:geovation:ent:grid-temp` | ent_geovation | `Websintesi/Fontes/ent_geovation.c:244` | `mkdtemp` | code-source |
| `evidence:geovation:ent:grid-write` | ent_geovation | `Websintesi/Fontes/ent_geovation.c:256` | `grid_GravaGrid` | code-source |
| `evidence:geovation:ent:filter-types` | ent_geovation | `Websintesi/Fontes/trace_filter.h:11` | `trace_filter` | code-header |
| `evidence:geovation:ent:filter-new` | ent_geovation | `Websintesi/Fontes/trace_filter.c:17` | `new_trace_filter` | code-source |
| `evidence:geovation:ent:filter-parse` | ent_geovation | `Websintesi/Fontes/trace_filter.c:57` | `extract_trace_filter` | code-source |
| `evidence:geovation:ent:filter-query` | ent_geovation | `Websintesi/Fontes/trace_filter.c:117` | `extract_query` | code-source |
| `evidence:geovation:ent:filter-use` | ent_geovation | `Websintesi/Fontes/ent_geovation.c:151` | `extract_query` | code-source |
| `evidence:geovation:ent:filter-delete` | ent_geovation | `Websintesi/Fontes/trace_filter.c:25` | `delete_trace_filter` | code-source |
| `evidence:geovation:ent:filter-cleanup` | ent_geovation | `Websintesi/Fontes/ent_geovation.c:321` | `delete_trace_filter` | code-source |
| `evidence:geovation:ent:set-global-word` | ent_geovation | `Websintesi/Fontes/ent_geovation.c:23` | `set_global_word` | code-source |
| `evidence:geovation:ent:batch-size` | ent_geovation | `Websintesi/Fontes/ent_geovation.c:73` | `traces_per_iter` | code-source |
| `evidence:geovation:ent:batch-alloc` | ent_geovation | `Websintesi/Fontes/ent_geovation.c:277` | `malloc` | code-source |
| `evidence:geovation:ent:batch-cleanup` | ent_geovation | `Websintesi/Fontes/ent_geovation.c:314` | `tupi_delete_trace` | code-source |
| `evidence:geovation:ent:mapfile` | ent_geovation | `Websintesi/Fontes/ent_geovation.c:137` | `load_map_words` | code-source |
| `evidence:geovation:ent:end` | ent_geovation | `Websintesi/Fontes/ent_geovation.c:326` | `null` | code-source |
| `evidence:geovation:sai:data-init` | sai_geovation | `Websintesi/Fontes/sai_geovation.c:73` | `tupi_new_data` | code-source |
| `evidence:geovation:sai:open-read` | sai_geovation | `Websintesi/Fontes/sai_geovation.c:78` | `tupi_open_read` | code-source |
| `evidence:geovation:sai:pipe` | sai_geovation | `Websintesi/Fontes/sai_geovation.c:84` | `tupi_is_pipe` | code-source |
| `evidence:geovation:sai:data-cleanup` | sai_geovation | `Websintesi/Fontes/sai_geovation.c:123` | `tupi_delete_data` | code-source |
| `evidence:geovation:sai:writer-open` | sai_geovation | `Websintesi/Fontes/sai_geovation.c:90` | `g2_writer_open` | code-source |
| `evidence:geovation:sai:writer-close` | sai_geovation | `Websintesi/Fontes/sai_geovation.c:116` | `g2_writer_close` | code-source |
| `evidence:geovation:sai:batch-size` | sai_geovation | `Websintesi/Fontes/sai_geovation.c:92` | `nTraces` | code-source |
| `evidence:geovation:sai:batch-alloc` | sai_geovation | `Websintesi/Fontes/sai_geovation.c:93` | `malloc` | code-source |
| `evidence:geovation:sai:batch-cleanup` | sai_geovation | `Websintesi/Fontes/sai_geovation.c:119` | `tupi_delete_trace` | code-source |
| `evidence:geovation:sai:read-batch` | sai_geovation | `Websintesi/Fontes/sai_geovation.c:104` | `tupi_read` | code-source |
| `evidence:geovation:sai:write-batch` | sai_geovation | `Websintesi/Fontes/sai_geovation.c:109` | `g2_writer_write` | code-source |
| `evidence:geovation:sai:data-error` | sai_geovation | `Websintesi/Fontes/sai_geovation.c:75` | `WS_aborta` | code-source |
| `evidence:geovation:sai:read-error` | sai_geovation | `Websintesi/Fontes/sai_geovation.c:105` | `WS_aborta` | code-source |
| `evidence:geovation:sai:mapfile` | sai_geovation | `Websintesi/Fontes/sai_geovation.c:54` | `load_map_words` | code-source |
| `evidence:geovation:sai:end` | sai_geovation | `Websintesi/Fontes/sai_geovation.c:125` | `null` | code-source |
| `evidence:geovation:ent:header` | ent_geovation | `Websintesi/Fontes/ent_geovation.h:1` | `ENT_GEOVATION_H_` | code-header |
| `evidence:geovation:sai:header` | sai_geovation | `Websintesi/Fontes/sai_geovation.h:1` | `null` | code-header |
| `evidence:geovation:ent:project-constants` | ent_geovation | `Comum/tgproj_constantes.c:12` | `tgproj_projeto` | code-source |
| `evidence:geovation:sai:project-constants` | sai_geovation | `Comum/tgproj_constantes.c:12` | `tgproj_projeto` | code-source |
| `evidence:geovation:ent:build-exe` | ent_geovation | `Websintesi/Fontes/Makefile:39` | `PACOTE_PRODUTO` | build |
| `evidence:geovation:sai:build-exe` | sai_geovation | `Websintesi/Fontes/Makefile:39` | `PACOTE_PRODUTO` | build |
| `evidence:geovation:ent:build-comum` | ent_geovation | `Comum/Makefile:36` | `COMUM_PRODUTO` | build |
| `evidence:geovation:sai:build-comum` | sai_geovation | `Comum/Makefile:36` | `COMUM_PRODUTO` | build |
| `evidence:geovation:ent:link-core` | ent_geovation | `Websintesi/Fontes/set_ambiente.sh:44` | `PACOTE_LIBS` | build |
| `evidence:geovation:sai:link-core` | sai_geovation | `Websintesi/Fontes/set_ambiente.sh:40` | `PACOTE_LIBS` | build |
| `evidence:geovation:ent:deploy` | ent_geovation | `.tgproj/tgproj.conf:75` | `deploy.groups` | build |
| `evidence:geovation:sai:deploy` | sai_geovation | `.tgproj/tgproj.conf:75` | `deploy.groups` | build |
| `evidence:geovation:ent:include-grid` | ent_geovation | `Websintesi/Fontes/ent_geovation.c:10` | `null` | code-source |
| `evidence:geovation:ent:include-summary` | ent_geovation | `Websintesi/Fontes/ent_geovation.c:19` | `null` | code-source |
