# Mapa arquitetural: templates

Canon: [02-canon.json](../../../production-cell-mapeamento/02-canon.json)

Mapa JSON correspondente: [templates.map.json](templates.map.json).

## Identity and coverage

- [fato observado] Projeto `templates`, checkout `templates`, branch `master`, HEAD `888a07903ba3a369ef0928036ebb19a4114fd0d2` e root commit `afe59b9320a94eeb9f6c72ab2594d5da451a83e8`; o branch está 47 commits atrás de origin/master.
- [fato observado] Há somente `docs/resumo_técnico/` e `obs_u4w7.md` untracked e nenhuma alteração rastreada. Esses arquivos não foram usados; a leitura é do HEAD local.
- Cobertura: 21 headers autorais + CLI11 vendored, 13 implementações C++, tgmake/pkg-config, newproj e exemplos. São 14 módulos, 5 camadas e 211 entradas C++ (175 functions, 24 types e 12 constants).

## Layers and responsibilities

- A biblioteca implementa extension contracts para Function/Parameters/I/O/Environment, estratégias Tupi de I/O e execução local/remota; não é apenas um conjunto de templates textuais (`evidence:templates:api:type-base-function`, `evidence:templates:io:read-process-write`, `evidence:templates:dep:libengine-create`).
- LocalEnvironment executa o laço serial. BaseParallelEnvironment distribui works por LibEngine (alias default) ou Work Queue, podendo sobrepor leitura/escrita com std::thread (`evidence:templates:bindings:default-environment`, `evidence:templates:thread:write-overlap`).
- Exemplos e newproj são camada de consumo/scaffolding: os 13 .cpp de src formam a biblioteca, enquanto newproj copia modelos e placeholders (`evidence:templates:build:sources`, `evidence:templates:scaffold:newproj-copy`).

## Public API

- Contagem mecânica: **211 entradas C++** — 175 functions, 24 types e 12 constants, extraídas dos 21 headers autorais; CLI11 não é contada como API autoral (`evidence:templates:headers:public-root`, `evidence:templates:dep:cli11`).
- A superfície é C++: classes públicas, constructors/destructors/methods públicos, macros/enums e dez funções tupiUtils. Campos públicos estão no modelo de state; métodos protected não foram promovidos a public API (`evidence:templates:bindings:cpp-abi`).
- Não há superfície C/Fortran/SWIG autoral. A regra build suporta Fortran genericamente, mas o manifesto de src não encontra arquivos dessas linguagens (`evidence:templates:build:no-fortran`, `evidence:templates:build:sources`).
- ParallelEnvironment é alias de ParallelEnvironmentLibEngine por macro; ParallelEnvironmentWorkQueue é alternativa pública, com work_queue tipado C incluído via extern "C" (`evidence:templates:api:type-parallel-environment-alias`, `evidence:templates:bindings:workqueue-c`).

## Internal modules

- BaseReaderWriterTupi centraliza handles/traces e transfer; BaseReaderWriterIndexedTupi adiciona words/indexer e as três strategies refinam trace, gather e random gather (`evidence:templates:state:rw-fields`, `evidence:templates:state:indexer-fields`).
- IOSeismicFunction possui os vectors de readers/writers, enquanto environments mantêm refs de IO/Function e controlam works/tempdir/progresso (`evidence:templates:state:io-close`, `evidence:templates:state:env-fields`).
- CLI11.hpp é vendored, newproj copia modelos e exemplos contêm algoritmos manuais do consumidor. Nenhum desses arquivos entra no archive por estar fora de src (`evidence:templates:dep:cli11`, `evidence:templates:scaffold:example-manual`, `evidence:templates:build:sources`).

## Dependencies

- **templates → tupi / itp**: includes públicos e implementações usam data/traces/layout/open/read/write/pipe/config/descriptor; são dependências efetivas por include e symbol, não inferidas do nome do diretório (`evidence:templates:dep:tupi-include`, `evidence:templates:dep:tupi-symbol`, `evidence:templates:dep:itp-symbol`).
- **templates → uitp_indexer / xtplib_c**: words/indexer/iterators e init/add/finish aparecem na I/O indexada; xtp_open/get_word_values alimenta logical works. Requires declara somente uitp_indexer entre os dois (`evidence:templates:dep:indexer-symbol`, `evidence:templates:dep:xtp-symbol`, `evidence:templates:build:pc-requires`).
- **templates → LibEngine / CCTools Work Queue**: elr.h cria/destrói paralelismo e manager/worker no backend default; cctools/work_queue.h cria tasks/workers no alternativo (`evidence:templates:dep:libengine-create`, `evidence:templates:dep:workqueue-create`).
- **templates → grid / BaseGeof / adaptador_itp**: grid types/leitura, bsg logging/errors e AIP_PLATFORM/PLAT_* cruzam a public API e o fluxo (`evidence:templates:dep:grid-symbol`, `evidence:templates:dep:bsg`, `evidence:templates:dep:adaptador`).
- **templates → Boost.Filesystem / vendored CLI11 / POSIX+threads+OpenMP**: filesystem, parser de parâmetros, unistd/popen/filesystem, std::thread e critical sustentam implementação e ABI (`evidence:templates:dep:boost`, `evidence:templates:dep:cli11`, `evidence:templates:thread:omp-critical`).

## Ownership and lifetime

- ReaderWriter possui `tupi_data` e todos os `tupi_trace*` de traces, destruídos em close/clean_traces. IOSeismicFunction possui os readers/writers dos vetores; ref_reader é alias de um input sem delete próprio (`evidence:templates:state:rw-cleanup`, `evidence:templates:state:io-close`, `evidence:templates:state:ref-alias`).
- Indexer/iterators são membros e têm finish explícito; gather aux_trace muda de owner ao entrar em traces e herdou o mesmo cleanup (`evidence:templates:state:indexer-close`, `evidence:templates:state:gather-aux`).
- BaseParallelEnvironment tem `delete(tp)` comentado no close comum, destructor base não chama close e WorkQueue usa detached launch thread. Esses lifetimes permanecem acoplamento explícito, não RAII generalizado (`evidence:templates:state:env-close`, `evidence:templates:thread:wq-detach`).

## State and concurrency

- O estado inclui posição física/lógica, words/indexer, traces, remote work/resources, CLI params, progress files e runtime provider. Exposição pública desses campos faz parte da ABI C++ (`evidence:templates:state:rw-fields`, `evidence:templates:state:env-fields`).
- BaseParallelEnvironment sobrepõe escrita da task anterior à leitura/processamento seguinte, mas junta a thread antes do próximo do_task e no fim. Remote output tem thread joined; WorkQueue launch é detached (`evidence:templates:thread:write-overlap`, `evidence:templates:thread:write-join`, `evidence:templates:thread:wq-detach`).
- RandomGather protege somente iterator_init com omp critical. Não se conclui thread safety de state mutável ou providers; múltiplos processos remotos e arquivos são também mecanismos de paralelismo (`evidence:templates:thread:omp-critical`, `evidence:templates:dep:libengine-create`).

## Coupling and invariants

