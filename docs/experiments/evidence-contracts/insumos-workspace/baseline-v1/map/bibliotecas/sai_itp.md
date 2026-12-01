# Mapa arquitetural: sai_itp

Canon: [02-canon.json](../../../production-cell-mapeamento/02-canon.json)

Mapa JSON correspondente: [sai_itp.map.json](sai_itp.map.json).

## Identity and coverage

- [fato observado] Projeto `sai_itp`, checkout `sai_itp`, branch `feature/reorder-engine`, HEAD `a7c24873ec5182cb400f757c68168ea1a5daaac6` e root commit `c68847ade5270e586db7718a68e78d6cb5ef7492`.
- [fato observado] A working tree contém quatro arquivos rastreados modificados e `Obj/` untracked. O mapa usa somente `git archive` do HEAD; não usa a working tree nem o diretório de objetos.
- Escopo excluído explicitamente: `Comum/sai_itp.c`, `Comum/sai_itp.h`, `Websintesi/Fontes/sai_itp.c` e `Testes/val_reorder_engine.c` na versão da working tree. O diff total observado é de 419 inserções e 13 remoções.
- Cobertura do HEAD: um public header, quatro fontes C de produção entre Comum/frontends/metadados, 7 módulos e quatro camadas. O motor estagiado citado aqui já existe no HEAD.

## Layers and responsibilities

- A biblioteca Comum valida/remove saída, grava e indexa traces, gerencia parallel feed e produz layout (`evidence:sai_itp:filesystem:check`, `evidence:sai_itp:write`, `evidence:sai_itp:layout`).
- WebSintesi oferece escrita simples ou ordenada e coordena o motor estagiado por leitura sequencial + escrita posicional (`evidence:sai_itp:web:write-loop`, `evidence:sai_itp:web:reorder`).
- Promax converte traces e headers, escreve por partition e pode gerar grid do database ou dos traces (`evidence:sai_itp:promax:conversion`, `evidence:sai_itp:promax:grid`).

## Public API

- Contagem mecânica do mapa: **11 entradas** — 7 functions, 1 type, 1 constant, 2 binding entry points, todos C.
- Os 9 itens C compartilhados vêm exclusivamente de `Comum/sai_itp.h`; `FUNCAO_WS` e `socket_tool_c` são bindings separados dos dois frontends (`evidence:sai_itp:public:header`, `evidence:sai_itp:web:entry`, `evidence:sai_itp:promax:entry`).
- Funções globais sem esse header — por exemplo helpers exclusivos dos frontends — e globais tgproj não contam como public API (`evidence:sai_itp:metadata:globals`, `evidence:sai_itp:promax:entry`).
- O ctx é o único tipo opaco da shared API. `sai_itp_feed` já está no HEAD e desacopla indexação da escrita; seu record é explicitamente base 1 (`evidence:sai_itp:public:ctx`, `evidence:sai_itp:feed`).

## Internal modules

- `indexing-feed` contém o estado principal: serial `uitp_indexer_add` ou batch pendente alimentado por `uitp_indexer_feed_trace` (`evidence:sai_itp:feed`, `evidence:sai_itp:ctx:flush`).
- `reorder-output` pertence ao frontend e não à biblioteca estática: usa index iterator, mapa fwd e tupi_reorder_writer (`evidence:sai_itp:web:iterator`, `evidence:sai_itp:web:writer-open`).
- Os demais helpers globais dos frontends permanecem internal modules porque não há declaração pública compartilhada correspondente (`evidence:sai_itp:web:global`, `evidence:sai_itp:promax:grid`).

## Dependencies

