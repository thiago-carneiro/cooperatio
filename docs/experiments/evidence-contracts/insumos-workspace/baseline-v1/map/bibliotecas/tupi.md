# Mapa arquitetural: tupi

Canon: [02-canon.json](../../../production-cell-mapeamento/02-canon.json)

Mapa JSON correspondente: [tupi.map.json](tupi.map.json).

## Identity and coverage

- [fato observado] `tupi` tem project root `0647f4acf044c922930405d6af5f5a3162eb5ec5`. O checkout selecionado estava na branch `tutorial_fixes`, HEAD `fc30525a444f9dd385e93e9f855d6ae06e85eeff`, com working tree dirty. As consultas git locais mostraram 7 tracked modifications, 14 documentos untracked e 4 arquivos untracked em um dataset de teste; esse estado anterior foi preservado.
- [fato observado] O baseline C/C++/Fortran é o HEAD declarado, porque esses arquivos nativos não estavam modificados. As evidências congeladas são lidas nesse HEAD; a working tree não é tratada silenciosamente como se fosse o commit.
- **Working-tree-only, separado do baseline:** `Fontes/python/tupi.i` implementa `get_minmax_header_words` e `Fontes/python/itp/itp.py` acrescenta `ItpReader.header_minmax`. Somente essas duas entradas das 260 APIs usam ids `python-working*`; as demais modificações locais não acrescentaram APIs ao mapa (`evidence:tupi:api-python-get_minmax_header_words`, `evidence:tupi:working-itpheader-minmax`).
- Cobertura de produção: 9 public headers C instalados, fontes C nativos, bindings Fortran/Python, regras CMake/tgmake e teste específico de parallel write. Não foram lidos outros checkouts, worktrees ou PRs e não houve acesso de rede.
- O mapa contém **4 camadas, 13 módulos, 260 public APIs, 10 objetos de state, 19 couplings e 328 referências de evidência**.
- Não foram executados build, testes, SWIG ou benchmarks. O `nm` de um binário local já existente foi apenas verificação suplementar de linkage e não substituiu headers/build como evidência primária.

## Layers and responsibilities

- [fato observado] `c-public-api`: oferece a superfície C/C++ instalada para lifecycle do dado, I/O sequencial/random, iteradores, metadata, words, traces e errors. Tipos concretos conectam essa camada diretamente à ITP (`evidence:tupi:build-file-set`, `evidence:tupi:types-data`, `evidence:tupi:io-open-impl`, `evidence:tupi:word-direct-forward`).
- [fato observado] `binding-api`: expõe a C API e adaptadores Fortran/Python. Além de conversões, os bindings têm regras próprias de ownership; pyitp acrescenta reader/writer e views de metadata (`evidence:tupi:build-fortran-target`, `evidence:tupi:build-python-setup`, `evidence:tupi:build-python-package`, `evidence:tupi:fortran-data-lifetime`).
- [fato observado] `positioning-internal`: mantém em cada `tupi_data` o mapa de contagens de records por partition/segment para random access e consultas de posição. Essa estrutura não retém payloads de segment e não constitui `segment cache` (`evidence:tupi:map-public-layout`, `evidence:tupi:map-calc`, `evidence:tupi:io-random-kind`).
- [fato observado] `support-internal`: reúne logging com efeito lateral em `errno` e especificações SWIG legadas fora das rotas principais de build (`evidence:tupi:logging-errno`, `evidence:tupi:legacy-old-binding`, `evidence:tupi:tgmake-python-generation`).
- Forwarders triviais, como contagens de words delegadas ao descriptor ITP, são distinguidos das composições tupi: lifecycle, posicionamento, iteradores, agregações minmax e operações online/pipe (`evidence:tupi:word-direct-forward`, `evidence:tupi:word-global-minmax`, `evidence:tupi:io-open-impl`).

## Public API

A contagem reproduzida do JSON é de **260 entradas**. O `FILE_SET` instala os headers C, enquanto as superfícies Fortran e Python são comprovadas pelos próprios bindings e regras de package (`evidence:tupi:build-file-set`, `evidence:tupi:build-fortran-target`, `evidence:tupi:build-python-setup`, `evidence:tupi:build-python-package`).

| Superfície | Entradas | Conteúdo |
| --- | ---: | --- |
| C | 198 | 122 functions, 18 types e 58 constants |
| C++ | 1 | header agregador com linkage `extern "C"` |
| Fortran | 34 | módulo SWIG agregado e 33 adaptadores específicos |
| Python | 27 | 6 types e 21 bindings, incluindo os dois locais `python-working*` |
| **Total** | **260** | **122 functions, 24 types, 58 constants e 56 bindings** |

- **C/C++:** `tupi/tupi.h` agrega types, errors, I/O, iterators, metadata, words e traces; `tupi_cleanup.h` também aparece no `FILE_SET`. A public ABI usa aliases ITP e structs concretas, não uma interface opaque (`evidence:tupi:public-aggregate`, `evidence:tupi:public-extern-cpp`, `evidence:tupi:itp-public-includes`, `evidence:tupi:types-data`, `evidence:tupi:build-file-set`).
- **Fortran:** os adaptadores convertem unions/values, arrays e traces, substituem lifecycle C por `tupi_new_data_f`/`tupi_delete_data_f`, criam typed accessors e oferecem cópia/bind de buffers (`evidence:tupi:api-fortran-tupi_new_data_f`, `evidence:tupi:api-fortran-tupi_delete_data_f`, `evidence:tupi:api-fortran-tupi_trace_bind_header`, `evidence:tupi:api-fortran-tupi_get_minmax_header_words_f`).
- **Python:** `%module tupi` inclui a C API e `itp/word.h`; pyitp publica `ItpReader`, `ItpWriter`, `Descriptor`, `Trace` e dictionaries/views de words. A iteração de reader reutiliza um único `tupi_trace` (`evidence:tupi:binding-python-swig`, `evidence:tupi:api-python-itp.itpreader`, `evidence:tupi:api-python-itp.itpwriter`, `evidence:tupi:api-python-itp.itp_core.trace`, `evidence:tupi:python-reader-traces`).
- **Divergência local explícita:** no HEAD, `tupi_get_minmax_header_words` era um stub Python; na working tree, `get_minmax_header_words` monta os arrays e chama a função C, e `header_minmax` passa a expor esse resultado. Essa diferença não foi retroaplicada ao baseline nem apagada do estado local (`evidence:tupi:api-python-get_minmax_header_words`, `evidence:tupi:working-itpheader-minmax`).
- **Intenção versus exportação:** `tupi_cleanup.h` diz privativo e três helpers de metadata dizem internal, mas os headers são instalados. O mapa segue a exportação C efetiva; os três helpers de metadata são explicitamente ignorados no binding Fortran (`evidence:tupi:cleanup-private-comment`, `evidence:tupi:metadata-internal-comment`, `evidence:tupi:metadata-fortran-ignore`, `evidence:tupi:build-file-set`).
- Linkage global sem declaração pública não foi promovido a API. Foram separados 16 helpers internos, incluindo os de `data-map`, `tupi_exec_metadata`, `tupi_validate_err_code` e os `*_read_direct_kind` sem header (`evidence:tupi:map-init`, `evidence:tupi:metadata-exec`, `evidence:tupi:error-msg-impl`, `evidence:tupi:io-random-kind`).

## Internal modules

- `types` (public) — Aliases de tipos ITP, structs públicas de dataset/trace/layout, estados e constantes de layout e metadata. (`evidence:tupi:types-data`, `evidence:tupi:error-global-table`).
- `io` (public) — Cria/abre/fecha/destrói estruturas tupi_data, coordena partitions e segments, realiza leitura/escrita sequencial, random, online e pipe, layout e sorting ids. (`evidence:tupi:io-new-data`, `evidence:tupi:io-open-impl`, `evidence:tupi:io-random-kind`, `evidence:tupi:io-read-pipe`).
- `iterator` (public) — Itera dataset/partition/segment/trace por flags compartilhadas no próprio tupi_data e troca os handles correntes nas transições. (`evidence:tupi:iterator-comments`, `evidence:tupi:iterator-next-part`, `evidence:tupi:iterator-next-segment`).
- `word` (public) — Encaminha consultas triviais ao descriptor ITP e compõe edição/leitura de words com agregações globais de min/max por partitions. (`evidence:tupi:word-direct-forward`, `evidence:tupi:word-global-minmax`).
- `trace` (public) — Aloca, copia e libera buffers de header/samples conforme os tamanhos do descriptor aberto; o chamador mantém o struct externo. (`evidence:tupi:trace-new`, `evidence:tupi:trace-delete`).
- `metadata` (public) — Localiza, aguarda, copia e cria links de Grid/Indice e metadata arbitrário por filesystem e comandos POSIX shell. (`evidence:tupi:metadata-exec`, `evidence:tupi:metadata-check`, `evidence:tupi:metadata-internal-comment`).
- `error` (public) — Define códigos e mensagens de erro, logging e finalização opcional do processo com cleanup. (`evidence:tupi:error-enum`, `evidence:tupi:error-global-table`, `evidence:tupi:error-halt`).
- `cleanup` (public) — Libera tupi_data após erro sem abortar diretamente; seu comentário de intenção privada diverge da instalação pública do header. (`evidence:tupi:cleanup-impl`, `evidence:tupi:cleanup-private-comment`, `evidence:tupi:build-file-set`).
- `data-map` (internal) — Aloca e atualiza um array por partition com contagens do primeiro/último segment e número de segments, com reuse offline e recálculo online. (`evidence:tupi:map-init`, `evidence:tupi:map-calc`, `evidence:tupi:map-clear`).
- `fortran-binding` (public) — Gera módulos Fortran e adapta unions C, arrays, genéricos, traces e ownership de tupi_data alocado pelo wrapper. (`evidence:tupi:build-fortran-target`, `evidence:tupi:fortran-data-lifetime`, `evidence:tupi:fortran-data-free`).
- `python-binding` (public) — Empacota o módulo SWIG tupi e o pacote itp, com leitura sequencial por generator, escrita simples, dictionaries de words e NumPy views sobre buffers do trace. (`evidence:tupi:build-python-setup`, `evidence:tupi:build-python-package`, `evidence:tupi:python-reader-traces`, `evidence:tupi:python-trace-buffer`).
- `legacy-swig` (internal) — Conserva tupi.i/tupi_swig.h e swigpy/pytupi.i fora da rota CMake principal e da geração Python tgmake atual. (`evidence:tupi:legacy-old-binding`, `evidence:tupi:tgmake-python-generation`).
- `logging` (internal) — Emite logs em stderr e zera errno no macro log_err; não estabelece sincronização entre chamadas. (`evidence:tupi:logging-errno`).

- `data-map` é o único estado cache-like encontrado: guarda primeiro/último record e contagem de segments por partition, com reuse offline e recálculo online. Não é `segment cache`. Nenhuma batch API de traces foi encontrada nas declarações ou implementações cobertas; loops de minmax não foram renomeados como batch (`evidence:tupi:map-public-layout`, `evidence:tupi:map-init`, `evidence:tupi:map-calc`, `evidence:tupi:map-clear`, `evidence:tupi:word-global-minmax`).

## Dependencies

