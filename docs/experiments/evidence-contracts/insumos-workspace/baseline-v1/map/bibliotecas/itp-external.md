# Mapa arquitetural: itp-external

Canon: [02-canon.json](../../../production-cell-mapeamento/02-canon.json)

Mapa JSON correspondente: [itp-external.map.json](itp-external.map.json).

Projeções correspondentes: [public-apis.json](../apis/public-apis.json) e
[state-ownership.json](../estado/state-ownership.json).

## Identity and coverage

- [fato observado] `library_id=itp-external`, checkout `itp-external`, branch `main`, HEAD
  `5cf7f7267c32192e339e10e6deddb4d6d810e2c0`, status limpo. O root commit contratado é
  `aeb1c3fc79999918e65020782df1532e52a613e7`.
- **external/vendored: reference by default**. Uma única project identity contém quatro snapshots de distribuição; estes
  não viram quatro novas identities e não se fundem com `itp`, `tupi`, `uitp_indexer` e `xtplib_c` internos.
- [fato observado] A distribuição produz quatro archives independentes, com targets em `libitp/Makefile:8`,
  `libtupi/Makefile:8`, `libuitp_indexer/Makefile:8` e `libxtplib_c/Makefile:8`; inclui dois exemplos, 218 arquivos de
  dados sample e um PDF.
- Cobertura: 33 arquivos em `libitp`, 22 em `libtupi`, 6 em `libuitp_indexer`, 23 em `libxtplib_c`, 4 em code samples,
  218 em data samples, 1 PDF e 2 arquivos de raiz; total 309.

## Layers and responsibilities

- **snapshot-libitp**: [fato observado] Snapshot external/vendored low-level de data, descriptor, partition, segment e
  physical I/O. Modules: `libitp-configuration, libitp-result, libitp-word, libitp-default-words, libitp-descriptor,
  libitp-data, libitp-partition, libitp-segment, libitp-descriptor-file, libitp-storage`
  (`evidence:itp-external:libitp:build:target`, `evidence:itp-external:libitp:data:open`).
- **snapshot-libtupi**: [fato observado] Snapshot external/vendored high-level que compõe handles e iterators sobre
  libitp. Modules: `libtupi-data, libtupi-iterator, libtupi-word, libtupi-trace, libtupi-metadata, libtupi-error,
  libtupi-legacy-swig` (`evidence:itp-external:libtupi:build:target`,
  `evidence:itp-external:libtupi:contract:umbrella`).
- **snapshot-libuitp-indexer**: [fato observado] Snapshot external/vendored de criação e consumo de índices sobre
  ITP/XTP. Modules: `libuitp-index-writer, libuitp-indexed-iterator` (`evidence:itp-external:libuitp:build:target`,
  `evidence:itp-external:libuitp:indexer:init`, `evidence:itp-external:libuitp:iterator:init`).
- **snapshot-libxtplib-c**: [fato observado] Snapshot external/vendored do formato XTP, readers e writer em RAM.
  Modules: `libxtp-format-types, libxtp-data-reader, libxtp-part-reader, libxtp-part-writer, libxtp-words,
  libxtp-serialization` (`evidence:itp-external:libxtp:build:target`, `evidence:itp-external:libxtp:format:version`).
- **distribution-examples**: [fato observado] Exemplos de uso da distribuição e da ligação final, sem ampliar library
  identities. Modules: `sample-basic, sample-index` (`evidence:itp-external:samples:basic:link`,
  `evidence:itp-external:samples:index:link`).

## Public API

- Contagem mecânica total: **505 entradas** — 276 functions, 48 types e 181 constants, todas com binding C.
- `libitp`: **223** — 109 functions, 15 types e 99 constants.
- `libtupi`: **188** — 121 functions, 18 types e 49 constants.
- `libuitp_indexer`: **23** — 11 functions, 6 types e 6 constants.
- `libxtp`: **71** — 35 functions, 9 types e 27 constants.
- Functions contam `prototype` e `function` do ctags; types incluem aliases e tipos públicos nomeados; constants incluem
  macros de domínio, enumerators e objetos `extern const`. Include guards, `restrict` e campos individuais de structs
  não são entradas autônomas. Declarações repetidas são unificadas e preservam todas as evidências.
- Não há install manifest. `export_surface=build-export` registra a superfície distribuída pelo build sem afirmar
  instalação. Headers C oferecem compatibilidade `extern "C"`; isso não duplica entradas como binding C++ autônomo.
- Em `libxtplib_c`, `XTP.h` contém 26 functions. A seleção acrescenta nove em `xtp_word.h`, total 35. A inclusão dos
  cinco headers é explícita e sua ambiguidade de exportação permanece nas limitações.
- `libtupi/tupi_swig.h` foi mantido como modulo interno de binding legado, não como public API gerada ou instalada
  (`evidence:itp-external:libtupi:legacy:swig`).

## Internal modules

- `libitp-descriptor-file` e `libitp-storage` separam persistência do contrato low-level; `libtupi-legacy-swig` não
  altera a superfície pública distribuída; `libxtp-serialization`, `libxtp-words` e suporte de árvore/arrays preservam a
  composição do snapshot XTP.
- `sample-basic` mostra leitura sequencial e `sample-index` mostra criação e leitura filtrada/ordenada de índices. Eles
  são consumidores da distribuição, não bibliotecas adicionais (`evidence:itp-external:samples:basic:link`,
  `evidence:itp-external:samples:index:link`).

## Dependencies

- Direção consumer → provider: `libtupi → libitp` por include/symbol
  (`evidence:itp-external:libtupi:dependency:itp-include`, `evidence:itp-external:libtupi:data:descriptor-free`).
- Direção consumer → provider: `libuitp_indexer → libtupi` por include/symbol
  (`evidence:itp-external:libuitp:dependency:tupi-include`, `evidence:itp-external:libuitp:dependency:tupi-symbol`).
- Direção consumer → provider: `libuitp_indexer → libitp` por include/symbol
  (`evidence:itp-external:libuitp:dependency:itp-include`, `evidence:itp-external:libuitp:dependency:itp-symbol`).
- Direção consumer → provider: `libuitp_indexer → libxtplib_c` por include/symbol
  (`evidence:itp-external:libuitp:dependency:xtp-include`, `evidence:itp-external:libuitp:dependency:xtp-symbol`).
- Exemplos: `sample → libtupi/libitp` e `sample_index → quatro snapshots` por include e link
  (`evidence:itp-external:samples:basic:includes`, `evidence:itp-external:samples:basic:link`,
  `evidence:itp-external:samples:index:includes`, `evidence:itp-external:samples:index:link`).
- Third-party: `libitp → khash` e `libxtplib_c → SGLIB`. POSIX/libc/math incluem `mkfifo`, file descriptors e `fabs`
  (`evidence:itp-external:libitp:third-party:khash-license`, `evidence:itp-external:libxtp:third-party:sglib-license`,
  `evidence:itp-external:libxtp:dependency:math-symbol`).
- Não se emite aresta link de `libtupi` para `libitp` somente por `CFLAGS`: archive estático e include path não propagam
  link target. Os providers externos preservam `external/vendored` e não são reescritos como os projetos internos
  homônimos.
- Busca local não encontrou referência direta a `itp-external` nos checkouts internos selecionados; não há aresta
  comprovada internal project → itp-external nessa cobertura.

## Ownership and lifetime

- `itp_descriptor_t` tem arrays inline e cópia independente; `itp_data_open` copia descriptor/config por valor. Handles
  data, partition e segment têm pares open/close; partition e segment carregam referências emprestadas
  (`evidence:itp-external:libitp:descriptor:fields`, `evidence:itp-external:libitp:data:fields`).
- `tupi_data` permanece com o caller como struct; `tupi_delete_data` libera paths, map e descriptor. Trace é análogo:
  delete libera buffers, não a struct (`evidence:itp-external:libtupi:data:new`,
  `evidence:itp-external:libtupi:data:delete`, `evidence:itp-external:libtupi:trace:delete`).
- `uitp_indexer` embute `XTP_Part` e possui `new_words`; `uitp_indexed_iterator` possui `trace_list` e recursos do
  `tupi_data` interno. Seus finish limpam esses recursos (`evidence:itp-external:libuitp:indexer:finish`,
  `evidence:itp-external:libuitp:iterator:finish`).
- `xtp_destroy` e `xtp_part_destroy` liberam conteúdo, não a struct do caller. Arrays retornados por consultas pertencem
  ao caller (`evidence:itp-external:libxtp:data:destroy`, `evidence:itp-external:libxtp:part:destroy`,
  `evidence:itp-external:libxtp:word:outputs`).

## State and concurrency

- `itp_data_t` contém fd e `is_pipe_empty`; `tupi_data` contém posições, modos, map, layout e iterator flags; indexer
  contém o XTP em construção; os tipos XTP contêm listas, buckets e árvores. Todos os registros de thread_safety ficam
  `not-established`.
- O global `struct word_map *map` é escrito durante init e consumido pelo `qsort`; clean_map o libera. Chamadas
  concorrentes não têm isolamento estabelecido e exigiriam sincronização externa
  (`evidence:itp-external:libuitp:iterator:global-map`, `evidence:itp-external:libuitp:iterator:init-map`).

## Coupling and invariants

- Colisão nominal com internos: 109 functions `itp_*`, 121 `tupi_*`, 11 `uitp_*` e 35 `xtp_*`. Headers/archives das duas
  origens não devem ser misturados sem controle explícito de ABI. O resultado de static link depende dos objetos
  extraídos e da ordem; não se afirma erro universal.
- Public ABI: `tupi_data` expõe low-level pointers e posição, `uitp_indexer` embute `XTP_Part`, e XTP expõe listas,
  buckets e árvores. Prefixos do grafo usam o snapshot para não confundir as project identities.
- Versões persistidas: ITP 89 e XTP 1 são formatos, não releases. Named pipe usa `mkfifo` e ACK/EOT, sem HTTP/proxy
  (`evidence:itp-external:libitp:format:version`, `evidence:itp-external:libxtp:format:version`,
  `evidence:itp-external:libitp:data:pipe-create`).
- Build: C99, `-O2 -march=native -D_GNU_SOURCE` e `ar q`, sem CMake, install/export manifest ou testes no snapshot.
  `-march=native` acopla otimização ao host de build (`evidence:itp-external:libitp:build:flags`,
  `evidence:itp-external:libtupi:build:flags`, `evidence:itp-external:libuitp:build:flags`,
  `evidence:itp-external:libxtp:build:flags`).

## Evidence and limitations

### Proveniência medida

- `libitp`: o sync `f2044521c2ea36cd5dba11917f8ee13dc1cc6121` declara `itp=R1_5_5`. Após remover somente o prelúdio
  literal de copyright, 32/32 C/H coincidem com `itp:R1_5_5`.
- `libtupi`: o mesmo sync declara `tupi=R1_6_3`. Sob a mesma normalização, 21/21 C/H coincidem com `tupi:R1_6_3`. A
  correspondência não prova commit-fonte causal nem funde identities.
- `libuitp_indexer`: 19 de 578 commits pesquisados têm 5/5 C/H idênticos; nenhum tag local teve 5/5. Não há commit-fonte
  único estabelecido.
- `libxtplib_c`: dois de 262 commits têm 22/22 C/H idênticos (`f137ccee0c5a0beb7f05f27f6246d6a1a59e5aec` e
  `5189da033ed4ddb485aafa2485c20dc3b382f0d0`); nenhum tag local teve 22/22.

### Diferenças de escopo

- Baseline local: `itp` 595fc12e0fc5e74ff54b46c66f99906e0be857d4, `tupi` fc30525a444f9dd385e93e9f855d6ae06e85eeff,
  `uitp_indexer` 8c4f34777c5207570ee62c6de9c05991d1b5f2fb, `xtplib_c` 8be9a2b1b959f5a1857d015f1e84fed976d425c3.
- `libitp`: 32 versus 42 C/H, 10 somente internos, 70 functions adicionais no interno. `libtupi`: 21 nomes iguais, com
  `tupi_err_msg` adicionado no interno. `libuitp_indexer`: 5 versus 13 C/H e 24 functions adicionais. `libxtplib_c`: 22
  versus 38 C/H, três somente no snapshot, 19 somente no interno e 75 functions adicionais na seleção pública comparada.
- Essas medidas valem para os HEADs locais citados, não para todos os releases nem produção. Arquivos diferentes podem
  divergir em comentários e/ou semântica; a normalização de copyright foi separada da comparação.

### Limitações

- Não houve compilação nem execução; sucesso de link e comportamento dinâmico não estão verificados.
- Proveniência medida por VCS: libitp corresponde a itp:R1_5_5 e libtupi a tupi:R1_6_3 após remover apenas o prelúdio
  literal de copyright; isso não funde project identities.
- libuitp_indexer tem 19 commits internos com 5/5 C/H idênticos e nenhum tag completo; libxtplib_c tem dois commits com
  22/22 e nenhum tag completo; commit-fonte único não foi estabelecido.
- A comparação nominal de APIs com os projetos internos usa os HEADs locais detalhados no guia, não todos os releases
  nem produção.
- Sem install manifest: quatro Makefiles independentes, C99 e archives. export_surface=build-export preserva essa
  limitação.
- Em libxtplib_c, XTP.h é a superfície mínima consumida por outros snapshots; xtp_const.h, xtp_ret_codes.h, xtp_types.h
  e xtp_word.h foram incluídos como headers públicos distribuídos e análogos ao export interno atual.
- As 35 functions de libxtplib_c no risco de colisão contam XTP.h e xtp_word.h; os 110 nomes do projeto interno atual
  incluem a expansão Read/Writer.
- A busca local não encontrou referência direta a itp-external nos checkouts internos selecionados; produção remota e
  consumidores externos não foram pesquisados.
- Fan-in, fan-out, ciclos e o dependency graph global ficam para o dependency-analyst; as arestas comprovadas estão
  preservadas como consumer → provider em coupling.
- Todos os registros de thread_safety ficam not-established salvo evidência documental posterior; o shared global map
  permanece acoplamento explícito.

### Catálogo de evidências deste mapa

Root commit comum: `aeb1c3fc79999918e65020782df1532e52a613e7`; checkout: `itp-external`. Linhas e símbolos seguem
`evidence.schema.json`. As medidas VCS acima são identificadas por commits; toda evidência de código/build/binding usa
os registros abaixo.

