# Mapa arquitetural: uitp_indexer

Canon: [02-canon.json](../../../production-cell-mapeamento/02-canon.json)

Mapa JSON correspondente: [uitp_indexer.map.json](uitp_indexer.map.json).

## Identity and coverage

- [fato observado] Projeto `uitp_indexer`, checkout `uitp_indexer`, branch `master` e HEAD
  `8c4f34777c5207570ee62c6de9c05991d1b5f2fb`. O project root commit contratado é
  `cd7c4b517a8d04e3663bd41b4101f3a97648b18c`.
- [fato observado] `git status --short --untracked-files=all` ficou vazio antes e depois da escrita do mapa;
  branch, HEAD e dirty status foram preservados nesta correção do guia.
- O build produz uma biblioteca estática, instala cinco headers C e módulos Fortran, exporta o alias
  `uitp_indexer::uitp_indexer` e instala duas ferramentas no caminho CMake
  (`evidence:uitp_indexer:build-lib-target`, `evidence:uitp_indexer:build-alias`,
  `evidence:uitp_indexer:build-export-headers`, `evidence:uitp_indexer:build-installer`,
  `evidence:uitp_indexer:test-cli-install`).
- Cobertura: seis fontes C, dois bindings Fortran, cinco headers instalados, dois headers internos,
  13 módulos arquiteturais, cinco camadas, oito objetos de state/ownership e 23 acoplamentos.
  As 112 ocorrências `TEST_CASE` catalogadas nas fontes são evidência de verificação, não ampliação da API.

## Layers and responsibilities

- `index-building` reúne o indexador serial em RAM, o feed com external sort, a resolução compartilhada de
  palavras e o adaptador OpenMP. O serial estende palavras faltantes; o feed grava somente índice novo e usa
  rounds, slots, runs e fusão (`evidence:uitp_indexer:serial-resolve`,
  `evidence:uitp_indexer:feed-create-impl`, `evidence:uitp_indexer:feed-trace-impl`).
- `ordered-reading` abre apenas as palavras pedidas no XTP, materializa a permutação filtrada, ordena os
  traces e executa leituras posicionais de trace ou header (`evidence:uitp_indexer:iterator-open-words`,
  `evidence:uitp_indexer:iterator-next-impl`, `evidence:uitp_indexer:iterator-get-index-impl`).
- `provenance` mede bytes+mtime de cada partition e mantém `Processamentos` append-only no diretório do
  índice; o parser JSON interno preserva int64 e limita profundidade (`evidence:uitp_indexer:proc-measure-impl`,
  `evidence:uitp_indexer:proc-journal-path`, `evidence:uitp_indexer:proc-json-depth`).
- `language-contracts` contém os status C e os módulos Fortran de indexação serial e leitura;
  `delivery-and-verification` cobre build, ferramentas instaladas e verificações de equivalência
  (`evidence:uitp_indexer:indexer-status-type`, `evidence:uitp_indexer:fortran-indexer-module`,
  `evidence:uitp_indexer:fortran-iterator-module`, `evidence:uitp_indexer:test-spill-equivalence`).

## Public API

- Contagem mecânica do mapa: **79 entradas** — 35 functions, 11 types, 19 constants e 14 bindings.
  Por linguagem: **65 entradas C** e **14 interfaces Fortran**.
- As 65 entradas C cobrem todas as declarations públicas dos cinco headers instalados: oito functions do
  indexador serial, 15 do feed/words, sete do iterador, cinco de provenance, além dos types, enums e macros de
  domínio. Include guards não contam como API (`evidence:uitp_indexer:build-export-headers`,
  `evidence:uitp_indexer:indexer-status-type`, `evidence:uitp_indexer:proc-result-type`).
- O serial aceita criar ou estender índices, enquanto o feed recusa extensão. Ao criar um dataset, a posição
  serial vem de `tupi_get_num_reg_part`; portanto `tupi_write` precede `uitp_indexer_add`
  (`evidence:uitp_indexer:serial-write-order`, `evidence:uitp_indexer:serial-record-position`,
  `evidence:uitp_indexer:feed-create-impl`).
- No iterador, `iterator_index` é 0-based, mas o trace devolvido e o `trace_index` do feed são 1-based;
  partitions também são 1-based. Filtros usam limites inclusivos e seguem a ordem de `sort_words`
  (`evidence:uitp_indexer:iterator-get-trace-index`, `evidence:uitp_indexer:feed-trace`,
  `evidence:uitp_indexer:word-filter-type`, `evidence:uitp_indexer:trace-filter-type`).
- As 14 interfaces Fortran ficam em `uitp_indexer` e `uitp_indexed_iter`. Os helpers `new/free`, ausentes dos
  headers C instalados, entram somente como bindings. Não há wrappers para feed, provenance, variants custom,
  `uitp_indexed_iterator_get_trace_index` ou `uitp_indexer_finish_status`
  (`evidence:uitp_indexer:fortran-indexer-new`, `evidence:uitp_indexer:fortran-indexer-finish`,
  `evidence:uitp_indexer:fortran-iterator-init`, `evidence:uitp_indexer:fortran-iterator-finish`).

## Internal modules

- `shared-word-resolution` valida o descriptor e separa palavras presentes das faltantes sem instalar seu
  header. O plano do feed guarda offset/type por palavra e converte o índice 1-based para offset 0-based;
  qualquer palavra fora da validação devolve o fluxo ao caminho tupi/itp
  (`evidence:uitp_indexer:serial-resolve`, `evidence:uitp_indexer:feed-word-plan`,
  `evidence:uitp_indexer:feed-word-plan-build`).