A direção é sempre **consumer → provider**. Arestas abaixo requerem include, link ou uso de símbolo, não proximidade de diretórios.

| Consumer | Provider | Kind/scope | Evidência |
| --- | --- | --- | --- |
| `tupi` | `itp` | include/internal | Headers públicos ITP (`evidence:tupi:itp-public-includes`) |
| `tupi`, `tupi_fortran` | `itp::itp` | link/internal | `find_package` e `target_link_libraries` (`evidence:tupi:itp-find-package`, `evidence:tupi:itp-link-target`) |
| `tupi` | `itp` | symbol/internal | `itp_data_open`, escritas por segment e forwarders de descriptor (`evidence:tupi:io-open-impl`, `evidence:tupi:io-write-impl`, `evidence:tupi:word-direct-forward`) |
| `tupi`/Python binding | `itp` | include-symbol/binding internal | `%include` de `itp/word.h` e wrappers de descriptor (`evidence:tupi:binding-python-swig`, `evidence:tupi:api-python-tupi_iter_global_word`) |
| `pyitp` | `numpy` | build+symbol/external | Dependency declarada e views NumPy sobre buffers (`evidence:tupi:python-numpy-dependency`, `evidence:tupi:python-trace-buffer`) |
| `tupi` | C/POSIX e shell | include+symbol/external | `system`, `popen`, `sleep`, `cp`, `find`, `ls` e `grep` em metadata/Grid (`evidence:tupi:metadata-exec`, `evidence:tupi:metadata-check`, `evidence:tupi:io-grid-system`) |
| build `tupi` | SWIG | build/external | Targets Fortran e geração Python tgmake (`evidence:tupi:build-fortran-target`, `evidence:tupi:tgmake-python-generation`) |
| `tupi I/O`, iterators | `data-map` interno | include+symbol/internal | Inicialização/atualização/consulta do mapa no posicionamento (`evidence:tupi:map-init`, `evidence:tupi:map-calc`, `evidence:tupi:io-random-kind`, `evidence:tupi:iterator-next-segment`) |

- Não foram inferidas dependências de `BaseGeof`, MPI ou de outro checkout apenas por convenção de nome. CMake/tgmake são rotas distintas: C11 + targets CMake versus C99 + geração Python tgmake (`evidence:tupi:build-static-library`, `evidence:tupi:build-fortran-target`, `evidence:tupi:cmake-c11`, `evidence:tupi:tgmake-c99`, `evidence:tupi:tgmake-python-generation`).
- `tupi_swig.h` é identificado como old Python binding; a rota atual usa `Fontes/python/tupi.i`. As especificações legadas não foram somadas à public API sem build que as provesse (`evidence:tupi:legacy-old-binding`, `evidence:tupi:tgmake-python-generation`, `evidence:tupi:build-python-setup`).

## Ownership and lifetime

- **tupi_data** — owner: Caller owns the outer struct in C; tupi owns descriptor, ITP handles, paths and embedded map resources until close/delete transitions. The Fortran wrapper additionally owns the outer allocation. Create/open: tupi_new_data; tupi_new_data_f in Fortran. Destroy/close: tupi_delete_data; tupi_delete_data_f in Fortran. Lifetime: DATA_INIT após new; DATA_OPEN após open; DATA_CLOSED após close; DATA_ERROR em várias falhas. Reabrir pode ocorrer de INIT/CLOSED. partition/segment correntes são fechados ou substituídos nas transições e delete libera os recursos retidos. (`evidence:tupi:types-data`, `evidence:tupi:io-new-data`, `evidence:tupi:io-open-impl`, `evidence:tupi:io-close-impl`, `evidence:tupi:io-delete-impl`, `evidence:tupi:fortran-data-lifetime`, `evidence:tupi:fortran-data-free`).
- **tupi_trace, tupi_trace_header e tupi_trace_samples** — owner: Caller owns the outer structs and must release library-allocated value buffers with the delete operations; copy operations may allocate destination buffers. Create/open: tupi_new_trace, tupi_new_trace_header, tupi_new_trace_samples, tupi_copy_trace*. Destroy/close: tupi_delete_trace e tupi_delete_trace_header para os buffers, não para o struct externo. Lifetime: Buffers válidos após criação com tupi_data aberto até delete; os buffers permanecem independentes do cursor do dataset, salvo views emprestadas criadas pelos bindings. (`evidence:tupi:trace-new`, `evidence:tupi:trace-delete`, `evidence:tupi:trace-copy`).
- **tupi_data_map embutido em tupi_data** — owner: Owned by its containing tupi_data; storage is reallocated as partitions become known and released by clear/delete/open-error. Create/open: tupi_init_data_map sob demanda; tap enrichment por tupi_update_data_map e tupi_calculate_data_map. Destroy/close: tupi_clear_data_map. Lifetime: Lazy desde a primeira open/init até delete ou falha de open; offline reutiliza entradas preenchidas, online recalcula o último segment. Armazena contagens, não conteúdo de segments. (`evidence:tupi:map-public-layout`, `evidence:tupi:map-init`, `evidence:tupi:map-calc`, `evidence:tupi:map-clear`, `evidence:tupi:io-delete-impl`).
- **itp_descriptor_t retido por tupi_data** — owner: tupi_data owns a newly created or deep-copied descriptor; tupi_get_descriptor returns a borrowed const reference. Create/open: tupi_new_data; tupi_set_descriptor ou carga durante tupi_open. Destroy/close: itp_descriptor_free em tupi_set_descriptor, read open e tupi_delete_data. Lifetime: Entre new/load e delete; a referência de tupi_get_descriptor não deve sobreviver ao owner nem a substituições do descriptor. (`evidence:tupi:io-new-data`, `evidence:tupi:io-descriptor-get`, `evidence:tupi:io-descriptor-set`, `evidence:tupi:io-delete-impl`).
- **tupi_word e aliases tupi_global_word/tupi_header_word** — owner: Caller owns the struct value; strings returned by tupi_get_word_key/tupi_get_word_desc are fresh allocations owned by the caller. Create/open: tupi_new_word; tupi_copy_word; consultas preenchem o struct. Destroy/close: free para as strings retornadas por get_word_key/get_word_desc; nenhum destroy para o struct. Lifetime: Valor independente, copiável; as strings alocadas precisam ser liberadas pelo consumidor após uso. (`evidence:tupi:word-new`, `evidence:tupi:word-key-allocation`, `evidence:tupi:word-desc-allocation`).
- **word_ids retornado por tupi_get_sorting_ids** — owner: Caller receives a malloc-allocated C array; no matching tupi deallocator exists in the inspected public surface. Create/open: tupi_get_sorting_ids. Destroy/close: free pelo caller C; lifetime/deallocation do pointer Fortran permanece OPEN. Lifetime: O array independe de tupi_data após a cópia; o wrapper Fortran c_f_pointer usa a mesma alocação sem rotina específica de liberação no adaptador lido. (`evidence:tupi:io-sorting-ids`, `evidence:tupi:fortran-sorting-ids`).
- **TUPI_ERROR_MESSAGES e TUPI_METADATA_NAME** — owner: Process-wide static storage exported by tupi; pointees are string literals but pointer arrays are not declared const. Create/open: None. Destroy/close: None. Lifetime: Duração do processo; compartilhado por todas as instâncias tupi_data e consumidores que ligam a biblioteca. (`evidence:tupi:error-global-table`, `evidence:tupi:metadata-global-table`).
- **errno usado pelo logging** — owner: C runtime/thread-local state as supplied by the platform; tupi logging resets it to zero and does not wrap the mutation in a library lock. Create/open: None. Destroy/close: None. Lifetime: Estado do ambiente de execução alterado incidentalmente por log_err, fora do ownership de tupi_data. (`evidence:tupi:logging-errno`).
- **itp.ItpReader e itp.ItpWriter** — owner: Python object owns its SWIG tupi_data and delegates close/delete; reader traces uses one reusable tupi_trace buffer. Create/open: __init__. Destroy/close: close e __del__. Lifetime: Aberto no construtor até close; reader reutiliza um trace ao produzir wrappers Trace, portanto as views devem ser entendidas como emprestadas e não como cópias independentes. (`evidence:tupi:python-reader-traces`, `evidence:tupi:python-reader-close`, `evidence:tupi:python-trace-buffer`).
- **itp.itp_core.Trace e NumPy samples view** — owner: Trace borrows a SWIG tupi_trace; samples is a NumPy view created from its address, not an owning copy. Create/open: Trace(data, tupi_trace). Destroy/close: None. Lifetime: Válida apenas enquanto o buffer do tupi_trace subjacente permanecer válido e não for reutilizado; ItpReader reutiliza esse buffer durante a iteração. (`evidence:tupi:python-trace-buffer`, `evidence:tupi:python-reader-traces`).

- [questão aberta] `word_ids` é alocado para o caller C e reutilizado pelo pointer Fortran, mas nenhum deallocator Fortran específico aparece no adaptador lido. Não foi presumido free indireto (`evidence:tupi:io-sorting-ids`, `evidence:tupi:fortran-sorting-ids`).
- [questão aberta] `tupi_err_msg` declara `const char*`, porém a implementação lida imprime e não tem `return`; não se atribuiu uma string nem um lifetime válido a esse retorno (`evidence:tupi:error-msg-impl`).

## State and concurrency

- `tupi_data` concentra `DATA_INIT/OPEN/CLOSED/ERROR`, modes, posições 1-based, handles atuais, paths, sorting ids, layout, retry/online config e flags dos três níveis de iterator. Reabrir é aceito de INIT/CLOSED; muitas falhas marcam DATA_ERROR (`evidence:tupi:types-data`, `evidence:tupi:io-open-impl`, `evidence:tupi:io-close-impl`, `evidence:tupi:io-num-record-sentinel`).
- Iterators de dataset/partition/segment compartilham `it_part_start`, `it_seg_start` e `it_rec_start` no próprio objeto, sem contextos independentes. `next` fecha/reabre handles e reinicia flags inferiores (`evidence:tupi:types-data`, `evidence:tupi:iterator-comments`, `evidence:tupi:iterator-next-part`, `evidence:tupi:iterator-next-segment`).
- Random access exige `ACCESS_RANDOM`, atualiza o mapa e pode fechar/reabrir `tupi_data` ao mudar de partition. O cálculo record→segment pressupõe que todos os segments, exceto o último, têm o mesmo número de records (`evidence:tupi:io-random-open`, `evidence:tupi:io-random-kind`, `evidence:tupi:io-partition-kind`, `evidence:tupi:map-calc`).
- Online configura `max_attempts=-1` e delega espera à ITP; metadata faz polling próprio com `sleep`. Pipe é um stream sem handles normais de partition/segment e rejeita avanços desses níveis (`evidence:tupi:io-online-open`, `evidence:tupi:io-open-impl`, `evidence:tupi:metadata-check`, `evidence:tupi:io-read-pipe`, `evidence:tupi:iterator-next-part`).
- `TUPI_ERROR_MESSAGES` e `TUPI_METADATA_NAME` possuem storage compartilhado de processo e slots de ponteiro mutáveis. `log_err` escreve `stderr` e zera `errno`, fora do isolamento por objeto (`evidence:tupi:error-global-table`, `evidence:tupi:metadata-global-table-coupling`, `evidence:tupi:logging-errno`).
- O desenho de paralelismo visível é producer/partition com objetos/processos distintos; o teste usa `fork` e write sinaliza a última partition. O teste lido define `num_parts=1`, portanto não mede escalabilidade nem atomicidade multiwriter (`evidence:tupi:test-parallel-fork`, `evidence:tupi:test-parallel-count`, `evidence:tupi:io-write-impl`, `evidence:tupi:map-init`).
- [questão aberta] Thread-safety e reentrância não foram estabelecidos para um mesmo `tupi_data`, globals, bindings ou providers. Não houve execução concorrente nem sync primitive adicional atribuída à biblioteca.