- part=0 significa todo o dado no contrato base e abre partition física 1; logical parts podem ser fatias de uniques/XTP values, não necessariamente diretórios físicos (`evidence:templates:io:physical-partition`, `evidence:templates:io:unique-flat-range`).
- Indexação de saída é write-then-index por trace e não ocorre em pipe. Gather agrupa por valores contíguos/iterator, e logical works usam produto cartesiano de unique values (`evidence:templates:io:index-write`, `evidence:templates:io:gather-read`, `evidence:templates:io:unique-flat-range`).
- A lista Requires não descreve sozinha a ABI: tupi/itp/xtp/WorkQueue/Boost são comprovados por código e precisam permanecer arestas separadas no grafo (`evidence:templates:build:pc-requires`, `evidence:templates:dep:xtp-symbol`, `evidence:templates:dep:workqueue-header`).

## Evidence and limitations

- Não houve build, testes, nm nem inspeção de libtemplates.a: não existe diretório lib/ neste checkout. Exportação ABI decorre de lib.inc/includes, -ltemplates e definições/declarações C++; não se mediu symbol table nem compatibilidade binária.
- A working tree tem docs/resumo_técnico/ e obs_u4w7.md untracked, e master está 47 commits atrás de origin/master. Não há modificações rastreadas. O mapa descreve somente o HEAD 888a07903ba3a369ef0928036ebb19a4114fd0d2, sem consultar a rede nem as revisões posteriores.
- As 13 fontes C++ de src foram lidas por responsabilidade e por todos os pontos usados nas alegações; não se executou call graph dinâmico. Os 228 arquivos fonte/script de examples/newproj foram classificados como consumer code/scaffolding por manifesto e amostras ancoradas, não mapeados como implementação da biblioteca.
- Protected virtual methods não foram contados como public API; eles permanecem extension surface para subclasses, mas esta contagem cobre tipos e métodos públicos, mais macros/enums e funções de namespace. Campos públicos são cobertos por state/coupling.
- Cleanup de XTP_Data em get_part_count, outer filter.words e alguns early returns não está demonstrado pelos pares vistos; o mapa registra essas lacunas sem declarar que os providers não liberam recursos indiretamente.
- Thread safety não foi estabelecida para um mesmo environment/reader/writer nem para providers. std::thread, detached thread e omp critical foram descritos pelo que protegem no código, sem benchmark nem execução concorrente.
- pkg-config não resolve @VERSION@ no template-fonte e nenhum pack_lib foi executado. Dependências transitivas no ambiente final não foram resolvidas; somente include/link/symbol observados são afirmados.

### Catálogo de evidências deste mapa

Root commit comum: `afe59b9320a94eeb9f6c72ab2594d5da451a83e8`; checkout: `templates`. Linhas e símbolos conforme o contrato `evidence.schema.json`.