- O iterador tem fast paths distintos: single-word sem filtro usa ordem XTP; multi-word sem filtro usa
  counting sort estável da última à primeira palavra; single-word com um filtro consulta range; os demais
  filtros ativos usam mapa esparso e qsort (`evidence:uitp_indexer:iterator-multiword`,
  `evidence:uitp_indexer:iterator-single-filter`, `evidence:uitp_indexer:iterator-sparse-map`).
- `proc-json` é interno, depende apenas da libc e cobre o subconjunto JSON do journal, inclusive escapes,
  int64 e recusa de números fracionários. `feed-openmp` fica em unidade separada para isolar a referência ao
  hook da xtplib_c (`evidence:uitp_indexer:proc-json-parse`, `evidence:uitp_indexer:proc-json-depth`,
  `evidence:uitp_indexer:feed-openmp-impl`).
- As ferramentas C++ ficam fonte em `Testes/`, mas são unidades instaladas distintas da biblioteca; a suíte
  compara serial/feed, leitura por trace/batch, buffers e threads sem transformar esses casos em especificação
  adicional (`evidence:uitp_indexer:test-cli-install`, `evidence:uitp_indexer:test-feed-byte-identity`,
  `evidence:uitp_indexer:test-feed-batch`, `evidence:uitp_indexer:test-spill-equivalence`).

## Dependencies

- **uitp_indexer → tupi**: os headers usam `tupi_data`, `tupi_header_word` e traces; a implementação abre
  dados, lê records posicionais e consulta palavras. O link CMake é PUBLIC (`evidence:uitp_indexer:indexer-type`,
  `evidence:uitp_indexer:iterator-next-impl`, `evidence:uitp_indexer:build-links`).
- **uitp_indexer → itp**: descriptor, word layout e conversão para double aparecem por include e símbolo; o
  plano otimizado reproduz esses offsets e mantém fallback pela biblioteca (`evidence:uitp_indexer:serial-resolve`,
  `evidence:uitp_indexer:feed-word-plan-build`, `evidence:uitp_indexer:build-links`).
- **uitp_indexer → xtplib_c**: `XTP_Part`, `XTP_Part_Writer` e `XTP_Read_Data` possuem a serialização e as
  consultas XTP. O único formato persistente adicional implementado aqui é `Processamentos`
  (`evidence:uitp_indexer:feed-object`, `evidence:uitp_indexer:iterator-open-words`,
  `evidence:uitp_indexer:proc-journal-path`, `evidence:uitp_indexer:build-links`).
- **BaseGeof em teste, não aresta de produção**: o vínculo localizado é `-lBaseGeof` na lista tgmake dos
  testes. Sem include ou chamada correspondente no código de produção, isso não foi promovido a symbol edge
  (`evidence:uitp_indexer:test-legacy-basegeof`, `evidence:uitp_indexer:build-lib-sources`).
- **OpenMP/CLI11/Catch2**: OpenMP é exigido por testes e ferramentas, CLI11 é obtido para as duas CLIs e
  Catch2 é vendorizado. O requisito pkg-config da biblioteca contém somente `xtplib_c tupi itp`
  (`evidence:uitp_indexer:test-openmp`, `evidence:uitp_indexer:test-cli11`,
  `evidence:uitp_indexer:test-catch2`, `evidence:uitp_indexer:build-pkg-deps`).
- POSIX/Linux sustenta stat, diretórios, descriptors e `F_OFD_SETLKW` de `Processamentos`. CMake declara C11;
  tgmake declara C99 e suprime Fortran em Geovation/Tecgraf; a CI segue tgmake
  (`evidence:uitp_indexer:proc-append-impl`, `evidence:uitp_indexer:build-c-standard`,
  `evidence:uitp_indexer:legacy-c-standard`, `evidence:uitp_indexer:legacy-fortran-selection`,
  `evidence:uitp_indexer:legacy-ci`).

## Ownership and lifetime

- `uitp_indexer` pertence ao caller como struct, mas possui `new_words` e recursos XTP até
  `uitp_indexer_finish` ou `uitp_indexer_finish_status`; ambos liberam e zeram a struct inclusive em falha
  (`evidence:uitp_indexer:indexer-type`, `evidence:uitp_indexer:serial-finish-impl`).
- `uitp_indexer_feed` é opaco e possui writer, palavras, ids, plano e caminhos copiados. `finish` grava sem
  liberar e marca `written`; `destroy` continua obrigatório em qualquer caminho e zera o ponteiro
  (`evidence:uitp_indexer:feed-object`, `evidence:uitp_indexer:feed-plan-copy`,
  `evidence:uitp_indexer:feed-destroy-impl`, `evidence:uitp_indexer:feed-finish-impl`).
- `uitp_indexer_words` possui cópias profundas, torna-se imutável após open e precisa viver apenas até cada
  create retornar. Pode ser fechado com feeds vivos porque nenhum ponteiro interno é retido pelo feed
  (`evidence:uitp_indexer:feed-shared-words`, `evidence:uitp_indexer:feed-plan-copy`,
  `evidence:uitp_indexer:words-close`).