## Coupling and invariants

- **itp-link-include** (build) — tupi depends on internal provider itp by public includes, find_package(itp REQUIRED) and public link of both tupi and tupi_fortran to itp::itp. (`evidence:tupi:itp-public-includes`, `evidence:tupi:itp-find-package`, `evidence:tupi:itp-link-target`).
- **itp-symbol-usage** (other) — A camada não apenas reexporta tipos: open/read/write chamam itp_data_*, itp_partition_* e itp_segment_* diretamente, enquanto word chama operações do descriptor ITP. (`evidence:tupi:io-open-impl`, `evidence:tupi:io-write-impl`, `evidence:tupi:word-direct-forward`).
- **public-itp-abi** (public-type) — A public ABI expõe aliases para tipos ITP e structs tupi_data concretas com itp_descriptor_t, itp_data_t, itp_partition_t e itp_segment_t; consumer fica acoplado aos headers e invariantes de 1-based positions. (`evidence:tupi:itp-public-includes`, `evidence:tupi:types-data`, `evidence:tupi:types-1based`).
- **trivial-word-forwarders** (other) — Casos triviais incluem aliases de tipos e forwarders diretos de contagens e acesso a words para ITP; agregações minmax e coordenação de estado/I/O são composições tupi, não simples renomeações. (`evidence:tupi:word-direct-forward`, `evidence:tupi:word-global-minmax`, `evidence:tupi:itp-public-includes`, `evidence:tupi:io-open-impl`).
- **random-map-invariant** (io) — Random access por dataset/partition exige ACCESS_RANDOM e mantém mapa por tupi_data; o cálculo record→segment assume que todos os segments, exceto o último, têm a mesma quantidade de records. (`evidence:tupi:io-random-open`, `evidence:tupi:io-random-kind`, `evidence:tupi:io-partition-kind`, `evidence:tupi:map-calc`).
- **map-reuse-not-cache** (shared-state) — A cache-like state presente é somente o mapa de contagens: offline entradas completas são reutilizadas, online último segment é recalculado; nenhum buffer de segment é retido nessa estrutura. (`evidence:tupi:map-public-layout`, `evidence:tupi:map-calc`, `evidence:tupi:map-clear`).
- **shared-iterator-context** (shared-state) — Iteradores de dataset, partition e segment compartilham it_part_start, it_seg_start e it_rec_start em tupi_data, sem contextos independentes; has/next também altera handles e posição corrente. (`evidence:tupi:types-data`, `evidence:tupi:iterator-comments`, `evidence:tupi:iterator-next-part`, `evidence:tupi:iterator-next-segment`).
- **partition-segment-transition** (io) — Troca sequencial de partition/segment fecha e reabre handles ITP; random access também pode fechar/reabrir tupi_data ao mudar de partition e substituir o current_segment ao mudar de segment. (`evidence:tupi:iterator-next-part`, `evidence:tupi:iterator-next-segment`, `evidence:tupi:io-partition-kind`, `evidence:tupi:io-random-kind`).
- **pipe-flat-stream** (io) — Pipe usa itp_data_read_pipe/write_pipe como stream sem current_partition/current_segment e rejeita has/next de partition/segment; EOT ajusta record_count ao cursor atual. (`evidence:tupi:io-read-pipe`, `evidence:tupi:io-open-impl`, `evidence:tupi:iterator-next-part`, `evidence:tupi:io-write-impl`).
- **online-polling** (io) — is_online=true configura max_attempts=-1 e passa configuração à ITP para espera por dados; metadata implementa polling próprio com sleep(wait_sec), mostrando duas esperas em camadas diferentes. (`evidence:tupi:io-online-open`, `evidence:tupi:io-open-impl`, `evidence:tupi:metadata-check`).
- **parallel-partitions** (threading) — O modelo de paralelismo evidenciado é producer por partition com objetos/processos distintos e write marcando last partition; o teste usa fork, não threads internas, e está configurado com num_parts=1, portanto thread-safety não é estabelecida. (`evidence:tupi:test-parallel-fork`, `evidence:tupi:test-parallel-count`, `evidence:tupi:io-write-impl`, `evidence:tupi:map-init`).
- **shared-globals** (shared-state) — TUPI_ERROR_MESSAGES e TUPI_METADATA_NAME têm storage global compartilhado e slots de ponteiro mutáveis, enquanto log_err escreve stderr e zera errno; esses efeitos ficam fora do isolamento por tupi_data. (`evidence:tupi:error-global-table`, `evidence:tupi:metadata-global-table-coupling`, `evidence:tupi:logging-errno`).
- **errors-coarse-stateful** (other) — A maioria das operações retorna TUPI_ERR_NUMBER, traduz resultados ITP em grupos de erro e frequentemente marca DATA_ERROR; há ainda sentinels 0/-1/bool e tupi_halt_on_err que faz cleanup seguido de exit. (`evidence:tupi:error-enum`, `evidence:tupi:error-msg-impl`, `evidence:tupi:io-random-kind`, `evidence:tupi:error-halt`, `evidence:tupi:io-num-record-sentinel`).
- **metadata-posix-shell** (io) — Metadata e Grid dependem de POSIX access/open/close e de system/popen com cp/find/ls/grep, adicionando comportamento de processo e filesystem fora da ITP. (`evidence:tupi:metadata-exec`, `evidence:tupi:metadata-check`, `evidence:tupi:io-grid-system`).
- **binding-ownership** (public-type) — Fortran new/delete aloca e libera também o struct tupi_data, diferente do caller-provided struct C; Python Trace expõe NumPy views sobre buffers reutilizados pelo reader, exigindo lifetime emprestado. (`evidence:tupi:fortran-data-lifetime`, `evidence:tupi:fortran-data-free`, `evidence:tupi:python-reader-traces`, `evidence:tupi:python-trace-buffer`).
- **build-dual-config** (build) — CMake produz tupi STATIC e tupi_fortran com c_std_11; tgmake usa C99 e outras opções e gera Python por SWIG separadamente, então superfície/exportação deve ser lida por rota de build e não por um único artefato presumido. (`evidence:tupi:build-static-library`, `evidence:tupi:build-fortran-target`, `evidence:tupi:cmake-c11`, `evidence:tupi:tgmake-c99`, `evidence:tupi:tgmake-python-generation`).
- **public-private-ambiguity** (public-type) — tupi_cleanup.h diz privativo e três declarações de metadata dizem internal, mas os headers estão no FILE_SET público; o mapa segue a exportação efetiva C e marca a intenção conflitante como questão aberta. (`evidence:tupi:cleanup-private-comment`, `evidence:tupi:metadata-internal-comment`, `evidence:tupi:metadata-fortran-ignore`, `evidence:tupi:build-file-set`).
- **legacy-binding-routes** (build) — tupi_swig.h é indicado como old Python binding no CMake, enquanto tgmake gera a partir de Fontes/python/tupi.i; não se deve somar legacy-swig à superfície principal sem build que o prove. (`evidence:tupi:legacy-old-binding`, `evidence:tupi:tgmake-python-generation`, `evidence:tupi:build-python-setup`).
- **python-numpy** (build) — pyitp declara dependência numpy>=1.19.5 e usa ctypes para criar arrays sem cópia; o provider é externo ao workspace mapeado. (`evidence:tupi:python-numpy-dependency`, `evidence:tupi:python-ctypes-import`, `evidence:tupi:python-trace-buffer`).

## Evidence and limitations

### Classificação e método

- **Fato observado**: alegações ancoradas nas referências listadas abaixo. **Questão aberta**: limite ou contradição que não foi completada por inferência. As consultas git e contagens do artefato são identificadas separadamente das citações de código.
- Evidências nativas do baseline são resolvidas no HEAD `fc30525a444f9dd385e93e9f855d6ae06e85eeff`; somente a divergência Python declarada é working-tree state. O root `0647f4acf044c922930405d6af5f5a3162eb5ec5` identifica a project identity e não substitui o HEAD revisional.
- Não houve build, teste, SWIG ou benchmark. O arquivo estático existente associado ao HEAD ajudou apenas a identificar 16 helpers link-visible sem declaração pública; ele não foi reconstruído.
- A pesquisa lexical por `segment.?cache`, `batch` e `lote` em `Fontes/**` e `Includes/**`, no HEAD e na working tree, retornou zero ocorrências. Isso sustenta somente a ausência no checkout medido, não uma afirmação sobre PRs, branches remotas ou outros checkouts.
- Permanecem abertos: intenção private/internal versus exportação, deallocation Fortran de `word_ids`, ausência de `return` em `tupi_err_msg` e thread-safety. A suposição de uniformidade de records por segment em random access é um invariante explícito, não uma regra generalizada a formatos fora do código lido (`evidence:tupi:cleanup-private-comment`, `evidence:tupi:metadata-internal-comment`, `evidence:tupi:io-sorting-ids`, `evidence:tupi:fortran-sorting-ids`, `evidence:tupi:error-msg-impl`, `evidence:tupi:io-partition-kind`).
- O mapa usa 122 C functions públicas declaradas e separa APIs da working tree por id; não transforma loops internos de minmax em batch nem o record map em `segment cache` (`evidence:tupi:word-global-minmax`, `evidence:tupi:map-public-layout`, `evidence:tupi:map-calc`).

### Limitações registradas no mapa

