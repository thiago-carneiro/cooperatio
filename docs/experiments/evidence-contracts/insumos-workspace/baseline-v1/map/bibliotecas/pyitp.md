# Mapa arquitetural: pyitp

Canon: [02-canon.json](../../../production-cell-mapeamento/02-canon.json)

Mapa JSON correspondente: [pyitp.map.json](pyitp.map.json).

## Identity and coverage

- [fato observado] Projeto `pyitp`, checkout `pyitp`, branch `main`, HEAD `306c1e7bed9851f319a0b9cf348a6791d6e54cc6` e root commit `d69dc55f3a55eb38c02ea7c54b1d0b349744ce01`.
- [fato observado] `git status --short --branch` mostra somente `docs/resumo_técnico/` untracked e nenhum arquivo rastreado modificado. O conteúdo lido coincide com o HEAD; untracked ficou fora do escopo.
- Cobertura: wrapper/manual `pyitp.py`, build/publish/container e script de integração. O mapa contém 70 entradas de public API source-visible (66 functions e 4 types), 8 módulos conceituais e 3 camadas.

## Layers and responsibilities

- A facade Python modela dataset/trace/partition, enquanto a camada nativa externa realiza as operações ITP por nanobind (`evidence:pyitp:bindings:nanobind`, `evidence:pyitp:bindings:itp-handle`).
- Leitura separa generators sequenciais/pipe/partition/gathers de consultas de metadata. Escrita separa writer global lazy de PartitionWriter explícito (`evidence:pyitp:state:work-buffer`, `evidence:pyitp:state:partition-close`).
- O build é empacotamento, não compilação de pyitp: a implementação de alto nível é manual em Python; apenas `__init__.py` e `setup.py` de staging são gerados por publish.sh (`evidence:pyitp:build:pure-wheel`, `evidence:pyitp:build:exports`).

## Public API

- Contagem mecânica: **70 entradas Python** — 66 functions e 4 types. O wheel reexporta classes e métodos equivalentes a 69 entradas; `read_all_traces` fica apenas no módulo-fonte (`evidence:pyitp:build:exports`).
- As classes exportadas pelo wheel são `ItpError`, `ItpData`, `PartitionWriter` e `Trace`; as funções top-level exportadas são `merge_traces`, `stack_gather` e `summary`. Métodos/properties/protocolos `with` foram contados individualmente (`evidence:pyitp:build:exports`).
- Não há SWIG nem implementação nanobind local: `_itp` é provider externo e seus símbolos não foram promovidos a exports de pyitp (`evidence:pyitp:bindings:nanobind`, `evidence:pyitp:build:bindings-loader`).
- A superfície real do HEAD não inclui `traces_batched`; `stack_gather` recebe `List[Trace]` e `gathers` produz famílias, não pares `(key, family)` (`evidence:pyitp:api:function-stack-gather`, `evidence:pyitp:api:method-itp-data-gathers`).

## Internal modules

- Todos os módulos funcionais compartilham `pyitp.py`; os ids do mapa são responsabilidades conceituais, não pacotes físicos separados (`evidence:pyitp:api:type-itp-data`).
- _TracePushbackCursor é internal: sustenta lookahead de um trace e descarte de famílias abandonadas, sem entrar na public API (`evidence:pyitp:state:cursor`, `evidence:pyitp:state:gather-skip`).
- Build/testes são auxiliares. O script de testes é imperativo e orientado a dado real; não altera a superfície nem prova execução deste mapa (`evidence:pyitp:scaffold:tests`).

## Dependencies

- **pyitp → itp-bindings / itp**: a wheel gerada importa `itp_bindings`, que registra o módulo nanobind `itp`. Data/descriptor/partition/segment/iterators e helpers nativos sustentam toda I/O (`evidence:pyitp:build:bindings-loader`, `evidence:pyitp:bindings:native-read`, `evidence:pyitp:bindings:native-write`).
- **pyitp → itp (libitp, por provider externo)**: os nomes nativos consumidos correspondem à C API ITP; este checkout não contém nem compila essa biblioteca, então a aresta local comprovada é Python import/symbol (`evidence:pyitp:bindings:itp-handle`, `evidence:pyitp:bindings:descriptor`).
- **pyitp → NumPy**: `frombuffer`, cópias, views, stack, mean e estatísticas implementam o modelo de samples (`evidence:pyitp:state:trace-copy`, `evidence:pyitp:state:stack-buffer`).
- **pyitp → Python stdlib**: generators/itertools, typing e estruturas de dados. O pacote publicado gera `install_requires` com NumPy e wheel nativo; a imagem Alpine instala libstdc++/libgcc (`evidence:pyitp:build:dependency`, `evidence:pyitp:build:container`).