- O iterador possui `trace_list` e seu handle `partition`; `finish` libera ambos e zera a struct. No uso
  Fortran, `free` sem `finish` não libera os membros (`evidence:uitp_indexer:iterator-type`,
  `evidence:uitp_indexer:iterator-finish-impl`, `evidence:uitp_indexer:iterator-new-impl`).
- `uitp_proc_measurement` é um valor sem recursos dinâmicos. Cada `Processamentos` pertence ao diretório da
  partition e persiste após os handles; a árvore `uitp_pjson_value` tem par parse/free
  (`evidence:uitp_indexer:proc-measurement-type`, `evidence:uitp_indexer:proc-journal-path`,
  `evidence:uitp_indexer:proc-json-parse`, `evidence:uitp_indexer:proc-json-free`).

## State and concurrency

- O feed contém writer, palavras, ids, plano, measurement e flag `written`. As threads de alimentação são do
  caller e usam `thread_id` e handles tupi próprios; os campos lidos por `feed_trace` permanecem constantes
  na round, enquanto o writer mantém o estado mutável dos runs (`evidence:uitp_indexer:feed-object`,
  `evidence:uitp_indexer:feed-trace-impl`, `evidence:uitp_indexer:feed-trace`).
- `uitp_indexer_words` não sofre escrita após open por disciplina de implementação e admite creates
  concorrentes. Sua chave lexical separa caminho absoluto de relativo, mas não detecta mutação in-place do
  dataset (`evidence:uitp_indexer:feed-shared-words`, `evidence:uitp_indexer:feed-create-impl`).
- O iterador guarda posição corrente e toda a permutação. O ponteiro global `map`, usado pelo comparator e por
  filtros esparsos durante init, é compartilhado por invocações: init concorrente não é thread-safe nesses
  caminhos (`evidence:uitp_indexer:iterator-global-map`, `evidence:uitp_indexer:iterator-qsort`,
  `evidence:uitp_indexer:iterator-sparse-map`).
- `Processamentos` separa o ponto de append por partition e serializa cada arquivo inteiro com OFD lock;
  single write, fsync e verificação preservam as linhas. Os testes cobrem threads e processos concorrentes,
  sem criar garantia para escrita concorrente na mesma partition XTP (`evidence:uitp_indexer:proc-append-impl`,
  `evidence:uitp_indexer:proc-journal-path`, `evidence:uitp_indexer:test-proc-contention`).
- OpenMP entra por callback opcional, e a thread assíncrona de runs é configurável. O objeto OpenMP separado
  evita impor o runtime a quem não referencia esse símbolo (`evidence:uitp_indexer:feed-set-parallel-for`,
  `evidence:uitp_indexer:feed-set-async-runs`, `evidence:uitp_indexer:feed-openmp-impl`).

## Coupling and invariants

- A ABI pública expõe layouts concretos de `uitp_indexer` e `uitp_indexed_iterator`, incluindo handles de
  tupi/xtplib_c; feed e words são opacos (`evidence:uitp_indexer:indexer-type`,
  `evidence:uitp_indexer:iterator-type`, `evidence:uitp_indexer:feed-type`).
- A indexação incremental é assimétrica: serial estende; feed recusa. O índice físico permanece na xtplib_c,
  enquanto provenance deriva `Indice.NNNNNN` pelo provider e reproduz o layout `Particao.%06d` do itp
  (`evidence:uitp_indexer:serial-resolve`, `evidence:uitp_indexer:feed-create-impl`,
  `evidence:uitp_indexer:proc-journal-path`, `evidence:uitp_indexer:proc-partition-format`).
- A medição lê somente o nível plano da partition, ignora dotfiles e entradas não regulares e rejeita zero
  bytes mensuráveis. `check_index` converte essa ausência em UNKNOWN, não em match zero
  (`evidence:uitp_indexer:proc-measure-file`, `evidence:uitp_indexer:proc-measure-impl`,
  `evidence:uitp_indexer:proc-check-impl`).
- A identidade do journal é partition+conjunto de palavras, insensível a ordem e duplicatas. A última entrada
  casada decide: medição ilegível ou divergente resulta DIVERGED; ausência resulta UNKNOWN. A âncora do feed é
  medida antes da leitura e escrita após o XTP; falha de provenance não desfaz um XTP já gravado
  (`evidence:uitp_indexer:proc-verdict`, `evidence:uitp_indexer:proc-read-impl`,
  `evidence:uitp_indexer:feed-anchor-impl`, `evidence:uitp_indexer:feed-finish-impl`).
- O append monta a linha antes de abrir, limita 64 KiB e exige lock, write única e verificação. O leitor usa
  chunks de 16 KiB e ignora cauda incompleta (`evidence:uitp_indexer:proc-max-line`,
  `evidence:uitp_indexer:proc-append-impl`, `evidence:uitp_indexer:proc-read-impl`).
- `uitp_indexer_finish` preserva ABI void e registra erro no stderr; `finish_status` devolve ERR_XTP. Várias
  precondições do serial/iterador são apenas assert, inclusive tamanho dos filtros e limites de índice
  (`evidence:uitp_indexer:serial-finish-void`, `evidence:uitp_indexer:indexer-finish-status`,
  `evidence:uitp_indexer:iterator-init`, `evidence:uitp_indexer:iterator-get-trace-index`).