1. Checkout medido sem rede nem PR: branch tutorial_fixes, HEAD fc30525a444f9dd385e93e9f855d6ae06e85eeff e project root 0647f4acf044c922930405d6af5f5a3162eb5ec5. Working tree estava dirty com 7 arquivos tracked modificados (Fontes/python/README-dev.md, build.sh, install.sh, itp/itp.py, itp/itp_core.py, tupi.i e Fontes/tgmake_gera.sh), 14 documentos untracked em Docs/resumo_técnico e 4 arquivos untracked em um dataset de Testes/Dados/Out.
2. O baseline estrutural C/C++/Fortran é o HEAD identificado; os arquivos nativos usados não estavam modificados. Working-tree state separado: Fontes/python/tupi.i substitui o stub tupi_get_minmax_header_words do HEAD pela função get_minmax_header_words e itp.py acrescenta ItpReader.header_minmax; somente essas duas entradas Python do mapa são exclusivas da working tree e estão prefixadas python-working ou identificadas aqui. As demais modificações não introduziram APIs mapeadas.
3. Não houve evidência de segment cache no HEAD nem na working tree pesquisada. Em particular, nenhum conteúdo de PR foi presumido: tupi_data_map armazena apenas contagens para posicionamento e não dados de segment. A pesquisa lexical por segment.?cache, batch e lote em Fontes e Includes retornou zero ocorrências; esse check é uma limitação de cobertura lexical, não prova sobre branches ou PRs.
4. Nenhuma batch API para traces está declarada nas public APIs mapeadas nem implementada nos módulos de I/O lidos. Loops de agregação minmax e mapas de posição não foram reclassificados como batch.
5. OPEN — intenção versus exportação: tupi_cleanup.h declara-se privado e tupi_has_metadata/tupi_check_metadata/tupi_get_metadata_path são comentados internal, mas o build instala os headers e C exporta os símbolos. Foram incluídos na superfície pública efetiva; os três metadata helpers são omitidos pelo binding Fortran.
6. O arquivo estático existente associado ao HEAD contém símbolos globais sem declaração em public headers: tupi_{init,calculate,update,clear}_data_map, tupi_data_map_{start_of,end,first,last}, tupi_exec_metadata, tupi_validate_err_code, tupi_partition_read_direct_kind, tupi_read_direct_kind, tupi_segment_read_direct, tupi_segment_read_direct_header, tupi_segment_read_direct_samples e tupi_segment_read_direct_kind; foram tratados como internal/link-visible, não como public API declarada. Esse binário não foi reconstruído nesta tarefa.
7. OPEN — word_ids de tupi_get_sorting_ids é malloc-owned pelo caller C e o wrapper Fortran expõe o mesmo ponteiro via c_f_pointer; nenhuma operação pública específica de liberação foi encontrada no adaptador lido.
8. OPEN — tupi_err_msg declara const char* na public API, mas a implementação lida imprime e não tem return; não se atribui válida referência/lifetime de string a esse símbolo.
9. Paralelismo foi mapeado apenas quanto ao desenho producer/partition visível no código e no teste com fork. O teste lido define num_parts=1; nenhuma conclusão de escalabilidade, atomicidade multiwriter ou thread-safety foi medida.
10. Não foram executados build, testes, SWIG ou benchmarks e não se inspecionou PR/rede. A enumeração binária usou somente artefato local já existente e tags curtas do HEAD; build scripts, fontes e headers são as evidências primárias do mapa.
11. A cobertura arquitetural limita-se a fontes mantidos, headers, bindings, build e teste específico de parallel write; exemplos, documentação, datasets, binários gerados e caches de ferramentas não foram promovidos a evidência de comportamento adicional.

### Catálogo de evidências deste mapa

Project root: `0647f4acf044c922930405d6af5f5a3162eb5ec5`. Cada citação é relativa ao checkout `tupi`; `null` indica evidência estrutural, macro gerada ou de build sem símbolo textual único na linha.