## Ownership and lifetime

- ItpData possui o handle C e fecha writer/data; descriptor é emprestado desse handle. Trace não possui descriptor e exige origem aberta para get/set_header, invariante também explicitado pela fixture de testes (`evidence:pyitp:state:data-close`, `evidence:pyitp:limits:descriptor-comment`).
- PartitionWriter possui iterator/partition nativos, não o ItpData recebido. Readers liberam iterators em finally e fecham partition no caminho específico (`evidence:pyitp:state:partition-close`, `evidence:pyitp:state:partition-reader-finally`).
- Samples são NumPy buffers Python; copy=False evita somente a segunda cópia NumPy, não a alocação de bytes no binding (`evidence:pyitp:state:trace-copy`, `evidence:pyitp:api:method-itp-data-traces`).
- read_all_traces transfere ao caller uma lista e um dataset aberto, que deve permanecer aberto para manter os descriptors válidos e depois ser fechado pelo caller (`evidence:pyitp:state:all-traces`).

## State and concurrency

- O estado do dataset inclui modo, pipe, partition de escopo, tamanhos e writer lazy; o close zera handles e marca `_closed` (`evidence:pyitp:state:data-fields`, `evidence:pyitp:state:data-close`).
- Não há criação de threads ou locks no wrapper. O mapa não atribui thread safety a handles, descriptors, writers ou runtime externo (`evidence:pyitp:limits:no-threading`, `evidence:pyitp:bindings:nanobind`).
- A forma de streaming é por generator; famílias lazy exigem consumo serial. materialize, headers, stack e read_all mudam a memória para família/segment/dataset (`evidence:pyitp:state:gather-skip`, `evidence:pyitp:io:batch-headers-memory`, `evidence:pyitp:state:stack-buffer`).
- Não existe batch API de traces no HEAD. O batch físico de headers ocorre por segment através do helper, enquanto sample_stats acumula escalares (`evidence:pyitp:io:headers`, `evidence:pyitp:io:stats`).

## Coupling and invariants

- Partitions e segments são base 1; `ACCESS_RANDOM` não é preservado no retry de pipe e a escrita é sempre sequencial (`evidence:pyitp:io:partition-index`, `evidence:pyitp:io:pipe-retry`, `evidence:pyitp:bindings:native-write`).
- Gathers depende de valores contíguos: sem ordenação, uma mesma chave reaparece como famílias diferentes. Família abandonada é drenada antes do próximo grupo (`evidence:pyitp:state:gather`, `evidence:pyitp:state:gather-skip`).
- A fronteira Python/C é o acoplamento central: handles e descriptors ficam inválidos ao fechar dados, e mudanças na ABI nanobind reverberam em toda a facade (`evidence:pyitp:bindings:nanobind`, `evidence:pyitp:state:data-close`).

## Evidence and limitations

- Não houve build, import, execução de testes nem inspeção binária. O código-fonte da extensão nanobind e a wheel publicada não estão neste checkout; exports nativos, GIL e ownership interno C permanecem fora da evidência.
- A working tree tem somente docs/resumo_técnico/ untracked; não há modificações rastreadas. O mapa usa os arquivos do HEAD 306c1e7bed9851f319a0b9cf348a6791d6e54cc6 e não usa os documentos untracked.
- O README não descreve fielmente todo o HEAD: traces_batched está ausente; gathers devolve somente a família, não tupla (chave, família); stack_gather exige objeto com len e monta np.stack, não média incremental de iterator. As entradas do mapa seguem pyitp.py, não essas promessas.
- A wheel gerada reexporta sete nomes; read_all_traces é pública no módulo-fonte mas não no __init__ gerado. A contagem de public API separa essa diferença, sem afirmar compatibilidade com versões anteriores.
- Ownership dos descriptors temporários desc_copy/desc em falhas parciais de create_from/create_new não é determinável somente pelo wrapper; não foi inferido um destructor inexistente no fonte.
- Não se mediu consumo de memória, desempenho, comportamento de pipe nem thread safety. Comentários sobre buffer/cópia são registrados como contrato do código, não como benchmark.

### Catálogo de evidências deste mapa