- Os testes corroboram equivalência byte a byte, ordem/posição e concorrência de journal. Eles não provam
  configurações não exercitadas, desempate total, thread safety geral nem execução atual do HEAD
  (`evidence:uitp_indexer:test-feed-byte-identity`, `evidence:uitp_indexer:test-iterator-order`,
  `evidence:uitp_indexer:test-iterator-position`, `evidence:uitp_indexer:test-proc-contention`).

## Evidence and limitations

### Classificação e validação

- **Fato observado**: alegações estruturais acompanhadas pelas referências prefixadas por `uitp_indexer` abaixo,
  resolvidas no HEAD declarado. **Questões abertas**: desempate total, thread safety fora dos contratos e
  cobertura de execução das configurações não medidas.
- A produção/correção não reconstruiu binários e não executou testes. O `build_xtp3` encontrado é anterior às
  fontes e não foi usado como evidência; a validação é estática, inclusive schema, mapa↔guia e resolução das
  151 citations no HEAD.
- Nenhum catálogo global ou check compartilhado foi alterado nesta correção. A tabela abaixo incorpora ao
  guia as mesmas 151 evidências do mapa e do relatório auxiliar, que deixa de ser necessário ao checker.

### Limitações preservadas

- A superfície Fortran é mais estreita que a C: não declara feed, provenance, variants custom,
  `uitp_indexed_iterator_get_trace_index` nem `uitp_indexer_finish_status`
  (`evidence:uitp_indexer:fortran-indexer-module`, `evidence:uitp_indexer:fortran-iterator-module`).
- `Processamentos` compara soma de bytes e mtime, não conteúdo. Datasets com medidas coincidentes não são
  distinguidos, e reanchor depende de equivalência e quiescência garantidas pelo chamador
  (`evidence:uitp_indexer:proc-measure-impl`, `evidence:uitp_indexer:proc-reanchor-impl`).
- Não foi encontrado contrato público uniforme para traces com todas as palavras iguais: qsort e counting
  sort têm propriedades diferentes, e ordem incidental não foi elevada a especificação
  (`evidence:uitp_indexer:iterator-qsort`, `evidence:uitp_indexer:iterator-multiword`).
- Thread safety não foi generalizada: o serial compartilha structs mutáveis, a tupi exige handles por thread
  e inserções concorrentes na mesma partition XTP não foram estabelecidas por este checkout
  (`evidence:uitp_indexer:indexer-type`, `evidence:uitp_indexer:feed-trace`,
  `evidence:uitp_indexer:iterator-global-map`).

### Catálogo de evidências deste mapa

Root commit comum: `cd7c4b517a8d04e3663bd41b4101f3a97648b18c`; checkout: `uitp_indexer`.
Linhas e símbolos seguem `evidence.schema.json`; as 151 linhas abaixo cobrem integralmente o mapa.