- **sai_itp → tupi**: tipos públicos e symbols de escrita, headers, layout e reorder; WebSintesi e Promax ligam `-ltupi` (`evidence:sai_itp:public:tupi-include`, `evidence:sai_itp:write`, `evidence:sai_itp:layout`, `evidence:sai_itp:build:web-libs`, `evidence:sai_itp:build:promax-libs`).
- **sai_itp → uitp_indexer**: criação/add/feed/finish e index iterators, com link declarado nos dois frontends (`evidence:sai_itp:ctx:create`, `evidence:sai_itp:ctx:flush`, `evidence:sai_itp:web:iterator`).
- **sai_itp → xtplib_c**: tipos e open/destroy em layout, spill configuration e links `-lxtplib_c` (`evidence:sai_itp:layout`, `evidence:sai_itp:spill:set`, `evidence:sai_itp:build:web-libs`).
- **sai_itp → itp**: o link é explícito e o frontend usa default_words; Promax também usa itp/descriptor. Não se inventa include edge para Comum além das dependências reais (`evidence:sai_itp:web:itp-include`, `evidence:sai_itp:promax:itp-include`, `evidence:sai_itp:build:web-libs`, `evidence:sai_itp:build:promax-libs`).
- **sai_itp → adaptador_itp**: Comum chama aip_print/aip_fatal_error e os links WebSintesi/Promax declaram `-ladaptador_itp` (`evidence:sai_itp:filesystem:check`, `evidence:sai_itp:build:web-libs`, `evidence:sai_itp:build:promax-libs`).
- **sai_itp → runtime WebSintesi/Promax/grid/BaseGeof**: entry points e symbols dos frontends mais flags de build. Arestas de include/link/symbol devem ser mantidas separadas pelo dependency-analyst (`evidence:sai_itp:web:entry`, `evidence:sai_itp:promax:conversion`, `evidence:sai_itp:promax:grid`).
- **sai_itp → OpenMP/POSIX**: pragma no batch e filesystem por access/stat/nftw/remove/unlink (`evidence:sai_itp:build:openmp`, `evidence:sai_itp:filesystem:remove`).

## Ownership and lifetime

- `sai_itp_indexer` cria o contexto e toma ownership do indexer e dos arrays que aloca; `sai_itp_indexer_finish` é o único destructor composto e aceita NULL (`evidence:sai_itp:ctx:create`, `evidence:sai_itp:ctx:destroy`).
- O batch copia `trace->header.values` e a posição para slots próprios antes do trace do caller ser reciclado. Cada header de slot tem new/delete correspondente (`evidence:sai_itp:ctx:alloc`, `evidence:sai_itp:feed`, `evidence:sai_itp:ctx:destroy`).
- `pending_itp_data_out` é referência emprestada; o caller precisa manter o handle vivo até o flush/finish. O ctx não chama close/delete nesse handle (`evidence:sai_itp:ctx:fields`, `evidence:sai_itp:ctx:destroy`).
- O reorder writer tem par open/close próprio. `XTP_Data` em layout tem open/destroy local; nenhum desses objetos é transferido ao ctx (`evidence:sai_itp:web:writer-close`, `evidence:sai_itp:layout`).

## State and concurrency

- O ctx guarda partition atual, feeding, capacidade do round, arrays e contagem pendente. Quando enche ou finaliza, flush alimenta o provider e zera pending_count (`evidence:sai_itp:ctx:fields`, `evidence:sai_itp:ctx:flush`).
- O batch não contém o laço de leitura: os frontends alimentam traces serialmente; a região OpenMP processa os headers já copiados. `num_threads` é pedido ao runtime (`evidence:sai_itp:feed`, `evidence:sai_itp:ctx:flush`).
- O flush compartilha `pending_itp_data_out` entre chamadas feed_trace e não declara disciplina de thread safety para uso simultâneo do mesmo ctx. A composição depende do contrato do provider e fica not established localmente (`evidence:sai_itp:ctx:flush`).
- Mudança de partition fecha feed e passa definitivamente ao caminho serial. Paralelismo por partitions ocorre fora do ctx, por invocações WebSintesi/Promax distintas (`evidence:sai_itp:feed:partition`, `evidence:sai_itp:web:partition`, `evidence:sai_itp:promax:rank`).
- `SAI_ITP_INDEX_THREADS` e o override de spill alteram estratégia/estado global; `number_chaves_max` é global const interno do frontend (`evidence:sai_itp:threads`, `evidence:sai_itp:spill:set`, `evidence:sai_itp:web:global`).

## Coupling and invariants

- `sai_itp_write` preserva write-then-index e posição atual; `sai_itp_feed` permite que o reorder engine informe a posição lógica fwd[p]+1 sem uma segunda escrita (`evidence:sai_itp:write`, `evidence:sai_itp:web:feed-position`).
- O motor estagiado só fecha com sucesso quando o writer fecha a saída completa; o índice é finalizado depois do writer (`evidence:sai_itp:web:writer-close`).
- A escalabilidade por partitions e o parallel feed são mecanismos diferentes: o primeiro usa invocações independentes; o segundo usa OpenMP dentro de um ctx. Não se combina uma garantia de segurança entre eles (`evidence:sai_itp:web:no-sort`, `evidence:sai_itp:ctx:flush`).
- A validação de diretório não remove nada por si só; os fluxos chamam remove_dir apenas fora do modo paralelo para reutilizar a saída por partitions (`evidence:sai_itp:filesystem:check`, `evidence:sai_itp:web:remove-output`).