| Evidence ID | Citation | Symbol | Source kind |
| --- | --- | --- | --- |
| `evidence:itp-external:libitp:api:libitp-itp-configuration-h:const-access-random` | `libitp/itp/configuration.h:34` | `ACCESS_RANDOM` | code-header |
| `evidence:itp-external:libitp:api:libitp-itp-configuration-h:const-access-sequential` | `libitp/itp/configuration.h:33` | `ACCESS_SEQUENTIAL` | code-header |
| `evidence:itp-external:libitp:api:libitp-itp-configuration-h:const-access-stream` | `libitp/itp/configuration.h:35` | `ACCESS_STREAM` | code-header |
| `evidence:itp-external:libitp:api:libitp-itp-configuration-h:const-access-unknown` | `libitp/itp/configuration.h:32` | `ACCESS_UNKNOWN` | code-header |
| `evidence:itp-external:libitp:api:libitp-itp-configuration-h:const-itp-last-segment-marker-data` | `libitp/itp/configuration.h:58` | `ITP_LAST_SEGMENT_MARKER_DATA` | code-header |
| `evidence:itp-external:libitp:api:libitp-itp-configuration-h:const-itp-last-segment-marker-none` | `libitp/itp/configuration.h:56` | `ITP_LAST_SEGMENT_MARKER_NONE` | code-header |
| `evidence:itp-external:libitp:api:libitp-itp-configuration-h:const-itp-last-segment-marker-part` | `libitp/itp/configuration.h:57` | `ITP_LAST_SEGMENT_MARKER_PART` | code-header |
| `evidence:itp-external:libitp:api:libitp-itp-configuration-h:const-mode-read` | `libitp/itp/configuration.h:27` | `MODE_READ` | code-header |
| `evidence:itp-external:libitp:api:libitp-itp-configuration-h:const-mode-unknown` | `libitp/itp/configuration.h:25` | `MODE_UNKNOWN` | code-header |
| `evidence:itp-external:libitp:api:libitp-itp-configuration-h:const-mode-write` | `libitp/itp/configuration.h:26` | `MODE_WRITE` | code-header |
| `evidence:itp-external:libitp:api:libitp-itp-configuration-h:func-itp-config-build` | `libitp/itp/configuration.h:61` | `itp_config_build` | code-header |
| `evidence:itp-external:libitp:api:libitp-itp-configuration-h:type-itp-config-access-mode-t` | `libitp/itp/configuration.h:36` | `itp_config_access_mode_t` | code-header |
| `evidence:itp-external:libitp:api:libitp-itp-configuration-h:type-itp-config-open-mode-t` | `libitp/itp/configuration.h:28` | `itp_config_open_mode_t` | code-header |
| `evidence:itp-external:libitp:api:libitp-itp-configuration-h:type-itp-config-tolerancy-t` | `libitp/itp/configuration.h:42` | `itp_config_tolerancy_t` | code-header |
| `evidence:itp-external:libitp:api:libitp-itp-configuration-h:type-itp-configuration-t` | `libitp/itp/configuration.h:50` | `itp_configuration_t` | code-header |
| `evidence:itp-external:libitp:api:libitp-itp-configuration-h:type-itp-last-segment-marker` | `libitp/itp/configuration.h:55` | `itp_last_segment_marker` | code-header |
| `evidence:itp-external:libitp:api:libitp-itp-data-h:const-error-existing` | `libitp/itp/data.h:30` | `ERROR_EXISTING` | code-header |
| `evidence:itp-external:libitp:api:libitp-itp-data-h:const-ignore-existing` | `libitp/itp/data.h:32` | `IGNORE_EXISTING` | code-header |
| `evidence:itp-external:libitp:api:libitp-itp-data-h:const-overwrite-existing` | `libitp/itp/data.h:31` | `OVERWRITE_EXISTING` | code-header |
| `evidence:itp-external:libitp:api:libitp-itp-data-h:func-itp-data-close` | `libitp/itp/data.h:74` | `itp_data_close` | code-header |
| `evidence:itp-external:libitp:api:libitp-itp-data-h:func-itp-data-create` | `libitp/itp/data.h:51` | `itp_data_create` | code-header |
| `evidence:itp-external:libitp:api:libitp-itp-data-h:func-itp-data-find-global-word` | `libitp/itp/data.h:194` | `itp_data_find_global_word` | code-header |
| `evidence:itp-external:libitp:api:libitp-itp-data-h:func-itp-data-find-header-word` | `libitp/itp/data.h:175` | `itp_data_find_header_word` | code-header |
| `evidence:itp-external:libitp:api:libitp-itp-data-h:func-itp-data-find-sort-word` | `libitp/itp/data.h:212` | `itp_data_find_sort_word` | code-header |
| `evidence:itp-external:libitp:api:libitp-itp-data-h:func-itp-data-get-configuration` | `libitp/itp/data.h:95` | `itp_data_get_configuration` | code-header |
| `evidence:itp-external:libitp:api:libitp-itp-data-h:func-itp-data-get-descriptor` | `libitp/itp/data.h:87` | `itp_data_get_descriptor` | code-header |
| `evidence:itp-external:libitp:api:libitp-itp-data-h:func-itp-data-get-global-word` | `libitp/itp/data.h:203` | `itp_data_get_global_word` | code-header |
| `evidence:itp-external:libitp:api:libitp-itp-data-h:func-itp-data-get-global-word-value` | `libitp/itp/data.h:241` | `itp_data_get_global_word_value` | code-header |
| `evidence:itp-external:libitp:api:libitp-itp-data-h:func-itp-data-get-header-word` | `libitp/itp/data.h:184` | `itp_data_get_header_word` | code-header |
| `evidence:itp-external:libitp:api:libitp-itp-data-h:func-itp-data-get-max-regs` | `libitp/itp/data.h:298` | `itp_data_get_max_regs` | code-header |
| `evidence:itp-external:libitp:api:libitp-itp-data-h:func-itp-data-get-partition-count` | `libitp/itp/data.h:79` | `itp_data_get_partition_count` | code-header |
| `evidence:itp-external:libitp:api:libitp-itp-data-h:func-itp-data-get-record-size` | `libitp/itp/data.h:266` | `itp_data_get_record_size` | code-header |
| `evidence:itp-external:libitp:api:libitp-itp-data-h:func-itp-data-get-revision` | `libitp/itp/data.h:165` | `itp_data_get_revision` | code-header |
| `evidence:itp-external:libitp:api:libitp-itp-data-h:func-itp-data-get-sort-word` | `libitp/itp/data.h:221` | `itp_data_get_sort_word` | code-header |
| `evidence:itp-external:libitp:api:libitp-itp-data-h:func-itp-data-get-sort-words` | `libitp/itp/data.h:231` | `itp_data_get_sort_words` | code-header |
| `evidence:itp-external:libitp:api:libitp-itp-data-h:func-itp-data-get-version` | `libitp/itp/data.h:157` | `itp_data_get_version` | code-header |
| `evidence:itp-external:libitp:api:libitp-itp-data-h:func-itp-data-has-record-kind` | `libitp/itp/data.h:286` | `itp_data_has_record_kind` | code-header |
| `evidence:itp-external:libitp:api:libitp-itp-data-h:func-itp-data-is-complete` | `libitp/itp/data.h:315` | `itp_data_is_complete` | code-header |
| `evidence:itp-external:libitp:api:libitp-itp-data-h:func-itp-data-is-empty` | `libitp/itp/data.h:116` | `itp_data_is_empty` | code-header |
| `evidence:itp-external:libitp:api:libitp-itp-data-h:func-itp-data-is-pipe` | `libitp/itp/data.h:107` | `itp_data_is_pipe` | code-header |
| `evidence:itp-external:libitp:api:libitp-itp-data-h:func-itp-data-open` | `libitp/itp/data.h:68` | `itp_data_open` | code-header |
| `evidence:itp-external:libitp:api:libitp-itp-data-h:func-itp-data-read-pipe` | `libitp/itp/data.h:131` | `itp_data_read_pipe` | code-header |
| `evidence:itp-external:libitp:api:libitp-itp-data-h:func-itp-data-record-new` | `libitp/itp/data.h:277` | `itp_data_record_new` | code-header |
| `evidence:itp-external:libitp:api:libitp-itp-data-h:func-itp-data-set-global-word-value` | `libitp/itp/data.h:251` | `itp_data_set_global_word_value` | code-header |
| `evidence:itp-external:libitp:api:libitp-itp-data-h:func-itp-data-write-pipe` | `libitp/itp/data.h:143` | `itp_data_write_pipe` | code-header |
| `evidence:itp-external:libitp:api:libitp-itp-data-h:type-itp-data-create-behavior` | `libitp/itp/data.h:29` | `itp_data_create_behavior` | code-header |
| `evidence:itp-external:libitp:api:libitp-itp-data-h:type-itp-data-t` | `libitp/itp/data.h:27` | `itp_data_t` | code-header |
| `evidence:itp-external:libitp:api:libitp-itp-default-words-h:const-itp-dim-2d` | `libitp/itp/default_words.h:29` | `ITP_DIM_2D` | code-header |
| `evidence:itp-external:libitp:api:libitp-itp-default-words-h:const-itp-dim-3d` | `libitp/itp/default_words.h:32` | `ITP_DIM_3D` | code-header |
| `evidence:itp-external:libitp:api:libitp-itp-default-words-h:const-itp-domain-depth` | `libitp/itp/default_words.h:88` | `ITP_DOMAIN_DEPTH` | code-header |
| `evidence:itp-external:libitp:api:libitp-itp-default-words-h:const-itp-domain-fk` | `libitp/itp/default_words.h:76` | `ITP_DOMAIN_FK` | code-header |
| `evidence:itp-external:libitp:api:libitp-itp-default-words-h:const-itp-domain-flexed` | `libitp/itp/default_words.h:94` | `ITP_DOMAIN_FLEXED` | code-header |
| `evidence:itp-external:libitp:api:libitp-itp-default-words-h:const-itp-domain-ft` | `libitp/itp/default_words.h:73` | `ITP_DOMAIN_FT` | code-header |
| `evidence:itp-external:libitp:api:libitp-itp-default-words-h:const-itp-domain-fx` | `libitp/itp/default_words.h:70` | `ITP_DOMAIN_FX` | code-header |
| `evidence:itp-external:libitp:api:libitp-itp-default-words-h:const-itp-domain-mbt` | `libitp/itp/default_words.h:85` | `ITP_DOMAIN_MBT` | code-header |
| `evidence:itp-external:libitp:api:libitp-itp-default-words-h:const-itp-domain-semb` | `libitp/itp/default_words.h:82` | `ITP_DOMAIN_SEMB` | code-header |
| `evidence:itp-external:libitp:api:libitp-itp-default-words-h:const-itp-domain-taup` | `libitp/itp/default_words.h:79` | `ITP_DOMAIN_TAUP` | code-header |
| `evidence:itp-external:libitp:api:libitp-itp-default-words-h:const-itp-domain-tslice` | `libitp/itp/default_words.h:91` | `ITP_DOMAIN_TSLICE` | code-header |
| `evidence:itp-external:libitp:api:libitp-itp-default-words-h:const-itp-domain-tx` | `libitp/itp/default_words.h:67` | `ITP_DOMAIN_TX` | code-header |
| `evidence:itp-external:libitp:api:libitp-itp-default-words-h:const-itp-domain-unknown` | `libitp/itp/default_words.h:64` | `ITP_DOMAIN_UNKNOWN` | code-header |
| `evidence:itp-external:libitp:api:libitp-itp-default-words-h:const-itp-sealand-land` | `libitp/itp/default_words.h:37` | `ITP_SEALAND_LAND` | code-header |
| `evidence:itp-external:libitp:api:libitp-itp-default-words-h:const-itp-sealand-sea` | `libitp/itp/default_words.h:40` | `ITP_SEALAND_SEA` | code-header |
| `evidence:itp-external:libitp:api:libitp-itp-default-words-h:const-itp-stack-pos` | `libitp/itp/default_words.h:48` | `ITP_STACK_POS` | code-header |
| `evidence:itp-external:libitp:api:libitp-itp-default-words-h:const-itp-stack-pre` | `libitp/itp/default_words.h:45` | `ITP_STACK_PRE` | code-header |
| `evidence:itp-external:libitp:api:libitp-itp-default-words-h:const-itp-trc-type-dead` | `libitp/itp/default_words.h:104` | `ITP_TRC_TYPE_DEAD` | code-header |
| `evidence:itp-external:libitp:api:libitp-itp-default-words-h:const-itp-trc-type-dummy` | `libitp/itp/default_words.h:107` | `ITP_TRC_TYPE_DUMMY` | code-header |
| `evidence:itp-external:libitp:api:libitp-itp-default-words-h:const-itp-trc-type-live` | `libitp/itp/default_words.h:101` | `ITP_TRC_TYPE_LIVE` | code-header |
| `evidence:itp-external:libitp:api:libitp-itp-default-words-h:const-itp-trc-type-sweep` | `libitp/itp/default_words.h:116` | `ITP_TRC_TYPE_SWEEP` | code-header |
| `evidence:itp-external:libitp:api:libitp-itp-default-words-h:const-itp-trc-type-tbreak` | `libitp/itp/default_words.h:110` | `ITP_TRC_TYPE_TBREAK` | code-header |
| `evidence:itp-external:libitp:api:libitp-itp-default-words-h:const-itp-trc-type-timing` | `libitp/itp/default_words.h:119` | `ITP_TRC_TYPE_TIMING` | code-header |
| `evidence:itp-external:libitp:api:libitp-itp-default-words-h:const-itp-trc-type-uphole` | `libitp/itp/default_words.h:113` | `ITP_TRC_TYPE_UPHOLE` | code-header |
| `evidence:itp-external:libitp:api:libitp-itp-default-words-h:const-itp-trc-type-wbreak` | `libitp/itp/default_words.h:122` | `ITP_TRC_TYPE_WBREAK` | code-header |
| `evidence:itp-external:libitp:api:libitp-itp-default-words-h:const-itp-unit-ft` | `libitp/itp/default_words.h:53` | `ITP_UNIT_FT` | code-header |
| `evidence:itp-external:libitp:api:libitp-itp-default-words-h:const-itp-unit-met` | `libitp/itp/default_words.h:59` | `ITP_UNIT_MET` | code-header |
| `evidence:itp-external:libitp:api:libitp-itp-default-words-h:const-itp-unit-secarc` | `libitp/itp/default_words.h:56` | `ITP_UNIT_SECARC` | code-header |
| `evidence:itp-external:libitp:api:libitp-itp-descriptor-h:const-itp-max-sort` | `libitp/itp/descriptor.h:34` | `ITP_MAX_SORT` | code-header |
| `evidence:itp-external:libitp:api:libitp-itp-descriptor-h:const-itp-record-header` | `libitp/itp/descriptor.h:41` | `ITP_RECORD_HEADER` | code-header |
| `evidence:itp-external:libitp:api:libitp-itp-descriptor-h:const-itp-record-samples` | `libitp/itp/descriptor.h:40` | `ITP_RECORD_SAMPLES` | code-header |
| `evidence:itp-external:libitp:api:libitp-itp-descriptor-h:const-itp-record-sort` | `libitp/itp/descriptor.h:42` | `ITP_RECORD_SORT` | code-header |
| `evidence:itp-external:libitp:api:libitp-itp-descriptor-h:func-itp-descriptor-add-global-word` | `libitp/itp/descriptor.h:238` | `itp_descriptor_add_global_word` | code-header |
| `evidence:itp-external:libitp:api:libitp-itp-descriptor-h:func-itp-descriptor-add-global-word-std` | `libitp/itp/descriptor.h:294` | `itp_descriptor_add_global_word_std` | code-header |
| `evidence:itp-external:libitp:api:libitp-itp-descriptor-h:func-itp-descriptor-add-header-word` | `libitp/itp/descriptor.h:259` | `itp_descriptor_add_header_word` | code-header |
| `evidence:itp-external:libitp:api:libitp-itp-descriptor-h:func-itp-descriptor-add-header-word-std` | `libitp/itp/descriptor.h:311` | `itp_descriptor_add_header_word_std` | code-header |
| `evidence:itp-external:libitp:api:libitp-itp-descriptor-h:func-itp-descriptor-add-sort-word` | `libitp/itp/descriptor.h:277` | `itp_descriptor_add_sort_word` | code-header |
| `evidence:itp-external:libitp:api:libitp-itp-descriptor-h:func-itp-descriptor-calculate-min-max` | `libitp/itp/descriptor.h:430` | `itp_descriptor_calculate_min_max` | code-header |
| `evidence:itp-external:libitp:api:libitp-itp-descriptor-h:func-itp-descriptor-copy` | `libitp/itp/descriptor.h:81` | `itp_descriptor_copy` | code-header |
| `evidence:itp-external:libitp:api:libitp-itp-descriptor-h:func-itp-descriptor-del-global-word` | `libitp/itp/descriptor.h:369` | `itp_descriptor_del_global_word` | code-header |
| `evidence:itp-external:libitp:api:libitp-itp-descriptor-h:func-itp-descriptor-del-header-word` | `libitp/itp/descriptor.h:382` | `itp_descriptor_del_header_word` | code-header |
| `evidence:itp-external:libitp:api:libitp-itp-descriptor-h:func-itp-descriptor-del-sort-word` | `libitp/itp/descriptor.h:394` | `itp_descriptor_del_sort_word` | code-header |
| `evidence:itp-external:libitp:api:libitp-itp-descriptor-h:func-itp-descriptor-find-global-word` | `libitp/itp/descriptor.h:145` | `itp_descriptor_find_global_word` | code-header |
| `evidence:itp-external:libitp:api:libitp-itp-descriptor-h:func-itp-descriptor-find-header-word` | `libitp/itp/descriptor.h:126` | `itp_descriptor_find_header_word` | code-header |
| `evidence:itp-external:libitp:api:libitp-itp-descriptor-h:func-itp-descriptor-find-sort-word` | `libitp/itp/descriptor.h:163` | `itp_descriptor_find_sort_word` | code-header |
| `evidence:itp-external:libitp:api:libitp-itp-descriptor-h:func-itp-descriptor-free` | `libitp/itp/descriptor.h:100` | `itp_descriptor_free` | code-header |
| `evidence:itp-external:libitp:api:libitp-itp-descriptor-h:func-itp-descriptor-get-global-word` | `libitp/itp/descriptor.h:154` | `itp_descriptor_get_global_word` | code-header |
| `evidence:itp-external:libitp:api:libitp-itp-descriptor-h:func-itp-descriptor-get-global-word-count` | `libitp/itp/descriptor.h:476` | `itp_descriptor_get_global_word_count` | code-header |
| `evidence:itp-external:libitp:api:libitp-itp-descriptor-h:func-itp-descriptor-get-global-word-value` | `libitp/itp/descriptor.h:412` | `itp_descriptor_get_global_word_value` | code-header |
| `evidence:itp-external:libitp:api:libitp-itp-descriptor-h:func-itp-descriptor-get-header-word` | `libitp/itp/descriptor.h:135` | `itp_descriptor_get_header_word` | code-header |
| `evidence:itp-external:libitp:api:libitp-itp-descriptor-h:func-itp-descriptor-get-header-word-count` | `libitp/itp/descriptor.h:483` | `itp_descriptor_get_header_word_count` | code-header |
| `evidence:itp-external:libitp:api:libitp-itp-descriptor-h:func-itp-descriptor-get-max-regs` | `libitp/itp/descriptor.h:453` | `itp_descriptor_get_max_regs` | code-header |
| `evidence:itp-external:libitp:api:libitp-itp-descriptor-h:func-itp-descriptor-get-record-size` | `libitp/itp/descriptor.h:197` | `itp_descriptor_get_record_size` | code-header |
| `evidence:itp-external:libitp:api:libitp-itp-descriptor-h:func-itp-descriptor-get-revision` | `libitp/itp/descriptor.h:116` | `itp_descriptor_get_revision` | code-header |
| `evidence:itp-external:libitp:api:libitp-itp-descriptor-h:func-itp-descriptor-get-sort-word` | `libitp/itp/descriptor.h:172` | `itp_descriptor_get_sort_word` | code-header |
| `evidence:itp-external:libitp:api:libitp-itp-descriptor-h:func-itp-descriptor-get-sort-word-count` | `libitp/itp/descriptor.h:490` | `itp_descriptor_get_sort_word_count` | code-header |
| `evidence:itp-external:libitp:api:libitp-itp-descriptor-h:func-itp-descriptor-get-sort-words` | `libitp/itp/descriptor.h:182` | `itp_descriptor_get_sort_words` | code-header |
| `evidence:itp-external:libitp:api:libitp-itp-descriptor-h:func-itp-descriptor-get-version` | `libitp/itp/descriptor.h:108` | `itp_descriptor_get_version` | code-header |
| `evidence:itp-external:libitp:api:libitp-itp-descriptor-h:func-itp-descriptor-has-record-kind` | `libitp/itp/descriptor.h:217` | `itp_descriptor_has_record_kind` | code-header |
| `evidence:itp-external:libitp:api:libitp-itp-descriptor-h:func-itp-descriptor-is-global-man` | `libitp/itp/descriptor.h:344` | `itp_descriptor_is_global_man` | code-header |
| `evidence:itp-external:libitp:api:libitp-itp-descriptor-h:func-itp-descriptor-is-global-std` | `libitp/itp/descriptor.h:322` | `itp_descriptor_is_global_std` | code-header |
| `evidence:itp-external:libitp:api:libitp-itp-descriptor-h:func-itp-descriptor-is-header-man` | `libitp/itp/descriptor.h:356` | `itp_descriptor_is_header_man` | code-header |
| `evidence:itp-external:libitp:api:libitp-itp-descriptor-h:func-itp-descriptor-is-header-std` | `libitp/itp/descriptor.h:333` | `itp_descriptor_is_header_std` | code-header |
| `evidence:itp-external:libitp:api:libitp-itp-descriptor-h:func-itp-descriptor-is-pipe` | `libitp/itp/descriptor.h:469` | `itp_descriptor_is_pipe` | code-header |
| `evidence:itp-external:libitp:api:libitp-itp-descriptor-h:func-itp-descriptor-iter-global-word` | `libitp/itp/descriptor.h:510` | `itp_descriptor_iter_global_word` | code-header |
| `evidence:itp-external:libitp:api:libitp-itp-descriptor-h:func-itp-descriptor-iter-header-word` | `libitp/itp/descriptor.h:529` | `itp_descriptor_iter_header_word` | code-header |
| `evidence:itp-external:libitp:api:libitp-itp-descriptor-h:func-itp-descriptor-iter-sort-word` | `libitp/itp/descriptor.h:548` | `itp_descriptor_iter_sort_word` | code-header |
| `evidence:itp-external:libitp:api:libitp-itp-descriptor-h:func-itp-descriptor-load` | `libitp/itp/descriptor.h:68` | `itp_descriptor_load` | code-header |
| `evidence:itp-external:libitp:api:libitp-itp-descriptor-h:func-itp-descriptor-new` | `libitp/itp/descriptor.h:58` | `itp_descriptor_new` | code-header |
| `evidence:itp-external:libitp:api:libitp-itp-descriptor-h:func-itp-descriptor-record-new` | `libitp/itp/descriptor.h:208` | `itp_descriptor_record_new` | code-header |
| `evidence:itp-external:libitp:api:libitp-itp-descriptor-h:func-itp-descriptor-save` | `libitp/itp/descriptor.h:90` | `itp_descriptor_save` | code-header |
| `evidence:itp-external:libitp:api:libitp-itp-descriptor-h:func-itp-descriptor-set-global-word-value` | `libitp/itp/descriptor.h:403` | `itp_descriptor_set_global_word_value` | code-header |
| `evidence:itp-external:libitp:api:libitp-itp-descriptor-h:func-itp-descriptor-set-pipe` | `libitp/itp/descriptor.h:461` | `itp_descriptor_set_pipe` | code-header |
| `evidence:itp-external:libitp:api:libitp-itp-descriptor-h:type-itp-descriptor-t` | `libitp/itp/descriptor.h:48` | `itp_descriptor_t` | code-header |
| `evidence:itp-external:libitp:api:libitp-itp-descriptor-h:type-itp-record-kind` | `libitp/itp/descriptor.h:39` | `itp_record_kind` | code-header |
| `evidence:itp-external:libitp:api:libitp-itp-partition-h:func-itp-partition-close` | `libitp/itp/partition.h:48` | `itp_partition_close` | code-header |
| `evidence:itp-external:libitp:api:libitp-itp-partition-h:func-itp-partition-get-min-max-record` | `libitp/itp/partition.h:129` | `itp_partition_get_min_max_record` | code-header |
| `evidence:itp-external:libitp:api:libitp-itp-partition-h:func-itp-partition-get-record-count` | `libitp/itp/partition.h:89` | `itp_partition_get_record_count` | code-header |
| `evidence:itp-external:libitp:api:libitp-itp-partition-h:func-itp-partition-get-record-counts` | `libitp/itp/partition.h:104` | `itp_partition_get_record_counts` | code-header |
| `evidence:itp-external:libitp:api:libitp-itp-partition-h:func-itp-partition-is-complete` | `libitp/itp/partition.h:150` | `itp_partition_is_complete` | code-header |
| `evidence:itp-external:libitp:api:libitp-itp-partition-h:func-itp-partition-is-last` | `libitp/itp/partition.h:76` | `itp_partition_is_last` | code-header |
| `evidence:itp-external:libitp:api:libitp-itp-partition-h:func-itp-partition-open` | `libitp/itp/partition.h:41` | `itp_partition_open` | code-header |
| `evidence:itp-external:libitp:api:libitp-itp-partition-h:func-itp-partition-remove` | `libitp/itp/partition.h:138` | `itp_partition_remove` | code-header |
| `evidence:itp-external:libitp:api:libitp-itp-partition-h:func-itp-partition-segment-count` | `libitp/itp/partition.h:63` | `itp_partition_segment_count` | code-header |
| `evidence:itp-external:libitp:api:libitp-itp-partition-h:type-itp-partition-t` | `libitp/itp/partition.h:32` | `itp_partition_t` | code-header |
| `evidence:itp-external:libitp:api:libitp-itp-result-h:const-itp-result-data-mkdir-error` | `libitp/itp/result.h:64` | `ITP_RESULT_DATA_MKDIR_ERROR` | code-header |
| `evidence:itp-external:libitp:api:libitp-itp-result-h:const-itp-result-data-rmdir-error` | `libitp/itp/result.h:65` | `ITP_RESULT_DATA_RMDIR_ERROR` | code-header |
| `evidence:itp-external:libitp:api:libitp-itp-result-h:const-itp-result-dir-error` | `libitp/itp/result.h:63` | `ITP_RESULT_DIR_ERROR` | code-header |
| `evidence:itp-external:libitp:api:libitp-itp-result-h:const-itp-result-empty-data` | `libitp/itp/result.h:46` | `ITP_RESULT_EMPTY_DATA` | code-header |
| `evidence:itp-external:libitp:api:libitp-itp-result-h:const-itp-result-empty-partition` | `libitp/itp/result.h:45` | `ITP_RESULT_EMPTY_PARTITION` | code-header |
| `evidence:itp-external:libitp:api:libitp-itp-result-h:const-itp-result-empty-segment` | `libitp/itp/result.h:69` | `ITP_RESULT_EMPTY_SEGMENT` | code-header |
| `evidence:itp-external:libitp:api:libitp-itp-result-h:const-itp-result-error` | `libitp/itp/result.h:24` | `ITP_RESULT_ERROR` | code-header |
| `evidence:itp-external:libitp:api:libitp-itp-result-h:const-itp-result-error-crc` | `libitp/itp/result.h:25` | `ITP_RESULT_ERROR_CRC` | code-header |
| `evidence:itp-external:libitp:api:libitp-itp-result-h:const-itp-result-file-open-error` | `libitp/itp/result.h:29` | `ITP_RESULT_FILE_OPEN_ERROR` | code-header |
| `evidence:itp-external:libitp:api:libitp-itp-result-h:const-itp-result-file-read-error` | `libitp/itp/result.h:31` | `ITP_RESULT_FILE_READ_ERROR` | code-header |
| `evidence:itp-external:libitp:api:libitp-itp-result-h:const-itp-result-file-write-error` | `libitp/itp/result.h:30` | `ITP_RESULT_FILE_WRITE_ERROR` | code-header |
| `evidence:itp-external:libitp:api:libitp-itp-result-h:const-itp-result-invalid-operation` | `libitp/itp/result.h:47` | `ITP_RESULT_INVALID_OPERATION` | code-header |
| `evidence:itp-external:libitp:api:libitp-itp-result-h:const-itp-result-invalid-pos` | `libitp/itp/result.h:38` | `ITP_RESULT_INVALID_POS` | code-header |
| `evidence:itp-external:libitp:api:libitp-itp-result-h:const-itp-result-missing-segment-file` | `libitp/itp/result.h:41` | `ITP_RESULT_MISSING_SEGMENT_FILE` | code-header |
| `evidence:itp-external:libitp:api:libitp-itp-result-h:const-itp-result-no-header` | `libitp/itp/result.h:39` | `ITP_RESULT_NO_HEADER` | code-header |
| `evidence:itp-external:libitp:api:libitp-itp-result-h:const-itp-result-no-memory` | `libitp/itp/result.h:28` | `ITP_RESULT_NO_MEMORY` | code-header |
| `evidence:itp-external:libitp:api:libitp-itp-result-h:const-itp-result-no-sort` | `libitp/itp/result.h:40` | `ITP_RESULT_NO_SORT` | code-header |
| `evidence:itp-external:libitp:api:libitp-itp-result-h:const-itp-result-ok` | `libitp/itp/result.h:23` | `ITP_RESULT_OK` | code-header |
| `evidence:itp-external:libitp:api:libitp-itp-result-h:const-itp-result-partition-mkdir-error` | `libitp/itp/result.h:62` | `ITP_RESULT_PARTITION_MKDIR_ERROR` | code-header |
| `evidence:itp-external:libitp:api:libitp-itp-result-h:const-itp-result-path-not-found` | `libitp/itp/result.h:26` | `ITP_RESULT_PATH_NOT_FOUND` | code-header |
| `evidence:itp-external:libitp:api:libitp-itp-result-h:const-itp-result-path-too-long` | `libitp/itp/result.h:48` | `ITP_RESULT_PATH_TOO_LONG` | code-header |
| `evidence:itp-external:libitp:api:libitp-itp-result-h:const-itp-result-pipe-eot` | `libitp/itp/result.h:66` | `ITP_RESULT_PIPE_EOT` | code-header |
| `evidence:itp-external:libitp:api:libitp-itp-result-h:const-itp-result-pipe-unexpected-bytes-read` | `libitp/itp/result.h:67` | `ITP_RESULT_PIPE_UNEXPECTED_BYTES_READ` | code-header |
| `evidence:itp-external:libitp:api:libitp-itp-result-h:const-itp-result-pipe-unexpected-first-signal` | `libitp/itp/result.h:68` | `ITP_RESULT_PIPE_UNEXPECTED_FIRST_SIGNAL` | code-header |
| `evidence:itp-external:libitp:api:libitp-itp-result-h:const-itp-result-premature-eof` | `libitp/itp/result.h:32` | `ITP_RESULT_PREMATURE_EOF` | code-header |
| `evidence:itp-external:libitp:api:libitp-itp-result-h:const-itp-result-section-not-found` | `libitp/itp/result.h:27` | `ITP_RESULT_SECTION_NOT_FOUND` | code-header |
| `evidence:itp-external:libitp:api:libitp-itp-result-h:const-itp-result-word-change-nskeys` | `libitp/itp/result.h:60` | `ITP_RESULT_WORD_CHANGE_NSKEYS` | code-header |
| `evidence:itp-external:libitp:api:libitp-itp-result-h:const-itp-result-word-del-man` | `libitp/itp/result.h:54` | `ITP_RESULT_WORD_DEL_MAN` | code-header |
| `evidence:itp-external:libitp:api:libitp-itp-result-h:const-itp-result-word-del-sort` | `libitp/itp/result.h:61` | `ITP_RESULT_WORD_DEL_SORT` | code-header |
| `evidence:itp-external:libitp:api:libitp-itp-result-h:const-itp-result-word-exists` | `libitp/itp/result.h:51` | `ITP_RESULT_WORD_EXISTS` | code-header |
| `evidence:itp-external:libitp:api:libitp-itp-result-h:const-itp-result-word-incomplete` | `libitp/itp/result.h:55` | `ITP_RESULT_WORD_INCOMPLETE` | code-header |
| `evidence:itp-external:libitp:api:libitp-itp-result-h:const-itp-result-word-invalid-index` | `libitp/itp/result.h:49` | `ITP_RESULT_WORD_INVALID_INDEX` | code-header |
| `evidence:itp-external:libitp:api:libitp-itp-result-h:const-itp-result-word-invalid-type` | `libitp/itp/result.h:50` | `ITP_RESULT_WORD_INVALID_TYPE` | code-header |
| `evidence:itp-external:libitp:api:libitp-itp-result-h:const-itp-result-word-is-std` | `libitp/itp/result.h:52` | `ITP_RESULT_WORD_IS_STD` | code-header |
| `evidence:itp-external:libitp:api:libitp-itp-result-h:const-itp-result-word-isnot-std` | `libitp/itp/result.h:53` | `ITP_RESULT_WORD_ISNOT_STD` | code-header |
| `evidence:itp-external:libitp:api:libitp-itp-result-h:const-itp-result-word-max-words` | `libitp/itp/result.h:57` | `ITP_RESULT_WORD_MAX_WORDS` | code-header |
| `evidence:itp-external:libitp:api:libitp-itp-result-h:const-itp-result-word-no-words` | `libitp/itp/result.h:58` | `ITP_RESULT_WORD_NO_WORDS` | code-header |
| `evidence:itp-external:libitp:api:libitp-itp-result-h:const-itp-result-word-not-found` | `libitp/itp/result.h:59` | `ITP_RESULT_WORD_NOT_FOUND` | code-header |
| `evidence:itp-external:libitp:api:libitp-itp-result-h:const-itp-result-word-wrong-chars` | `libitp/itp/result.h:56` | `ITP_RESULT_WORD_WRONG_CHARS` | code-header |
| `evidence:itp-external:libitp:api:libitp-itp-result-h:const-itp-result-wrong-close` | `libitp/itp/result.h:44` | `ITP_RESULT_WRONG_CLOSE` | code-header |
| `evidence:itp-external:libitp:api:libitp-itp-result-h:const-itp-result-wrong-format` | `libitp/itp/result.h:33` | `ITP_RESULT_WRONG_FORMAT` | code-header |
| `evidence:itp-external:libitp:api:libitp-itp-result-h:const-itp-result-wrong-narqs` | `libitp/itp/result.h:42` | `ITP_RESULT_WRONG_NARQS` | code-header |
| `evidence:itp-external:libitp:api:libitp-itp-result-h:const-itp-result-wrong-partition` | `libitp/itp/result.h:36` | `ITP_RESULT_WRONG_PARTITION` | code-header |
| `evidence:itp-external:libitp:api:libitp-itp-result-h:const-itp-result-wrong-revision` | `libitp/itp/result.h:35` | `ITP_RESULT_WRONG_REVISION` | code-header |
| `evidence:itp-external:libitp:api:libitp-itp-result-h:const-itp-result-wrong-segment` | `libitp/itp/result.h:37` | `ITP_RESULT_WRONG_SEGMENT` | code-header |
| `evidence:itp-external:libitp:api:libitp-itp-result-h:const-itp-result-wrong-tamreg` | `libitp/itp/result.h:43` | `ITP_RESULT_WRONG_TAMREG` | code-header |
| `evidence:itp-external:libitp:api:libitp-itp-result-h:const-itp-result-wrong-version` | `libitp/itp/result.h:34` | `ITP_RESULT_WRONG_VERSION` | code-header |
| `evidence:itp-external:libitp:api:libitp-itp-result-h:func-itp-log-result` | `libitp/itp/result.h:85` | `itp_log_result` | code-header |
| `evidence:itp-external:libitp:api:libitp-itp-result-h:type-itp-result-t` | `libitp/itp/result.h:70` | `itp_result_t` | code-header |
| `evidence:itp-external:libitp:api:libitp-itp-segment-h:func-itp-segment-close-read` | `libitp/itp/segment.h:47` | `itp_segment_close_read` | code-header |
| `evidence:itp-external:libitp:api:libitp-itp-segment-h:func-itp-segment-close-write` | `libitp/itp/segment.h:55` | `itp_segment_close_write` | code-header |
| `evidence:itp-external:libitp:api:libitp-itp-segment-h:func-itp-segment-get-last-marker` | `libitp/itp/segment.h:84` | `itp_segment_get_last_marker` | code-header |
| `evidence:itp-external:libitp:api:libitp-itp-segment-h:func-itp-segment-get-max-record` | `libitp/itp/segment.h:125` | `itp_segment_get_max_record` | code-header |
| `evidence:itp-external:libitp:api:libitp-itp-segment-h:func-itp-segment-get-min-record` | `libitp/itp/segment.h:116` | `itp_segment_get_min_record` | code-header |
| `evidence:itp-external:libitp:api:libitp-itp-segment-h:func-itp-segment-get-record` | `libitp/itp/segment.h:107` | `itp_segment_get_record` | code-header |
| `evidence:itp-external:libitp:api:libitp-itp-segment-h:func-itp-segment-get-record-count` | `libitp/itp/segment.h:94` | `itp_segment_get_record_count` | code-header |
| `evidence:itp-external:libitp:api:libitp-itp-segment-h:func-itp-segment-get-size` | `libitp/itp/segment.h:153` | `itp_segment_get_size` | code-header |
| `evidence:itp-external:libitp:api:libitp-itp-segment-h:func-itp-segment-is-full` | `libitp/itp/segment.h:144` | `itp_segment_is_full` | code-header |
| `evidence:itp-external:libitp:api:libitp-itp-segment-h:func-itp-segment-is-last` | `libitp/itp/segment.h:66` | `itp_segment_is_last` | code-header |
| `evidence:itp-external:libitp:api:libitp-itp-segment-h:func-itp-segment-is-last-partition` | `libitp/itp/segment.h:76` | `itp_segment_is_last_partition` | code-header |
| `evidence:itp-external:libitp:api:libitp-itp-segment-h:func-itp-segment-open` | `libitp/itp/segment.h:40` | `itp_segment_open` | code-header |
| `evidence:itp-external:libitp:api:libitp-itp-segment-h:func-itp-segment-write-trace` | `libitp/itp/segment.h:136` | `itp_segment_write_trace` | code-header |
| `evidence:itp-external:libitp:api:libitp-itp-segment-h:type-itp-segment-t` | `libitp/itp/segment.h:32` | `itp_segment_t` | code-header |
| `evidence:itp-external:libitp:api:libitp-itp-word-h:const-double` | `libitp/itp/word.h:47` | `DOUBLE` | code-header |
| `evidence:itp-external:libitp:api:libitp-itp-word-h:const-float` | `libitp/itp/word.h:45` | `FLOAT` | code-header |
| `evidence:itp-external:libitp:api:libitp-itp-word-h:const-integer` | `libitp/itp/word.h:44` | `INTEGER` | code-header |
| `evidence:itp-external:libitp:api:libitp-itp-word-h:const-itp-max-word-desc-size` | `libitp/itp/word.h:39` | `ITP_MAX_WORD_DESC_SIZE` | code-header |
| `evidence:itp-external:libitp:api:libitp-itp-word-h:const-itp-max-word-key-size` | `libitp/itp/word.h:33` | `ITP_MAX_WORD_KEY_SIZE` | code-header |
| `evidence:itp-external:libitp:api:libitp-itp-word-h:const-long` | `libitp/itp/word.h:46` | `LONG` | code-header |
| `evidence:itp-external:libitp:api:libitp-itp-word-h:const-word-type-unknown` | `libitp/itp/word.h:43` | `WORD_TYPE_UNKNOWN` | code-header |
| `evidence:itp-external:libitp:api:libitp-itp-word-h:func-itp-value-cmp` | `libitp/itp/word.h:145` | `itp_value_cmp` | code-header |
| `evidence:itp-external:libitp:api:libitp-itp-word-h:func-itp-value-from-double` | `libitp/itp/word.h:201` | `itp_value_from_double` | code-header |
| `evidence:itp-external:libitp:api:libitp-itp-word-h:func-itp-value-from-float` | `libitp/itp/word.h:194` | `itp_value_from_float` | code-header |
| `evidence:itp-external:libitp:api:libitp-itp-word-h:func-itp-value-from-int` | `libitp/itp/word.h:180` | `itp_value_from_int` | code-header |
| `evidence:itp-external:libitp:api:libitp-itp-word-h:func-itp-value-from-long` | `libitp/itp/word.h:187` | `itp_value_from_long` | code-header |
| `evidence:itp-external:libitp:api:libitp-itp-word-h:func-itp-value-from-type` | `libitp/itp/word.h:213` | `itp_value_from_type` | code-header |
| `evidence:itp-external:libitp:api:libitp-itp-word-h:func-itp-value-to-double` | `libitp/itp/word.h:173` | `itp_value_to_double` | code-header |
| `evidence:itp-external:libitp:api:libitp-itp-word-h:func-itp-value-to-float` | `libitp/itp/word.h:166` | `itp_value_to_float` | code-header |
| `evidence:itp-external:libitp:api:libitp-itp-word-h:func-itp-value-to-int` | `libitp/itp/word.h:152` | `itp_value_to_int` | code-header |
| `evidence:itp-external:libitp:api:libitp-itp-word-h:func-itp-value-to-long` | `libitp/itp/word.h:159` | `itp_value_to_long` | code-header |
| `evidence:itp-external:libitp:api:libitp-itp-word-h:func-itp-value-to-type` | `libitp/itp/word.h:225` | `itp_value_to_type` | code-header |
| `evidence:itp-external:libitp:api:libitp-itp-word-h:func-itp-word-copy` | `libitp/itp/word.h:105` | `itp_word_copy` | code-header |
| `evidence:itp-external:libitp:api:libitp-itp-word-h:func-itp-word-get-header-word-value` | `libitp/itp/word.h:115` | `itp_word_get_header_word_value` | code-header |
| `evidence:itp-external:libitp:api:libitp-itp-word-h:func-itp-word-is-global-man` | `libitp/itp/word.h:89` | `itp_word_is_global_man` | code-header |
| `evidence:itp-external:libitp:api:libitp-itp-word-h:func-itp-word-is-global-std` | `libitp/itp/word.h:75` | `itp_word_is_global_std` | code-header |
| `evidence:itp-external:libitp:api:libitp-itp-word-h:func-itp-word-is-header-man` | `libitp/itp/word.h:96` | `itp_word_is_header_man` | code-header |
| `evidence:itp-external:libitp:api:libitp-itp-word-h:func-itp-word-is-header-std` | `libitp/itp/word.h:82` | `itp_word_is_header_std` | code-header |
| `evidence:itp-external:libitp:api:libitp-itp-word-h:func-itp-word-set-header-word-value` | `libitp/itp/word.h:126` | `itp_word_set_header_word_value` | code-header |
| `evidence:itp-external:libitp:api:libitp-itp-word-h:type-itp-types` | `libitp/itp/word.h:48` | `itp_types` | code-header |
| `evidence:itp-external:libitp:api:libitp-itp-word-h:type-itp-value-t` | `libitp/itp/word.h:58` | `itp_value_t` | code-header |
| `evidence:itp-external:libitp:api:libitp-itp-word-h:type-itp-word-t` | `libitp/itp/word.h:67` | `itp_word_t` | code-header |
| `evidence:itp-external:libitp:build:flags` | `libitp/Makefile:9` | `null` | build |
| `evidence:itp-external:libitp:build:target` | `libitp/Makefile:8` | `libitp.a` | build |
| `evidence:itp-external:libitp:data:close` | `libitp/data.c:226` | `free` | code-source |
| `evidence:itp-external:libitp:data:fields` | `libitp/private_types.h:24` | `_itp_data_t` | code-header |
| `evidence:itp-external:libitp:data:open` | `libitp/itp/data.h:68` | `itp_data_open` | code-header |
| `evidence:itp-external:libitp:data:pipe-create` | `libitp/data.c:172` | `mkfifo` | code-source |
| `evidence:itp-external:libitp:data:pipe-eot` | `libitp/data.c:221` | `EOT` | code-source |
| `evidence:itp-external:libitp:descriptor:fields` | `libitp/descriptor_priv.h:26` | `_itp_descriptor_t` | code-header |
| `evidence:itp-external:libitp:descriptor:khash` | `libitp/descriptor_file.c:27` | `null` | code-source |
| `evidence:itp-external:libitp:descriptor:new` | `libitp/descriptor.c:56` | `itp_descriptor_new` | code-source |
| `evidence:itp-external:libitp:format:version` | `libitp/config.h:21` | `ITP_VERSION` | code-header |
| `evidence:itp-external:libitp:partition:fields` | `libitp/private_types.h:33` | `_itp_partition_t` | code-header |
| `evidence:itp-external:libitp:partition:open` | `libitp/partition.c:45` | `itp_partition_open` | code-source |
| `evidence:itp-external:libitp:segment:fields` | `libitp/private_types.h:45` | `_itp_segment_t` | code-header |
| `evidence:itp-external:libitp:segment:open` | `libitp/segment.c:59` | `itp_segment_open` | code-source |
| `evidence:itp-external:libitp:storage:preamble` | `libitp/segment_file.c:187` | `_check_preamble` | code-source |
| `evidence:itp-external:libitp:third-party:khash-license` | `libitp/khash.h:6` | `null` | code-header |
| `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-cleanup-h:func-tupi-cleanup-data` | `libtupi/tupi/tupi_cleanup.h:39` | `tupi_cleanup_data` | code-header |
| `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-error-h:const-tupi-err-invalid-argument` | `libtupi/tupi/tupi_error.h:36` | `TUPI_ERR_INVALID_ARGUMENT` | code-header |
| `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-error-h:const-tupi-err-invalid-data-access-mode` | `libtupi/tupi/tupi_error.h:43` | `TUPI_ERR_INVALID_DATA_ACCESS_MODE` | code-header |
| `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-error-h:const-tupi-err-invalid-data-position` | `libtupi/tupi/tupi_error.h:44` | `TUPI_ERR_INVALID_DATA_POSITION` | code-header |
| `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-error-h:const-tupi-err-invalid-data-properties-copy` | `libtupi/tupi/tupi_error.h:42` | `TUPI_ERR_INVALID_DATA_PROPERTIES_COPY` | code-header |
| `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-error-h:const-tupi-err-invalid-data-properties-init` | `libtupi/tupi/tupi_error.h:41` | `TUPI_ERR_INVALID_DATA_PROPERTIES_INIT` | code-header |
| `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-error-h:const-tupi-err-invalid-data-state` | `libtupi/tupi/tupi_error.h:40` | `TUPI_ERR_INVALID_DATA_STATE` | code-header |
| `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-error-h:const-tupi-err-io-error-data-not-ready` | `libtupi/tupi/tupi_error.h:50` | `TUPI_ERR_IO_ERROR_DATA_NOT_READY` | code-header |
| `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-error-h:const-tupi-err-io-error-on-close` | `libtupi/tupi/tupi_error.h:47` | `TUPI_ERR_IO_ERROR_ON_CLOSE` | code-header |
| `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-error-h:const-tupi-err-io-error-on-open` | `libtupi/tupi/tupi_error.h:46` | `TUPI_ERR_IO_ERROR_ON_OPEN` | code-header |
| `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-error-h:const-tupi-err-io-error-on-read` | `libtupi/tupi/tupi_error.h:49` | `TUPI_ERR_IO_ERROR_ON_READ` | code-header |
| `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-error-h:const-tupi-err-io-error-on-write` | `libtupi/tupi/tupi_error.h:48` | `TUPI_ERR_IO_ERROR_ON_WRITE` | code-header |
| `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-error-h:const-tupi-err-iterator` | `libtupi/tupi/tupi_error.h:52` | `TUPI_ERR_ITERATOR` | code-header |
| `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-error-h:const-tupi-err-iterator-is-over` | `libtupi/tupi/tupi_error.h:56` | `TUPI_ERR_ITERATOR_IS_OVER` | code-header |
| `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-error-h:const-tupi-err-iterator-partition` | `libtupi/tupi/tupi_error.h:54` | `TUPI_ERR_ITERATOR_PARTITION` | code-header |
| `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-error-h:const-tupi-err-iterator-segment` | `libtupi/tupi/tupi_error.h:53` | `TUPI_ERR_ITERATOR_SEGMENT` | code-header |
| `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-error-h:const-tupi-err-iterator-trace` | `libtupi/tupi/tupi_error.h:55` | `TUPI_ERR_ITERATOR_TRACE` | code-header |
| `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-error-h:const-tupi-err-layout-read` | `libtupi/tupi/tupi_error.h:70` | `TUPI_ERR_LAYOUT_READ` | code-header |
| `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-error-h:const-tupi-err-layout-write` | `libtupi/tupi/tupi_error.h:69` | `TUPI_ERR_LAYOUT_WRITE` | code-header |
| `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-error-h:const-tupi-err-metadata-copy` | `libtupi/tupi/tupi_error.h:65` | `TUPI_ERR_METADATA_COPY` | code-header |
| `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-error-h:const-tupi-err-metadata-link` | `libtupi/tupi/tupi_error.h:67` | `TUPI_ERR_METADATA_LINK` | code-header |
| `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-error-h:const-tupi-err-unable-to-malloc` | `libtupi/tupi/tupi_error.h:38` | `TUPI_ERR_UNABLE_TO_MALLOC` | code-header |
| `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-error-h:const-tupi-err-unsupported-operation` | `libtupi/tupi/tupi_error.h:37` | `TUPI_ERR_UNSUPPORTED_OPERATION` | code-header |
| `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-error-h:const-tupi-err-word` | `libtupi/tupi/tupi_error.h:58` | `TUPI_ERR_WORD` | code-header |
| `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-error-h:const-tupi-err-word-invalid-type` | `libtupi/tupi/tupi_error.h:62` | `TUPI_ERR_WORD_INVALID_TYPE` | code-header |
| `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-error-h:const-tupi-err-word-read` | `libtupi/tupi/tupi_error.h:60` | `TUPI_ERR_WORD_READ` | code-header |
| `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-error-h:const-tupi-err-word-unavailable-key` | `libtupi/tupi/tupi_error.h:61` | `TUPI_ERR_WORD_UNAVAILABLE_KEY` | code-header |
| `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-error-h:const-tupi-err-word-unavailable-word` | `libtupi/tupi/tupi_error.h:63` | `TUPI_ERR_WORD_UNAVAILABLE_WORD` | code-header |
| `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-error-h:const-tupi-err-word-write` | `libtupi/tupi/tupi_error.h:59` | `TUPI_ERR_WORD_WRITE` | code-header |
| `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-error-h:const-tupi-success` | `libtupi/tupi/tupi_error.h:35` | `TUPI_SUCCESS` | code-header |
| `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-error-h:func-tupi-halt-on-err` | `libtupi/tupi/tupi_error.h:97` | `tupi_halt_on_err` | code-header |
| `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-error-h:func-tupi-hoe` | `libtupi/tupi/tupi_error.h:104` | `tupi_hoe` | code-header |
| `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-error-h:type-tupi-err-number` | `libtupi/tupi/tupi_error.h:90` | `TUPI_ERR_NUMBER` | code-header |
| `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-io-h:func-tupi-close` | `libtupi/tupi/tupi_io.h:193` | `tupi_close` | code-header |
| `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-io-h:func-tupi-close-last-partition` | `libtupi/tupi/tupi_io.h:204` | `tupi_close_last_partition` | code-header |
| `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-io-h:func-tupi-delete-data` | `libtupi/tupi/tupi_io.h:66` | `tupi_delete_data` | code-header |
| `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-io-h:func-tupi-dump-layout` | `libtupi/tupi/tupi_io.h:484` | `tupi_dump_layout` | code-header |
| `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-io-h:func-tupi-get-descriptor` | `libtupi/tupi/tupi_io.h:512` | `tupi_get_descriptor` | code-header |
| `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-io-h:func-tupi-get-num-partition` | `libtupi/tupi/tupi_io.h:323` | `tupi_get_num_partition` | code-header |
| `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-io-h:func-tupi-get-num-record` | `libtupi/tupi/tupi_io.h:305` | `tupi_get_num_record` | code-header |
| `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-io-h:func-tupi-get-num-reg-part` | `libtupi/tupi/tupi_io.h:520` | `tupi_get_num_reg_part` | code-header |
| `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-io-h:func-tupi-get-num-reg-seg` | `libtupi/tupi/tupi_io.h:522` | `tupi_get_num_reg_seg` | code-header |
| `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-io-h:func-tupi-get-num-segment` | `libtupi/tupi/tupi_io.h:314` | `tupi_get_num_segment` | code-header |
| `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-io-h:func-tupi-get-num-traces` | `libtupi/tupi/tupi_io.h:518` | `tupi_get_num_traces` | code-header |
| `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-io-h:func-tupi-get-segment-minmax-headers` | `libtupi/tupi/tupi_io.h:400` | `tupi_get_segment_minmax_headers` | code-header |
| `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-io-h:func-tupi-get-segments-count` | `libtupi/tupi/tupi_io.h:482` | `tupi_get_segments_count` | code-header |
| `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-io-h:func-tupi-get-sorting-ids` | `libtupi/tupi/tupi_io.h:361` | `tupi_get_sorting_ids` | code-header |
| `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-io-h:func-tupi-get-sorting-words` | `libtupi/tupi/tupi_io.h:376` | `tupi_get_sorting_words` | code-header |
| `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-io-h:func-tupi-get-total-partitions` | `libtupi/tupi/tupi_io.h:448` | `tupi_get_total_partitions` | code-header |
| `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-io-h:func-tupi-get-word-layout` | `libtupi/tupi/tupi_io.h:493` | `tupi_get_word_layout` | code-header |
| `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-io-h:func-tupi-is-complete` | `libtupi/tupi/tupi_io.h:524` | `tupi_is_complete` | code-header |
| `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-io-h:func-tupi-is-last-trace` | `libtupi/tupi/tupi_io.h:514` | `tupi_is_last_trace` | code-header |
| `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-io-h:func-tupi-is-online` | `libtupi/tupi/tupi_io.h:464` | `tupi_is_online` | code-header |
| `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-io-h:func-tupi-is-pipe` | `libtupi/tupi/tupi_io.h:428` | `tupi_is_pipe` | code-header |
| `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-io-h:func-tupi-new-data` | `libtupi/tupi/tupi_io.h:37` | `tupi_new_data` | code-header |
| `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-io-h:func-tupi-open-read` | `libtupi/tupi/tupi_io.h:113` | `tupi_open_read` | code-header |
| `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-io-h:func-tupi-open-read-pipe` | `libtupi/tupi/tupi_io.h:126` | `tupi_open_read_pipe` | code-header |
| `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-io-h:func-tupi-open-read-random` | `libtupi/tupi/tupi_io.h:143` | `tupi_open_read_random` | code-header |
| `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-io-h:func-tupi-open-write` | `libtupi/tupi/tupi_io.h:161` | `tupi_open_write` | code-header |
| `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-io-h:func-tupi-open-write-pipe` | `libtupi/tupi/tupi_io.h:179` | `tupi_open_write_pipe` | code-header |
| `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-io-h:func-tupi-partition-read-direct` | `libtupi/tupi/tupi_io.h:228` | `tupi_partition_read_direct` | code-header |
| `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-io-h:func-tupi-partition-read-direct-header` | `libtupi/tupi/tupi_io.h:236` | `tupi_partition_read_direct_header` | code-header |
| `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-io-h:func-tupi-partition-read-direct-samples` | `libtupi/tupi/tupi_io.h:244` | `tupi_partition_read_direct_samples` | code-header |
| `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-io-h:func-tupi-read` | `libtupi/tupi/tupi_io.h:212` | `tupi_read` | code-header |
| `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-io-h:func-tupi-read-current` | `libtupi/tupi/tupi_io.h:220` | `tupi_read_current` | code-header |
| `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-io-h:func-tupi-read-current-header` | `libtupi/tupi/tupi_io.h:289` | `tupi_read_current_header` | code-header |
| `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-io-h:func-tupi-read-direct` | `libtupi/tupi/tupi_io.h:256` | `tupi_read_direct` | code-header |
| `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-io-h:func-tupi-read-direct-header` | `libtupi/tupi/tupi_io.h:268` | `tupi_read_direct_header` | code-header |
| `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-io-h:func-tupi-read-direct-samples` | `libtupi/tupi/tupi_io.h:280` | `tupi_read_direct_samples` | code-header |
| `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-io-h:func-tupi-read-layout` | `libtupi/tupi/tupi_io.h:86` | `tupi_read_layout` | code-header |
| `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-io-h:func-tupi-set-data-max-attempts` | `libtupi/tupi/tupi_io.h:53` | `tupi_set_data_max_attempts` | code-header |
| `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-io-h:func-tupi-set-descriptor` | `libtupi/tupi/tupi_io.h:504` | `tupi_set_descriptor` | code-header |
| `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-io-h:func-tupi-set-pipe` | `libtupi/tupi/tupi_io.h:422` | `tupi_set_pipe` | code-header |
| `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-io-h:func-tupi-set-sorting-ids` | `libtupi/tupi/tupi_io.h:345` | `tupi_set_sorting_ids` | code-header |
| `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-io-h:func-tupi-update-num-reg-map` | `libtupi/tupi/tupi_io.h:456` | `tupi_update_num_reg_map` | code-header |
| `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-io-h:func-tupi-write` | `libtupi/tupi/tupi_io.h:296` | `tupi_write` | code-header |
| `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-io-h:func-tupi-write-layout` | `libtupi/tupi/tupi_io.h:76` | `tupi_write_layout` | code-header |
| `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-iterator-h:func-tupi-has-next-partition` | `libtupi/tupi/tupi_iterator.h:39` | `tupi_has_next_partition` | code-header |
| `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-iterator-h:func-tupi-has-next-segment` | `libtupi/tupi/tupi_iterator.h:46` | `tupi_has_next_segment` | code-header |
| `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-iterator-h:func-tupi-has-next-trace` | `libtupi/tupi/tupi_iterator.h:53` | `tupi_has_next_trace` | code-header |
| `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-iterator-h:func-tupi-itdata-has-next-partition` | `libtupi/tupi/tupi_iterator.h:22` | `tupi_itdata_has_next_partition` | code-header |
| `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-iterator-h:func-tupi-itdata-has-next-segment` | `libtupi/tupi/tupi_iterator.h:24` | `tupi_itdata_has_next_segment` | code-header |
| `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-iterator-h:func-tupi-itdata-has-next-trace` | `libtupi/tupi/tupi_iterator.h:26` | `tupi_itdata_has_next_trace` | code-header |
| `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-iterator-h:func-tupi-itdata-next-partition` | `libtupi/tupi/tupi_iterator.h:55` | `tupi_itdata_next_partition` | code-header |
| `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-iterator-h:func-tupi-itdata-next-segment` | `libtupi/tupi/tupi_iterator.h:57` | `tupi_itdata_next_segment` | code-header |
| `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-iterator-h:func-tupi-itdata-next-trace` | `libtupi/tupi/tupi_iterator.h:59` | `tupi_itdata_next_trace` | code-header |
| `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-iterator-h:func-tupi-itpart-has-next-segment` | `libtupi/tupi/tupi_iterator.h:28` | `tupi_itpart_has_next_segment` | code-header |
| `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-iterator-h:func-tupi-itpart-has-next-trace` | `libtupi/tupi/tupi_iterator.h:30` | `tupi_itpart_has_next_trace` | code-header |
| `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-iterator-h:func-tupi-itpart-next-segment` | `libtupi/tupi/tupi_iterator.h:61` | `tupi_itpart_next_segment` | code-header |
| `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-iterator-h:func-tupi-itpart-next-trace` | `libtupi/tupi/tupi_iterator.h:63` | `tupi_itpart_next_trace` | code-header |
| `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-iterator-h:func-tupi-itseg-has-next-trace` | `libtupi/tupi/tupi_iterator.h:32` | `tupi_itseg_has_next_trace` | code-header |
| `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-iterator-h:func-tupi-itseg-next-trace` | `libtupi/tupi/tupi_iterator.h:65` | `tupi_itseg_next_trace` | code-header |
| `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-iterator-h:func-tupi-next-header` | `libtupi/tupi/tupi_iterator.h:79` | `tupi_next_header` | code-header |
| `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-iterator-h:func-tupi-next-partition` | `libtupi/tupi/tupi_iterator.h:93` | `tupi_next_partition` | code-header |
| `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-iterator-h:func-tupi-next-segment` | `libtupi/tupi/tupi_iterator.h:86` | `tupi_next_segment` | code-header |
| `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-iterator-h:func-tupi-next-trace` | `libtupi/tupi/tupi_iterator.h:72` | `tupi_next_trace` | code-header |
| `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-metadata-h:func-tupi-check-grid` | `libtupi/tupi/tupi_metadata.h:33` | `tupi_check_grid` | code-header |
| `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-metadata-h:func-tupi-check-index` | `libtupi/tupi/tupi_metadata.h:36` | `tupi_check_index` | code-header |
| `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-metadata-h:func-tupi-check-metadata` | `libtupi/tupi/tupi_metadata.h:30` | `tupi_check_metadata` | code-header |
| `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-metadata-h:func-tupi-copy-grid` | `libtupi/tupi/tupi_metadata.h:82` | `tupi_copy_grid` | code-header |
| `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-metadata-h:func-tupi-copy-index` | `libtupi/tupi/tupi_metadata.h:94` | `tupi_copy_index` | code-header |
| `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-metadata-h:func-tupi-copy-metadata` | `libtupi/tupi/tupi_metadata.h:54` | `tupi_copy_metadata` | code-header |
| `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-metadata-h:func-tupi-get-metadata-path` | `libtupi/tupi/tupi_metadata.h:39` | `tupi_get_metadata_path` | code-header |
| `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-metadata-h:func-tupi-has-metadata` | `libtupi/tupi/tupi_metadata.h:27` | `tupi_has_metadata` | code-header |
| `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-metadata-h:func-tupi-link-index` | `libtupi/tupi/tupi_metadata.h:106` | `tupi_link_index` | code-header |
| `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-metadata-h:func-tupi-link-metadata` | `libtupi/tupi/tupi_metadata.h:69` | `tupi_link_metadata` | code-header |
| `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-trace-h:func-tupi-copy-trace` | `libtupi/tupi/tupi_trace.h:112` | `tupi_copy_trace` | code-header |
| `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-trace-h:func-tupi-copy-trace-header` | `libtupi/tupi/tupi_trace.h:96` | `tupi_copy_trace_header` | code-header |
| `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-trace-h:func-tupi-copy-trace-samples` | `libtupi/tupi/tupi_trace.h:80` | `tupi_copy_trace_samples` | code-header |
| `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-trace-h:func-tupi-delete-trace` | `libtupi/tupi/tupi_trace.h:55` | `tupi_delete_trace` | code-header |
| `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-trace-h:func-tupi-delete-trace-header` | `libtupi/tupi/tupi_trace.h:64` | `tupi_delete_trace_header` | code-header |
| `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-trace-h:func-tupi-new-trace` | `libtupi/tupi/tupi_trace.h:30` | `tupi_new_trace` | code-header |
| `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-trace-h:func-tupi-new-trace-header` | `libtupi/tupi/tupi_trace.h:46` | `tupi_new_trace_header` | code-header |
| `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-trace-h:func-tupi-new-trace-samples` | `libtupi/tupi/tupi_trace.h:38` | `tupi_new_trace_samples` | code-header |
| `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-types-h:const-data-closed` | `libtupi/tupi/tupi_types.h:88` | `DATA_CLOSED` | code-header |
| `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-types-h:const-data-error` | `libtupi/tupi/tupi_types.h:84` | `DATA_ERROR` | code-header |
| `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-types-h:const-data-init` | `libtupi/tupi/tupi_types.h:86` | `DATA_INIT` | code-header |
| `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-types-h:const-data-open` | `libtupi/tupi/tupi_types.h:87` | `DATA_OPEN` | code-header |
| `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-types-h:const-data-unknown` | `libtupi/tupi/tupi_types.h:85` | `DATA_UNKNOWN` | code-header |
| `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-types-h:const-tupi-max-path-length` | `libtupi/tupi/tupi_types.h:43` | `TUPI_MAX_PATH_LENGTH` | code-header |
| `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-types-h:const-tupi-max-sorting-keys` | `libtupi/tupi/tupi_types.h:58` | `TUPI_MAX_SORTING_KEYS` | code-header |
| `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-types-h:const-tupi-max-word-desc-size` | `libtupi/tupi/tupi_types.h:53` | `TUPI_MAX_WORD_DESC_SIZE` | code-header |
| `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-types-h:const-tupi-max-word-key-size` | `libtupi/tupi/tupi_types.h:48` | `TUPI_MAX_WORD_KEY_SIZE` | code-header |
| `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-types-h:const-tupi-metadata-descriptor` | `libtupi/tupi/tupi_types.h:235` | `TUPI_METADATA_DESCRIPTOR` | code-header |
| `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-types-h:const-tupi-metadata-descriptor-name` | `libtupi/tupi/tupi_types.h:229` | `TUPI_METADATA_DESCRIPTOR_NAME` | code-header |
| `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-types-h:const-tupi-metadata-grid` | `libtupi/tupi/tupi_types.h:236` | `TUPI_METADATA_GRID` | code-header |
| `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-types-h:const-tupi-metadata-grid-name` | `libtupi/tupi/tupi_types.h:230` | `TUPI_METADATA_GRID_NAME` | code-header |
| `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-types-h:const-tupi-metadata-history` | `libtupi/tupi/tupi_types.h:237` | `TUPI_METADATA_HISTORY` | code-header |
| `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-types-h:const-tupi-metadata-history-name` | `libtupi/tupi/tupi_types.h:231` | `TUPI_METADATA_HISTORY_NAME` | code-header |
| `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-types-h:const-tupi-metadata-index` | `libtupi/tupi/tupi_types.h:238` | `TUPI_METADATA_INDEX` | code-header |
| `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-types-h:const-tupi-metadata-index-name` | `libtupi/tupi/tupi_types.h:232` | `TUPI_METADATA_INDEX_NAME` | code-header |
| `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-types-h:const-tupi-metadata-size` | `libtupi/tupi/tupi_types.h:38` | `TUPI_METADATA_SIZE` | code-header |
| `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-types-h:const-tupi-test-data-max-attempts` | `libtupi/tupi/tupi_types.h:65` | `TUPI_TEST_DATA_MAX_ATTEMPTS` | code-header |
| `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-types-h:const-tupi-test-data-ready-sleep-time` | `libtupi/tupi/tupi_types.h:71` | `TUPI_TEST_DATA_READY_SLEEP_TIME` | code-header |
| `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-types-h:type-tupi-attr-val` | `libtupi/tupi/tupi_types.h:93` | `tupi_attr_val` | code-header |
| `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-types-h:type-tupi-data` | `libtupi/tupi/tupi_types.h:197` | `tupi_data` | code-header |
| `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-types-h:type-tupi-data-access-mode` | `libtupi/tupi/tupi_types.h:78` | `tupi_data_access_mode` | code-header |
| `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-types-h:type-tupi-data-map` | `libtupi/tupi/tupi_types.h:143` | `tupi_data_map` | code-header |
| `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-types-h:type-tupi-data-mode` | `libtupi/tupi/tupi_types.h:76` | `tupi_data_mode` | code-header |
| `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-types-h:type-tupi-data-state` | `libtupi/tupi/tupi_types.h:89` | `tupi_data_state` | code-header |
| `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-types-h:type-tupi-global-word` | `libtupi/tupi/tupi_types.h:100` | `tupi_global_word` | code-header |
| `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-types-h:type-tupi-header-word` | `libtupi/tupi/tupi_types.h:105` | `tupi_header_word` | code-header |
| `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-types-h:type-tupi-layout` | `libtupi/tupi/tupi_types.h:131` | `tupi_layout` | code-header |
| `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-types-h:type-tupi-metadata-type` | `libtupi/tupi/tupi_types.h:239` | `tupi_metadata_type` | code-header |
| `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-types-h:type-tupi-sorting-keys` | `libtupi/tupi/tupi_types.h:118` | `tupi_sorting_keys` | code-header |
| `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-types-h:type-tupi-trace` | `libtupi/tupi/tupi_types.h:225` | `tupi_trace` | code-header |
| `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-types-h:type-tupi-trace-header` | `libtupi/tupi/tupi_types.h:205` | `tupi_trace_header` | code-header |
| `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-types-h:type-tupi-trace-samples` | `libtupi/tupi/tupi_types.h:215` | `tupi_trace_samples` | code-header |
| `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-types-h:type-tupi-word` | `libtupi/tupi/tupi_types.h:95` | `tupi_word` | code-header |
| `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-types-h:type-tupi-word-layout` | `libtupi/tupi/tupi_types.h:125` | `tupi_word_layout` | code-header |
| `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-types-h:type-tupi-word-type` | `libtupi/tupi/tupi_types.h:91` | `tupi_word_type` | code-header |
| `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-word-h:func-tupi-add-global-word` | `libtupi/tupi/tupi_word.h:154` | `tupi_add_global_word` | code-header |
| `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-word-h:func-tupi-add-header-word-new` | `libtupi/tupi/tupi_word.h:249` | `tupi_add_header_word_new` | code-header |
| `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-word-h:func-tupi-add-header-word-std` | `libtupi/tupi/tupi_word.h:241` | `tupi_add_header_word_std` | code-header |
| `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-word-h:func-tupi-compare-word` | `libtupi/tupi/tupi_word.h:351` | `tupi_compare_word` | code-header |
| `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-word-h:func-tupi-copy-word` | `libtupi/tupi/tupi_word.h:126` | `tupi_copy_word` | code-header |
| `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-word-h:func-tupi-del-global-word` | `libtupi/tupi/tupi_word.h:194` | `tupi_del_global_word` | code-header |
| `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-word-h:func-tupi-del-header-word` | `libtupi/tupi/tupi_word.h:309` | `tupi_del_header_word` | code-header |
| `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-word-h:func-tupi-dump-word` | `libtupi/tupi/tupi_word.h:50` | `tupi_dump_word` | code-header |
| `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-word-h:func-tupi-get-global-word` | `libtupi/tupi/tupi_word.h:180` | `tupi_get_global_word` | code-header |
| `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-word-h:func-tupi-get-global-word-count` | `libtupi/tupi/tupi_word.h:30` | `tupi_get_global_word_count` | code-header |
| `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-word-h:func-tupi-get-global-word-index` | `libtupi/tupi/tupi_word.h:204` | `tupi_get_global_word_index` | code-header |
| `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-word-h:func-tupi-get-global-word-info` | `libtupi/tupi/tupi_word.h:172` | `tupi_get_global_word_info` | code-header |
| `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-word-h:func-tupi-get-header-word` | `libtupi/tupi/tupi_word.h:264` | `tupi_get_header_word` | code-header |
| `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-word-h:func-tupi-get-header-word-count` | `libtupi/tupi/tupi_word.h:36` | `tupi_get_header_word_count` | code-header |
| `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-word-h:func-tupi-get-header-word-index` | `libtupi/tupi/tupi_word.h:217` | `tupi_get_header_word_index` | code-header |
| `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-word-h:func-tupi-get-header-word-info` | `libtupi/tupi/tupi_word.h:275` | `tupi_get_header_word_info` | code-header |
| `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-word-h:func-tupi-get-header-word-value` | `libtupi/tupi/tupi_word.h:284` | `tupi_get_header_word_value` | code-header |
| `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-word-h:func-tupi-get-minmax-header-words` | `libtupi/tupi/tupi_word.h:325` | `tupi_get_minmax_header_words` | code-header |
| `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-word-h:func-tupi-get-minmax-samples` | `libtupi/tupi/tupi_word.h:365` | `tupi_get_minmax_samples` | code-header |
| `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-word-h:func-tupi-get-minmax-sort-words` | `libtupi/tupi/tupi_word.h:338` | `tupi_get_minmax_sort_words` | code-header |
| `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-word-h:func-tupi-get-minmax-time` | `libtupi/tupi/tupi_word.h:383` | `tupi_get_minmax_time` | code-header |
| `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-word-h:func-tupi-get-sort-word-count` | `libtupi/tupi/tupi_word.h:42` | `tupi_get_sort_word_count` | code-header |
| `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-word-h:func-tupi-get-word-desc` | `libtupi/tupi/tupi_word.h:107` | `tupi_get_word_desc` | code-header |
| `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-word-h:func-tupi-get-word-index` | `libtupi/tupi/tupi_word.h:97` | `tupi_get_word_index` | code-header |
| `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-word-h:func-tupi-get-word-key` | `libtupi/tupi/tupi_word.h:102` | `tupi_get_word_key` | code-header |
| `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-word-h:func-tupi-get-word-multiplicity` | `libtupi/tupi/tupi_word.h:117` | `tupi_get_word_multiplicity` | code-header |
| `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-word-h:func-tupi-get-word-type` | `libtupi/tupi/tupi_word.h:112` | `tupi_get_word_type` | code-header |
| `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-word-h:func-tupi-is-global-word-std` | `libtupi/tupi/tupi_word.h:144` | `tupi_is_global_word_std` | code-header |
| `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-word-h:func-tupi-is-header-word-std` | `libtupi/tupi/tupi_word.h:233` | `tupi_is_header_word_std` | code-header |
| `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-word-h:func-tupi-new-word` | `libtupi/tupi/tupi_word.h:62` | `tupi_new_word` | code-header |
| `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-word-h:func-tupi-set-global-word` | `libtupi/tupi/tupi_word.h:162` | `tupi_set_global_word` | code-header |
| `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-word-h:func-tupi-set-header-word-value` | `libtupi/tupi/tupi_word.h:294` | `tupi_set_header_word_value` | code-header |
| `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-word-h:func-tupi-set-word-desc` | `libtupi/tupi/tupi_word.h:80` | `tupi_set_word_desc` | code-header |
| `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-word-h:func-tupi-set-word-index` | `libtupi/tupi/tupi_word.h:68` | `tupi_set_word_index` | code-header |
| `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-word-h:func-tupi-set-word-key` | `libtupi/tupi/tupi_word.h:74` | `tupi_set_word_key` | code-header |
| `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-word-h:func-tupi-set-word-multiplicity` | `libtupi/tupi/tupi_word.h:92` | `tupi_set_word_multiplicity` | code-header |
| `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-word-h:func-tupi-set-word-type` | `libtupi/tupi/tupi_word.h:86` | `tupi_set_word_type` | code-header |
| `evidence:itp-external:libtupi:build:flags` | `libtupi/Makefile:9` | `null` | build |
| `evidence:itp-external:libtupi:build:target` | `libtupi/Makefile:8` | `libtupi.a` | build |
| `evidence:itp-external:libtupi:contract:umbrella` | `libtupi/tupi/tupi.h:17` | `null` | code-header |
| `evidence:itp-external:libtupi:data:delete` | `libtupi/tupi_io.c:808` | `tupi_delete_data` | code-source |
| `evidence:itp-external:libtupi:data:descriptor-free` | `libtupi/tupi_io.c:823` | `itp_descriptor_free` | code-source |
| `evidence:itp-external:libtupi:data:fields` | `libtupi/tupi/tupi_types.h:148` | `tupi_data` | code-header |
| `evidence:itp-external:libtupi:data:new` | `libtupi/tupi_io.c:130` | `tupi_new_data` | code-source |
| `evidence:itp-external:libtupi:dependency:itp-include` | `libtupi/tupi_data_map.c:16` | `null` | code-source |
| `evidence:itp-external:libtupi:legacy:swig` | `libtupi/tupi_swig.h:19` | `tupi_data` | binding |
| `evidence:itp-external:libtupi:metadata:module` | `libtupi/tupi_metadata.c:21` | `null` | code-source |
| `evidence:itp-external:libtupi:trace:delete` | `libtupi/tupi_trace.c:145` | `tupi_delete_trace` | code-source |
| `evidence:itp-external:libtupi:trace:new` | `libtupi/tupi_trace.c:21` | `tupi_new_trace` | code-source |
| `evidence:itp-external:libuitp:build:flags` | `libuitp_indexer/Makefile:9` | `null` | build |
| `evidence:itp-external:libuitp:build:target` | `libuitp_indexer/Makefile:8` | `libuitp_indexer.a` | build |
| `evidence:itp-external:libuitp:dependency:itp-include` | `libuitp_indexer/uitp_indexer.c:13` | `null` | code-source |
| `evidence:itp-external:libuitp:dependency:itp-symbol` | `libuitp_indexer/uitp_indexer.c:110` | `itp_value_to_double` | code-source |
| `evidence:itp-external:libuitp:dependency:tupi-include` | `libuitp_indexer/uitp_indexer.c:14` | `null` | code-source |
| `evidence:itp-external:libuitp:dependency:tupi-symbol` | `libuitp_indexer/uitp_indexer.c:105` | `tupi_get_num_reg_part` | code-source |
| `evidence:itp-external:libuitp:dependency:xtp-include` | `libuitp_indexer/uitp_indexer.h:14` | `null` | code-header |
| `evidence:itp-external:libuitp:dependency:xtp-symbol` | `libuitp_indexer/uitp_indexed_iter.c:141` | `xtp_open` | code-source |
| `evidence:itp-external:libuitp:indexer:fields` | `libuitp_indexer/uitp_indexer.h:22` | `uitp_indexer` | code-header |
| `evidence:itp-external:libuitp:indexer:finish` | `libuitp_indexer/uitp_indexer.c:121` | `uitp_indexer_finish` | code-source |
| `evidence:itp-external:libuitp:indexer:init` | `libuitp_indexer/uitp_indexer.c:19` | `uitp_indexer_init` | code-source |
| `evidence:itp-external:libuitp:indexer:init-partition` | `libuitp_indexer/uitp_indexer.c:25` | `uitp_indexer_init_partition` | code-source |
| `evidence:itp-external:libuitp:iterator:fields` | `libuitp_indexer/uitp_indexed_iter.h:22` | `uitp_indexed_iterator` | code-header |
| `evidence:itp-external:libuitp:iterator:finish` | `libuitp_indexer/uitp_indexed_iter.c:197` | `uitp_indexed_iterator_finish` | code-source |
| `evidence:itp-external:libuitp:iterator:global-map` | `libuitp_indexer/uitp_indexed_iter.c:31` | `map` | code-source |
| `evidence:itp-external:libuitp:iterator:init` | `libuitp_indexer/uitp_indexed_iter.c:131` | `uitp_indexed_iterator_init` | code-source |
| `evidence:itp-external:libuitp:iterator:init-map` | `libuitp_indexer/uitp_indexed_iter.c:99` | `init_map` | code-source |
| `evidence:itp-external:libuitp_indexer:api:libuitp-indexer-uitp-indexed-iter-h:func-uitp-indexed-iterator-finish` | `libuitp_indexer/uitp_indexed_iter.h:46` | `uitp_indexed_iterator_finish` | code-header |
| `evidence:itp-external:libuitp_indexer:api:libuitp-indexer-uitp-indexed-iter-h:func-uitp-indexed-iterator-get-trace-index` | `libuitp_indexer/uitp_indexed_iter.h:48` | `uitp_indexed_iterator_get_trace_index` | code-header |
| `evidence:itp-external:libuitp_indexer:api:libuitp-indexer-uitp-indexed-iter-h:func-uitp-indexed-iterator-has-next` | `libuitp_indexer/uitp_indexed_iter.h:40` | `uitp_indexed_iterator_has_next` | code-header |
| `evidence:itp-external:libuitp_indexer:api:libuitp-indexer-uitp-indexed-iter-h:func-uitp-indexed-iterator-init` | `libuitp_indexer/uitp_indexed_iter.h:37` | `uitp_indexed_iterator_init` | code-header |
| `evidence:itp-external:libuitp_indexer:api:libuitp-indexer-uitp-indexed-iter-h:func-uitp-indexed-iterator-next` | `libuitp_indexer/uitp_indexed_iter.h:42` | `uitp_indexed_iterator_next` | code-header |
| `evidence:itp-external:libuitp_indexer:api:libuitp-indexer-uitp-indexed-iter-h:func-uitp-indexed-iterator-next-header` | `libuitp_indexer/uitp_indexed_iter.h:44` | `uitp_indexed_iterator_next_header` | code-header |
| `evidence:itp-external:libuitp_indexer:api:libuitp-indexer-uitp-indexed-iter-h:type-trace-filter` | `libuitp_indexer/uitp_indexed_iter.h:33` | `trace_filter` | code-header |
| `evidence:itp-external:libuitp_indexer:api:libuitp-indexer-uitp-indexed-iter-h:type-uitp-indexed-iterator` | `libuitp_indexer/uitp_indexed_iter.h:27` | `uitp_indexed_iterator` | code-header |
| `evidence:itp-external:libuitp_indexer:api:libuitp-indexer-uitp-indexed-iter-h:type-uitp-indexed-trace` | `libuitp_indexer/uitp_indexed_iter.h:20` | `uitp_indexed_trace` | code-header |
| `evidence:itp-external:libuitp_indexer:api:libuitp-indexer-uitp-indexed-iter-h:type-word-filter` | `libuitp_indexer/uitp_indexed_iter.h:29` | `word_filter` | code-header |
| `evidence:itp-external:libuitp_indexer:api:libuitp-indexer-uitp-indexer-err-h:const-uitp-indexer-err-access` | `libuitp_indexer/uitp_indexer_err.h:21` | `UITP_INDEXER_ERR_ACCESS` | code-header |
| `evidence:itp-external:libuitp_indexer:api:libuitp-indexer-uitp-indexer-err-h:const-uitp-indexer-err-done-iter` | `libuitp_indexer/uitp_indexer_err.h:20` | `UITP_INDEXER_ERR_DONE_ITER` | code-header |
| `evidence:itp-external:libuitp_indexer:api:libuitp-indexer-uitp-indexer-err-h:const-uitp-indexer-err-mem` | `libuitp_indexer/uitp_indexer_err.h:18` | `UITP_INDEXER_ERR_MEM` | code-header |
| `evidence:itp-external:libuitp_indexer:api:libuitp-indexer-uitp-indexer-err-h:const-uitp-indexer-err-uitp` | `libuitp_indexer/uitp_indexer_err.h:19` | `UITP_INDEXER_ERR_UITP` | code-header |
| `evidence:itp-external:libuitp_indexer:api:libuitp-indexer-uitp-indexer-err-h:const-uitp-indexer-err-xtp` | `libuitp_indexer/uitp_indexer_err.h:17` | `UITP_INDEXER_ERR_XTP` | code-header |
| `evidence:itp-external:libuitp_indexer:api:libuitp-indexer-uitp-indexer-err-h:const-uitp-indexer-success` | `libuitp_indexer/uitp_indexer_err.h:16` | `UITP_INDEXER_SUCCESS` | code-header |
| `evidence:itp-external:libuitp_indexer:api:libuitp-indexer-uitp-indexer-err-h:type-uitp-indexer-status` | `libuitp_indexer/uitp_indexer_err.h:22` | `uitp_indexer_status` | code-header |
| `evidence:itp-external:libuitp_indexer:api:libuitp-indexer-uitp-indexer-h:func-uitp-indexer-add` | `libuitp_indexer/uitp_indexer.h:56` | `uitp_indexer_add` | code-header |
| `evidence:itp-external:libuitp_indexer:api:libuitp-indexer-uitp-indexer-h:func-uitp-indexer-finish` | `libuitp_indexer/uitp_indexer.h:60` | `uitp_indexer_finish` | code-header |
| `evidence:itp-external:libuitp_indexer:api:libuitp-indexer-uitp-indexer-h:func-uitp-indexer-init` | `libuitp_indexer/uitp_indexer.h:30` | `uitp_indexer_init` | code-header |
| `evidence:itp-external:libuitp_indexer:api:libuitp-indexer-uitp-indexer-h:func-uitp-indexer-init-partition` | `libuitp_indexer/uitp_indexer.h:32` | `uitp_indexer_init_partition` | code-header |
| `evidence:itp-external:libuitp_indexer:api:libuitp-indexer-uitp-indexer-h:func-uitp-indexer-need-calculate` | `libuitp_indexer/uitp_indexer.h:58` | `uitp_indexer_need_calculate` | code-header |
| `evidence:itp-external:libuitp_indexer:api:libuitp-indexer-uitp-indexer-h:type-uitp-indexer` | `libuitp_indexer/uitp_indexer.h:27` | `uitp_indexer` | code-header |
| `evidence:itp-external:libxtp:api:libxtplib-c-xtp-const-h:const-descriptor-file-name` | `libxtplib_c/xtp_const.h:15` | `DESCRIPTOR_FILE_NAME` | code-header |
| `evidence:itp-external:libxtp:api:libxtplib-c-xtp-const-h:const-descriptor-file-path-format` | `libxtplib_c/xtp_const.h:17` | `DESCRIPTOR_FILE_PATH_FORMAT` | code-header |
| `evidence:itp-external:libxtp:api:libxtplib-c-xtp-const-h:const-index-directory-format` | `libxtplib_c/xtp_const.h:11` | `INDEX_DIRECTORY_FORMAT` | code-header |
| `evidence:itp-external:libxtp:api:libxtplib-c-xtp-const-h:const-index-directory-path-format` | `libxtplib_c/xtp_const.h:12` | `INDEX_DIRECTORY_PATH_FORMAT` | code-header |
| `evidence:itp-external:libxtp:api:libxtplib-c-xtp-const-h:const-index-directory-prefix` | `libxtplib_c/xtp_const.h:7` | `INDEX_DIRECTORY_PREFIX` | code-header |
| `evidence:itp-external:libxtp:api:libxtplib-c-xtp-const-h:const-indexes-file-name` | `libxtplib_c/xtp_const.h:20` | `INDEXES_FILE_NAME` | code-header |
| `evidence:itp-external:libxtp:api:libxtplib-c-xtp-const-h:const-indexes-file-path-format` | `libxtplib_c/xtp_const.h:23` | `INDEXES_FILE_PATH_FORMAT` | code-header |
| `evidence:itp-external:libxtp:api:libxtplib-c-xtp-const-h:const-number-of-traces-prop` | `libxtplib_c/xtp_const.h:32` | `NUMBER_OF_TRACES_PROP` | code-header |
| `evidence:itp-external:libxtp:api:libxtplib-c-xtp-const-h:const-number-of-words-prop` | `libxtplib_c/xtp_const.h:29` | `NUMBER_OF_WORDS_PROP` | code-header |
| `evidence:itp-external:libxtp:api:libxtplib-c-xtp-const-h:const-partition-name-prop` | `libxtplib_c/xtp_const.h:38` | `PARTITION_NAME_PROP` | code-header |
| `evidence:itp-external:libxtp:api:libxtplib-c-xtp-const-h:const-values-file-name` | `libxtplib_c/xtp_const.h:19` | `VALUES_FILE_NAME` | code-header |
| `evidence:itp-external:libxtp:api:libxtplib-c-xtp-const-h:const-values-file-path-format` | `libxtplib_c/xtp_const.h:22` | `VALUES_FILE_PATH_FORMAT` | code-header |
| `evidence:itp-external:libxtp:api:libxtplib-c-xtp-const-h:const-version-prop` | `libxtplib_c/xtp_const.h:26` | `VERSION_PROP` | code-header |
| `evidence:itp-external:libxtp:api:libxtplib-c-xtp-const-h:const-word-name-prop` | `libxtplib_c/xtp_const.h:35` | `WORD_NAME_PROP` | code-header |
| `evidence:itp-external:libxtp:api:libxtplib-c-xtp-const-h:const-xtp-max-path-length` | `libxtplib_c/xtp_const.h:40` | `XTP_MAX_PATH_LENGTH` | code-header |
| `evidence:itp-external:libxtp:api:libxtplib-c-xtp-const-h:const-xtp-max-word-desc-size` | `libxtplib_c/xtp_const.h:42` | `XTP_MAX_WORD_DESC_SIZE` | code-header |
| `evidence:itp-external:libxtp:api:libxtplib-c-xtp-const-h:const-xtp-version` | `libxtplib_c/xtp_const.h:4` | `XTP_VERSION` | code-header |
| `evidence:itp-external:libxtp:api:libxtplib-c-xtp-h:func-xtp-destroy` | `libxtplib_c/XTP.h:63` | `xtp_destroy` | code-header |
| `evidence:itp-external:libxtp:api:libxtplib-c-xtp-h:func-xtp-get-min-max` | `libxtplib_c/XTP.h:152` | `xtp_get_min_max` | code-header |
| `evidence:itp-external:libxtp:api:libxtplib-c-xtp-h:func-xtp-get-num-word-values` | `libxtplib_c/XTP.h:86` | `xtp_get_num_word_values` | code-header |
| `evidence:itp-external:libxtp:api:libxtplib-c-xtp-h:func-xtp-get-trace-indexes` | `libxtplib_c/XTP.h:76` | `xtp_get_trace_indexes` | code-header |
| `evidence:itp-external:libxtp:api:libxtplib-c-xtp-h:func-xtp-get-word-values` | `libxtplib_c/XTP.h:96` | `xtp_get_word_values` | code-header |
| `evidence:itp-external:libxtp:api:libxtplib-c-xtp-h:func-xtp-get-word-values-map` | `libxtplib_c/XTP.h:302` | `xtp_get_word_values_map` | code-header |
| `evidence:itp-external:libxtp:api:libxtplib-c-xtp-h:func-xtp-get-words` | `libxtplib_c/XTP.h:105` | `xtp_get_words` | code-header |
| `evidence:itp-external:libxtp:api:libxtplib-c-xtp-h:func-xtp-has-word` | `libxtplib_c/XTP.h:113` | `xtp_has_word` | code-header |
| `evidence:itp-external:libxtp:api:libxtplib-c-xtp-h:func-xtp-index-cmp` | `libxtplib_c/XTP.h:289` | `xtp_index_cmp` | code-header |
| `evidence:itp-external:libxtp:api:libxtplib-c-xtp-h:func-xtp-open` | `libxtplib_c/XTP.h:54` | `xtp_open` | code-header |
| `evidence:itp-external:libxtp:api:libxtplib-c-xtp-h:func-xtp-part-create` | `libxtplib_c/XTP.h:229` | `xtp_part_create` | code-header |
| `evidence:itp-external:libxtp:api:libxtplib-c-xtp-h:func-xtp-part-destroy` | `libxtplib_c/XTP.h:170` | `xtp_part_destroy` | code-header |
| `evidence:itp-external:libxtp:api:libxtplib-c-xtp-h:func-xtp-part-get-min-max` | `libxtplib_c/XTP.h:220` | `xtp_part_get_min_max` | code-header |
| `evidence:itp-external:libxtp:api:libxtplib-c-xtp-h:func-xtp-part-get-trace-indexes` | `libxtplib_c/XTP.h:183` | `xtp_part_get_trace_indexes` | code-header |
| `evidence:itp-external:libxtp:api:libxtplib-c-xtp-h:func-xtp-part-get-word-values` | `libxtplib_c/XTP.h:193` | `xtp_part_get_word_values` | code-header |
| `evidence:itp-external:libxtp:api:libxtplib-c-xtp-h:func-xtp-part-get-words` | `libxtplib_c/XTP.h:202` | `xtp_part_get_words` | code-header |
| `evidence:itp-external:libxtp:api:libxtplib-c-xtp-h:func-xtp-part-has-word` | `libxtplib_c/XTP.h:210` | `xtp_part_has_word` | code-header |
| `evidence:itp-external:libxtp:api:libxtplib-c-xtp-h:func-xtp-part-open` | `libxtplib_c/XTP.h:161` | `xtp_part_open` | code-header |
| `evidence:itp-external:libxtp:api:libxtplib-c-xtp-h:func-xtp-part-set-index` | `libxtplib_c/XTP.h:252` | `xtp_part_set_index` | code-header |
| `evidence:itp-external:libxtp:api:libxtplib-c-xtp-h:func-xtp-part-set-index-single` | `libxtplib_c/XTP.h:281` | `xtp_part_set_index_single` | code-header |
| `evidence:itp-external:libxtp:api:libxtplib-c-xtp-h:func-xtp-part-set-min-max` | `libxtplib_c/XTP.h:239` | `xtp_part_set_min_max` | code-header |
| `evidence:itp-external:libxtp:api:libxtplib-c-xtp-h:func-xtp-part-set-path` | `libxtplib_c/XTP.h:260` | `xtp_part_set_path` | code-header |
| `evidence:itp-external:libxtp:api:libxtplib-c-xtp-h:func-xtp-part-write` | `libxtplib_c/XTP.h:270` | `xtp_part_write` | code-header |
| `evidence:itp-external:libxtp:api:libxtplib-c-xtp-h:func-xtp-partition-offset` | `libxtplib_c/XTP.h:125` | `xtp_partition_offset` | code-header |
| `evidence:itp-external:libxtp:api:libxtplib-c-xtp-h:func-xtp-traces-len` | `libxtplib_c/XTP.h:133` | `xtp_traces_len` | code-header |
| `evidence:itp-external:libxtp:api:libxtplib-c-xtp-h:func-xtp-traces-len-part` | `libxtplib_c/XTP.h:142` | `xtp_traces_len_part` | code-header |
| `evidence:itp-external:libxtp:api:libxtplib-c-xtp-h:type-xtp-data` | `libxtplib_c/XTP.h:40` | `XTP_Data` | code-header |
| `evidence:itp-external:libxtp:api:libxtplib-c-xtp-h:type-xtp-index` | `libxtplib_c/XTP.h:45` | `XTP_Index` | code-header |
| `evidence:itp-external:libxtp:api:libxtplib-c-xtp-h:type-xtp-part` | `libxtplib_c/XTP.h:30` | `XTP_Part` | code-header |
| `evidence:itp-external:libxtp:api:libxtplib-c-xtp-h:type-xtp-word` | `libxtplib_c/XTP.h:13` | `XTP_Word` | code-header |
| `evidence:itp-external:libxtp:api:libxtplib-c-xtp-h:type-xtp-word-list` | `libxtplib_c/XTP.h:20` | `XTP_Word_List` | code-header |
| `evidence:itp-external:libxtp:api:libxtplib-c-xtp-ret-codes-h:const-xtp-err-cannot-create-dir` | `libxtplib_c/xtp_ret_codes.h:15` | `XTP_ERR_CANNOT_CREATE_DIR` | code-header |
| `evidence:itp-external:libxtp:api:libxtplib-c-xtp-ret-codes-h:const-xtp-err-invalid-descriptor` | `libxtplib_c/xtp_ret_codes.h:19` | `XTP_ERR_INVALID_DESCRIPTOR` | code-header |
| `evidence:itp-external:libxtp:api:libxtplib-c-xtp-ret-codes-h:const-xtp-err-io` | `libxtplib_c/xtp_ret_codes.h:14` | `XTP_ERR_IO` | code-header |
| `evidence:itp-external:libxtp:api:libxtplib-c-xtp-ret-codes-h:const-xtp-err-malloc` | `libxtplib_c/xtp_ret_codes.h:11` | `XTP_ERR_MALLOC` | code-header |
| `evidence:itp-external:libxtp:api:libxtplib-c-xtp-ret-codes-h:const-xtp-err-trace-count` | `libxtplib_c/xtp_ret_codes.h:17` | `XTP_ERR_TRACE_COUNT` | code-header |
| `evidence:itp-external:libxtp:api:libxtplib-c-xtp-ret-codes-h:const-xtp-err-unsup-version` | `libxtplib_c/xtp_ret_codes.h:18` | `XTP_ERR_UNSUP_VERSION` | code-header |
| `evidence:itp-external:libxtp:api:libxtplib-c-xtp-ret-codes-h:const-xtp-err-value-not-found` | `libxtplib_c/xtp_ret_codes.h:12` | `XTP_ERR_VALUE_NOT_FOUND` | code-header |
| `evidence:itp-external:libxtp:api:libxtplib-c-xtp-ret-codes-h:const-xtp-err-word-count` | `libxtplib_c/xtp_ret_codes.h:16` | `XTP_ERR_WORD_COUNT` | code-header |
| `evidence:itp-external:libxtp:api:libxtplib-c-xtp-ret-codes-h:const-xtp-err-word-not-found` | `libxtplib_c/xtp_ret_codes.h:13` | `XTP_ERR_WORD_NOT_FOUND` | code-header |
| `evidence:itp-external:libxtp:api:libxtplib-c-xtp-ret-codes-h:const-xtp-success` | `libxtplib_c/xtp_ret_codes.h:10` | `XTP_SUCCESS` | code-header |
| `evidence:itp-external:libxtp:api:libxtplib-c-xtp-ret-codes-h:type-xtp-ret-code` | `libxtplib_c/xtp_ret_codes.h:21` | `XTP_RET_CODE` | code-header |
| `evidence:itp-external:libxtp:api:libxtplib-c-xtp-types-h:const-xtp-max-word-desc-size` | `libxtplib_c/xtp_types.h:10` | `XTP_MAX_WORD_DESC_SIZE` | code-header |
| `evidence:itp-external:libxtp:api:libxtplib-c-xtp-types-h:type-bucket-node` | `libxtplib_c/xtp_types.h:31` | `Bucket_Node` | code-header |
| `evidence:itp-external:libxtp:api:libxtplib-c-xtp-types-h:type-xtp-bucket` | `libxtplib_c/xtp_types.h:19` | `XTP_Bucket` | code-header |
| `evidence:itp-external:libxtp:api:libxtplib-c-xtp-types-h:type-xtp-raw-data` | `libxtplib_c/xtp_types.h:38` | `XTP_Raw_Data` | code-header |
| `evidence:itp-external:libxtp:api:libxtplib-c-xtp-types-h:type-xtp-word` | `libxtplib_c/xtp_types.h:40` | `XTP_Word` | code-header |
| `evidence:itp-external:libxtp:api:libxtplib-c-xtp-word-h:func-xtp-bucket-new` | `libxtplib_c/xtp_word.h:15` | `xtp_bucket_new` | code-header |
| `evidence:itp-external:libxtp:api:libxtplib-c-xtp-word-h:func-xtp-find-or-add-word-value` | `libxtplib_c/xtp_word.h:16` | `xtp_find_or_add_word_value` | code-header |
| `evidence:itp-external:libxtp:api:libxtplib-c-xtp-word-h:func-xtp-word-get-num-values` | `libxtplib_c/xtp_word.h:18` | `xtp_word_get_num_values` | code-header |
| `evidence:itp-external:libxtp:api:libxtplib-c-xtp-word-h:func-xtp-word-get-trace-indexes` | `libxtplib_c/xtp_word.h:20` | `xtp_word_get_trace_indexes` | code-header |
| `evidence:itp-external:libxtp:api:libxtplib-c-xtp-word-h:func-xtp-word-get-values` | `libxtplib_c/xtp_word.h:19` | `xtp_word_get_values` | code-header |
| `evidence:itp-external:libxtp:api:libxtplib-c-xtp-word-h:func-xtp-word-get-words` | `libxtplib_c/xtp_word.h:17` | `xtp_word_get_words` | code-header |
| `evidence:itp-external:libxtp:api:libxtplib-c-xtp-word-h:func-xtp-word-has-word` | `libxtplib_c/xtp_word.h:21` | `xtp_word_has_word` | code-header |
| `evidence:itp-external:libxtp:api:libxtplib-c-xtp-word-h:func-xtp-word-list-destroy` | `libxtplib_c/xtp_word.h:22` | `xtp_word_list_destroy` | code-header |
| `evidence:itp-external:libxtp:api:libxtplib-c-xtp-word-h:func-xtp-word-new` | `libxtplib_c/xtp_word.h:14` | `xtp_word_new` | code-header |
| `evidence:itp-external:libxtp:build:flags` | `libxtplib_c/Makefile:9` | `null` | build |
| `evidence:itp-external:libxtp:build:target` | `libxtplib_c/Makefile:8` | `libxtplib_c.a` | build |
| `evidence:itp-external:libxtp:data:destroy` | `libxtplib_c/xtp_reader.c:66` | `xtp_destroy` | code-source |
| `evidence:itp-external:libxtp:data:fields` | `libxtplib_c/XTP.h:32` | `XTP_Data` | code-header |
| `evidence:itp-external:libxtp:data:open` | `libxtplib_c/xtp_reader.c:31` | `xtp_open` | code-source |
| `evidence:itp-external:libxtp:dependency:math-symbol` | `libxtplib_c/xtp_find.c:14` | `fabs` | code-source |
| `evidence:itp-external:libxtp:format:version` | `libxtplib_c/xtp_const.h:4` | `XTP_VERSION` | code-header |
| `evidence:itp-external:libxtp:part:create` | `libxtplib_c/xtp_writer.c:37` | `xtp_part_create` | code-source |
| `evidence:itp-external:libxtp:part:destroy` | `libxtplib_c/xtp_part_reader.c:302` | `xtp_part_destroy` | code-source |
| `evidence:itp-external:libxtp:part:fields` | `libxtplib_c/XTP.h:22` | `XTP_Part` | code-header |
| `evidence:itp-external:libxtp:part:open` | `libxtplib_c/xtp_part_reader.c:262` | `xtp_part_open` | code-source |
| `evidence:itp-external:libxtp:part:write` | `libxtplib_c/xtp_writer.c:49` | `xtp_part_write` | code-source |
| `evidence:itp-external:libxtp:third-party:sglib-include` | `libxtplib_c/xtp_reader.c:10` | `null` | code-source |
| `evidence:itp-external:libxtp:third-party:sglib-license` | `libxtplib_c/sglib.h:3` | `null` | code-header |
| `evidence:itp-external:libxtp:word:fields` | `libxtplib_c/xtp_types.h:40` | `XTP_Word` | code-header |
| `evidence:itp-external:libxtp:word:list-destroy` | `libxtplib_c/xtp_word.c:163` | `xtp_word_list_destroy` | code-source |
| `evidence:itp-external:libxtp:word:new` | `libxtplib_c/xtp_word.c:24` | `xtp_word_new` | code-source |
| `evidence:itp-external:libxtp:word:outputs` | `libxtplib_c/XTP.h:76` | `xtp_get_trace_indexes` | code-header |
| `evidence:itp-external:samples:basic:includes` | `code-samples/sample/sample.c:9` | `null` | code-source |
| `evidence:itp-external:samples:basic:link` | `code-samples/sample/Makefile:10` | `LIBS` | build |
| `evidence:itp-external:samples:index:includes` | `code-samples/sample_index/sample_index.c:7` | `null` | code-source |
| `evidence:itp-external:samples:index:link` | `code-samples/sample_index/Makefile:10` | `LIBS` | build |