| Evidence ID | Citation | Symbol | Source kind |
| --- | --- | --- | --- |
| `evidence:templates:api:constant-cpu` | `includes/environment/BaseParallelEnvironment.h:26` | `CPU` | code-header |
| `evidence:templates:api:constant-fname-log-file` | `includes/environment/BaseParallelEnvironment.h:18` | `fname_log_file` | code-header |
| `evidence:templates:api:constant-fname-machine-specs` | `includes/environment/BaseParallelEnvironment.h:21` | `fname_tg_machine_specs` | code-header |
| `evidence:templates:api:constant-fname-parameters` | `includes/parameter/CmdLineParameterSeismicFunction.h:16` | `fname_parameters` | code-header |
| `evidence:templates:api:constant-fname-remote-input` | `includes/environment/BaseParallelEnvironment.h:16` | `fname_remote_input` | code-header |
| `evidence:templates:api:constant-fname-remote-output` | `includes/environment/BaseParallelEnvironment.h:17` | `fname_remote_output` | code-header |
| `evidence:templates:api:constant-gpu` | `includes/environment/BaseParallelEnvironment.h:27` | `GPU` | code-header |
| `evidence:templates:api:constant-open-read-max-tries` | `includes/io/BaseReaderWriterTupi.h:19` | `BaseReaderWriterTupi_OPEN_READ_MAX_TRIES` | code-header |
| `evidence:templates:api:constant-remote-prog-file` | `includes/tempUtils/tempUtils.hpp:11` | `remote_prog_file` | code-header |
| `evidence:templates:api:constant-teste-define` | `includes/parameter/CmdLineParameterSeismicFunction.h:18` | `teste_define` | code-header |
| `evidence:templates:api:constant-use-libengine` | `includes/environment/ParallelEnvironment.h:11` | `USE_LIBENGINE_PARALLEL_ENVIRONMENT` | code-header |
| `evidence:templates:api:constant-ws-prog-file` | `includes/tempUtils/tempUtils.hpp:10` | `ws_prog_file` | code-header |
| `evidence:templates:api:function-tupiutils-get-header-value` | `includes/tempUtils/tupiUtils.hpp:22` | `get_header_value` | code-header |
| `evidence:templates:api:function-tupiutils-get-numsmp` | `includes/tempUtils/tupiUtils.hpp:73` | `get_numsmp` | code-header |
| `evidence:templates:api:function-tupiutils-get-samprat` | `includes/tempUtils/tupiUtils.hpp:57` | `get_samprat` | code-header |
| `evidence:templates:api:function-tupiutils-input-filename-is-pipe` | `includes/tempUtils/tupiUtils.hpp:88` | `input_filename_is_pipe` | code-header |
| `evidence:templates:api:function-tupiutils-new-header-word` | `includes/tempUtils/tupiUtils.hpp:42` | `new_header_word` | code-header |
| `evidence:templates:api:function-tupiutils-new-std-header-word` | `includes/tempUtils/tupiUtils.hpp:49` | `new_std_header_word` | code-header |
| `evidence:templates:api:function-tupiutils-set-header-keys` | `includes/tempUtils/tupiUtils.hpp:96` | `set_header_keys` | code-header |
| `evidence:templates:api:function-tupiutils-set-header-value` | `includes/tempUtils/tupiUtils.hpp:32` | `set_header_value` | code-header |
| `evidence:templates:api:function-tupiutils-set-numsmp` | `includes/tempUtils/tupiUtils.hpp:81` | `set_numsmp` | code-header |
| `evidence:templates:api:function-tupiutils-set-samprat` | `includes/tempUtils/tupiUtils.hpp:65` | `set_samprat` | code-header |
| `evidence:templates:api:method-base-function-base-function` | `includes/function/BaseFunction.h:33` | `~BaseFunction` | code-header |
| `evidence:templates:api:method-base-function-close` | `includes/function/BaseFunction.h:30` | `close` | code-header |
| `evidence:templates:api:method-base-function-get-ntasks` | `includes/function/BaseFunction.h:21` | `get_ntasks` | code-header |
| `evidence:templates:api:method-base-function-prepare` | `includes/function/BaseFunction.h:15` | `prepare` | code-header |
| `evidence:templates:api:method-base-function-processing-function` | `includes/function/BaseFunction.h:26` | `processing_function` | code-header |
| `evidence:templates:api:method-base-io-base-io` | `includes/io/BaseIO.h:27` | `~BaseIO` | code-header |
| `evidence:templates:api:method-base-parallel-environment-base-parallel-environment` | `includes/environment/BaseParallelEnvironment.h:54` | `BaseParallelEnvironment` | code-header |
| `evidence:templates:api:method-base-parallel-environment-base-parallel-environment-2` | `includes/environment/BaseParallelEnvironment.h:67` | `BaseParallelEnvironment` | code-header |
| `evidence:templates:api:method-base-parallel-environment-base-parallel-environment-3` | `includes/environment/BaseParallelEnvironment.h:78` | `~BaseParallelEnvironment` | code-header |
| `evidence:templates:api:method-base-parallel-environment-close` | `includes/environment/BaseParallelEnvironment.h:115` | `close` | code-header |
| `evidence:templates:api:method-base-parallel-environment-configure` | `includes/environment/BaseParallelEnvironment.h:96` | `configure` | code-header |
| `evidence:templates:api:method-base-parallel-environment-prepare` | `includes/environment/BaseParallelEnvironment.h:103` | `prepare` | code-header |
| `evidence:templates:api:method-base-parallel-environment-process` | `includes/environment/BaseParallelEnvironment.h:109` | `process` | code-header |
| `evidence:templates:api:method-base-parameter-base-parameter` | `includes/parameter/BaseParameter.h:14` | `BaseParameter` | code-header |
| `evidence:templates:api:method-base-parameter-base-parameter-2` | `includes/parameter/BaseParameter.h:17` | `~BaseParameter` | code-header |
| `evidence:templates:api:method-base-parameter-read` | `includes/parameter/BaseParameter.h:21` | `read` | code-header |
| `evidence:templates:api:method-base-parameter-write-file` | `includes/parameter/BaseParameter.h:26` | `write_file` | code-header |
| `evidence:templates:api:method-base-reader-writer-base-reader-writer` | `includes/io/BaseReaderWriter.h:152` | `~BaseReaderWriter` | code-header |
| `evidence:templates:api:method-base-reader-writer-change-part-read` | `includes/io/BaseReaderWriter.h:55` | `change_part_read` | code-header |
| `evidence:templates:api:method-base-reader-writer-change-part-write` | `includes/io/BaseReaderWriter.h:61` | `change_part_write` | code-header |
| `evidence:templates:api:method-base-reader-writer-close` | `includes/io/BaseReaderWriter.h:149` | `close` | code-header |
| `evidence:templates:api:method-base-reader-writer-close-read` | `includes/io/BaseReaderWriter.h:66` | `close_read` | code-header |
| `evidence:templates:api:method-base-reader-writer-close-read-ref` | `includes/io/BaseReaderWriter.h:49` | `close_read_ref` | code-header |
| `evidence:templates:api:method-base-reader-writer-close-write` | `includes/io/BaseReaderWriter.h:71` | `close_write` | code-header |
| `evidence:templates:api:method-base-reader-writer-data-read-transfer-to-remote` | `includes/io/BaseReaderWriter.h:119` | `data_read_transfer_to_remote` | code-header |
| `evidence:templates:api:method-base-reader-writer-data-write-transfer-from-remote` | `includes/io/BaseReaderWriter.h:124` | `data_write_transfer_from_remote` | code-header |
| `evidence:templates:api:method-base-reader-writer-exist-read` | `includes/io/BaseReaderWriter.h:129` | `exist_read` | code-header |
| `evidence:templates:api:method-base-reader-writer-exist-write` | `includes/io/BaseReaderWriter.h:133` | `exist_write` | code-header |
| `evidence:templates:api:method-base-reader-writer-get-num-uniques` | `includes/io/BaseReaderWriter.h:81` | `get_num_uniques` | code-header |
| `evidence:templates:api:method-base-reader-writer-get-part-count-read` | `includes/io/BaseReaderWriter.h:110` | `get_part_count_read` | code-header |
| `evidence:templates:api:method-base-reader-writer-get-part-count-write` | `includes/io/BaseReaderWriter.h:113` | `get_part_count_write` | code-header |
| `evidence:templates:api:method-base-reader-writer-has-data` | `includes/io/BaseReaderWriter.h:76` | `has_data` | code-header |
| `evidence:templates:api:method-base-reader-writer-indexed-tupi-base-reader-writer-indexed-tupi` | `includes/io/BaseReaderWriterIndexedTupi.h:25` | `BaseReaderWriterIndexedTupi` | code-header |
| `evidence:templates:api:method-base-reader-writer-indexed-tupi-base-reader-writer-indexed-tupi-2` | `includes/io/BaseReaderWriterIndexedTupi.h:30` | `~BaseReaderWriterIndexedTupi` | code-header |
| `evidence:templates:api:method-base-reader-writer-indexed-tupi-close` | `includes/io/BaseReaderWriterIndexedTupi.h:63` | `close` | code-header |
| `evidence:templates:api:method-base-reader-writer-indexed-tupi-close-write` | `includes/io/BaseReaderWriterIndexedTupi.h:60` | `close_write` | code-header |
| `evidence:templates:api:method-base-reader-writer-indexed-tupi-configure` | `includes/io/BaseReaderWriterIndexedTupi.h:39` | `configure` | code-header |
| `evidence:templates:api:method-base-reader-writer-indexed-tupi-copy-dir` | `includes/io/BaseReaderWriterIndexedTupi.h:79` | `copyDir` | code-header |
| `evidence:templates:api:method-base-reader-writer-indexed-tupi-data-read-transfer-to-remote` | `includes/io/BaseReaderWriterIndexedTupi.h:84` | `data_read_transfer_to_remote` | code-header |
| `evidence:templates:api:method-base-reader-writer-indexed-tupi-has-data` | `includes/io/BaseReaderWriterIndexedTupi.h:68` | `has_data` | code-header |
| `evidence:templates:api:method-base-reader-writer-indexed-tupi-is-complete-read` | `includes/io/BaseReaderWriterIndexedTupi.h:73` | `is_complete_read` | code-header |
| `evidence:templates:api:method-base-reader-writer-indexed-tupi-open-read` | `includes/io/BaseReaderWriterIndexedTupi.h:44` | `open_read` | code-header |
| `evidence:templates:api:method-base-reader-writer-indexed-tupi-open-write` | `includes/io/BaseReaderWriterIndexedTupi.h:51` | `open_write` | code-header |
| `evidence:templates:api:method-base-reader-writer-indexed-tupi-read` | `includes/io/BaseReaderWriterIndexedTupi.h:54` | `read` | code-header |
| `evidence:templates:api:method-base-reader-writer-indexed-tupi-write` | `includes/io/BaseReaderWriterIndexedTupi.h:57` | `write` | code-header |
| `evidence:templates:api:method-base-reader-writer-is-complete-read` | `includes/io/BaseReaderWriter.h:101` | `is_complete_read` | code-header |
| `evidence:templates:api:method-base-reader-writer-is-complete-write` | `includes/io/BaseReaderWriter.h:106` | `is_complete_write` | code-header |
| `evidence:templates:api:method-base-reader-writer-is-open-read` | `includes/io/BaseReaderWriter.h:91` | `is_open_read` | code-header |
| `evidence:templates:api:method-base-reader-writer-is-open-write` | `includes/io/BaseReaderWriter.h:95` | `is_open_write` | code-header |
| `evidence:templates:api:method-base-reader-writer-is-pipe-read` | `includes/io/BaseReaderWriter.h:86` | `is_pipe_read` | code-header |
| `evidence:templates:api:method-base-reader-writer-open-read` | `includes/io/BaseReaderWriter.h:33` | `open_read` | code-header |
| `evidence:templates:api:method-base-reader-writer-open-read-ref` | `includes/io/BaseReaderWriter.h:45` | `open_read_ref` | code-header |
| `evidence:templates:api:method-base-reader-writer-open-write` | `includes/io/BaseReaderWriter.h:40` | `open_write` | code-header |
| `evidence:templates:api:method-base-reader-writer-prepare-read` | `includes/io/BaseReaderWriter.h:21` | `prepare_read` | code-header |
| `evidence:templates:api:method-base-reader-writer-prepare-write` | `includes/io/BaseReaderWriter.h:27` | `prepare_write` | code-header |
| `evidence:templates:api:method-base-reader-writer-read` | `includes/io/BaseReaderWriter.h:143` | `read` | code-header |
| `evidence:templates:api:method-base-reader-writer-remove-file-read` | `includes/io/BaseReaderWriter.h:138` | `remove_file_read` | code-header |
| `evidence:templates:api:method-base-reader-writer-remove-file-write` | `includes/io/BaseReaderWriter.h:139` | `remove_file_write` | code-header |
| `evidence:templates:api:method-base-reader-writer-tupi-base-reader-writer-tupi` | `includes/io/BaseReaderWriterTupi.h:26` | `BaseReaderWriterTupi` | code-header |
| `evidence:templates:api:method-base-reader-writer-tupi-base-reader-writer-tupi-2` | `includes/io/BaseReaderWriterTupi.h:33` | `~BaseReaderWriterTupi` | code-header |
| `evidence:templates:api:method-base-reader-writer-tupi-change-part-read` | `includes/io/BaseReaderWriterTupi.h:95` | `change_part_read` | code-header |
| `evidence:templates:api:method-base-reader-writer-tupi-change-part-write` | `includes/io/BaseReaderWriterTupi.h:101` | `change_part_write` | code-header |
| `evidence:templates:api:method-base-reader-writer-tupi-clean-traces` | `includes/io/BaseReaderWriterTupi.h:119` | `clean_traces` | code-header |
| `evidence:templates:api:method-base-reader-writer-tupi-close` | `includes/io/BaseReaderWriterTupi.h:115` | `close` | code-header |
| `evidence:templates:api:method-base-reader-writer-tupi-close-read` | `includes/io/BaseReaderWriterTupi.h:105` | `close_read` | code-header |
| `evidence:templates:api:method-base-reader-writer-tupi-close-read-ref` | `includes/io/BaseReaderWriterTupi.h:90` | `close_read_ref` | code-header |
| `evidence:templates:api:method-base-reader-writer-tupi-close-write` | `includes/io/BaseReaderWriterTupi.h:110` | `close_write` | code-header |
| `evidence:templates:api:method-base-reader-writer-tupi-data-read-transfer-to-remote` | `includes/io/BaseReaderWriterTupi.h:149` | `data_read_transfer_to_remote` | code-header |
| `evidence:templates:api:method-base-reader-writer-tupi-data-write-transfer-from-remote` | `includes/io/BaseReaderWriterTupi.h:154` | `data_write_transfer_from_remote` | code-header |
| `evidence:templates:api:method-base-reader-writer-tupi-exist-read` | `includes/io/BaseReaderWriterTupi.h:185` | `exist_read` | code-header |
| `evidence:templates:api:method-base-reader-writer-tupi-exist-write` | `includes/io/BaseReaderWriterTupi.h:189` | `exist_write` | code-header |
| `evidence:templates:api:method-base-reader-writer-tupi-get-part-count-read` | `includes/io/BaseReaderWriterTupi.h:140` | `get_part_count_read` | code-header |
| `evidence:templates:api:method-base-reader-writer-tupi-get-part-count-write` | `includes/io/BaseReaderWriterTupi.h:143` | `get_part_count_write` | code-header |
| `evidence:templates:api:method-base-reader-writer-tupi-has-data` | `includes/io/BaseReaderWriterTupi.h:159` | `has_data` | code-header |
| `evidence:templates:api:method-base-reader-writer-tupi-is-complete-read` | `includes/io/BaseReaderWriterTupi.h:134` | `is_complete_read` | code-header |
| `evidence:templates:api:method-base-reader-writer-tupi-is-complete-write` | `includes/io/BaseReaderWriterTupi.h:137` | `is_complete_write` | code-header |
| `evidence:templates:api:method-base-reader-writer-tupi-is-open-read` | `includes/io/BaseReaderWriterTupi.h:127` | `is_open_read` | code-header |
| `evidence:templates:api:method-base-reader-writer-tupi-is-open-write` | `includes/io/BaseReaderWriterTupi.h:131` | `is_open_write` | code-header |
| `evidence:templates:api:method-base-reader-writer-tupi-is-pipe-read` | `includes/io/BaseReaderWriterTupi.h:123` | `is_pipe_read` | code-header |
| `evidence:templates:api:method-base-reader-writer-tupi-open-read` | `includes/io/BaseReaderWriterTupi.h:74` | `open_read` | code-header |
| `evidence:templates:api:method-base-reader-writer-tupi-open-read-ref` | `includes/io/BaseReaderWriterTupi.h:86` | `open_read_ref` | code-header |
| `evidence:templates:api:method-base-reader-writer-tupi-open-write` | `includes/io/BaseReaderWriterTupi.h:81` | `open_write` | code-header |
| `evidence:templates:api:method-base-reader-writer-tupi-prepare-read` | `includes/io/BaseReaderWriterTupi.h:63` | `prepare_read` | code-header |
| `evidence:templates:api:method-base-reader-writer-tupi-prepare-traces-read` | `includes/io/BaseReaderWriterTupi.h:168` | `prepare_traces_read` | code-header |
| `evidence:templates:api:method-base-reader-writer-tupi-prepare-traces-write` | `includes/io/BaseReaderWriterTupi.h:172` | `prepare_traces_write` | code-header |
| `evidence:templates:api:method-base-reader-writer-tupi-prepare-write` | `includes/io/BaseReaderWriterTupi.h:69` | `prepare_write` | code-header |
| `evidence:templates:api:method-base-reader-writer-tupi-remove-file-read` | `includes/io/BaseReaderWriterTupi.h:194` | `remove_file_read` | code-header |
| `evidence:templates:api:method-base-reader-writer-tupi-remove-file-write` | `includes/io/BaseReaderWriterTupi.h:198` | `remove_file_write` | code-header |
| `evidence:templates:api:method-base-reader-writer-write` | `includes/io/BaseReaderWriter.h:146` | `write` | code-header |
| `evidence:templates:api:method-cmd-line-parameter-seismic-function-change-option-values` | `includes/parameter/CmdLineParameterSeismicFunction.h:60` | `change_option_values` | code-header |
| `evidence:templates:api:method-cmd-line-parameter-seismic-function-close` | `includes/parameter/CmdLineParameterSeismicFunction.h:36` | `close` | code-header |
| `evidence:templates:api:method-cmd-line-parameter-seismic-function-cmd-line-parameter-seismic-function` | `includes/parameter/CmdLineParameterSeismicFunction.h:26` | `CmdLineParameterSeismicFunction` | code-header |
| `evidence:templates:api:method-cmd-line-parameter-seismic-function-cmd-line-parameter-seismic-function-2` | `includes/parameter/CmdLineParameterSeismicFunction.h:29` | `~CmdLineParameterSeismicFunction` | code-header |
| `evidence:templates:api:method-cmd-line-parameter-seismic-function-get-option-value` | `includes/parameter/CmdLineParameterSeismicFunction.h:67` | `get_option_value` | code-header |
| `evidence:templates:api:method-cmd-line-parameter-seismic-function-parse` | `includes/parameter/CmdLineParameterSeismicFunction.h:49` | `parse` | code-header |
| `evidence:templates:api:method-cmd-line-parameter-seismic-function-read` | `includes/parameter/CmdLineParameterSeismicFunction.h:54` | `read` | code-header |
| `evidence:templates:api:method-cmd-line-parameter-seismic-function-show-help` | `includes/parameter/CmdLineParameterSeismicFunction.h:79` | `showHelp` | code-header |
| `evidence:templates:api:method-cmd-line-parameter-seismic-function-show-parameters` | `includes/parameter/CmdLineParameterSeismicFunction.h:40` | `showParameters` | code-header |
| `evidence:templates:api:method-cmd-line-parameter-seismic-function-show-parameters-2` | `includes/parameter/CmdLineParameterSeismicFunction.h:43` | `showParameters` | code-header |
| `evidence:templates:api:method-cmd-line-parameter-seismic-function-write-file` | `includes/parameter/CmdLineParameterSeismicFunction.h:75` | `write_file` | code-header |
| `evidence:templates:api:method-ioseismic-function-change-header` | `includes/io/IOSeismicFunction.h:123` | `change_header` | code-header |
| `evidence:templates:api:method-ioseismic-function-change-inputs-uniques-per-partition` | `includes/io/IOSeismicFunction.h:80` | `change_inputs_uniques_per_partition` | code-header |
| `evidence:templates:api:method-ioseismic-function-close` | `includes/io/IOSeismicFunction.h:93` | `close` | code-header |
| `evidence:templates:api:method-ioseismic-function-configure` | `includes/io/IOSeismicFunction.h:99` | `configure` | code-header |
| `evidence:templates:api:method-ioseismic-function-ioseismic-function` | `includes/io/IOSeismicFunction.h:59` | `IOSeismicFunction` | code-header |
| `evidence:templates:api:method-ioseismic-function-load-grid` | `includes/io/IOSeismicFunction.h:132` | `load_grid` | code-header |
| `evidence:templates:api:method-ioseismic-function-prepare` | `includes/io/IOSeismicFunction.h:67` | `prepare` | code-header |
| `evidence:templates:api:method-ioseismic-function-read-inputs` | `includes/io/IOSeismicFunction.h:73` | `read_inputs` | code-header |
| `evidence:templates:api:method-ioseismic-function-trace-consistency-check` | `includes/io/IOSeismicFunction.h:106` | `trace_consistency_check` | code-header |
| `evidence:templates:api:method-ioseismic-function-write-outputs` | `includes/io/IOSeismicFunction.h:86` | `write_outputs` | code-header |
| `evidence:templates:api:method-local-environment-close` | `includes/environment/LocalEnvironment.h:56` | `close` | code-header |
| `evidence:templates:api:method-local-environment-configure` | `includes/environment/LocalEnvironment.h:47` | `configure` | code-header |
| `evidence:templates:api:method-local-environment-local-environment` | `includes/environment/LocalEnvironment.h:19` | `LocalEnvironment` | code-header |
| `evidence:templates:api:method-local-environment-local-environment-2` | `includes/environment/LocalEnvironment.h:26` | `LocalEnvironment` | code-header |
| `evidence:templates:api:method-local-environment-local-environment-3` | `includes/environment/LocalEnvironment.h:36` | `~LocalEnvironment` | code-header |
| `evidence:templates:api:method-local-environment-prepare` | `includes/environment/LocalEnvironment.h:50` | `prepare` | code-header |
| `evidence:templates:api:method-local-environment-process` | `includes/environment/LocalEnvironment.h:53` | `process` | code-header |
| `evidence:templates:api:method-parallel-environment-lib-engine-configure` | `includes/environment/ParallelEnvironmentLibEngine.h:68` | `configure` | code-header |
| `evidence:templates:api:method-parallel-environment-lib-engine-parallel-environment-lib-engine` | `includes/environment/ParallelEnvironmentLibEngine.h:26` | `ParallelEnvironmentLibEngine` | code-header |
| `evidence:templates:api:method-parallel-environment-lib-engine-parallel-environment-lib-engine-2` | `includes/environment/ParallelEnvironmentLibEngine.h:39` | `ParallelEnvironmentLibEngine` | code-header |
| `evidence:templates:api:method-parallel-environment-lib-engine-parallel-environment-lib-engine-3` | `includes/environment/ParallelEnvironmentLibEngine.h:50` | `~ParallelEnvironmentLibEngine` | code-header |
| `evidence:templates:api:method-parallel-environment-work-queue-configure` | `includes/environment/ParallelEnvironmentWorkQueue.h:74` | `configure` | code-header |
| `evidence:templates:api:method-parallel-environment-work-queue-parallel-environment-work-queue` | `includes/environment/ParallelEnvironmentWorkQueue.h:29` | `ParallelEnvironmentWorkQueue` | code-header |
| `evidence:templates:api:method-parallel-environment-work-queue-parallel-environment-work-queue-2` | `includes/environment/ParallelEnvironmentWorkQueue.h:45` | `ParallelEnvironmentWorkQueue` | code-header |
| `evidence:templates:api:method-parallel-environment-work-queue-parallel-environment-work-queue-3` | `includes/environment/ParallelEnvironmentWorkQueue.h:56` | `~ParallelEnvironmentWorkQueue` | code-header |
| `evidence:templates:api:method-reader-writer-tupi-indexed-gather-iterator-close-read` | `includes/io/ReaderWriterTupiIndexedGatherIterator.h:43` | `close_read` | code-header |
| `evidence:templates:api:method-reader-writer-tupi-indexed-gather-iterator-configure` | `includes/io/ReaderWriterTupiIndexedGatherIterator.h:28` | `configure` | code-header |
| `evidence:templates:api:method-reader-writer-tupi-indexed-gather-iterator-get-num-uniques` | `includes/io/ReaderWriterTupiIndexedGatherIterator.h:50` | `get_num_uniques` | code-header |
| `evidence:templates:api:method-reader-writer-tupi-indexed-gather-iterator-get-part-count-read` | `includes/io/ReaderWriterTupiIndexedGatherIterator.h:54` | `get_part_count_read` | code-header |
| `evidence:templates:api:method-reader-writer-tupi-indexed-gather-iterator-has-data` | `includes/io/ReaderWriterTupiIndexedGatherIterator.h:48` | `has_data` | code-header |
| `evidence:templates:api:method-reader-writer-tupi-indexed-gather-iterator-open-read` | `includes/io/ReaderWriterTupiIndexedGatherIterator.h:33` | `open_read` | code-header |
| `evidence:templates:api:method-reader-writer-tupi-indexed-gather-iterator-open-read-ref` | `includes/io/ReaderWriterTupiIndexedGatherIterator.h:37` | `open_read_ref` | code-header |
| `evidence:templates:api:method-reader-writer-tupi-indexed-gather-iterator-read` | `includes/io/ReaderWriterTupiIndexedGatherIterator.h:40` | `read` | code-header |
| `evidence:templates:api:method-reader-writer-tupi-indexed-random-gather-close-read` | `includes/io/ReaderWriterTupiIndexedRandomGather.h:43` | `close_read` | code-header |
| `evidence:templates:api:method-reader-writer-tupi-indexed-random-gather-configure` | `includes/io/ReaderWriterTupiIndexedRandomGather.h:25` | `configure` | code-header |
| `evidence:templates:api:method-reader-writer-tupi-indexed-random-gather-get-num-uniques` | `includes/io/ReaderWriterTupiIndexedRandomGather.h:55` | `get_num_uniques` | code-header |
| `evidence:templates:api:method-reader-writer-tupi-indexed-random-gather-has-data` | `includes/io/ReaderWriterTupiIndexedRandomGather.h:48` | `has_data` | code-header |
| `evidence:templates:api:method-reader-writer-tupi-indexed-random-gather-open-read` | `includes/io/ReaderWriterTupiIndexedRandomGather.h:29` | `open_read` | code-header |
| `evidence:templates:api:method-reader-writer-tupi-indexed-random-gather-open-read-ref` | `includes/io/ReaderWriterTupiIndexedRandomGather.h:52` | `open_read_ref` | code-header |
| `evidence:templates:api:method-reader-writer-tupi-indexed-random-gather-read` | `includes/io/ReaderWriterTupiIndexedRandomGather.h:33` | `read` | code-header |
| `evidence:templates:api:method-reader-writer-tupi-indexed-random-gather-read-2` | `includes/io/ReaderWriterTupiIndexedRandomGather.h:39` | `read` | code-header |
| `evidence:templates:api:method-reader-writer-tupi-seq-trace-configure` | `includes/io/ReaderWriterTupiSeqTrace.h:15` | `configure` | code-header |
| `evidence:templates:api:method-reader-writer-tupi-seq-trace-get-num-uniques` | `includes/io/ReaderWriterTupiSeqTrace.h:42` | `get_num_uniques` | code-header |
| `evidence:templates:api:method-reader-writer-tupi-seq-trace-get-part-count-read` | `includes/io/ReaderWriterTupiSeqTrace.h:46` | `get_part_count_read` | code-header |
| `evidence:templates:api:method-reader-writer-tupi-seq-trace-has-data` | `includes/io/ReaderWriterTupiSeqTrace.h:37` | `has_data` | code-header |
| `evidence:templates:api:method-reader-writer-tupi-seq-trace-is-complete-read` | `includes/io/ReaderWriterTupiSeqTrace.h:51` | `is_complete_read` | code-header |
| `evidence:templates:api:method-reader-writer-tupi-seq-trace-open-read` | `includes/io/ReaderWriterTupiSeqTrace.h:28` | `open_read` | code-header |
| `evidence:templates:api:method-reader-writer-tupi-seq-trace-open-read-ref` | `includes/io/ReaderWriterTupiSeqTrace.h:32` | `open_read_ref` | code-header |
| `evidence:templates:api:method-reader-writer-tupi-seq-trace-prepare-traces-read` | `includes/io/ReaderWriterTupiSeqTrace.h:19` | `prepare_traces_read` | code-header |
| `evidence:templates:api:method-reader-writer-tupi-seq-trace-prepare-traces-write` | `includes/io/ReaderWriterTupiSeqTrace.h:23` | `prepare_traces_write` | code-header |
| `evidence:templates:api:method-reader-writer-tupi-seq-trace-read` | `includes/io/ReaderWriterTupiSeqTrace.h:55` | `read` | code-header |
| `evidence:templates:api:method-reader-writer-tupi-seq-trace-write` | `includes/io/ReaderWriterTupiSeqTrace.h:59` | `write` | code-header |
| `evidence:templates:api:method-seismic-function-close` | `includes/function/SeismicFunction.h:66` | `close` | code-header |
| `evidence:templates:api:method-seismic-function-configure` | `includes/function/SeismicFunction.h:26` | `configure` | code-header |
| `evidence:templates:api:method-seismic-function-get-ntasks` | `includes/function/SeismicFunction.h:41` | `get_ntasks` | code-header |
| `evidence:templates:api:method-seismic-function-prepare` | `includes/function/SeismicFunction.h:35` | `prepare` | code-header |
| `evidence:templates:api:method-seismic-function-processing-function` | `includes/function/SeismicFunction.h:71` | `processing_function` | code-header |
| `evidence:templates:api:method-seismic-function-processing-function-2` | `includes/function/SeismicFunction.h:75` | `processing_function` | code-header |
| `evidence:templates:api:method-seismic-function-seismic-function` | `includes/function/SeismicFunction.h:16` | `SeismicFunction` | code-header |
| `evidence:templates:api:method-seismic-function-seismic-function-2` | `includes/function/SeismicFunction.h:19` | `SeismicFunction` | code-header |
| `evidence:templates:api:method-temp-utils-temp-progress-define-remotedir` | `includes/tempUtils/tempUtils.hpp:37` | `define_remotedir` | code-header |
| `evidence:templates:api:method-temp-utils-temp-progress-print-perc` | `includes/tempUtils/tempUtils.hpp:33` | `printPerc` | code-header |
| `evidence:templates:api:method-temp-utils-temp-progress-setelem-name` | `includes/tempUtils/tempUtils.hpp:41` | `setelemName` | code-header |
| `evidence:templates:api:method-temp-utils-temp-progress-temp-progress` | `includes/tempUtils/tempUtils.hpp:24` | `tempProgress` | code-header |
| `evidence:templates:api:method-temp-utils-temp-progress-temp-progress-2` | `includes/tempUtils/tempUtils.hpp:27` | `~tempProgress` | code-header |
| `evidence:templates:api:type-base-environment` | `includes/environment/BaseEnvironment.h:7` | `BaseEnvironment` | code-header |
| `evidence:templates:api:type-base-function` | `includes/function/BaseFunction.h:9` | `BaseFunction` | code-header |
| `evidence:templates:api:type-base-io` | `includes/io/BaseIO.h:10` | `BaseIO` | code-header |
| `evidence:templates:api:type-base-parallel-environment` | `includes/environment/BaseParallelEnvironment.h:44` | `BaseParallelEnvironment` | code-header |
| `evidence:templates:api:type-base-parameter` | `includes/parameter/BaseParameter.h:10` | `BaseParameter` | code-header |
| `evidence:templates:api:type-base-reader-writer` | `includes/io/BaseReaderWriter.h:10` | `BaseReaderWriter` | code-header |
| `evidence:templates:api:type-base-reader-writer-indexed-tupi` | `includes/io/BaseReaderWriterIndexedTupi.h:21` | `BaseReaderWriterIndexedTupi` | code-header |
| `evidence:templates:api:type-base-reader-writer-tupi` | `includes/io/BaseReaderWriterTupi.h:22` | `BaseReaderWriterTupi` | code-header |
| `evidence:templates:api:type-cmd-line-parameter-seismic-function` | `includes/parameter/CmdLineParameterSeismicFunction.h:22` | `CmdLineParameterSeismicFunction` | code-header |
| `evidence:templates:api:type-input` | `includes/io/IOSeismicFunction.h:25` | `input_t` | code-header |
| `evidence:templates:api:type-ioseismic-function` | `includes/io/IOSeismicFunction.h:53` | `IOSeismicFunction` | code-header |
| `evidence:templates:api:type-local-environment` | `includes/environment/LocalEnvironment.h:15` | `LocalEnvironment` | code-header |
| `evidence:templates:api:type-output` | `includes/io/IOSeismicFunction.h:39` | `output_t` | code-header |
| `evidence:templates:api:type-parallel-environment-alias` | `includes/environment/ParallelEnvironment.h:15` | `ParallelEnvironment` | code-header |
| `evidence:templates:api:type-parallel-environment-lib-engine` | `includes/environment/ParallelEnvironmentLibEngine.h:16` | `ParallelEnvironmentLibEngine` | code-header |
| `evidence:templates:api:type-parallel-environment-work-queue` | `includes/environment/ParallelEnvironmentWorkQueue.h:19` | `ParallelEnvironmentWorkQueue` | code-header |
| `evidence:templates:api:type-parallel-parameter` | `includes/parameter/ParallelParameter.h:11` | `parallelParameter` | code-header |
| `evidence:templates:api:type-reader-writer-tupi-indexed-gather-iterator` | `includes/io/ReaderWriterTupiIndexedGatherIterator.h:17` | `ReaderWriterTupiIndexedGatherIterator` | code-header |
| `evidence:templates:api:type-reader-writer-tupi-indexed-random-gather` | `includes/io/ReaderWriterTupiIndexedRandomGather.h:18` | `ReaderWriterTupiIndexedRandomGather` | code-header |
| `evidence:templates:api:type-reader-writer-tupi-seq-trace` | `includes/io/ReaderWriterTupiSeqTrace.h:7` | `ReaderWriterTupiSeqTrace` | code-header |
| `evidence:templates:api:type-remote-machine-specs` | `includes/environment/BaseParallelEnvironment.h:42` | `remote_machine_specs_t` | code-header |
| `evidence:templates:api:type-resource-type` | `includes/environment/BaseParallelEnvironment.h:28` | `resource_type_t` | code-header |
| `evidence:templates:api:type-seismic-function` | `includes/function/SeismicFunction.h:12` | `SeismicFunction` | code-header |
| `evidence:templates:api:type-temp-utils-temp-progress` | `includes/tempUtils/tempUtils.hpp:17` | `tempProgress` | code-header |
| `evidence:templates:bindings:cpp-abi` | `includes/io/BaseReaderWriterTupi.h:22` | `BaseReaderWriterTupi` | code-header |
| `evidence:templates:bindings:default-environment` | `includes/environment/ParallelEnvironment.h:11` | `USE_LIBENGINE_PARALLEL_ENVIRONMENT` | code-header |
| `evidence:templates:bindings:workqueue-c` | `includes/environment/ParallelEnvironmentWorkQueue.h:14` | `extern "C"` | code-header |
| `evidence:templates:build:archive` | `.tgproj/set_ambiente.sh:91` | `LIB_PRODUTO` | build |
| `evidence:templates:build:archive-rule` | `src/Makefile:37` | `LIB_PRODUTO` | build |
| `evidence:templates:build:cxx` | `src/set_ambiente.sh:24` | `CXXFLAGS` | build |
| `evidence:templates:build:no-fortran` | `src/tgmake_gera.sh:13` | `LIB_SRC_F90` | build |
| `evidence:templates:build:openmp` | `.tgproj/set_ambiente.sh:110` | `OPENMPFLAG` | build |
| `evidence:templates:build:pc-includes` | `.tgproj/templates.pc:23` | `Cflags` | build |
| `evidence:templates:build:pc-link` | `.tgproj/templates.pc:22` | `-ltemplates` | build |
| `evidence:templates:build:pc-requires` | `.tgproj/templates.pc:21` | `Requires` | build |
| `evidence:templates:build:sources` | `src/set_ambiente.sh:12` | `LIB_SRC_CC` | build |
| `evidence:templates:build:type` | `.tgproj/tgproj.conf:25` | `project.type` | build |
| `evidence:templates:dep:adaptador` | `src/environment/BaseParallelEnvironment.cpp:40` | `AIP_PLATFORM` | code-source |
| `evidence:templates:dep:boost` | `src/io/BaseReaderWriterTupi.cpp:66` | `boost::filesystem::exists` | code-source |
| `evidence:templates:dep:bsg` | `src/io/IOSeismicFunction.cpp:36` | `bsg_msg_OcorreErro` | code-source |
| `evidence:templates:dep:cli11` | `includes/parameter/CmdLineParameterSeismicFunction.h:12` | `CLI11.hpp` | code-header |
| `evidence:templates:dep:grid-include` | `includes/io/IOSeismicFunction.h:12` | `grid_prototipos.h` | code-header |
| `evidence:templates:dep:grid-symbol` | `src/io/IOSeismicFunction.cpp:145` | `grid_LeGrid` | code-source |
| `evidence:templates:dep:indexer-include` | `includes/io/BaseReaderWriterIndexedTupi.h:15` | `uitp_indexer.h` | code-header |
| `evidence:templates:dep:indexer-symbol` | `src/io/BaseReaderWriterIndexedTupi.cpp:157` | `uitp_indexer_init_partition` | code-source |
| `evidence:templates:dep:itp-include` | `src/io/BaseReaderWriterTupi.cpp:8` | `itp/descriptor.h` | code-source |
| `evidence:templates:dep:itp-symbol` | `src/io/BaseReaderWriterTupi.cpp:142` | `itp_config_build` | code-source |
| `evidence:templates:dep:libengine-create` | `src/environment/ParallelEnvironmentLibEngine.cpp:110` | `elr_prl_cria_paralelismo_c` | code-source |
| `evidence:templates:dep:libengine-destroy` | `src/environment/ParallelEnvironmentLibEngine.cpp:315` | `elr_manwrk_destroi_c` | code-source |
| `evidence:templates:dep:libengine-include` | `src/environment/ParallelEnvironmentLibEngine.cpp:7` | `elr.h` | code-source |
| `evidence:templates:dep:shell` | `src/environment/ParallelEnvironmentWorkQueue.cpp:125` | `worker_batch_submit_command` | code-source |
| `evidence:templates:dep:tupi-include` | `includes/io/BaseReaderWriterTupi.h:8` | `tupi/tupi.h` | code-header |
| `evidence:templates:dep:tupi-symbol` | `src/io/BaseReaderWriterTupi.cpp:280` | `tupi_open_write` | code-source |
| `evidence:templates:dep:workqueue-create` | `src/environment/ParallelEnvironmentWorkQueue.cpp:176` | `work_queue_create` | code-source |
| `evidence:templates:dep:workqueue-header` | `includes/environment/ParallelEnvironmentWorkQueue.h:16` | `cctools/work_queue.h` | code-header |
| `evidence:templates:dep:xtp-symbol` | `src/io/ReaderWriterTupiIndexedGatherIterator.cpp:282` | `XTP_Data` | code-source |
| `evidence:templates:errors:bsg-return` | `src/environment/LocalEnvironment.cpp:49` | `bsg_msg_OcorreErro` | code-source |
| `evidence:templates:errors:cli` | `src/parameter/CmdLineParameterSeismicFunction.cpp:40` | `parse` | code-source |
| `evidence:templates:errors:constructor` | `includes/environment/LocalEnvironment.h:31` | `runtime_error` | code-header |
| `evidence:templates:headers:public-root` | `.tgproj/templates.pc:16` | `includedir` | build |
| `evidence:templates:io:gather-read` | `src/io/ReaderWriterTupiIndexedGatherIterator.cpp:121` | `read` | code-source |
| `evidence:templates:io:index-create` | `src/io/BaseReaderWriterIndexedTupi.cpp:346` | `check_create_index` | code-source |
| `evidence:templates:io:index-write` | `src/io/BaseReaderWriterIndexedTupi.cpp:85` | `write` | code-source |
| `evidence:templates:io:logical-parts` | `src/io/ReaderWriterTupiIndexedGatherIterator.cpp:271` | `get_part_count_read` | code-source |
| `evidence:templates:io:parallel-read-process-write` | `src/environment/BaseParallelEnvironment.cpp:732` | `read_data` | code-source |
| `evidence:templates:io:physical-partition` | `src/io/BaseReaderWriterTupi.cpp:57` | `itp_part` | code-source |
| `evidence:templates:io:pipe-reference` | `src/io/BaseReaderWriterTupi.cpp:135` | `open_read_ref` | code-source |
| `evidence:templates:io:random-read` | `src/io/ReaderWriterTupiIndexedRandomGather.cpp:79` | `read` | code-source |
| `evidence:templates:io:read-open` | `src/io/BaseReaderWriterTupi.cpp:48` | `open_read` | code-source |
| `evidence:templates:io:read-process-write` | `src/environment/LocalEnvironment.cpp:72` | `read_data` | code-source |
| `evidence:templates:io:seq-read` | `src/io/ReaderWriterTupiSeqTrace.cpp:209` | `read` | code-source |
| `evidence:templates:io:unique-flat-range` | `src/io/ReaderWriterTupiIndexedGatherIterator.cpp:451` | `start_unique_total` | code-source |
| `evidence:templates:io:write-open` | `src/io/BaseReaderWriterTupi.cpp:260` | `open_write` | code-source |
| `evidence:templates:scaffold:example-manual` | `examples/ex_loc_tt/src/common/process.cpp:7` | `processing_function` | code-source |
| `evidence:templates:scaffold:example-wq` | `examples/ex_locrem_tt_wq/src/remote/remote.cpp:20` | `ParallelEnvironmentWorkQueue` | code-source |
| `evidence:templates:scaffold:model-consumer` | `tools/newproj/models/funcs/tt/src/common/io.cpp:5` | `configure` | code-source |
| `evidence:templates:scaffold:model-function` | `tools/newproj/models/funcs/tt/src/common/function.cpp:7` | `processing_function` | code-source |
| `evidence:templates:scaffold:newproj-copy` | `tools/newproj/newproj.sh:98` | `cp -r` | code-source |
| `evidence:templates:scaffold:newproj-substitute` | `tools/newproj/newproj.sh:134` | `function_name_placeholder` | code-source |
| `evidence:templates:state:env-close` | `src/environment/BaseParallelEnvironment.cpp:629` | `close` | code-source |
| `evidence:templates:state:env-fields` | `includes/environment/BaseParallelEnvironment.h:221` | `curr_work` | code-header |
| `evidence:templates:state:env-prepare` | `src/environment/BaseParallelEnvironment.cpp:53` | `prepare` | code-source |
| `evidence:templates:state:filter-memory` | `src/io/ReaderWriterTupiIndexedRandomGather.cpp:104` | `trace_filter` | code-source |
| `evidence:templates:state:gather-aux` | `src/io/ReaderWriterTupiIndexedGatherIterator.cpp:179` | `aux_trace` | code-source |
| `evidence:templates:state:gather-iterator-close` | `src/io/ReaderWriterTupiIndexedGatherIterator.cpp:255` | `close_read` | code-source |
| `evidence:templates:state:indexer-close` | `src/io/BaseReaderWriterIndexedTupi.cpp:173` | `close_write` | code-source |
| `evidence:templates:state:indexer-fields` | `includes/io/BaseReaderWriterIndexedTupi.h:88` | `words_index` | code-header |
| `evidence:templates:state:io-close` | `src/io/IOSeismicFunction.cpp:76` | `close` | code-source |
| `evidence:templates:state:io-fields` | `includes/io/IOSeismicFunction.h:167` | `inputs` | code-header |
| `evidence:templates:state:parameter` | `src/parameter/CmdLineParameterSeismicFunction.cpp:10` | `CmdLineParameterSeismicFunction` | code-source |
| `evidence:templates:state:progress` | `src/utils/tempUtils.cpp:43` | `~tempProgress` | code-source |
| `evidence:templates:state:ref-alias` | `tools/newproj/models/funcs/tt/src/common/io.cpp:18` | `ref_reader` | code-source |
| `evidence:templates:state:rw-cleanup` | `src/io/BaseReaderWriterTupi.cpp:434` | `close` | code-source |
| `evidence:templates:state:rw-fields` | `includes/io/BaseReaderWriterTupi.h:39` | `data_read` | code-header |
| `evidence:templates:state:trace-cleanup` | `src/io/BaseReaderWriterTupi.cpp:531` | `clean_traces` | code-source |
| `evidence:templates:state:wq-cleanup` | `src/environment/ParallelEnvironmentWorkQueue.cpp:418` | `work_queue_task_delete` | code-source |
| `evidence:templates:state:wq-fields` | `includes/environment/ParallelEnvironmentWorkQueue.h:121` | `queue` | code-header |
| `evidence:templates:state:xtp-buffers` | `src/io/ReaderWriterTupiIndexedGatherIterator.cpp:534` | `free` | code-source |
| `evidence:templates:thread:local-serial` | `src/environment/LocalEnvironment.cpp:39` | `process` | code-source |
| `evidence:templates:thread:omp-critical` | `src/io/ReaderWriterTupiIndexedRandomGather.cpp:123` | `uitp_indexed_iterator_init` | code-source |
| `evidence:templates:thread:poll-index` | `src/io/BaseReaderWriterIndexedTupi.cpp:356` | `index_exists` | code-source |
| `evidence:templates:thread:remote-read` | `src/environment/BaseParallelEnvironment.cpp:605` | `read_thread` | code-source |
| `evidence:templates:thread:wq-detach` | `src/environment/ParallelEnvironmentWorkQueue.cpp:234` | `launch_thread` | code-source |
| `evidence:templates:thread:write-join` | `src/environment/BaseParallelEnvironment.cpp:751` | `joinable` | code-source |
| `evidence:templates:thread:write-overlap` | `src/environment/BaseParallelEnvironment.cpp:725` | `write_threads` | code-source |