## Evidence and limitations

- **Fato observado**: o conteúdo arquitetural vem somente do HEAD arquivado. **Inferência**: a exigência de manter handles vivos deriva dos ponteiros emprestados e dos pares de cleanup.
- Não houve build, testes nem nm. A conclusão de exportação usa o header consumido e os links, não uma symbol table.
- O reorder engine descrito pertence ao HEAD; as 419 inserções e 13 remoções posteriores na working tree permanecem fora do escopo e não foram classificadas arquiteturalmente.
- Não se mediu número real de workers, equivalência de índices, ordenação do output ou desempenho. Comentários e números existentes no código não são evidência de execução deste trabalho.
- Thread safety fica **not established** para o mesmo ctx/handle e para configuração global; paralelismo multi-partition via feed não acontece após a primeira troca de partition (`evidence:sai_itp:feed:partition`).

### Catálogo de evidências deste mapa

Root commit comum: `c68847ade5270e586db7718a68e78d6cb5ef7492`; checkout: `sai_itp`. Linhas e símbolos conforme o contrato `evidence.schema.json`.

| Evidence ID | Citation | Symbol | Source kind |
| --- | --- | --- | --- |
| `evidence:sai_itp:build:archive` | `Comum/Makefile:77` | `PRODUTO` | build |
| `evidence:sai_itp:build:sources` | `Comum/tgmake_usr_gera.sh:25` | `USR_SRC_CC` | build |
| `evidence:sai_itp:build:openmp` | `Comum/tgmake_usr_fs_set_ambiente.sh:29` | `TGMAKE_CCFLAGS` | build |
| `evidence:sai_itp:build:web-libs` | `Websintesi/Fontes/tgmake_usr_set_ambiente.sh:18` | `USR_LIBS` | build |
| `evidence:sai_itp:build:promax-libs` | `Promax/Makefile:33` | `lista_libs` | build |
| `evidence:sai_itp:public:header` | `Comum/sai_itp.h:20` | `check_itp_directory` | code-header |
| `evidence:sai_itp:public:tupi-include` | `Comum/sai_itp.h:11` | null | code-header |
| `evidence:sai_itp:public:uitp-include` | `Comum/sai_itp.h:12` | null | code-header |
| `evidence:sai_itp:public:ctx` | `Comum/sai_itp.h:27` | `sai_itp_indexer_ctx` | code-header |
| `evidence:sai_itp:ctx:fields` | `Comum/sai_itp.c:106` | `sai_itp_indexer_ctx` | code-source |
| `evidence:sai_itp:ctx:create` | `Comum/sai_itp.c:258` | `sai_itp_indexer` | code-source |
| `evidence:sai_itp:ctx:destroy` | `Comum/sai_itp.c:228` | `sai_itp_indexer_finish` | code-source |
| `evidence:sai_itp:ctx:alloc` | `Comum/sai_itp.c:172` | `sai_itp_alloc_pending` | code-source |
| `evidence:sai_itp:ctx:flush` | `Comum/sai_itp.c:197` | `sai_itp_flush_pending` | code-source |
| `evidence:sai_itp:write` | `Comum/sai_itp.c:412` | `sai_itp_write` | code-source |
| `evidence:sai_itp:feed` | `Comum/sai_itp.c:430` | `sai_itp_feed` | code-source |
| `evidence:sai_itp:feed:partition` | `Comum/sai_itp.c:441` | `sai_itp_feed` | code-source |
| `evidence:sai_itp:threads` | `Comum/sai_itp.c:125` | `sai_itp_index_thread_count` | code-source |
| `evidence:sai_itp:spill:env` | `Comum/sai_itp.c:156` | `sai_itp_spill_buffer_bytes_override` | code-source |
| `evidence:sai_itp:spill:set` | `Comum/sai_itp.c:324` | `xtp_set_spill_buffer_bytes` | code-source |
| `evidence:sai_itp:filesystem:check` | `Comum/sai_itp.c:37` | `check_itp_directory` | code-source |
| `evidence:sai_itp:filesystem:remove` | `Comum/sai_itp.c:87` | `remove_dir` | code-source |
| `evidence:sai_itp:layout` | `Comum/sai_itp.c:364` | `tupi_fill_layout` | code-source |
| `evidence:sai_itp:web:entry` | `Websintesi/Fontes/sai_itp.c:51` | `FUNCAO_WS` | code-source |
| `evidence:sai_itp:web:params` | `Websintesi/Fontes/sai_itp.c:173` | `FLAG_EXEC_PARALLEL` | code-source |
| `evidence:sai_itp:web:partition` | `Websintesi/Fontes/sai_itp.c:177` | `flag_exec_parallel` | code-source |
| `evidence:sai_itp:web:no-sort` | `Websintesi/Fontes/sai_itp.c:228` | `flag_exec_parallel` | code-source |
| `evidence:sai_itp:web:remove-output` | `Websintesi/Fontes/sai_itp.c:364` | `flag_exec_parallel` | code-source |
| `evidence:sai_itp:web:write-loop` | `Websintesi/Fontes/sai_itp.c:560` | `tupi_has_next_trace` | code-source |
| `evidence:sai_itp:web:reorder` | `Websintesi/Fontes/sai_itp.c:632` | `flag_sort_engine` | code-source |
| `evidence:sai_itp:web:iterator` | `Websintesi/Fontes/sai_itp.c:645` | `uitp_indexed_iterator_init` | code-source |
| `evidence:sai_itp:web:writer-open` | `Websintesi/Fontes/sai_itp.c:670` | `tupi_reorder_writer_open_sorted` | code-source |
| `evidence:sai_itp:web:writer-write` | `Websintesi/Fontes/sai_itp.c:704` | `tupi_reorder_writer_write` | code-source |
| `evidence:sai_itp:web:feed-position` | `Websintesi/Fontes/sai_itp.c:709` | `sai_itp_feed` | code-source |
| `evidence:sai_itp:web:writer-close` | `Websintesi/Fontes/sai_itp.c:715` | `tupi_reorder_writer_close` | code-source |
| `evidence:sai_itp:promax:entry` | `Promax/sai.c:133` | `socket_tool_c` | code-source |
| `evidence:sai_itp:promax:conversion` | `Promax/sai.c:210` | `itp_conv_cria_ctx` | code-source |
| `evidence:sai_itp:promax:partition` | `Promax/sai.c:185` | `flag_paralelismo` | code-source |
| `evidence:sai_itp:promax:rank` | `Promax/sai.c:194` | `PMI_RANK` | code-source |
| `evidence:sai_itp:promax:grid` | `Promax/sai.c:35` | `gera_grid_database` | code-source |
| `evidence:sai_itp:promax:write` | `Promax/sai.c:280` | `stGetTrace` | code-source |
| `evidence:sai_itp:metadata:globals` | `Comum/tgproj_constantes.c:21` | `tgproj_projeto` | code-source |
| `evidence:sai_itp:web:global` | `Websintesi/Fontes/sai_itp.c:30` | `number_chaves_max` | code-source |
| `evidence:sai_itp:web:itp-include` | `Websintesi/Fontes/sai_itp.c:24` | null | code-source |
| `evidence:sai_itp:promax:itp-include` | `Promax/sai.c:20` | null | code-source |
| `evidence:sai_itp:api:constant-max-str-len` | `Comum/sai_itp.h:14` | `MAX_STR_LEN` | code-header |
| `evidence:sai_itp:api:function-check-itp-directory` | `Comum/sai_itp.h:20` | `check_itp_directory` | code-header |
| `evidence:sai_itp:api:function-remove-dir` | `Comum/sai_itp.h:22` | `remove_dir` | code-header |
| `evidence:sai_itp:api:type-indexer-ctx` | `Comum/sai_itp.h:27` | `sai_itp_indexer_ctx` | code-header |
| `evidence:sai_itp:api:function-indexer` | `Comum/sai_itp.h:29` | `sai_itp_indexer` | code-header |
| `evidence:sai_itp:api:function-write` | `Comum/sai_itp.h:31` | `sai_itp_write` | code-header |
| `evidence:sai_itp:api:function-feed` | `Comum/sai_itp.h:38` | `sai_itp_feed` | code-header |
| `evidence:sai_itp:api:function-indexer-finish` | `Comum/sai_itp.h:44` | `sai_itp_indexer_finish` | code-header |
| `evidence:sai_itp:api:function-fill-layout` | `Comum/sai_itp.h:46` | `tupi_fill_layout` | code-header |
| `evidence:sai_itp:api:binding-websintesi-entry` | `Websintesi/Fontes/sai_itp.c:51` | `FUNCAO_WS` | code-source |
| `evidence:sai_itp:api:binding-promax-entry` | `Promax/sai.c:133` | `socket_tool_c` | code-source |