| Evidence ID | Citation | Symbol | Source kind |
| --- | --- | --- | --- |
| `evidence:uitp_indexer:indexer-status-type` | `Includes/uitp_indexer_err.h:15` | `uitp_indexer_status` | `code-header` |
| `evidence:uitp_indexer:status-success` | `Includes/uitp_indexer_err.h:16` | `UITP_INDEXER_SUCCESS` | `code-header` |
| `evidence:uitp_indexer:status-err-xtp` | `Includes/uitp_indexer_err.h:17` | `UITP_INDEXER_ERR_XTP` | `code-header` |
| `evidence:uitp_indexer:status-err-mem` | `Includes/uitp_indexer_err.h:18` | `UITP_INDEXER_ERR_MEM` | `code-header` |
| `evidence:uitp_indexer:status-err-uitp` | `Includes/uitp_indexer_err.h:19` | `UITP_INDEXER_ERR_UITP` | `code-header` |
| `evidence:uitp_indexer:status-err-done-iter` | `Includes/uitp_indexer_err.h:20` | `UITP_INDEXER_ERR_DONE_ITER` | `code-header` |
| `evidence:uitp_indexer:status-err-access` | `Includes/uitp_indexer_err.h:21` | `UITP_INDEXER_ERR_ACCESS` | `code-header` |
| `evidence:uitp_indexer:indexer-type` | `Includes/uitp_indexer.h:22` | `uitp_indexer` | `code-header` |
| `evidence:uitp_indexer:indexer-init-custom` | `Includes/uitp_indexer.h:29` | `uitp_indexer_init_custom` | `code-header` |
| `evidence:uitp_indexer:indexer-init` | `Includes/uitp_indexer.h:31` | `uitp_indexer_init` | `code-header` |
| `evidence:uitp_indexer:indexer-init-partition-custom` | `Includes/uitp_indexer.h:33` | `uitp_indexer_init_partition_custom` | `code-header` |
| `evidence:uitp_indexer:indexer-init-partition` | `Includes/uitp_indexer.h:35` | `uitp_indexer_init_partition` | `code-header` |
| `evidence:uitp_indexer:indexer-add` | `Includes/uitp_indexer.h:58` | `uitp_indexer_add` | `code-header` |
| `evidence:uitp_indexer:indexer-need-calculate` | `Includes/uitp_indexer.h:60` | `uitp_indexer_need_calculate` | `code-header` |
| `evidence:uitp_indexer:indexer-finish` | `Includes/uitp_indexer.h:77` | `uitp_indexer_finish` | `code-header` |
| `evidence:uitp_indexer:indexer-finish-status` | `Includes/uitp_indexer.h:91` | `uitp_indexer_finish_status` | `code-header` |
| `evidence:uitp_indexer:feed-type` | `Includes/uitp_indexer_feed.h:72` | `uitp_indexer_feed` | `code-header` |
| `evidence:uitp_indexer:words-type` | `Includes/uitp_indexer_feed.h:101` | `uitp_indexer_words` | `code-header` |
| `evidence:uitp_indexer:words-open` | `Includes/uitp_indexer_feed.h:123` | `uitp_indexer_words_open` | `code-header` |
| `evidence:uitp_indexer:words-close` | `Includes/uitp_indexer_feed.h:131` | `uitp_indexer_words_close` | `code-header` |
| `evidence:uitp_indexer:feed-create` | `Includes/uitp_indexer_feed.h:156` | `uitp_indexer_feed_create` | `code-header` |
| `evidence:uitp_indexer:feed-create-with-words` | `Includes/uitp_indexer_feed.h:180` | `uitp_indexer_feed_create_with_words` | `code-header` |
| `evidence:uitp_indexer:feed-destroy` | `Includes/uitp_indexer_feed.h:188` | `uitp_indexer_feed_destroy` | `code-header` |
| `evidence:uitp_indexer:feed-set-parallel-for` | `Includes/uitp_indexer_feed.h:209` | `uitp_indexer_feed_set_parallel_for` | `code-header` |
| `evidence:uitp_indexer:feed-use-openmp` | `Includes/uitp_indexer_feed.h:223` | `uitp_indexer_feed_use_openmp` | `code-header` |
| `evidence:uitp_indexer:feed-set-async-runs` | `Includes/uitp_indexer_feed.h:241` | `uitp_indexer_feed_set_async_runs` | `code-header` |
| `evidence:uitp_indexer:feed-need-calculate` | `Includes/uitp_indexer_feed.h:245` | `uitp_indexer_feed_need_calculate` | `code-header` |
| `evidence:uitp_indexer:feed-words-per-trace` | `Includes/uitp_indexer_feed.h:248` | `uitp_indexer_feed_words_per_trace` | `code-header` |
| `evidence:uitp_indexer:feed-begin` | `Includes/uitp_indexer_feed.h:258` | `uitp_indexer_feed_begin` | `code-header` |
| `evidence:uitp_indexer:feed-trace` | `Includes/uitp_indexer_feed.h:265` | `uitp_indexer_feed_trace` | `code-header` |
| `evidence:uitp_indexer:feed-round-end` | `Includes/uitp_indexer_feed.h:269` | `uitp_indexer_feed_round_end` | `code-header` |
| `evidence:uitp_indexer:feed-end` | `Includes/uitp_indexer_feed.h:270` | `uitp_indexer_feed_end` | `code-header` |
| `evidence:uitp_indexer:feed-finish` | `Includes/uitp_indexer_feed.h:279` | `uitp_indexer_feed_finish` | `code-header` |
| `evidence:uitp_indexer:indexed-trace-type` | `Includes/uitp_indexed_iter.h:20` | `uitp_indexed_trace` | `code-header` |
| `evidence:uitp_indexer:iterator-type` | `Includes/uitp_indexed_iter.h:22` | `uitp_indexed_iterator` | `code-header` |
| `evidence:uitp_indexer:word-filter-type` | `Includes/uitp_indexed_iter.h:42` | `word_filter` | `code-header` |
| `evidence:uitp_indexer:trace-filter-type` | `Includes/uitp_indexed_iter.h:46` | `trace_filter` | `code-header` |
| `evidence:uitp_indexer:iterator-init-custom` | `Includes/uitp_indexed_iter.h:56` | `uitp_indexed_iterator_init_custom` | `code-header` |
| `evidence:uitp_indexer:iterator-init` | `Includes/uitp_indexed_iter.h:60` | `uitp_indexed_iterator_init` | `code-header` |
| `evidence:uitp_indexer:iterator-has-next` | `Includes/uitp_indexed_iter.h:63` | `uitp_indexed_iterator_has_next` | `code-header` |
| `evidence:uitp_indexer:iterator-next` | `Includes/uitp_indexed_iter.h:65` | `uitp_indexed_iterator_next` | `code-header` |
| `evidence:uitp_indexer:iterator-next-header` | `Includes/uitp_indexed_iter.h:67` | `uitp_indexed_iterator_next_header` | `code-header` |
| `evidence:uitp_indexer:iterator-finish` | `Includes/uitp_indexed_iter.h:76` | `uitp_indexed_iterator_finish` | `code-header` |
| `evidence:uitp_indexer:iterator-get-trace-index` | `Includes/uitp_indexed_iter.h:84` | `uitp_indexed_iterator_get_trace_index` | `code-header` |
| `evidence:uitp_indexer:proc-file-name` | `Includes/uitp_proc.h:67` | `UITP_PROC_FILE_NAME` | `code-header` |
| `evidence:uitp_indexer:proc-max-line` | `Includes/uitp_proc.h:71` | `UITP_PROC_MAX_LINE` | `code-header` |
| `evidence:uitp_indexer:proc-max-path` | `Includes/uitp_proc.h:73` | `UITP_PROC_MAX_PATH` | `code-header` |
| `evidence:uitp_indexer:proc-path-buf` | `Includes/uitp_proc.h:74` | `UITP_PROC_PATH_BUF` | `code-header` |
| `evidence:uitp_indexer:proc-status-type` | `Includes/uitp_proc.h:81` | `uitp_proc_status` | `code-header` |
| `evidence:uitp_indexer:proc-matches` | `Includes/uitp_proc.h:78` | `UITP_PROC_MATCHES` | `code-header` |
| `evidence:uitp_indexer:proc-diverged` | `Includes/uitp_proc.h:79` | `UITP_PROC_DIVERGED` | `code-header` |
| `evidence:uitp_indexer:proc-unknown` | `Includes/uitp_proc.h:80` | `UITP_PROC_UNKNOWN` | `code-header` |
| `evidence:uitp_indexer:proc-measurement-type` | `Includes/uitp_proc.h:87` | `uitp_proc_measurement` | `code-header` |
| `evidence:uitp_indexer:proc-result-type` | `Includes/uitp_proc.h:96` | `uitp_proc_result` | `code-header` |
| `evidence:uitp_indexer:proc-ok` | `Includes/uitp_proc.h:90` | `UITP_PROC_OK` | `code-header` |
| `evidence:uitp_indexer:proc-err-arg` | `Includes/uitp_proc.h:91` | `UITP_PROC_ERR_ARG` | `code-header` |
| `evidence:uitp_indexer:proc-err-cap` | `Includes/uitp_proc.h:92` | `UITP_PROC_ERR_CAP` | `code-header` |
| `evidence:uitp_indexer:proc-err-lock` | `Includes/uitp_proc.h:93` | `UITP_PROC_ERR_LOCK` | `code-header` |
| `evidence:uitp_indexer:proc-err-io` | `Includes/uitp_proc.h:94` | `UITP_PROC_ERR_IO` | `code-header` |
| `evidence:uitp_indexer:proc-err-no-anchor` | `Includes/uitp_proc.h:95` | `UITP_PROC_ERR_NO_ANCHOR` | `code-header` |
| `evidence:uitp_indexer:proc-status-text` | `Includes/uitp_proc.h:99` | `uitp_proc_status_text` | `code-header` |
| `evidence:uitp_indexer:proc-measure` | `Includes/uitp_proc.h:104` | `uitp_proc_measure` | `code-header` |
| `evidence:uitp_indexer:proc-write-index-entry` | `Includes/uitp_proc.h:112` | `uitp_proc_write_index_entry` | `code-header` |
| `evidence:uitp_indexer:proc-check-index` | `Includes/uitp_proc.h:120` | `uitp_proc_check_index` | `code-header` |
| `evidence:uitp_indexer:proc-reanchor` | `Includes/uitp_proc.h:129` | `uitp_proc_reanchor` | `code-header` |
| `evidence:uitp_indexer:fortran-indexer-new` | `Fontes/uitp_indexer_f.f90:8` | `uitp_indexer_new` | `binding` |
| `evidence:uitp_indexer:fortran-indexer-free` | `Fontes/uitp_indexer_f.f90:14` | `uitp_indexer_free` | `binding` |
| `evidence:uitp_indexer:fortran-indexer-init` | `Fontes/uitp_indexer_f.f90:21` | `uitp_indexer_init` | `binding` |
| `evidence:uitp_indexer:fortran-indexer-init-partition` | `Fontes/uitp_indexer_f.f90:32` | `uitp_indexer_init_partition` | `binding` |
| `evidence:uitp_indexer:fortran-indexer-add` | `Fontes/uitp_indexer_f.f90:44` | `uitp_indexer_add` | `binding` |
| `evidence:uitp_indexer:fortran-indexer-need-calculate` | `Fontes/uitp_indexer_f.f90:54` | `uitp_indexer_need_calculate` | `binding` |
| `evidence:uitp_indexer:fortran-indexer-finish` | `Fontes/uitp_indexer_f.f90:61` | `uitp_indexer_finish` | `binding` |
| `evidence:uitp_indexer:fortran-iterator-new` | `Fontes/uitp_indexed_iter_f.f90:7` | `uitp_indexed_iterator_new` | `binding` |
| `evidence:uitp_indexer:fortran-iterator-free` | `Fontes/uitp_indexed_iter_f.f90:13` | `uitp_indexed_iterator_free` | `binding` |
| `evidence:uitp_indexer:fortran-iterator-init` | `Fontes/uitp_indexed_iter_f.f90:21` | `uitp_indexed_iterator_init` | `binding` |
| `evidence:uitp_indexer:fortran-iterator-has-next` | `Fontes/uitp_indexed_iter_f.f90:33` | `uitp_indexed_iterator_has_next` | `binding` |
| `evidence:uitp_indexer:fortran-iterator-next` | `Fontes/uitp_indexed_iter_f.f90:41` | `uitp_indexed_iterator_next` | `binding` |
| `evidence:uitp_indexer:fortran-iterator-next-header` | `Fontes/uitp_indexed_iter_f.f90:50` | `uitp_indexed_iterator_next_header` | `binding` |
| `evidence:uitp_indexer:fortran-iterator-finish` | `Fontes/uitp_indexed_iter_f.f90:59` | `uitp_indexed_iterator_finish` | `binding` |
| `evidence:uitp_indexer:build-project` | `CMakeLists.txt:6` | `uitp_indexer` | `build` |
| `evidence:uitp_indexer:build-lib-sources` | `Fontes/CMakeLists.txt:1` | `lib_srcs` | `build` |
| `evidence:uitp_indexer:build-lib-target` | `Fontes/CMakeLists.txt:17` | `add_library` | `build` |
| `evidence:uitp_indexer:build-alias` | `Fontes/CMakeLists.txt:18` | `uitp_indexer::uitp_indexer` | `build` |
| `evidence:uitp_indexer:build-c-standard` | `Fontes/CMakeLists.txt:44` | `c_std_11` | `build` |
| `evidence:uitp_indexer:build-export-headers` | `Fontes/CMakeLists.txt:25` | `FILE_SET` | `build` |
| `evidence:uitp_indexer:build-links` | `Fontes/CMakeLists.txt:52` | `target_link_libraries` | `build` |
| `evidence:uitp_indexer:build-fortran-modules` | `Fontes/CMakeLists.txt:56` | `Fortran_MODULE_DIRECTORY` | `build` |
| `evidence:uitp_indexer:build-installer` | `Fontes/CMakeLists.txt:63` | `create_installer` | `build` |
| `evidence:uitp_indexer:build-pkg-deps` | `.tgproj/uitp_indexer.pc:23` | `Requires` | `build` |
| `evidence:uitp_indexer:legacy-c-standard` | `Fontes/set_ambiente.sh:27` | `CCFLAGS` | `build` |
| `evidence:uitp_indexer:legacy-fortran-selection` | `Fontes/set_ambiente.sh:16` | `PACOTE` | `build` |
| `evidence:uitp_indexer:legacy-ci` | `.gitlab-ci.yml:11` | `tgmake` | `build` |
| `evidence:uitp_indexer:test-build` | `Testes/CMakeLists.txt:20` | `UITP_TEST_SOURCES` | `build` |
| `evidence:uitp_indexer:test-openmp` | `Testes/CMakeLists.txt:44` | `find_package` | `build` |
| `evidence:uitp_indexer:test-cli-install` | `Testes/CMakeLists.txt:71` | `install` | `build` |
| `evidence:uitp_indexer:test-cli11` | `Testes/CMakeLists.txt:7` | `CLI11` | `build` |
| `evidence:uitp_indexer:test-catch2` | `Testes/CMakeLists.txt:17` | `Catch2` | `build` |
| `evidence:uitp_indexer:test-legacy-basegeof` | `Testes/set_ambiente.sh:33` | `TESTE_LIBS` | `build` |
| `evidence:uitp_indexer:serial-resolve` | `Fontes/uitp_indexer.c:22` | `uitp_partition_words_resolve` | `code-source` |
| `evidence:uitp_indexer:serial-partition-switch` | `Fontes/uitp_indexer.c:136` | `uitp_indexer_add` | `code-source` |
| `evidence:uitp_indexer:serial-record-position` | `Fontes/uitp_indexer.c:165` | `tupi_get_num_reg_part` | `code-source` |
| `evidence:uitp_indexer:serial-write-order` | `Includes/uitp_indexer.h:51` | `tupi_write` | `code-header` |
| `evidence:uitp_indexer:serial-finish-impl` | `Fontes/uitp_indexer.c:181` | `uitp_indexer_finish_status` | `code-source` |
| `evidence:uitp_indexer:serial-finish-void` | `Fontes/uitp_indexer.c:205` | `uitp_indexer_finish` | `code-source` |
| `evidence:uitp_indexer:feed-word-plan` | `Fontes/uitp_indexer_feed.c:61` | `uitp_word_plan` | `code-source` |
| `evidence:uitp_indexer:feed-word-plan-build` | `Fontes/uitp_indexer_feed.c:127` | `word_plan_build` | `code-source` |
| `evidence:uitp_indexer:feed-shared-words` | `Fontes/uitp_indexer_feed.c:422` | `uitp_indexer_words` | `code-source` |
| `evidence:uitp_indexer:feed-words-open-impl` | `Fontes/uitp_indexer_feed.c:468` | `uitp_indexer_words_open` | `code-source` |
| `evidence:uitp_indexer:feed-object` | `Fontes/uitp_indexer_feed.c:513` | `uitp_indexer_feed` | `code-source` |
| `evidence:uitp_indexer:feed-create-impl` | `Fontes/uitp_indexer_feed.c:617` | `uitp_indexer_feed_create_with_words` | `code-source` |
| `evidence:uitp_indexer:feed-plan-copy` | `Fontes/uitp_indexer_feed.c:716` | `word_plan` | `code-source` |
| `evidence:uitp_indexer:feed-destroy-impl` | `Fontes/uitp_indexer_feed.c:734` | `uitp_indexer_feed_destroy` | `code-source` |
| `evidence:uitp_indexer:feed-trace-impl` | `Fontes/uitp_indexer_feed.c:785` | `uitp_indexer_feed_trace` | `code-source` |
| `evidence:uitp_indexer:feed-anchor-impl` | `Fontes/uitp_indexer_feed.c:829` | `write_anchor_entry` | `code-source` |
| `evidence:uitp_indexer:feed-finish-impl` | `Fontes/uitp_indexer_feed.c:868` | `uitp_indexer_feed_finish` | `code-source` |
| `evidence:uitp_indexer:feed-openmp-impl` | `Fontes/uitp_indexer_omp.c:20` | `uitp_indexer_feed_use_openmp` | `code-source` |
| `evidence:uitp_indexer:iterator-global-map` | `Fontes/uitp_indexed_iter.c:27` | `map` | `code-source` |
| `evidence:uitp_indexer:iterator-qsort` | `Fontes/uitp_indexed_iter.c:45` | `sort_indexes` | `code-source` |
| `evidence:uitp_indexer:iterator-multiword` | `Fontes/uitp_indexed_iter.c:126` | `init_iter_multi_word_direct` | `code-source` |
| `evidence:uitp_indexer:iterator-sparse-map` | `Fontes/uitp_indexed_iter.c:439` | `init_sparse_map_from_global_indexes` | `code-source` |
| `evidence:uitp_indexer:iterator-init-impl` | `Fontes/uitp_indexed_iter.c:574` | `uitp_indexed_iterator_init_custom` | `code-source` |
| `evidence:uitp_indexer:iterator-open-words` | `Fontes/uitp_indexed_iter.c:614` | `xtp_read_open_words` | `code-source` |
| `evidence:uitp_indexer:iterator-single-filter` | `Fontes/uitp_indexed_iter.c:627` | `xtp_read_get_range_linear_indexes` | `code-source` |
| `evidence:uitp_indexer:iterator-next-impl` | `Fontes/uitp_indexed_iter.c:736` | `uitp_indexed_iterator_next` | `code-source` |
| `evidence:uitp_indexer:iterator-finish-impl` | `Fontes/uitp_indexed_iter.c:758` | `uitp_indexed_iterator_finish` | `code-source` |
| `evidence:uitp_indexer:iterator-get-index-impl` | `Fontes/uitp_indexed_iter.c:767` | `uitp_indexed_iterator_get_trace_index` | `code-source` |
| `evidence:uitp_indexer:iterator-new-impl` | `Fontes/uitp_indexed_iter.c:778` | `uitp_indexed_iterator_new` | `code-source` |
| `evidence:uitp_indexer:proc-measure-impl` | `Fontes/uitp_proc.c:98` | `uitp_proc_measure` | `code-source` |
| `evidence:uitp_indexer:proc-measure-file` | `Fontes/uitp_proc.c:77` | `measure_file` | `code-source` |
| `evidence:uitp_indexer:proc-partition-format` | `Fontes/uitp_proc.c:54` | `UITP_PROC_PARTITION_FMT` | `code-source` |
| `evidence:uitp_indexer:proc-format-impl` | `Fontes/uitp_proc.c:226` | `assemble_index_line` | `code-source` |
| `evidence:uitp_indexer:proc-append-impl` | `Fontes/uitp_proc.c:423` | `append_attempt` | `code-source` |
| `evidence:uitp_indexer:proc-journal-path` | `Fontes/uitp_proc.c:464` | `index_journal_path` | `code-source` |
| `evidence:uitp_indexer:proc-read-impl` | `Fontes/uitp_proc.c:787` | `read_journal_file` | `code-source` |
| `evidence:uitp_indexer:proc-verdict` | `Fontes/uitp_proc.c:827` | `verdict_from_entries` | `code-source` |
| `evidence:uitp_indexer:proc-check-impl` | `Fontes/uitp_proc.c:901` | `uitp_proc_check_index` | `code-source` |
| `evidence:uitp_indexer:proc-reanchor-impl` | `Fontes/uitp_proc.c:949` | `uitp_proc_reanchor` | `code-source` |
| `evidence:uitp_indexer:proc-json-tree` | `Fontes/uitp_proc_json.h:42` | `uitp_pjson_value` | `code-header` |
| `evidence:uitp_indexer:proc-json-parse` | `Fontes/uitp_proc_json.c:512` | `uitp_pjson_parse` | `code-source` |
| `evidence:uitp_indexer:proc-json-depth` | `Fontes/uitp_proc_json.c:495` | `pjson_parse_value` | `code-source` |
| `evidence:uitp_indexer:proc-json-free` | `Fontes/uitp_proc_json.c:98` | `uitp_pjson_free` | `code-source` |
| `evidence:uitp_indexer:fortran-indexer-module` | `Fontes/uitp_indexer_f.f90:1` | `uitp_indexer` | `binding` |
| `evidence:uitp_indexer:fortran-iterator-module` | `Fontes/uitp_indexed_iter_f.f90:1` | `uitp_indexed_iter` | `binding` |
| `evidence:uitp_indexer:test-feed-byte-identity` | `Testes/test_uitp_indexer_feed.cpp:466` | `feed_index_matches_indexer_api_byte_for_byte` | `code-source` |
| `evidence:uitp_indexer:test-feed-batch` | `Testes/test_uitp_indexer_feed.cpp:489` | `feed_batch_reads_match_per_trace_reads_byte_for_byte` | `code-source` |
| `evidence:uitp_indexer:test-iterator-order` | `Testes/test_uitp_indexed_iter.cpp:97` | `Lexicographic ordering correctness` | `code-source` |
| `evidence:uitp_indexer:test-iterator-position` | `Testes/test_uitp_indexed_iter.cpp:213` | `get_trace_index mapping and direct read consistency` | `code-source` |
| `evidence:uitp_indexer:test-proc-contention` | `Testes/test_uitp_proc.cpp:701` | `write_index_entry_serializes_concurrent_threads_on_one_journal` | `code-source` |
| `evidence:uitp_indexer:test-proc-check` | `Testes/test_uitp_proc.cpp:997` | `check_index_confers_when_the_anchor_matches_the_data` | `code-source` |
| `evidence:uitp_indexer:test-spill-equivalence` | `Testes/teste_spill_bytes.sh:243` | `null` | `code-source` |
| `evidence:uitp_indexer:test-e2e-scope` | `Testes/teste_integracao.sh:11` | `null` | `code-source` |