| Evidence ID | Checkout | Citation | Symbol | Source kind |
| --- | --- | --- | --- | --- |
| `evidence:tupi:api-c-data_closed` | tupi | `Includes/tupi/tupi_types.h:83` | `DATA_CLOSED` | code-header |
| `evidence:tupi:api-c-data_error` | tupi | `Includes/tupi/tupi_types.h:79` | `DATA_ERROR` | code-header |
| `evidence:tupi:api-c-data_init` | tupi | `Includes/tupi/tupi_types.h:81` | `DATA_INIT` | code-header |
| `evidence:tupi:api-c-data_open` | tupi | `Includes/tupi/tupi_types.h:82` | `DATA_OPEN` | code-header |
| `evidence:tupi:api-c-data_unknown` | tupi | `Includes/tupi/tupi_types.h:80` | `DATA_UNKNOWN` | code-header |
| `evidence:tupi:api-c-new_trace` | tupi | `Includes/tupi/tupi_types.h:222` | `NEW_TRACE` | code-header |
| `evidence:tupi:api-c-new_trace_header` | tupi | `Includes/tupi/tupi_types.h:205` | `NEW_TRACE_HEADER` | code-header |
| `evidence:tupi:api-c-new_trace_samples` | tupi | `Includes/tupi/tupi_types.h:215` | `NEW_TRACE_SAMPLES` | code-header |
| `evidence:tupi:api-c-new_word` | tupi | `Includes/tupi/tupi_types.h:105` | `NEW_WORD` | code-header |
| `evidence:tupi:api-c-tupi_add_global_word` | tupi | `Includes/tupi/tupi_word.h:149` | `tupi_add_global_word` | code-header |
| `evidence:tupi:api-c-tupi_add_header_word_new` | tupi | `Includes/tupi/tupi_word.h:244` | `tupi_add_header_word_new` | code-header |
| `evidence:tupi:api-c-tupi_add_header_word_std` | tupi | `Includes/tupi/tupi_word.h:236` | `tupi_add_header_word_std` | code-header |
| `evidence:tupi:api-c-tupi_attr_val` | tupi | `Includes/tupi/tupi_types.h:88` | `tupi_attr_val` | code-header |
| `evidence:tupi:api-c-tupi_check_grid` | tupi | `Includes/tupi/tupi_metadata.h:28` | `tupi_check_grid` | code-header |
| `evidence:tupi:api-c-tupi_check_index` | tupi | `Includes/tupi/tupi_metadata.h:31` | `tupi_check_index` | code-header |
| `evidence:tupi:api-c-tupi_check_metadata` | tupi | `Includes/tupi/tupi_metadata.h:25` | `tupi_check_metadata` | code-header |
| `evidence:tupi:api-c-tupi_cleanup_data` | tupi | `Includes/tupi/tupi_cleanup.h:34` | `tupi_cleanup_data` | code-header |
| `evidence:tupi:api-c-tupi_close` | tupi | `Includes/tupi/tupi_io.h:188` | `tupi_close` | code-header |
| `evidence:tupi:api-c-tupi_close_last_partition` | tupi | `Includes/tupi/tupi_io.h:199` | `tupi_close_last_partition` | code-header |
| `evidence:tupi:api-c-tupi_compare_word` | tupi | `Includes/tupi/tupi_word.h:346` | `tupi_compare_word` | code-header |
| `evidence:tupi:api-c-tupi_copy_grid` | tupi | `Includes/tupi/tupi_metadata.h:77` | `tupi_copy_grid` | code-header |
| `evidence:tupi:api-c-tupi_copy_index` | tupi | `Includes/tupi/tupi_metadata.h:89` | `tupi_copy_index` | code-header |
| `evidence:tupi:api-c-tupi_copy_metadata` | tupi | `Includes/tupi/tupi_metadata.h:49` | `tupi_copy_metadata` | code-header |
| `evidence:tupi:api-c-tupi_copy_trace` | tupi | `Includes/tupi/tupi_trace.h:107` | `tupi_copy_trace` | code-header |
| `evidence:tupi:api-c-tupi_copy_trace_header` | tupi | `Includes/tupi/tupi_trace.h:91` | `tupi_copy_trace_header` | code-header |
| `evidence:tupi:api-c-tupi_copy_trace_samples` | tupi | `Includes/tupi/tupi_trace.h:75` | `tupi_copy_trace_samples` | code-header |
| `evidence:tupi:api-c-tupi_copy_word` | tupi | `Includes/tupi/tupi_word.h:121` | `tupi_copy_word` | code-header |
| `evidence:tupi:api-c-tupi_data` | tupi | `Includes/tupi/tupi_types.h:192` | `tupi_data` | code-header |
| `evidence:tupi:api-c-tupi_data_access_mode` | tupi | `Includes/tupi/tupi_types.h:73` | `tupi_data_access_mode` | code-header |
| `evidence:tupi:api-c-tupi_data_map` | tupi | `Includes/tupi/tupi_types.h:138` | `tupi_data_map` | code-header |
| `evidence:tupi:api-c-tupi_data_mode` | tupi | `Includes/tupi/tupi_types.h:71` | `tupi_data_mode` | code-header |
| `evidence:tupi:api-c-tupi_data_state` | tupi | `Includes/tupi/tupi_types.h:84` | `tupi_data_state` | code-header |
| `evidence:tupi:api-c-tupi_del_global_word` | tupi | `Includes/tupi/tupi_word.h:189` | `tupi_del_global_word` | code-header |
| `evidence:tupi:api-c-tupi_del_header_word` | tupi | `Includes/tupi/tupi_word.h:304` | `tupi_del_header_word` | code-header |
| `evidence:tupi:api-c-tupi_delete_data` | tupi | `Includes/tupi/tupi_io.h:61` | `tupi_delete_data` | code-header |
| `evidence:tupi:api-c-tupi_delete_trace` | tupi | `Includes/tupi/tupi_trace.h:50` | `tupi_delete_trace` | code-header |
| `evidence:tupi:api-c-tupi_delete_trace_header` | tupi | `Includes/tupi/tupi_trace.h:59` | `tupi_delete_trace_header` | code-header |
| `evidence:tupi:api-c-tupi_dump_layout` | tupi | `Includes/tupi/tupi_io.h:481` | `tupi_dump_layout` | code-header |
| `evidence:tupi:api-c-tupi_dump_word` | tupi | `Includes/tupi/tupi_word.h:45` | `tupi_dump_word` | code-header |
| `evidence:tupi:api-c-tupi_err_invalid_argument` | tupi | `Includes/tupi/tupi_error.h:38` | `TUPI_ERR_INVALID_ARGUMENT` | code-header |
| `evidence:tupi:api-c-tupi_err_invalid_data_access_mode` | tupi | `Includes/tupi/tupi_error.h:45` | `TUPI_ERR_INVALID_DATA_ACCESS_MODE` | code-header |
| `evidence:tupi:api-c-tupi_err_invalid_data_position` | tupi | `Includes/tupi/tupi_error.h:46` | `TUPI_ERR_INVALID_DATA_POSITION` | code-header |
| `evidence:tupi:api-c-tupi_err_invalid_data_properties_copy` | tupi | `Includes/tupi/tupi_error.h:44` | `TUPI_ERR_INVALID_DATA_PROPERTIES_COPY` | code-header |
| `evidence:tupi:api-c-tupi_err_invalid_data_properties_init` | tupi | `Includes/tupi/tupi_error.h:43` | `TUPI_ERR_INVALID_DATA_PROPERTIES_INIT` | code-header |
| `evidence:tupi:api-c-tupi_err_invalid_data_state` | tupi | `Includes/tupi/tupi_error.h:42` | `TUPI_ERR_INVALID_DATA_STATE` | code-header |
| `evidence:tupi:api-c-tupi_err_io_error_data_not_ready` | tupi | `Includes/tupi/tupi_error.h:52` | `TUPI_ERR_IO_ERROR_DATA_NOT_READY` | code-header |
| `evidence:tupi:api-c-tupi_err_io_error_invalid_numsmp` | tupi | `Includes/tupi/tupi_error.h:53` | `TUPI_ERR_IO_ERROR_INVALID_NUMSMP` | code-header |
| `evidence:tupi:api-c-tupi_err_io_error_on_close` | tupi | `Includes/tupi/tupi_error.h:49` | `TUPI_ERR_IO_ERROR_ON_CLOSE` | code-header |
| `evidence:tupi:api-c-tupi_err_io_error_on_open` | tupi | `Includes/tupi/tupi_error.h:48` | `TUPI_ERR_IO_ERROR_ON_OPEN` | code-header |
| `evidence:tupi:api-c-tupi_err_io_error_on_read` | tupi | `Includes/tupi/tupi_error.h:51` | `TUPI_ERR_IO_ERROR_ON_READ` | code-header |
| `evidence:tupi:api-c-tupi_err_io_error_on_write` | tupi | `Includes/tupi/tupi_error.h:50` | `TUPI_ERR_IO_ERROR_ON_WRITE` | code-header |
| `evidence:tupi:api-c-tupi_err_iterator` | tupi | `Includes/tupi/tupi_error.h:55` | `TUPI_ERR_ITERATOR` | code-header |
| `evidence:tupi:api-c-tupi_err_iterator_is_over` | tupi | `Includes/tupi/tupi_error.h:59` | `TUPI_ERR_ITERATOR_IS_OVER` | code-header |
| `evidence:tupi:api-c-tupi_err_iterator_partition` | tupi | `Includes/tupi/tupi_error.h:57` | `TUPI_ERR_ITERATOR_PARTITION` | code-header |
| `evidence:tupi:api-c-tupi_err_iterator_segment` | tupi | `Includes/tupi/tupi_error.h:56` | `TUPI_ERR_ITERATOR_SEGMENT` | code-header |
| `evidence:tupi:api-c-tupi_err_iterator_trace` | tupi | `Includes/tupi/tupi_error.h:58` | `TUPI_ERR_ITERATOR_TRACE` | code-header |
| `evidence:tupi:api-c-tupi_err_layout_read` | tupi | `Includes/tupi/tupi_error.h:74` | `TUPI_ERR_LAYOUT_READ` | code-header |
| `evidence:tupi:api-c-tupi_err_layout_write` | tupi | `Includes/tupi/tupi_error.h:73` | `TUPI_ERR_LAYOUT_WRITE` | code-header |
| `evidence:tupi:api-c-tupi_err_metadata_copy` | tupi | `Includes/tupi/tupi_error.h:69` | `TUPI_ERR_METADATA_COPY` | code-header |
| `evidence:tupi:api-c-tupi_err_metadata_link` | tupi | `Includes/tupi/tupi_error.h:71` | `TUPI_ERR_METADATA_LINK` | code-header |
| `evidence:tupi:api-c-tupi_err_msg` | tupi | `Includes/tupi/tupi_error.h:84` | `tupi_err_msg` | code-header |
| `evidence:tupi:api-c-tupi_err_number` | tupi | `Includes/tupi/tupi_error.h:76` | `TUPI_ERR_NUMBER` | code-header |
| `evidence:tupi:api-c-tupi_err_unable_to_malloc` | tupi | `Includes/tupi/tupi_error.h:40` | `TUPI_ERR_UNABLE_TO_MALLOC` | code-header |
| `evidence:tupi:api-c-tupi_err_unsupported_operation` | tupi | `Includes/tupi/tupi_error.h:39` | `TUPI_ERR_UNSUPPORTED_OPERATION` | code-header |
| `evidence:tupi:api-c-tupi_err_word` | tupi | `Includes/tupi/tupi_error.h:61` | `TUPI_ERR_WORD` | code-header |
| `evidence:tupi:api-c-tupi_err_word_invalid_type` | tupi | `Includes/tupi/tupi_error.h:65` | `TUPI_ERR_WORD_INVALID_TYPE` | code-header |
| `evidence:tupi:api-c-tupi_err_word_read` | tupi | `Includes/tupi/tupi_error.h:63` | `TUPI_ERR_WORD_READ` | code-header |
| `evidence:tupi:api-c-tupi_err_word_unavailable_key` | tupi | `Includes/tupi/tupi_error.h:64` | `TUPI_ERR_WORD_UNAVAILABLE_KEY` | code-header |
| `evidence:tupi:api-c-tupi_err_word_unavailable_word` | tupi | `Includes/tupi/tupi_error.h:66` | `TUPI_ERR_WORD_UNAVAILABLE_WORD` | code-header |
| `evidence:tupi:api-c-tupi_err_word_write` | tupi | `Includes/tupi/tupi_error.h:62` | `TUPI_ERR_WORD_WRITE` | code-header |
| `evidence:tupi:api-c-tupi_err_word_write_invalid_character` | tupi | `Includes/tupi/tupi_error.h:67` | `TUPI_ERR_WORD_WRITE_INVALID_CHARACTER` | code-header |
| `evidence:tupi:api-c-tupi_error_messages` | tupi | `Includes/tupi/tupi_error.h:20` | `TUPI_ERROR_MESSAGES` | code-header |
| `evidence:tupi:api-c-tupi_error_messages_count` | tupi | `Includes/tupi/tupi_error.h:23` | `TUPI_ERROR_MESSAGES_COUNT` | code-header |
| `evidence:tupi:api-c-tupi_get_descriptor` | tupi | `Includes/tupi/tupi_io.h:509` | `tupi_get_descriptor` | code-header |
| `evidence:tupi:api-c-tupi_get_global_word` | tupi | `Includes/tupi/tupi_word.h:175` | `tupi_get_global_word` | code-header |
| `evidence:tupi:api-c-tupi_get_global_word_count` | tupi | `Includes/tupi/tupi_word.h:25` | `tupi_get_global_word_count` | code-header |
| `evidence:tupi:api-c-tupi_get_global_word_index` | tupi | `Includes/tupi/tupi_word.h:199` | `tupi_get_global_word_index` | code-header |
| `evidence:tupi:api-c-tupi_get_global_word_info` | tupi | `Includes/tupi/tupi_word.h:167` | `tupi_get_global_word_info` | code-header |
| `evidence:tupi:api-c-tupi_get_header_word` | tupi | `Includes/tupi/tupi_word.h:259` | `tupi_get_header_word` | code-header |
| `evidence:tupi:api-c-tupi_get_header_word_count` | tupi | `Includes/tupi/tupi_word.h:31` | `tupi_get_header_word_count` | code-header |
| `evidence:tupi:api-c-tupi_get_header_word_index` | tupi | `Includes/tupi/tupi_word.h:212` | `tupi_get_header_word_index` | code-header |
| `evidence:tupi:api-c-tupi_get_header_word_info` | tupi | `Includes/tupi/tupi_word.h:270` | `tupi_get_header_word_info` | code-header |
| `evidence:tupi:api-c-tupi_get_header_word_value` | tupi | `Includes/tupi/tupi_word.h:279` | `tupi_get_header_word_value` | code-header |
| `evidence:tupi:api-c-tupi_get_metadata_path` | tupi | `Includes/tupi/tupi_metadata.h:34` | `tupi_get_metadata_path` | code-header |
| `evidence:tupi:api-c-tupi_get_minmax_header_words` | tupi | `Includes/tupi/tupi_word.h:320` | `tupi_get_minmax_header_words` | code-header |
| `evidence:tupi:api-c-tupi_get_minmax_samples` | tupi | `Includes/tupi/tupi_word.h:360` | `tupi_get_minmax_samples` | code-header |
| `evidence:tupi:api-c-tupi_get_minmax_sort_words` | tupi | `Includes/tupi/tupi_word.h:333` | `tupi_get_minmax_sort_words` | code-header |
| `evidence:tupi:api-c-tupi_get_minmax_time` | tupi | `Includes/tupi/tupi_word.h:378` | `tupi_get_minmax_time` | code-header |
| `evidence:tupi:api-c-tupi_get_num_partition` | tupi | `Includes/tupi/tupi_io.h:318` | `tupi_get_num_partition` | code-header |
| `evidence:tupi:api-c-tupi_get_num_record` | tupi | `Includes/tupi/tupi_io.h:300` | `tupi_get_num_record` | code-header |
| `evidence:tupi:api-c-tupi_get_num_reg_part` | tupi | `Includes/tupi/tupi_io.h:517` | `tupi_get_num_reg_part` | code-header |
| `evidence:tupi:api-c-tupi_get_num_reg_seg` | tupi | `Includes/tupi/tupi_io.h:519` | `tupi_get_num_reg_seg` | code-header |
| `evidence:tupi:api-c-tupi_get_num_segment` | tupi | `Includes/tupi/tupi_io.h:309` | `tupi_get_num_segment` | code-header |
| `evidence:tupi:api-c-tupi_get_num_traces` | tupi | `Includes/tupi/tupi_io.h:515` | `tupi_get_num_traces` | code-header |
| `evidence:tupi:api-c-tupi_get_segment_minmax_headers` | tupi | `Includes/tupi/tupi_io.h:395` | `tupi_get_segment_minmax_headers` | code-header |
| `evidence:tupi:api-c-tupi_get_segments_count` | tupi | `Includes/tupi/tupi_io.h:479` | `tupi_get_segments_count` | code-header |
| `evidence:tupi:api-c-tupi_get_sort_word_count` | tupi | `Includes/tupi/tupi_word.h:37` | `tupi_get_sort_word_count` | code-header |
| `evidence:tupi:api-c-tupi_get_sorting_ids` | tupi | `Includes/tupi/tupi_io.h:356` | `tupi_get_sorting_ids` | code-header |
| `evidence:tupi:api-c-tupi_get_sorting_words` | tupi | `Includes/tupi/tupi_io.h:371` | `tupi_get_sorting_words` | code-header |
| `evidence:tupi:api-c-tupi_get_total_partitions` | tupi | `Includes/tupi/tupi_io.h:443` | `tupi_get_total_partitions` | code-header |
| `evidence:tupi:api-c-tupi_get_word_desc` | tupi | `Includes/tupi/tupi_word.h:102` | `tupi_get_word_desc` | code-header |
| `evidence:tupi:api-c-tupi_get_word_index` | tupi | `Includes/tupi/tupi_word.h:92` | `tupi_get_word_index` | code-header |
| `evidence:tupi:api-c-tupi_get_word_key` | tupi | `Includes/tupi/tupi_word.h:97` | `tupi_get_word_key` | code-header |
| `evidence:tupi:api-c-tupi_get_word_layout` | tupi | `Includes/tupi/tupi_io.h:490` | `tupi_get_word_layout` | code-header |
| `evidence:tupi:api-c-tupi_get_word_multiplicity` | tupi | `Includes/tupi/tupi_word.h:112` | `tupi_get_word_multiplicity` | code-header |
| `evidence:tupi:api-c-tupi_get_word_type` | tupi | `Includes/tupi/tupi_word.h:107` | `tupi_get_word_type` | code-header |
| `evidence:tupi:api-c-tupi_global_word` | tupi | `Includes/tupi/tupi_types.h:95` | `tupi_global_word` | code-header |
| `evidence:tupi:api-c-tupi_halt_on_err` | tupi | `Includes/tupi/tupi_error.h:83` | `tupi_halt_on_err` | code-header |
| `evidence:tupi:api-c-tupi_has_metadata` | tupi | `Includes/tupi/tupi_metadata.h:22` | `tupi_has_metadata` | code-header |
| `evidence:tupi:api-c-tupi_has_next_partition` | tupi | `Includes/tupi/tupi_iterator.h:34` | `tupi_has_next_partition` | code-header |
| `evidence:tupi:api-c-tupi_has_next_segment` | tupi | `Includes/tupi/tupi_iterator.h:41` | `tupi_has_next_segment` | code-header |
| `evidence:tupi:api-c-tupi_has_next_trace` | tupi | `Includes/tupi/tupi_iterator.h:48` | `tupi_has_next_trace` | code-header |
| `evidence:tupi:api-c-tupi_header_word` | tupi | `Includes/tupi/tupi_types.h:100` | `tupi_header_word` | code-header |
| `evidence:tupi:api-c-tupi_hoe` | tupi | `Includes/tupi/tupi_error.h:92` | `tupi_hoe` | code-header |
| `evidence:tupi:api-c-tupi_is_complete` | tupi | `Includes/tupi/tupi_io.h:521` | `tupi_is_complete` | code-header |
| `evidence:tupi:api-c-tupi_is_global_word_std` | tupi | `Includes/tupi/tupi_word.h:139` | `tupi_is_global_word_std` | code-header |
| `evidence:tupi:api-c-tupi_is_header_word_std` | tupi | `Includes/tupi/tupi_word.h:228` | `tupi_is_header_word_std` | code-header |
| `evidence:tupi:api-c-tupi_is_last_trace` | tupi | `Includes/tupi/tupi_io.h:511` | `tupi_is_last_trace` | code-header |
| `evidence:tupi:api-c-tupi_is_online` | tupi | `Includes/tupi/tupi_io.h:461` | `tupi_is_online` | code-header |
| `evidence:tupi:api-c-tupi_is_pipe` | tupi | `Includes/tupi/tupi_io.h:423` | `tupi_is_pipe` | code-header |
| `evidence:tupi:api-c-tupi_itdata_has_next_partition` | tupi | `Includes/tupi/tupi_iterator.h:17` | `tupi_itdata_has_next_partition` | code-header |
| `evidence:tupi:api-c-tupi_itdata_has_next_segment` | tupi | `Includes/tupi/tupi_iterator.h:19` | `tupi_itdata_has_next_segment` | code-header |
| `evidence:tupi:api-c-tupi_itdata_has_next_trace` | tupi | `Includes/tupi/tupi_iterator.h:21` | `tupi_itdata_has_next_trace` | code-header |
| `evidence:tupi:api-c-tupi_itdata_next_partition` | tupi | `Includes/tupi/tupi_iterator.h:50` | `tupi_itdata_next_partition` | code-header |
| `evidence:tupi:api-c-tupi_itdata_next_segment` | tupi | `Includes/tupi/tupi_iterator.h:52` | `tupi_itdata_next_segment` | code-header |
| `evidence:tupi:api-c-tupi_itdata_next_trace` | tupi | `Includes/tupi/tupi_iterator.h:54` | `tupi_itdata_next_trace` | code-header |
| `evidence:tupi:api-c-tupi_itpart_has_next_segment` | tupi | `Includes/tupi/tupi_iterator.h:23` | `tupi_itpart_has_next_segment` | code-header |
| `evidence:tupi:api-c-tupi_itpart_has_next_trace` | tupi | `Includes/tupi/tupi_iterator.h:25` | `tupi_itpart_has_next_trace` | code-header |
| `evidence:tupi:api-c-tupi_itpart_next_segment` | tupi | `Includes/tupi/tupi_iterator.h:56` | `tupi_itpart_next_segment` | code-header |
| `evidence:tupi:api-c-tupi_itpart_next_trace` | tupi | `Includes/tupi/tupi_iterator.h:58` | `tupi_itpart_next_trace` | code-header |
| `evidence:tupi:api-c-tupi_itseg_has_next_trace` | tupi | `Includes/tupi/tupi_iterator.h:27` | `tupi_itseg_has_next_trace` | code-header |
| `evidence:tupi:api-c-tupi_itseg_next_trace` | tupi | `Includes/tupi/tupi_iterator.h:60` | `tupi_itseg_next_trace` | code-header |
| `evidence:tupi:api-c-tupi_layout` | tupi | `Includes/tupi/tupi_types.h:126` | `tupi_layout` | code-header |
| `evidence:tupi:api-c-tupi_link_index` | tupi | `Includes/tupi/tupi_metadata.h:101` | `tupi_link_index` | code-header |
| `evidence:tupi:api-c-tupi_link_metadata` | tupi | `Includes/tupi/tupi_metadata.h:64` | `tupi_link_metadata` | code-header |
| `evidence:tupi:api-c-tupi_max_path_length` | tupi | `Includes/tupi/tupi_types.h:38` | `TUPI_MAX_PATH_LENGTH` | code-header |
| `evidence:tupi:api-c-tupi_max_sorting_keys` | tupi | `Includes/tupi/tupi_types.h:53` | `TUPI_MAX_SORTING_KEYS` | code-header |
| `evidence:tupi:api-c-tupi_max_word_desc_size` | tupi | `Includes/tupi/tupi_types.h:48` | `TUPI_MAX_WORD_DESC_SIZE` | code-header |
| `evidence:tupi:api-c-tupi_max_word_key_size` | tupi | `Includes/tupi/tupi_types.h:43` | `TUPI_MAX_WORD_KEY_SIZE` | code-header |
| `evidence:tupi:api-c-tupi_metadata_descriptor` | tupi | `Includes/tupi/tupi_types.h:230` | `TUPI_METADATA_DESCRIPTOR` | code-header |
| `evidence:tupi:api-c-tupi_metadata_descriptor_name` | tupi | `Includes/tupi/tupi_types.h:224` | `TUPI_METADATA_DESCRIPTOR_NAME` | code-header |
| `evidence:tupi:api-c-tupi_metadata_grid` | tupi | `Includes/tupi/tupi_types.h:231` | `TUPI_METADATA_GRID` | code-header |
| `evidence:tupi:api-c-tupi_metadata_grid_name` | tupi | `Includes/tupi/tupi_types.h:225` | `TUPI_METADATA_GRID_NAME` | code-header |
| `evidence:tupi:api-c-tupi_metadata_history` | tupi | `Includes/tupi/tupi_types.h:232` | `TUPI_METADATA_HISTORY` | code-header |
| `evidence:tupi:api-c-tupi_metadata_history_name` | tupi | `Includes/tupi/tupi_types.h:226` | `TUPI_METADATA_HISTORY_NAME` | code-header |
| `evidence:tupi:api-c-tupi_metadata_index` | tupi | `Includes/tupi/tupi_types.h:233` | `TUPI_METADATA_INDEX` | code-header |
| `evidence:tupi:api-c-tupi_metadata_index_name` | tupi | `Includes/tupi/tupi_types.h:227` | `TUPI_METADATA_INDEX_NAME` | code-header |
| `evidence:tupi:api-c-tupi_metadata_name` | tupi | `Includes/tupi/tupi_types.h:236` | `TUPI_METADATA_NAME` | code-header |
| `evidence:tupi:api-c-tupi_metadata_size` | tupi | `Includes/tupi/tupi_types.h:33` | `TUPI_METADATA_SIZE` | code-header |
| `evidence:tupi:api-c-tupi_metadata_type` | tupi | `Includes/tupi/tupi_types.h:234` | `tupi_metadata_type` | code-header |
| `evidence:tupi:api-c-tupi_new_data` | tupi | `Includes/tupi/tupi_io.h:32` | `tupi_new_data` | code-header |
| `evidence:tupi:api-c-tupi_new_trace` | tupi | `Includes/tupi/tupi_trace.h:25` | `tupi_new_trace` | code-header |
| `evidence:tupi:api-c-tupi_new_trace_header` | tupi | `Includes/tupi/tupi_trace.h:41` | `tupi_new_trace_header` | code-header |
| `evidence:tupi:api-c-tupi_new_trace_samples` | tupi | `Includes/tupi/tupi_trace.h:33` | `tupi_new_trace_samples` | code-header |
| `evidence:tupi:api-c-tupi_new_word` | tupi | `Includes/tupi/tupi_word.h:57` | `tupi_new_word` | code-header |
| `evidence:tupi:api-c-tupi_next_header` | tupi | `Includes/tupi/tupi_iterator.h:74` | `tupi_next_header` | code-header |
| `evidence:tupi:api-c-tupi_next_partition` | tupi | `Includes/tupi/tupi_iterator.h:88` | `tupi_next_partition` | code-header |
| `evidence:tupi:api-c-tupi_next_segment` | tupi | `Includes/tupi/tupi_iterator.h:81` | `tupi_next_segment` | code-header |
| `evidence:tupi:api-c-tupi_next_trace` | tupi | `Includes/tupi/tupi_iterator.h:67` | `tupi_next_trace` | code-header |
| `evidence:tupi:api-c-tupi_open_read` | tupi | `Includes/tupi/tupi_io.h:108` | `tupi_open_read` | code-header |
| `evidence:tupi:api-c-tupi_open_read_pipe` | tupi | `Includes/tupi/tupi_io.h:121` | `tupi_open_read_pipe` | code-header |
| `evidence:tupi:api-c-tupi_open_read_random` | tupi | `Includes/tupi/tupi_io.h:138` | `tupi_open_read_random` | code-header |
| `evidence:tupi:api-c-tupi_open_write` | tupi | `Includes/tupi/tupi_io.h:156` | `tupi_open_write` | code-header |
| `evidence:tupi:api-c-tupi_open_write_pipe` | tupi | `Includes/tupi/tupi_io.h:174` | `tupi_open_write_pipe` | code-header |
| `evidence:tupi:api-c-tupi_partition_read_direct` | tupi | `Includes/tupi/tupi_io.h:223` | `tupi_partition_read_direct` | code-header |
| `evidence:tupi:api-c-tupi_partition_read_direct_header` | tupi | `Includes/tupi/tupi_io.h:231` | `tupi_partition_read_direct_header` | code-header |
| `evidence:tupi:api-c-tupi_partition_read_direct_samples` | tupi | `Includes/tupi/tupi_io.h:239` | `tupi_partition_read_direct_samples` | code-header |
| `evidence:tupi:api-c-tupi_read` | tupi | `Includes/tupi/tupi_io.h:207` | `tupi_read` | code-header |
| `evidence:tupi:api-c-tupi_read_current` | tupi | `Includes/tupi/tupi_io.h:215` | `tupi_read_current` | code-header |
| `evidence:tupi:api-c-tupi_read_current_header` | tupi | `Includes/tupi/tupi_io.h:284` | `tupi_read_current_header` | code-header |
| `evidence:tupi:api-c-tupi_read_direct` | tupi | `Includes/tupi/tupi_io.h:251` | `tupi_read_direct` | code-header |
| `evidence:tupi:api-c-tupi_read_direct_header` | tupi | `Includes/tupi/tupi_io.h:263` | `tupi_read_direct_header` | code-header |
| `evidence:tupi:api-c-tupi_read_direct_samples` | tupi | `Includes/tupi/tupi_io.h:275` | `tupi_read_direct_samples` | code-header |
| `evidence:tupi:api-c-tupi_read_layout` | tupi | `Includes/tupi/tupi_io.h:81` | `tupi_read_layout` | code-header |
| `evidence:tupi:api-c-tupi_set_data_max_attempts` | tupi | `Includes/tupi/tupi_io.h:48` | `tupi_set_data_max_attempts` | code-header |
| `evidence:tupi:api-c-tupi_set_descriptor` | tupi | `Includes/tupi/tupi_io.h:501` | `tupi_set_descriptor` | code-header |
| `evidence:tupi:api-c-tupi_set_global_word` | tupi | `Includes/tupi/tupi_word.h:157` | `tupi_set_global_word` | code-header |
| `evidence:tupi:api-c-tupi_set_header_word_value` | tupi | `Includes/tupi/tupi_word.h:289` | `tupi_set_header_word_value` | code-header |
| `evidence:tupi:api-c-tupi_set_pipe` | tupi | `Includes/tupi/tupi_io.h:417` | `tupi_set_pipe` | code-header |
| `evidence:tupi:api-c-tupi_set_sorting_ids` | tupi | `Includes/tupi/tupi_io.h:340` | `tupi_set_sorting_ids` | code-header |
| `evidence:tupi:api-c-tupi_set_word_desc` | tupi | `Includes/tupi/tupi_word.h:75` | `tupi_set_word_desc` | code-header |
| `evidence:tupi:api-c-tupi_set_word_index` | tupi | `Includes/tupi/tupi_word.h:63` | `tupi_set_word_index` | code-header |
| `evidence:tupi:api-c-tupi_set_word_key` | tupi | `Includes/tupi/tupi_word.h:69` | `tupi_set_word_key` | code-header |
| `evidence:tupi:api-c-tupi_set_word_multiplicity` | tupi | `Includes/tupi/tupi_word.h:87` | `tupi_set_word_multiplicity` | code-header |
| `evidence:tupi:api-c-tupi_set_word_type` | tupi | `Includes/tupi/tupi_word.h:81` | `tupi_set_word_type` | code-header |
| `evidence:tupi:api-c-tupi_sorting_keys` | tupi | `Includes/tupi/tupi_types.h:113` | `tupi_sorting_keys` | code-header |
| `evidence:tupi:api-c-tupi_success` | tupi | `Includes/tupi/tupi_error.h:37` | `TUPI_SUCCESS` | code-header |
| `evidence:tupi:api-c-tupi_test_data_max_attempts` | tupi | `Includes/tupi/tupi_types.h:60` | `TUPI_TEST_DATA_MAX_ATTEMPTS` | code-header |
| `evidence:tupi:api-c-tupi_test_data_ready_sleep_time` | tupi | `Includes/tupi/tupi_types.h:66` | `TUPI_TEST_DATA_READY_SLEEP_TIME` | code-header |
| `evidence:tupi:api-c-tupi_trace` | tupi | `Includes/tupi/tupi_types.h:220` | `tupi_trace` | code-header |
| `evidence:tupi:api-c-tupi_trace_header` | tupi | `Includes/tupi/tupi_types.h:200` | `tupi_trace_header` | code-header |
| `evidence:tupi:api-c-tupi_trace_samples` | tupi | `Includes/tupi/tupi_types.h:210` | `tupi_trace_samples` | code-header |
| `evidence:tupi:api-c-tupi_update_num_reg_map` | tupi | `Includes/tupi/tupi_io.h:452` | `tupi_update_num_reg_map` | code-header |
| `evidence:tupi:api-c-tupi_word` | tupi | `Includes/tupi/tupi_types.h:90` | `tupi_word` | code-header |
| `evidence:tupi:api-c-tupi_word_layout` | tupi | `Includes/tupi/tupi_types.h:120` | `tupi_word_layout` | code-header |
| `evidence:tupi:api-c-tupi_word_type` | tupi | `Includes/tupi/tupi_types.h:86` | `tupi_word_type` | code-header |
| `evidence:tupi:api-c-tupi_write` | tupi | `Includes/tupi/tupi_io.h:291` | `tupi_write` | code-header |
| `evidence:tupi:api-c-tupi_write_layout` | tupi | `Includes/tupi/tupi_io.h:71` | `tupi_write_layout` | code-header |
| `evidence:tupi:api-fortran-tupi_add_global_word_double` | tupi | `Fontes/tupi_word.i:54` | `null` | binding |
| `evidence:tupi:api-fortran-tupi_add_global_word_float` | tupi | `Fontes/tupi_word.i:54` | `null` | binding |
| `evidence:tupi:api-fortran-tupi_add_global_word_int` | tupi | `Fontes/tupi_word.i:54` | `null` | binding |
| `evidence:tupi:api-fortran-tupi_add_global_word_long` | tupi | `Fontes/tupi_word.i:54` | `null` | binding |
| `evidence:tupi:api-fortran-tupi_delete_data_f` | tupi | `Fontes/tupi_io.i:64` | `tupi_delete_data_f` | binding |
| `evidence:tupi:api-fortran-tupi_get_global_word_double` | tupi | `Fontes/tupi_word.i:63` | `null` | binding |
| `evidence:tupi:api-fortran-tupi_get_global_word_float` | tupi | `Fontes/tupi_word.i:63` | `null` | binding |
| `evidence:tupi:api-fortran-tupi_get_global_word_int` | tupi | `Fontes/tupi_word.i:63` | `null` | binding |
| `evidence:tupi:api-fortran-tupi_get_global_word_long` | tupi | `Fontes/tupi_word.i:63` | `null` | binding |
| `evidence:tupi:api-fortran-tupi_get_header_word_value_double` | tupi | `Fontes/tupi_word.i:82` | `null` | binding |
| `evidence:tupi:api-fortran-tupi_get_header_word_value_float` | tupi | `Fontes/tupi_word.i:82` | `null` | binding |
| `evidence:tupi:api-fortran-tupi_get_header_word_value_int` | tupi | `Fontes/tupi_word.i:82` | `null` | binding |
| `evidence:tupi:api-fortran-tupi_get_header_word_value_long` | tupi | `Fontes/tupi_word.i:82` | `null` | binding |
| `evidence:tupi:api-fortran-tupi_get_minmax_header_words_f` | tupi | `Fontes/tupi_word.i:108` | `tupi_get_minmax_header_words_f` | binding |
| `evidence:tupi:api-fortran-tupi_get_minmax_sort_words_f` | tupi | `Fontes/tupi_word.i:121` | `tupi_get_minmax_sort_words_f` | binding |
| `evidence:tupi:api-fortran-tupi_get_sorting_ids` | tupi | `Fontes/tupi_io.i:97` | `tupi_get_sorting_ids` | binding |
| `evidence:tupi:api-fortran-tupi_get_sorting_words_f` | tupi | `Fontes/tupi_io.i:72` | `tupi_get_sorting_words_f` | binding |
| `evidence:tupi:api-fortran-tupi_is_last_trace_f` | tupi | `Fontes/tupi_io.i:84` | `tupi_is_last_trace_f` | binding |
| `evidence:tupi:api-fortran-tupi_new_data_f` | tupi | `Fontes/tupi_io.i:57` | `tupi_new_data_f` | binding |
| `evidence:tupi:api-fortran-tupi_set_global_word_double` | tupi | `Fontes/tupi_word.i:58` | `null` | binding |
| `evidence:tupi:api-fortran-tupi_set_global_word_float` | tupi | `Fontes/tupi_word.i:58` | `null` | binding |
| `evidence:tupi:api-fortran-tupi_set_global_word_int` | tupi | `Fontes/tupi_word.i:58` | `null` | binding |
| `evidence:tupi:api-fortran-tupi_set_global_word_long` | tupi | `Fontes/tupi_word.i:58` | `null` | binding |
| `evidence:tupi:api-fortran-tupi_set_header_word_value_double` | tupi | `Fontes/tupi_word.i:75` | `null` | binding |
| `evidence:tupi:api-fortran-tupi_set_header_word_value_float` | tupi | `Fontes/tupi_word.i:75` | `null` | binding |
| `evidence:tupi:api-fortran-tupi_set_header_word_value_int` | tupi | `Fontes/tupi_word.i:75` | `null` | binding |
| `evidence:tupi:api-fortran-tupi_set_header_word_value_long` | tupi | `Fontes/tupi_word.i:75` | `null` | binding |
| `evidence:tupi:api-fortran-tupi_trace_bind_header` | tupi | `Fontes/tupi_traco.i:78` | `tupi_trace_bind_header` | binding |
| `evidence:tupi:api-fortran-tupi_trace_bind_samples` | tupi | `Fontes/tupi_traco.i:87` | `tupi_trace_bind_samples` | binding |
| `evidence:tupi:api-fortran-tupi_trace_get_header` | tupi | `Fontes/tupi_traco.i:37` | `tupi_trace_get_header` | binding |
| `evidence:tupi:api-fortran-tupi_trace_get_samples` | tupi | `Fontes/tupi_traco.i:57` | `tupi_trace_get_samples` | binding |
| `evidence:tupi:api-fortran-tupi_trace_set_header` | tupi | `Fontes/tupi_traco.i:47` | `tupi_trace_set_header` | binding |
| `evidence:tupi:api-fortran-tupi_trace_set_samples` | tupi | `Fontes/tupi_traco.i:67` | `tupi_trace_set_samples` | binding |
| `evidence:tupi:api-python-as_python_type` | tupi | `Fontes/python/tupi.i:103` | `as_python_type` | binding |
| `evidence:tupi:api-python-asdict` | tupi | `Fontes/python/tupi.i:83` | `asdict` | binding |
| `evidence:tupi:api-python-from_dict` | tupi | `Fontes/python/tupi.i:89` | `from_dict` | binding |
| `evidence:tupi:api-python-get_minmax_header_words` | tupi | `Fontes/python/tupi.i:117` | `get_minmax_header_words` | binding |
| `evidence:tupi:api-python-itp.itp_core.descriptor` | tupi | `Fontes/python/itp/itp_core.py:143` | `Descriptor` | binding |
| `evidence:tupi:api-python-itp.itp_core.itpwordsinfodict` | tupi | `Fontes/python/itp/itp_core.py:18` | `ItpWordsInfoDict` | binding |
| `evidence:tupi:api-python-itp.itp_core.itpwordsvalueddict` | tupi | `Fontes/python/itp/itp_core.py:65` | `ItpWordsValuedDict` | binding |
| `evidence:tupi:api-python-itp.itp_core.trace` | tupi | `Fontes/python/itp/itp_core.py:263` | `Trace` | binding |
| `evidence:tupi:api-python-itp.itpreader` | tupi | `Fontes/python/itp/__init__.py:3` | `ItpReader` | binding |
| `evidence:tupi:api-python-itp.itpwriter` | tupi | `Fontes/python/itp/__init__.py:4` | `ItpWriter` | binding |
| `evidence:tupi:api-python-itp_value_t_pyvalue_get` | tupi | `Fontes/python/tupi.i:111` | `itp_value_t_pyvalue_get` | binding |
| `evidence:tupi:api-python-tupi_add_header_word` | tupi | `Fontes/python/tupi.i:52` | `tupi_add_header_word` | binding |
| `evidence:tupi:api-python-tupi_add_sort_word` | tupi | `Fontes/python/tupi.i:55` | `tupi_add_sort_word` | binding |
| `evidence:tupi:api-python-tupi_descriptor_del_global_word` | tupi | `Fontes/python/tupi.i:67` | `null` | binding |
| `evidence:tupi:api-python-tupi_descriptor_del_header_word` | tupi | `Fontes/python/tupi.i:68` | `null` | binding |
| `evidence:tupi:api-python-tupi_descriptor_del_sort_word` | tupi | `Fontes/python/tupi.i:69` | `null` | binding |
| `evidence:tupi:api-python-tupi_dump_word_stderr` | tupi | `Fontes/python/tupi.i:72` | `tupi_dump_word_stderr` | binding |
| `evidence:tupi:api-python-tupi_get_sort_word` | tupi | `Fontes/python/tupi.i:32` | `tupi_get_sort_word` | binding |
| `evidence:tupi:api-python-tupi_get_sort_word_info` | tupi | `Fontes/python/tupi.i:29` | `tupi_get_sort_word_info` | binding |
| `evidence:tupi:api-python-tupi_iter_global_word` | tupi | `Fontes/python/tupi.i:47` | `null` | binding |
| `evidence:tupi:api-python-tupi_iter_header_word` | tupi | `Fontes/python/tupi.i:48` | `null` | binding |
| `evidence:tupi:api-python-tupi_iter_sort_word` | tupi | `Fontes/python/tupi.i:49` | `null` | binding |
| `evidence:tupi:api-python-tupi_set_sort_word_value` | tupi | `Fontes/python/tupi.i:35` | `tupi_set_sort_word_value` | binding |
| `evidence:tupi:api-python-value_from` | tupi | `Fontes/python/tupi.i:108` | `value_from` | binding |
| `evidence:tupi:api-python-value_to` | tupi | `Fontes/python/tupi.i:106` | `value_to` | binding |
| `evidence:tupi:binding-fortran-modules` | tupi | `Fontes/CMakeLists.txt:86` | `swig_headers` | build |
| `evidence:tupi:binding-python-swig` | tupi | `Fontes/python/tupi.i:17` | `%include` | binding |
| `evidence:tupi:build-file-set` | tupi | `Fontes/CMakeLists.txt:40` | `PUBLIC` | build |
| `evidence:tupi:build-fortran-target` | tupi | `Fontes/CMakeLists.txt:96` | `tupi_fortran` | build |
| `evidence:tupi:build-python-package` | tupi | `Fontes/python/pyproject.toml:19` | `packages` | build |
| `evidence:tupi:build-python-setup` | tupi | `Fontes/python/setup.py:7` | `setup` | build |
| `evidence:tupi:build-static-library` | tupi | `Fontes/CMakeLists.txt:23` | `add_library` | build |
| `evidence:tupi:cleanup-impl` | tupi | `Fontes/tupi_cleanup.c:11` | `tupi_cleanup_data` | code-source |
| `evidence:tupi:cleanup-private-comment` | tupi | `Includes/tupi/tupi_cleanup.h:2` | `privativo` | code-header |
| `evidence:tupi:cmake-c11` | tupi | `Fontes/CMakeLists.txt:27` | `c_std_11` | build |
| `evidence:tupi:error-enum` | tupi | `Includes/tupi/tupi_error.h:36` | `TUPI_ERR_NUMBER` | code-header |
| `evidence:tupi:error-global-table` | tupi | `Fontes/tupi_error.c:15` | `TUPI_ERROR_MESSAGES` | code-source |
| `evidence:tupi:error-halt` | tupi | `Fontes/tupi_error.c:73` | `tupi_halt_on_err` | code-source |
| `evidence:tupi:error-msg-impl` | tupi | `Fontes/tupi_error.c:57` | `tupi_err_msg` | code-source |
| `evidence:tupi:fortran-data-free` | tupi | `Fontes/tupi_io.i:64` | `tupi_delete_data_f` | binding |
| `evidence:tupi:fortran-data-lifetime` | tupi | `Fontes/tupi_io.i:57` | `tupi_new_data_f` | binding |
| `evidence:tupi:fortran-sorting-ids` | tupi | `Fontes/tupi_io.i:97` | `tupi_get_sorting_ids` | binding |
| `evidence:tupi:io-close-impl` | tupi | `Fontes/tupi_io.c:190` | `tupi_close` | code-source |
| `evidence:tupi:io-delete-impl` | tupi | `Fontes/tupi_io.c:802` | `tupi_delete_data` | code-source |
| `evidence:tupi:io-descriptor-get` | tupi | `Fontes/tupi_io.c:240` | `tupi_get_descriptor` | code-source |
| `evidence:tupi:io-descriptor-set` | tupi | `Fontes/tupi_io.c:244` | `tupi_set_descriptor` | code-source |
| `evidence:tupi:io-grid-system` | tupi | `Fontes/tupi_io.c:313` | `grid_path` | code-source |
| `evidence:tupi:io-new-data` | tupi | `Fontes/tupi_io.c:125` | `tupi_new_data` | code-source |
| `evidence:tupi:io-num-record-sentinel` | tupi | `Fontes/tupi_io.c:860` | `tupi_get_num_record` | code-source |
| `evidence:tupi:io-online-open` | tupi | `Fontes/tupi_io.c:437` | `tupi_open_read` | code-source |
| `evidence:tupi:io-open-impl` | tupi | `Fontes/tupi_io.c:272` | `tupi_open` | code-source |
| `evidence:tupi:io-partition-kind` | tupi | `Fontes/tupi_io.c:587` | `tupi_partition_read_direct_kind` | code-source |
| `evidence:tupi:io-random-kind` | tupi | `Fontes/tupi_io.c:683` | `tupi_read_direct_kind` | code-source |
| `evidence:tupi:io-random-open` | tupi | `Fontes/tupi_io.c:443` | `tupi_open_read_random` | code-source |
| `evidence:tupi:io-read-pipe` | tupi | `Fontes/tupi_io.c:514` | `tupi_read_pipe` | code-source |
| `evidence:tupi:io-sorting-ids` | tupi | `Fontes/tupi_io.c:881` | `tupi_get_sorting_ids` | code-source |
| `evidence:tupi:io-write-impl` | tupi | `Fontes/tupi_io.c:761` | `tupi_write` | code-source |
| `evidence:tupi:iterator-comments` | tupi | `Fontes/tupi_iterator.c:21` | `TODO` | code-source |
| `evidence:tupi:iterator-next-part` | tupi | `Fontes/tupi_iterator.c:96` | `tupi_itdata_next_partition` | code-source |
| `evidence:tupi:iterator-next-segment` | tupi | `Fontes/tupi_iterator.c:196` | `tupi_itpart_next_segment` | code-source |
| `evidence:tupi:itp-find-package` | tupi | `cmake/tupiDeps.cmake:1` | `find_package` | build |
| `evidence:tupi:itp-link-target` | tupi | `Fontes/CMakeLists.txt:95` | `itp::itp` | build |
| `evidence:tupi:itp-public-includes` | tupi | `Includes/tupi/tupi_types.h:12` | `itp/word.h` | code-header |
| `evidence:tupi:legacy-old-binding` | tupi | `Fontes/CMakeLists.txt:13` | `tupi_swig.h` | build |
| `evidence:tupi:logging-errno` | tupi | `Fontes/dbg.h:20` | `log_err` | code-source |
| `evidence:tupi:map-calc` | tupi | `Fontes/tupi_data_map.c:64` | `tupi_calculate_data_map` | code-source |
| `evidence:tupi:map-clear` | tupi | `Fontes/tupi_data_map.c:159` | `tupi_clear_data_map` | code-source |
| `evidence:tupi:map-init` | tupi | `Fontes/tupi_data_map.c:16` | `tupi_init_data_map` | code-source |
| `evidence:tupi:map-public-layout` | tupi | `Includes/tupi/tupi_types.h:128` | `tupi_data_map` | code-header |
| `evidence:tupi:metadata-check` | tupi | `Fontes/tupi_metadata.c:49` | `tupi_check_metadata` | code-source |
| `evidence:tupi:metadata-exec` | tupi | `Fontes/tupi_metadata.c:110` | `tupi_exec_metadata` | code-source |
| `evidence:tupi:metadata-fortran-ignore` | tupi | `Fontes/tupi_metadata.i:8` | `%ignore` | binding |
| `evidence:tupi:metadata-global-table` | tupi | `Fontes/tupi_types.c:48` | `TUPI_METADATA_NAME` | code-source |
| `evidence:tupi:metadata-global-table-coupling` | tupi | `Fontes/tupi_types.c:48` | `TUPI_METADATA_NAME` | code-source |
| `evidence:tupi:metadata-internal-comment` | tupi | `Includes/tupi/tupi_metadata.h:21` | `internal` | code-header |
| `evidence:tupi:public-aggregate` | tupi | `Includes/tupi/tupi.h:12` | `tupi_types.h` | code-header |
| `evidence:tupi:public-extern-cpp` | tupi | `Includes/tupi/tupi_types.h:19` | `__cplusplus` | code-header |
| `evidence:tupi:python-ctypes-import` | tupi | `Fontes/python/itp/itp_core.py:11` | `ctypes` | binding |
| `evidence:tupi:python-numpy-dependency` | tupi | `Fontes/python/pyproject.toml:15` | `dependencies` | build |
| `evidence:tupi:python-reader-close` | tupi | `Fontes/python/itp/itp.py:102` | `close` | binding |
| `evidence:tupi:python-reader-traces` | tupi | `Fontes/python/itp/itp.py:94` | `traces` | binding |
| `evidence:tupi:python-trace-buffer` | tupi | `Fontes/python/itp/itp_core.py:268` | `from_address` | binding |
| `evidence:tupi:test-parallel-count` | tupi | `Testes/tupi_parallel_write.cpp:147` | `num_parts` | code-source |
| `evidence:tupi:test-parallel-fork` | tupi | `Testes/tupi_parallel_write.cpp:167` | `fork` | code-source |
| `evidence:tupi:tgmake-c99` | tupi | `Fontes/set_ambiente.sh:50` | `std=c99` | build |
| `evidence:tupi:tgmake-python-generation` | tupi | `Fontes/tgmake_gera.sh:65` | `SWIG` | build |
| `evidence:tupi:trace-copy` | tupi | `Fontes/tupi_trace.c:67` | `tupi_copy_trace_samples` | code-source |
| `evidence:tupi:trace-delete` | tupi | `Fontes/tupi_trace.c:140` | `tupi_delete_trace` | code-source |
| `evidence:tupi:trace-new` | tupi | `Fontes/tupi_trace.c:16` | `tupi_new_trace` | code-source |
| `evidence:tupi:types-1based` | tupi | `Includes/tupi/tupi_types.h:155` | `num_partition` | code-header |
| `evidence:tupi:types-data` | tupi | `Includes/tupi/tupi_types.h:143` | `tupi_data` | code-header |
| `evidence:tupi:word-desc-allocation` | tupi | `Fontes/tupi_word.c:100` | `tupi_get_word_desc` | code-source |
| `evidence:tupi:word-direct-forward` | tupi | `Fontes/tupi_word.c:17` | `tupi_get_global_word_count` | code-source |
| `evidence:tupi:word-global-minmax` | tupi | `Fontes/tupi_word.c:434` | `tupi_get_minmax` | code-source |
| `evidence:tupi:word-key-allocation` | tupi | `Fontes/tupi_word.c:93` | `tupi_get_word_key` | code-source |
| `evidence:tupi:word-new` | tupi | `Fontes/tupi_word.c:57` | `tupi_new_word` | code-source |
| `evidence:tupi:working-itpheader-minmax` | tupi | `Fontes/python/itp/itp.py:52` | `header_minmax` | binding |