Root commit comum: `d69dc55f3a55eb38c02ea7c54b1d0b349744ce01`; checkout: `pyitp`. Linhas e símbolos conforme o contrato `evidence.schema.json`.

| Evidence ID | Citation | Symbol | Source kind |
| --- | --- | --- | --- |
| `evidence:pyitp:api:function-merge-traces` | `pyitp.py:1365` | `merge_traces` | code-source |
| `evidence:pyitp:api:function-read-all-traces` | `pyitp.py:1352` | `read_all_traces` | code-source |
| `evidence:pyitp:api:function-stack-gather` | `pyitp.py:1400` | `stack_gather` | code-source |
| `evidence:pyitp:api:function-summary` | `pyitp.py:1450` | `summary` | code-source |
| `evidence:pyitp:api:method-itp-data-all-partition-trace-counts` | `pyitp.py:1207` | `all_partition_trace_counts` | code-source |
| `evidence:pyitp:api:method-itp-data-close` | `pyitp.py:1318` | `close` | code-source |
| `evidence:pyitp:api:method-itp-data-create-from` | `pyitp.py:361` | `create_from` | code-source |
| `evidence:pyitp:api:method-itp-data-create-new` | `pyitp.py:432` | `create_new` | code-source |
| `evidence:pyitp:api:method-itp-data-del` | `pyitp.py:1342` | `__del__` | code-source |
| `evidence:pyitp:api:method-itp-data-descriptor` | `pyitp.py:565` | `descriptor` | code-source |
| `evidence:pyitp:api:method-itp-data-dimension` | `pyitp.py:589` | `dimension` | code-source |
| `evidence:pyitp:api:method-itp-data-enter` | `pyitp.py:556` | `__enter__` | code-source |
| `evidence:pyitp:api:method-itp-data-exit` | `pyitp.py:559` | `__exit__` | code-source |
| `evidence:pyitp:api:method-itp-data-find-global-word` | `pyitp.py:681` | `find_global_word` | code-source |
| `evidence:pyitp:api:method-itp-data-find-header-word` | `pyitp.py:677` | `find_header_word` | code-source |
| `evidence:pyitp:api:method-itp-data-gathers` | `pyitp.py:828` | `gathers` | code-source |
| `evidence:pyitp:api:method-itp-data-get-global` | `pyitp.py:633` | `get_global` | code-source |
| `evidence:pyitp:api:method-itp-data-global-word-count` | `pyitp.py:644` | `global_word_count` | code-source |
| `evidence:pyitp:api:method-itp-data-global-words` | `pyitp.py:655` | `global_words` | code-source |
| `evidence:pyitp:api:method-itp-data-header-min-max` | `pyitp.py:1146` | `header_min_max` | code-source |
| `evidence:pyitp:api:method-itp-data-header-size` | `pyitp.py:606` | `header_size` | code-source |
| `evidence:pyitp:api:method-itp-data-header-word-count` | `pyitp.py:648` | `header_word_count` | code-source |
| `evidence:pyitp:api:method-itp-data-header-words` | `pyitp.py:664` | `header_words` | code-source |
| `evidence:pyitp:api:method-itp-data-headers` | `pyitp.py:907` | `headers` | code-source |
| `evidence:pyitp:api:method-itp-data-init` | `pyitp.py:234` | `__init__` | code-source |
| `evidence:pyitp:api:method-itp-data-is-complete` | `pyitp.py:620` | `is_complete` | code-source |
| `evidence:pyitp:api:method-itp-data-is-empty` | `pyitp.py:616` | `is_empty` | code-source |
| `evidence:pyitp:api:method-itp-data-is-pipe` | `pyitp.py:594` | `is_pipe` | code-source |
| `evidence:pyitp:api:method-itp-data-mode` | `pyitp.py:574` | `mode` | code-source |
| `evidence:pyitp:api:method-itp-data-new-trace` | `pyitp.py:1271` | `new_trace` | code-source |
| `evidence:pyitp:api:method-itp-data-num-partitions` | `pyitp.py:599` | `num_partitions` | code-source |
| `evidence:pyitp:api:method-itp-data-num-samples` | `pyitp.py:579` | `num_samples` | code-source |
| `evidence:pyitp:api:method-itp-data-open-read` | `pyitp.py:252` | `open_read` | code-source |
| `evidence:pyitp:api:method-itp-data-open-read-partition` | `pyitp.py:332` | `open_read_partition` | code-source |
| `evidence:pyitp:api:method-itp-data-partition-trace-count` | `pyitp.py:1062` | `partition_trace_count` | code-source |
| `evidence:pyitp:api:method-itp-data-partition-traces` | `pyitp.py:789` | `partition_traces` | code-source |
| `evidence:pyitp:api:method-itp-data-partition-writer` | `pyitp.py:1284` | `partition_writer` | code-source |
| `evidence:pyitp:api:method-itp-data-path` | `pyitp.py:570` | `path` | code-source |
| `evidence:pyitp:api:method-itp-data-pipe-traces` | `pyitp.py:754` | `pipe_traces` | code-source |
| `evidence:pyitp:api:method-itp-data-read-trace-count` | `pyitp.py:1051` | `read_trace_count` | code-source |
| `evidence:pyitp:api:method-itp-data-repr` | `pyitp.py:1338` | `__repr__` | code-source |
| `evidence:pyitp:api:method-itp-data-revision` | `pyitp.py:628` | `revision` | code-source |
| `evidence:pyitp:api:method-itp-data-sample-min-max` | `pyitp.py:1081` | `sample_min_max` | code-source |
| `evidence:pyitp:api:method-itp-data-sample-rate` | `pyitp.py:584` | `sample_rate` | code-source |
| `evidence:pyitp:api:method-itp-data-sample-stats` | `pyitp.py:982` | `sample_stats` | code-source |
| `evidence:pyitp:api:method-itp-data-samples-size` | `pyitp.py:611` | `samples_size` | code-source |
| `evidence:pyitp:api:method-itp-data-set-global` | `pyitp.py:637` | `set_global` | code-source |
| `evidence:pyitp:api:method-itp-data-sort-word-count` | `pyitp.py:652` | `sort_word_count` | code-source |
| `evidence:pyitp:api:method-itp-data-sort-words` | `pyitp.py:673` | `sort_words` | code-source |
| `evidence:pyitp:api:method-itp-data-traces` | `pyitp.py:698` | `traces` | code-source |
| `evidence:pyitp:api:method-itp-data-version` | `pyitp.py:624` | `version` | code-source |
| `evidence:pyitp:api:method-itp-data-write-trace` | `pyitp.py:1251` | `write_trace` | code-source |
| `evidence:pyitp:api:method-partition-writer-close` | `pyitp.py:149` | `close` | code-source |
| `evidence:pyitp:api:method-partition-writer-enter` | `pyitp.py:173` | `__enter__` | code-source |
| `evidence:pyitp:api:method-partition-writer-exit` | `pyitp.py:176` | `__exit__` | code-source |
| `evidence:pyitp:api:method-partition-writer-init` | `pyitp.py:118` | `__init__` | code-source |
| `evidence:pyitp:api:method-partition-writer-is-full` | `pyitp.py:145` | `is_full` | code-source |
| `evidence:pyitp:api:method-partition-writer-repr` | `pyitp.py:179` | `__repr__` | code-source |
| `evidence:pyitp:api:method-partition-writer-write-trace` | `pyitp.py:135` | `write_trace` | code-source |
| `evidence:pyitp:api:method-trace-get-header` | `pyitp.py:61` | `get_header` | code-source |
| `evidence:pyitp:api:method-trace-header-bytes` | `pyitp.py:77` | `header_bytes` | code-source |
| `evidence:pyitp:api:method-trace-init` | `pyitp.py:53` | `__init__` | code-source |
| `evidence:pyitp:api:method-trace-num-samples` | `pyitp.py:87` | `num_samples` | code-source |
| `evidence:pyitp:api:method-trace-repr` | `pyitp.py:90` | `__repr__` | code-source |
| `evidence:pyitp:api:method-trace-samples-bytes` | `pyitp.py:82` | `samples_bytes` | code-source |
| `evidence:pyitp:api:method-trace-set-header` | `pyitp.py:68` | `set_header` | code-source |
| `evidence:pyitp:api:type-itp-data` | `pyitp.py:224` | `ItpData` | code-source |
| `evidence:pyitp:api:type-itp-error` | `pyitp.py:36` | `ItpError` | code-source |
| `evidence:pyitp:api:type-partition-writer` | `pyitp.py:97` | `PartitionWriter` | code-source |
| `evidence:pyitp:api:type-trace` | `pyitp.py:44` | `Trace` | code-source |
| `evidence:pyitp:bindings:descriptor` | `pyitp.py:322` | `itp_data_get_descriptor` | binding |
| `evidence:pyitp:bindings:itp-handle` | `pyitp.py:304` | `itp_data_open` | binding |
| `evidence:pyitp:bindings:nanobind` | `pyitp.py:30` | `itp` | binding |
| `evidence:pyitp:bindings:native-read` | `pyitp.py:743` | `helper_data_read_trace` | binding |
| `evidence:pyitp:bindings:native-write` | `pyitp.py:1268` | `helper_data_write_trace` | binding |
| `evidence:pyitp:build:bindings-loader` | `publish.sh:104` | `itp_bindings` | build |
| `evidence:pyitp:build:container` | `pyitp.def:1` | null | build |
| `evidence:pyitp:build:dependency` | `publish.sh:127` | `python_requires` | build |
| `evidence:pyitp:build:development-python` | `build.sh:55` | `PYVER` | build |
| `evidence:pyitp:build:exports` | `publish.sh:107` | `from pyitp._pyitp import` | build |
| `evidence:pyitp:build:pure-wheel` | `publish.sh:120` | `setup` | build |
| `evidence:pyitp:errors:access` | `pyitp.py:289` | `ValueError` | code-source |
| `evidence:pyitp:errors:close-finally` | `pyitp.py:1332` | `finally` | code-source |
| `evidence:pyitp:errors:type` | `pyitp.py:36` | `ItpError` | code-source |
| `evidence:pyitp:io:batch-headers-memory` | `pyitp.py:970` | `flat` | code-source |
| `evidence:pyitp:io:headers` | `pyitp.py:968` | `helper_segment_read_all_headers` | code-source |
| `evidence:pyitp:io:minmax` | `pyitp.py:1125` | `helper_partition_sample_min_max` | code-source |
| `evidence:pyitp:io:partition-index` | `pyitp.py:789` | `partition` | code-source |
| `evidence:pyitp:io:pipe-read` | `pyitp.py:780` | `helper_pipe_read_trace` | code-source |
| `evidence:pyitp:io:pipe-retry` | `pyitp.py:311` | `retry_access` | code-source |
| `evidence:pyitp:io:pipe-write` | `pyitp.py:1264` | `helper_pipe_write_trace` | code-source |
| `evidence:pyitp:io:read-access` | `pyitp.py:287` | `ACCESS_SEQUENTIAL` | code-source |
| `evidence:pyitp:io:stats` | `pyitp.py:1027` | `trace` | code-source |
| `evidence:pyitp:limits:descriptor-comment` | `teste_pyitp.py:408` | `inp_ref` | code-source |
| `evidence:pyitp:limits:no-threading` | `pyitp.py:22` | null | code-source |
| `evidence:pyitp:scaffold:tests` | `teste_pyitp.py:16` | `sys.argv` | code-source |
| `evidence:pyitp:state:all-traces` | `pyitp.py:1352` | `read_all_traces` | code-source |
| `evidence:pyitp:state:cursor` | `pyitp.py:184` | `_TracePushbackCursor` | code-source |
| `evidence:pyitp:state:data-close` | `pyitp.py:1318` | `close` | code-source |
| `evidence:pyitp:state:data-fields` | `pyitp.py:234` | `__init__` | code-source |
| `evidence:pyitp:state:gather` | `pyitp.py:871` | `cursor` | code-source |
| `evidence:pyitp:state:gather-skip` | `pyitp.py:890` | `skip_value` | code-source |
| `evidence:pyitp:state:partition-close` | `pyitp.py:149` | `close` | code-source |
| `evidence:pyitp:state:partition-reader-finally` | `pyitp.py:824` | `finally` | code-source |
| `evidence:pyitp:state:partition-writer` | `pyitp.py:118` | `__init__` | code-source |
| `evidence:pyitp:state:reader-finally` | `pyitp.py:738` | `itp_data_trace_reader_iter_new` | code-source |
| `evidence:pyitp:state:stack-buffer` | `pyitp.py:1441` | `np.stack` | code-source |
| `evidence:pyitp:state:trace-copy` | `pyitp.py:747` | `np.frombuffer` | code-source |
| `evidence:pyitp:state:trace-descriptor` | `pyitp.py:750` | `Trace` | code-source |
| `evidence:pyitp:state:trace-fields` | `pyitp.py:51` | `__slots__` | code-source |
| `evidence:pyitp:state:work-buffer` | `pyitp.py:1233` | `_ensure_writer` | code-source |
