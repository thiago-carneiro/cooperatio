# Mapa arquitetural: itp

Canon: [02-canon.json](../../../production-cell-mapeamento/02-canon.json)

Mapa JSON correspondente: [itp.map.json](itp.map.json).

## Identity and coverage

- [fato observado] Projeto `itp`, checkout selecionado `itp`, branch `feat/leitura-posicional` e HEAD `595fc12e0fc5e74ff54b46c66f99906e0be857d4`. O root commit contratado é `2823a4759a1c3893adab361cddce7b6213d3019e`.
- [fato observado] `git diff` e `git diff --cached` ficaram vazios. O dirty status contém somente untracked de compilação/teste, inclusive `build-tupi-deps/` e um objeto de teste; nenhum deles foi usado como fonte primária.
- [fato observado] O build produz `libitp.a`, exporta 13 headers C por FILE_SET e pode gerar/instalar sete módulos Fortran (`evidence:itp:build:target`, `evidence:itp:build:headers`, `evidence:itp:build:fortran-install`).
- Cobertura: 20 fontes C de produção, 13 headers C instalados, sete interfaces SWIG mais um helper de typemaps, 19 módulos arquiteturais e quatro camadas. Testes, worktrees e código gerado em árvores untracked não ampliam a superfície.

## Layers and responsibilities

- [fato observado] `public-contract` reúne value types, diagnóstico, descriptor e os objetos data/partition/segment; a fronteira pública segue a lista FILE_SET, não a existência de headers privados (`evidence:itp:build:headers`).
- [fato observado] `public-traversal` compõe iterators por partition, segment e trace. A camada data cria partitions e segments sob demanda e fecha o último como DATA (`evidence:itp:data-trace-iterator:new`, `evidence:itp:data-trace-iterator:writer-free`).
- [fato observado] `physical-io` trata Descritor, preambles, records e CRC sem elevar detalhes internos à API. O segment conhece a semântica min/max; o segment file declara não entender records (`evidence:itp:segment-file:fields`, `evidence:itp:segment:close-write`).
- [fato observado] `language-binding` é seletivo: os arquivos `.i` definem inclusões, exclusões, renames e accessors tipados. Sete módulos aparecem no build condicionado a `LibItp_BuildItpFortran` (`evidence:itp:build:fortran`).

## Public API

- Contagem mecânica do mapa: **419 entradas** — 179 functions C, 25 types C, 179 constants C e 36 extensões/módulos binding. Por linguagem: 383 entradas C e 36 Fortran.
- As 383 entradas C cobrem toda function/prototype, type de domínio, enumerator, macro de domínio e extern const dos 13 headers instalados. As 36 entradas Fortran cobrem sete módulos, 16 accessors tipados, quatro interfaces genéricas, cinco constantes legadas e quatro renames públicos adicionais. Declarações C repetidas no binding não foram duplicadas.
- Include guards e `restrict` não contam como API de domínio. Funções globais sem header exportado, como helpers de `word.c`, `segment_file.h` e `tolerant_io.h`, ficam internas apesar de poderem ter linkage externo (`evidence:itp:build:headers`).
- O binding ignora `itp_log_result` e `ITP_RESULT_MSG`, os tipos `itp_value_t` e os acessos C genéricos por valor; substitui partes por accessors tipados e interfaces genéricas Fortran (`evidence:itp:api:binding-module-itp-word`, `evidence:itp:api:binding-module-itp-descriptor`).
- [fato observado] As saídas `Includes/itp/*.f90` são ignoradas por build, não fontes versionadas do HEAD. Por isso, as 36 extensões binding são `generated-binding`: seus sete módulos citam os `%module` e as demais entradas citam `%insert(fdecl)`, `%inline` ou `%rename` nos `.i` geradores; não se presume .f90 no HEAD (`evidence:itp:build:generated-f90-ignore`).
- [fato observado] `swig_add_library(LANGUAGE Fortran)` e o diretório de módulos no build tree explicam a geração reproduzível; a instalação publica somente os `.mod` gerados, sem instalar ou versionar os `.f90` (`evidence:itp:build:fortran`, `evidence:itp:build:fortran-install`).
- Leitura: `itp_segment_get_record` aceita posição 1..N; `itp_segment_pread_record` exige ACCESS_RANDOM. Batch lê até N inclusive, devolve zero registros em N+1 para segment não vazio e nunca expõe min/max (`evidence:itp:segment:read`, `evidence:itp:segment:pread`, `evidence:itp:segment:bulk-read`).
- Escrita: `itp_segment_write_trace` grava samples, header e sort derivado; `write_traces` usa slabs e aceita count zero como no-op após validar posição. close_write acrescenta dois trailers por record kind (`evidence:itp:segment:write-trace`, `evidence:itp:segment:bulk-write`, `evidence:itp:segment:close-write`).
- Batch físico usa até `ITP_BULK_CHUNK_RECORDS` records por chunk, dois iovecs por record e CRC por posição. pwritev é precedido por flush e reposicionamento do stream; NREG só aumenta no sucesso (`evidence:itp:segment-file:bulk-read`, `evidence:itp:segment-file:bulk-write`).

## Internal modules

- `descriptor-file` faz parse/format com CRC e escreve por arquivo temporário + rename (`evidence:itp:descriptor:file-read`, `evidence:itp:descriptor:file-write`).
- `tolerant-io` possui stream/fd/buffer e fixa BUFFERED ou POSITIONAL na abertura; fallback bufferizado reabre em retentativas, enquanto o posicional usa offsets e não reabre (`evidence:itp:tolerant-io:open`, `evidence:itp:tolerant-io:read-crc`, `evidence:itp:tolerant-io:preadv`).
- `filesystem` abstrai acesso a diretórios, NFS e rename; `checksum` faz CRC de linha/record. OpenMP é restrito a SIMD no checksum e não estabelece execução por threads (`evidence:itp:filesystem:items`, `evidence:itp:build:openmp`, `evidence:itp:checksum:record`).

## Dependencies

- Direção interna: data consulta descriptor/filesystem; partition consulta segment/filesystem; segment consulta descriptor e segment-file; segment-file consulta tolerant-io/checksum; todos usam result/config (`evidence:itp:data:open`, `evidence:itp:partition:open`, `evidence:itp:segment:open`, `evidence:itp:segment-file:open`).
- Composição de iterators: data-trace → partition-trace → segment-trace; em paralelo, partition/segment possuem iterators próprios para lifecycle e detach (`evidence:itp:data-trace-iterator:new`, `evidence:itp:partition-trace-iterator:new`).
- Build/binding: itp declara link PUBLIC para itp_fortran; sete `.i` formam o grafo result → word → configuration/descriptor → data → partition → segment. Isso não cria aresta para outra biblioteca externa (`evidence:itp:build:fortran`).
- Externo comprovado: interfaces POSIX/Linux usadas por filesystem/tolerant-io/segment-file, runtime C e suporte de compilação SWIG/Fortran. `-fopenmp-simd` não implica runtime OpenMP (`evidence:itp:tolerant-io:open`, `evidence:itp:segment-file:bulk-write`, `evidence:itp:build:openmp`).
- [questão aberta] `README.md` menciona `-lBaseGeof`, mas essa prosa não sustenta aresta atual. Não foram encontrados include/link correspondentes nos arquivos de produção/CMake medidos; o dependency-analyst deve decidir apenas com evidência de include, link ou símbolo.

## Ownership and lifetime

- `itp_descriptor_new/load/copy` retorna objeto ao caller, liberado por `itp_descriptor_free`. Seus arrays são inline, portanto a cópia rasa cria instância independente. `itp_data_open` copia descriptor/config por valor (`evidence:itp:descriptor:fields`, `evidence:itp:descriptor:new`, `evidence:itp:descriptor:load`, `evidence:itp:descriptor:copy`, `evidence:itp:data:config-copy`).
- `itp_data_open/close`, `itp_partition_open/close` e `itp_segment_open/close_*` estabelecem os pares de alta camada. Partition retém data emprestado; segment retém part/desc/config e possui buffers e arquivos (`evidence:itp:data:fields`, `evidence:itp:partition:fields`, `evidence:itp:segment:fields`).
- `itp_data_get_descriptor` devolve ponteiro const emprestado pela estrutura do dado (`evidence:itp:data:get-descriptor`). Records devolvidos por `*_record_new` são malloc e pertencem ao caller, conforme os próprios contratos C extraídos no mapa.
- Iterators fecham objetos anexados ao avançar/resetar/liberar; `detach` transfere a partition/segment ao caller (`evidence:itp:partition-iterator:detach`, `evidence:itp:segment-iterator:detach`).
- `itp_seg_trace_*_free` libera apenas o cursor. Iterators de partition/data são donos dos iterators internos e propagam o fechamento; writer de data marca o último segment DATA (`evidence:itp:segment-trace-iterator:reader-free`, `evidence:itp:data-trace-iterator:writer-free`).
- `tolerant_close` libera path, fecha stream/fd e só depois libera o buffer fornecido a setvbuf (`evidence:itp:tolerant-io:close`).

## State and concurrency

- State principal: config/desc no dado; contagens snapshot offline; cursor totals/current_index; ponteiros current_* mais detached; posição global e limites de rotação; preamble/NREG; buffers min/max/sort; stream/fd/buffer/access/error_count em tolerant_file (`evidence:itp:data:fields`, `evidence:itp:partition-iterator:fields`, `evidence:itp:tolerant-io:fields`).
- Em leitura online as contagens são reavaliadas; em offline são capturadas na abertura. Em escrita, listagem vazia evita espera para permitir o estado inicial de iterators (`evidence:itp:data:counts`, `evidence:itp:partition:open`).
- Todos os iterators estão documentados como not thread-safe. O build ativa somente OpenMP SIMD, sem criar threads (`evidence:itp:partition-iterator:thread`, `evidence:itp:segment-iterator:thread`, `evidence:itp:segment-trace-iterator:thread`, `evidence:itp:partition-trace-iterator:thread`, `evidence:itp:data-trace-iterator:thread`, `evidence:itp:build:openmp`).
- Existem duas globais CRC mais uma de espera do descriptor, deliberadamente fora dos headers, para teste/diagnóstico. Não há premissas de thread safety para mutá-las (`evidence:itp:tolerant-io:globals`, `evidence:itp:descriptor:wait-global`).
- [questão aberta] Segurança de preadv em objetos distintos e de uso concorrente do mesmo objeto não foi provada; não usar este mapa como declaração documented-safe. Esse aspecto permanece not established no código lido.

## Coupling and invariants

- Records, partitions, segments, traces e word ids são 1-based; zero é antes-do-primeiro nos iterators. Os três accessors de word lists usam iter 0-based, exceção explícita (`evidence:itp:segment:read`, `evidence:itp:descriptor:word-iter-index`).
- O offset físico usa `SEGMENT_HEADER_SIZE + index_zero_based*(TAMREG+CRC)`. A segment layer diminui dois trailers em leitura; close_write os grava antes do preamble final (`evidence:itp:segment-file:offset`, `evidence:itp:segment:read`, `evidence:itp:segment:close-write`).
- ACCESS_RANDOM exige disciplina posicional e recusa caminhos incompatíveis; batch preadv também funciona com o fd de streams bufferizados. Escrita posicional pwrite unitária não existe na superfície lida (`evidence:itp:segment:pread`, `evidence:itp:segment-file:read`, `evidence:itp:tolerant-io:read-crc`).
- `NULL`/0 nos iterators pode significar fim ou erro; data writer documenta essa ambiguidade. Erros operacionais retornam `itp_result_t`; várias pré-condições são asserts e não garantem falha sob NDEBUG (`evidence:itp:data-trace-iterator:null-error`, `evidence:itp:result:type`, `evidence:itp:segment:read`).
- O estado compartilhado de retry e o formato introduzem acoplamentos de processo e de layout. O público também se acopla ao ABI dos tipos concretos `itp_configuration_t`, `itp_word_t` e `itp_value_t`; data/partition/segment e iterators são opacos (`evidence:itp:configuration:types`, `evidence:itp:word:type`, `evidence:itp:word:value-type`).

## Evidence and limitations

### Classificação

- **Fato observado**: alegações acompanhadas dos IDs de evidência catalogados abaixo e resolvíveis neste checkout.
- **Inferência**: a exigência de manter os objetos-pai vivos deriva dos ponteiros emprestados; não há contador de referências ou operação de retain.
- **Questões abertas**: segurança concorrente além dos iterators, segurança de objetos posicionais independentes e eventual vínculo atual com BaseGeof.
- Não houve build/testes novos nem execução de dados. O arquivo estático untracked foi consultado apenas para separar linkage de exportação; toda evidência durável usa fonte/build/binding rastreado.

### Catálogo de evidências deste mapa

Root commit comum: `2823a4759a1c3893adab361cddce7b6213d3019e`; checkout: `itp`. Linhas e símbolos conforme o contrato `evidence.schema.json`.

| Evidence ID | Citation | Symbol | Source kind |
| --- | --- | --- | --- |
| `evidence:itp:build:target` | `Fontes/CMakeLists.txt:36` | `add_library` | build |
| `evidence:itp:build:headers` | `Fontes/CMakeLists.txt:61` | `HEADERS` | build |
| `evidence:itp:build:openmp` | `Fontes/CMakeLists.txt:49` | `null` | build |
| `evidence:itp:build:fortran` | `Fontes/CMakeLists.txt:102` | `swig_add_library` | build |
| `evidence:itp:build:generated-f90-ignore` | `.gitignore:15` | `null` | build |
| `evidence:itp:build:fortran-install` | `cmake/package-helpers.cmake:112` | `null` | build |
| `evidence:itp:result:type` | `Includes/itp/result.h:17` | `_itp_result_t` | code-header |
| `evidence:itp:configuration:types` | `Includes/itp/configuration.h:39` | `_itp_configuration` | code-header |
| `evidence:itp:configuration:build` | `Includes/itp/configuration.h:56` | `itp_config_build` | code-header |
| `evidence:itp:word:type` | `Includes/itp/word.h:57` | `_itp_word_t` | code-header |
| `evidence:itp:word:value-type` | `Includes/itp/word.h:47` | `itp_value_t` | code-header |
| `evidence:itp:default:words` | `Includes/itp/default_words.h:125` | `DIM_WORD` | code-header |
| `evidence:itp:descriptor:fields` | `Fontes/descriptor_priv.h:27` | `_itp_descriptor_t` | code-header |
| `evidence:itp:descriptor:new` | `Fontes/descriptor.c:51` | `itp_descriptor_new` | code-source |
| `evidence:itp:descriptor:load` | `Fontes/descriptor.c:68` | `itp_descriptor_load` | code-source |
| `evidence:itp:descriptor:copy` | `Fontes/descriptor.c:84` | `itp_descriptor_copy` | code-source |
| `evidence:itp:descriptor:file-write` | `Fontes/descriptor_file.c:360` | `itp_descriptor_file_write` | code-source |
| `evidence:itp:descriptor:file-read` | `Fontes/descriptor_file.c:252` | `itp_descriptor_file_read` | code-source |
| `evidence:itp:descriptor:word-iter-index` | `Includes/itp/descriptor.h:491` | `null` | code-header |
| `evidence:itp:data:open` | `Fontes/data.c:110` | `itp_data_open` | code-source |
| `evidence:itp:data:config-copy` | `Fontes/data.c:118` | `itp_data_open` | code-source |
| `evidence:itp:data:close` | `Fontes/data.c:212` | `itp_data_close` | code-source |
| `evidence:itp:data:fields` | `Fontes/private_types.h:19` | `_itp_data_t` | code-header |
| `evidence:itp:data:get-descriptor` | `Fontes/data.c:245` | `itp_data_get_descriptor` | code-source |
| `evidence:itp:data:pipe-read` | `Fontes/data.c:276` | `itp_data_read_pipe` | code-source |
| `evidence:itp:data:counts` | `Fontes/data.c:227` | `itp_data_get_partition_count` | code-source |
| `evidence:itp:partition:fields` | `Fontes/private_types.h:28` | `_itp_partition_t` | code-header |
| `evidence:itp:partition:open` | `Fontes/partition.c:40` | `itp_partition_open` | code-source |
| `evidence:itp:partition:open-segment` | `Fontes/partition.c:213` | `itp_partition_get_min_max_record` | code-source |
| `evidence:itp:segment:fields` | `Fontes/private_types.h:40` | `_itp_segment_t` | code-header |
| `evidence:itp:segment:open` | `Fontes/segment.c:69` | `itp_segment_open` | code-source |
| `evidence:itp:segment:close-write` | `Fontes/segment.c:110` | `itp_segment_close_write` | code-source |
| `evidence:itp:segment:read` | `Fontes/segment.c:153` | `itp_segment_get_record` | code-source |
| `evidence:itp:segment:pread` | `Fontes/segment.c:194` | `itp_segment_pread_record` | code-source |
| `evidence:itp:segment:bulk-read` | `Fontes/segment.c:228` | `itp_segment_get_records` | code-source |
| `evidence:itp:segment:write-trace` | `Fontes/segment.c:372` | `itp_segment_write_trace` | code-source |
| `evidence:itp:segment:bulk-write` | `Fontes/segment.c:428` | `itp_segment_write_traces` | code-source |
| `evidence:itp:segment-file:fields` | `Fontes/segment_file.h:91` | `itp_segment_file_t` | code-header |
| `evidence:itp:segment-file:open` | `Fontes/segment_file.c:211` | `itp_segment_file_open` | code-source |
| `evidence:itp:segment-file:format` | `Fontes/segment_file.c:55` | `SEGMENT_FILE_PATTERN` | code-source |
| `evidence:itp:segment-file:offset` | `Fontes/segment_file.c:69` | `_get_bytes_offset` | code-source |
| `evidence:itp:segment-file:read` | `Fontes/segment_file.c:391` | `itp_segment_file_read_record` | code-source |
| `evidence:itp:segment-file:bulk-read` | `Fontes/segment_file.c:527` | `itp_segment_file_read_records` | code-source |
| `evidence:itp:segment-file:bulk-write` | `Fontes/segment_file.c:621` | `_write_chunk` | code-source |
| `evidence:itp:tolerant-io:fields` | `Fontes/tolerant_io.c:21` | `_tolerant_file` | code-source |
| `evidence:itp:tolerant-io:open` | `Fontes/tolerant_io.c:189` | `tolerant_open_access` | code-source |
| `evidence:itp:tolerant-io:close` | `Fontes/tolerant_io.c:230` | `tolerant_close` | code-source |
| `evidence:itp:tolerant-io:read-crc` | `Fontes/tolerant_io.c:248` | `tolerant_read_crc` | code-source |
| `evidence:itp:tolerant-io:preadv` | `Fontes/tolerant_io.c:408` | `tolerant_preadv_crc` | code-source |
| `evidence:itp:tolerant-io:globals` | `Fontes/tolerant_io.c:122` | `itp_crc_default_tries` | code-source |
| `evidence:itp:descriptor:wait-global` | `Fontes/descriptor_file.c:43` | `itp_descriptor_tolerant_wait_seconds` | code-source |
| `evidence:itp:filesystem:items` | `Fontes/filesystem.c:108` | `itp_get_num_items` | code-source |
| `evidence:itp:checksum:record` | `Fontes/checksum.c:67` | `get_record_checksum` | code-source |
| `evidence:itp:partition-iterator:new` | `Fontes/partition_iterator.c:41` | `itp_part_reader_iter_new` | code-source |
| `evidence:itp:partition-iterator:fields` | `Fontes/partition_iterator.c:10` | `_itp_part_iter` | code-source |
| `evidence:itp:partition-iterator:detach` | `Fontes/partition_iterator.c:103` | `itp_part_reader_iter_detach` | code-source |
| `evidence:itp:partition-iterator:thread` | `Includes/itp/partition_iterator.h:37` | `null` | code-header |
| `evidence:itp:segment-iterator:new` | `Fontes/segment_iterator.c:40` | `itp_seg_reader_iter_new` | code-source |
| `evidence:itp:segment-iterator:fields` | `Fontes/segment_iterator.c:9` | `_itp_seg_iter` | code-source |
| `evidence:itp:segment-iterator:detach` | `Fontes/segment_iterator.c:103` | `itp_seg_reader_iter_detach` | code-source |
| `evidence:itp:segment-iterator:thread` | `Includes/itp/segment_iterator.h:42` | `null` | code-header |
| `evidence:itp:segment-trace-iterator:new` | `Fontes/segment_trace_iterator.c:29` | `itp_seg_trace_reader_iter_new` | code-source |
| `evidence:itp:segment-trace-iterator:fields` | `Fontes/segment_trace_iterator.c:11` | `_itp_seg_trace_reader_iter` | code-source |
| `evidence:itp:segment-trace-iterator:writer-fields` | `Fontes/segment_trace_iterator.c:16` | `_itp_seg_trace_writer_iter` | code-source |
| `evidence:itp:segment-trace-iterator:reader-free` | `Fontes/segment_trace_iterator.c:41` | `itp_seg_trace_reader_iter_free` | code-source |
| `evidence:itp:segment-trace-iterator:set-trace` | `Fontes/segment_trace_iterator.c:132` | `itp_seg_trace_writer_iter_set_trace` | code-source |
| `evidence:itp:segment-trace-iterator:thread` | `Includes/itp/segment_trace_iterator.h:41` | `null` | code-header |
| `evidence:itp:partition-trace-iterator:new` | `Fontes/partition_trace_iterator.c:44` | `itp_part_trace_reader_iter_new` | code-source |
| `evidence:itp:partition-trace-iterator:reader-fields` | `Fontes/partition_trace_iterator.c:9` | `_itp_part_trace_reader_iter_t` | code-source |
| `evidence:itp:partition-trace-iterator:writer-fields` | `Fontes/partition_trace_iterator.c:16` | `_itp_part_trace_writer_iter_t` | code-source |
| `evidence:itp:partition-trace-iterator:reader-free` | `Fontes/partition_trace_iterator.c:58` | `itp_part_trace_reader_iter_free` | code-source |
| `evidence:itp:partition-trace-iterator:writer-free` | `Fontes/partition_trace_iterator.c:142` | `itp_part_trace_writer_iter_free` | code-source |
| `evidence:itp:partition-trace-iterator:thread` | `Includes/itp/partition_trace_iterator.h:63` | `null` | code-header |
| `evidence:itp:data-trace-iterator:new` | `Fontes/data_trace_iterator.c:55` | `itp_data_trace_reader_iter_new` | code-source |
| `evidence:itp:data-trace-iterator:reader-fields` | `Fontes/data_trace_iterator.c:9` | `_itp_data_trace_reader_iter` | code-source |
| `evidence:itp:data-trace-iterator:writer-fields` | `Fontes/data_trace_iterator.c:16` | `_itp_data_trace_writer_iter` | code-source |
| `evidence:itp:data-trace-iterator:reader-free` | `Fontes/data_trace_iterator.c:73` | `itp_data_trace_reader_iter_free` | code-source |
| `evidence:itp:data-trace-iterator:writer-free` | `Fontes/data_trace_iterator.c:170` | `itp_data_trace_writer_iter_free` | code-source |
| `evidence:itp:data-trace-iterator:next` | `Fontes/data_trace_iterator.c:177` | `itp_data_trace_writer_iter_next` | code-source |
| `evidence:itp:data-trace-iterator:null-error` | `Includes/itp/data_trace_iterator.h:144` | `null` | code-header |
| `evidence:itp:data-trace-iterator:thread` | `Includes/itp/data_trace_iterator.h:14` | `null` | code-header |
| `evidence:itp:errors:macros` | `Fontes/config.h:56` | `ITP_LOG_RESULT` | code-header |
| `evidence:itp:api:constant-aaxfilt-word` | `Includes/itp/default_words.h:143` | `AAXFILT_WORD` | code-header |
| `evidence:itp:api:constant-aaxslop-word` | `Includes/itp/default_words.h:144` | `AAXSLOP_WORD` | code-header |
| `evidence:itp:api:constant-access-random` | `Includes/itp/configuration.h:29` | `ACCESS_RANDOM` | code-header |
| `evidence:itp:api:constant-access-sequential` | `Includes/itp/configuration.h:28` | `ACCESS_SEQUENTIAL` | code-header |
| `evidence:itp:api:constant-access-stream` | `Includes/itp/configuration.h:30` | `ACCESS_STREAM` | code-header |
| `evidence:itp:api:constant-access-unknown` | `Includes/itp/configuration.h:27` | `ACCESS_UNKNOWN` | code-header |
| `evidence:itp:api:constant-amp-norm-word` | `Includes/itp/default_words.h:192` | `AMP_NORM_WORD` | code-header |
| `evidence:itp:api:constant-aoffset-word` | `Includes/itp/default_words.h:170` | `AOFFSET_WORD` | code-header |
| `evidence:itp:api:constant-cdp-elev-word` | `Includes/itp/default_words.h:188` | `CDP_ELEV_WORD` | code-header |
| `evidence:itp:api:constant-cdp-nfld-word` | `Includes/itp/default_words.h:169` | `CDP_NFLD_WORD` | code-header |
| `evidence:itp:api:constant-cdp-sloc-word` | `Includes/itp/default_words.h:191` | `CDP_SLOC_WORD` | code-header |
| `evidence:itp:api:constant-cdp-word` | `Includes/itp/default_words.h:156` | `CDP_WORD` | code-header |
| `evidence:itp:api:constant-cdp-xd-word` | `Includes/itp/default_words.h:186` | `CDP_XD_WORD` | code-header |
| `evidence:itp:api:constant-cdp-yd-word` | `Includes/itp/default_words.h:187` | `CDP_YD_WORD` | code-header |
| `evidence:itp:api:constant-chan-word` | `Includes/itp/default_words.h:166` | `CHAN_WORD` | code-header |
| `evidence:itp:api:constant-datrec-word` | `Includes/itp/default_words.h:139` | `DATREC_WORD` | code-header |
| `evidence:itp:api:constant-depth-word` | `Includes/itp/default_words.h:174` | `DEPTH_WORD` | code-header |
| `evidence:itp:api:constant-dim-word` | `Includes/itp/default_words.h:125` | `DIM_WORD` | code-header |
| `evidence:itp:api:constant-domain-word` | `Includes/itp/default_words.h:133` | `DOMAIN_WORD` | code-header |
| `evidence:itp:api:constant-double` | `Includes/itp/word.h:44` | `DOUBLE` | code-header |
| `evidence:itp:api:constant-earlyg-word` | `Includes/itp/default_words.h:142` | `EARLYG_WORD` | code-header |
| `evidence:itp:api:constant-end-ens-word` | `Includes/itp/default_words.h:193` | `END_ENS_WORD` | code-header |
| `evidence:itp:api:constant-error-existing` | `Includes/itp/data.h:25` | `ERROR_EXISTING` | code-header |
| `evidence:itp:api:constant-fb-pick-word` | `Includes/itp/default_words.h:215` | `FB_PICK_WORD` | code-header |
| `evidence:itp:api:constant-ffid-word` | `Includes/itp/default_words.h:165` | `FFID_WORD` | code-header |
| `evidence:itp:api:constant-float` | `Includes/itp/word.h:42` | `FLOAT` | code-header |
| `evidence:itp:api:constant-fnl-stat-word` | `Includes/itp/default_words.h:199` | `FNL_STAT_WORD` | code-header |
| `evidence:itp:api:constant-freqxh-word` | `Includes/itp/default_words.h:148` | `FREQXH_WORD` | code-header |
| `evidence:itp:api:constant-freqxl-word` | `Includes/itp/default_words.h:147` | `FREQXL_WORD` | code-header |
| `evidence:itp:api:constant-freqxn-word` | `Includes/itp/default_words.h:145` | `FREQXN_WORD` | code-header |
| `evidence:itp:api:constant-fxhslop-word` | `Includes/itp/default_words.h:150` | `FXHSLOP_WORD` | code-header |
| `evidence:itp:api:constant-fxlslop-word` | `Includes/itp/default_words.h:149` | `FXLSLOP_WORD` | code-header |
| `evidence:itp:api:constant-fxnslop-word` | `Includes/itp/default_words.h:146` | `FXNSLOP_WORD` | code-header |
| `evidence:itp:api:constant-gainx-word` | `Includes/itp/default_words.h:140` | `GAINX_WORD` | code-header |
| `evidence:itp:api:constant-ignore-existing` | `Includes/itp/data.h:27` | `IGNORE_EXISTING` | code-header |
| `evidence:itp:api:constant-iline-no-word` | `Includes/itp/default_words.h:189` | `ILINE_NO_WORD` | code-header |
| `evidence:itp:api:constant-integer` | `Includes/itp/word.h:41` | `INTEGER` | code-header |
| `evidence:itp:api:constant-itp-dim-2d` | `Includes/itp/default_words.h:24` | `ITP_DIM_2D` | code-header |
| `evidence:itp:api:constant-itp-dim-3d` | `Includes/itp/default_words.h:27` | `ITP_DIM_3D` | code-header |
| `evidence:itp:api:constant-itp-domain-depth` | `Includes/itp/default_words.h:83` | `ITP_DOMAIN_DEPTH` | code-header |
| `evidence:itp:api:constant-itp-domain-fk` | `Includes/itp/default_words.h:71` | `ITP_DOMAIN_FK` | code-header |
| `evidence:itp:api:constant-itp-domain-flexed` | `Includes/itp/default_words.h:89` | `ITP_DOMAIN_FLEXED` | code-header |
| `evidence:itp:api:constant-itp-domain-ft` | `Includes/itp/default_words.h:68` | `ITP_DOMAIN_FT` | code-header |
| `evidence:itp:api:constant-itp-domain-fx` | `Includes/itp/default_words.h:65` | `ITP_DOMAIN_FX` | code-header |
| `evidence:itp:api:constant-itp-domain-mbt` | `Includes/itp/default_words.h:80` | `ITP_DOMAIN_MBT` | code-header |
| `evidence:itp:api:constant-itp-domain-semb` | `Includes/itp/default_words.h:77` | `ITP_DOMAIN_SEMB` | code-header |
| `evidence:itp:api:constant-itp-domain-taup` | `Includes/itp/default_words.h:74` | `ITP_DOMAIN_TAUP` | code-header |
| `evidence:itp:api:constant-itp-domain-tslice` | `Includes/itp/default_words.h:86` | `ITP_DOMAIN_TSLICE` | code-header |
| `evidence:itp:api:constant-itp-domain-tx` | `Includes/itp/default_words.h:62` | `ITP_DOMAIN_TX` | code-header |
| `evidence:itp:api:constant-itp-domain-unknown` | `Includes/itp/default_words.h:59` | `ITP_DOMAIN_UNKNOWN` | code-header |
| `evidence:itp:api:constant-itp-last-segment-marker-data` | `Includes/itp/configuration.h:53` | `ITP_LAST_SEGMENT_MARKER_DATA` | code-header |
| `evidence:itp:api:constant-itp-last-segment-marker-none` | `Includes/itp/configuration.h:51` | `ITP_LAST_SEGMENT_MARKER_NONE` | code-header |
| `evidence:itp:api:constant-itp-last-segment-marker-part` | `Includes/itp/configuration.h:52` | `ITP_LAST_SEGMENT_MARKER_PART` | code-header |
| `evidence:itp:api:constant-itp-max-sort` | `Includes/itp/descriptor.h:29` | `ITP_MAX_SORT` | code-header |
| `evidence:itp:api:constant-itp-max-word-desc-size` | `Includes/itp/word.h:36` | `ITP_MAX_WORD_DESC_SIZE` | code-header |
| `evidence:itp:api:constant-itp-max-word-key-size` | `Includes/itp/word.h:30` | `ITP_MAX_WORD_KEY_SIZE` | code-header |
| `evidence:itp:api:constant-itp-record-header` | `Includes/itp/descriptor.h:36` | `ITP_RECORD_HEADER` | code-header |
| `evidence:itp:api:constant-itp-record-samples` | `Includes/itp/descriptor.h:35` | `ITP_RECORD_SAMPLES` | code-header |
| `evidence:itp:api:constant-itp-record-sort` | `Includes/itp/descriptor.h:37` | `ITP_RECORD_SORT` | code-header |
| `evidence:itp:api:constant-itp-result-data-mkdir-error` | `Includes/itp/result.h:59` | `ITP_RESULT_DATA_MKDIR_ERROR` | code-header |
| `evidence:itp:api:constant-itp-result-data-rmdir-error` | `Includes/itp/result.h:60` | `ITP_RESULT_DATA_RMDIR_ERROR` | code-header |
| `evidence:itp:api:constant-itp-result-dir-error` | `Includes/itp/result.h:58` | `ITP_RESULT_DIR_ERROR` | code-header |
| `evidence:itp:api:constant-itp-result-empty-data` | `Includes/itp/result.h:41` | `ITP_RESULT_EMPTY_DATA` | code-header |
| `evidence:itp:api:constant-itp-result-empty-partition` | `Includes/itp/result.h:40` | `ITP_RESULT_EMPTY_PARTITION` | code-header |
| `evidence:itp:api:constant-itp-result-empty-segment` | `Includes/itp/result.h:64` | `ITP_RESULT_EMPTY_SEGMENT` | code-header |
| `evidence:itp:api:constant-itp-result-error` | `Includes/itp/result.h:19` | `ITP_RESULT_ERROR` | code-header |
| `evidence:itp:api:constant-itp-result-error-crc` | `Includes/itp/result.h:20` | `ITP_RESULT_ERROR_CRC` | code-header |
| `evidence:itp:api:constant-itp-result-file-open-error` | `Includes/itp/result.h:24` | `ITP_RESULT_FILE_OPEN_ERROR` | code-header |
| `evidence:itp:api:constant-itp-result-file-read-error` | `Includes/itp/result.h:26` | `ITP_RESULT_FILE_READ_ERROR` | code-header |
| `evidence:itp:api:constant-itp-result-file-write-error` | `Includes/itp/result.h:25` | `ITP_RESULT_FILE_WRITE_ERROR` | code-header |
| `evidence:itp:api:constant-itp-result-invalid-operation` | `Includes/itp/result.h:42` | `ITP_RESULT_INVALID_OPERATION` | code-header |
| `evidence:itp:api:constant-itp-result-invalid-pos` | `Includes/itp/result.h:33` | `ITP_RESULT_INVALID_POS` | code-header |
| `evidence:itp:api:constant-itp-result-last-value` | `Includes/itp/result.h:67` | `ITP_RESULT_LAST_VALUE` | code-header |
| `evidence:itp:api:constant-itp-result-missing-segment-file` | `Includes/itp/result.h:36` | `ITP_RESULT_MISSING_SEGMENT_FILE` | code-header |
| `evidence:itp:api:constant-itp-result-msg` | `Includes/itp/result.h:70` | `ITP_RESULT_MSG` | code-header |
| `evidence:itp:api:constant-itp-result-no-header` | `Includes/itp/result.h:34` | `ITP_RESULT_NO_HEADER` | code-header |
| `evidence:itp:api:constant-itp-result-no-memory` | `Includes/itp/result.h:23` | `ITP_RESULT_NO_MEMORY` | code-header |
| `evidence:itp:api:constant-itp-result-no-sort` | `Includes/itp/result.h:35` | `ITP_RESULT_NO_SORT` | code-header |
| `evidence:itp:api:constant-itp-result-ok` | `Includes/itp/result.h:18` | `ITP_RESULT_OK` | code-header |
| `evidence:itp:api:constant-itp-result-partition-mkdir-error` | `Includes/itp/result.h:57` | `ITP_RESULT_PARTITION_MKDIR_ERROR` | code-header |
| `evidence:itp:api:constant-itp-result-path-not-found` | `Includes/itp/result.h:21` | `ITP_RESULT_PATH_NOT_FOUND` | code-header |
| `evidence:itp:api:constant-itp-result-path-too-long` | `Includes/itp/result.h:43` | `ITP_RESULT_PATH_TOO_LONG` | code-header |
| `evidence:itp:api:constant-itp-result-pipe-eot` | `Includes/itp/result.h:61` | `ITP_RESULT_PIPE_EOT` | code-header |
| `evidence:itp:api:constant-itp-result-pipe-unexpected-bytes-read` | `Includes/itp/result.h:62` | `ITP_RESULT_PIPE_UNEXPECTED_BYTES_READ` | code-header |
| `evidence:itp:api:constant-itp-result-pipe-unexpected-first-signal` | `Includes/itp/result.h:63` | `ITP_RESULT_PIPE_UNEXPECTED_FIRST_SIGNAL` | code-header |
| `evidence:itp:api:constant-itp-result-premature-eof` | `Includes/itp/result.h:27` | `ITP_RESULT_PREMATURE_EOF` | code-header |
| `evidence:itp:api:constant-itp-result-section-not-found` | `Includes/itp/result.h:22` | `ITP_RESULT_SECTION_NOT_FOUND` | code-header |
| `evidence:itp:api:constant-itp-result-word-change-nskeys` | `Includes/itp/result.h:55` | `ITP_RESULT_WORD_CHANGE_NSKEYS` | code-header |
| `evidence:itp:api:constant-itp-result-word-del-man` | `Includes/itp/result.h:49` | `ITP_RESULT_WORD_DEL_MAN` | code-header |
| `evidence:itp:api:constant-itp-result-word-del-sort` | `Includes/itp/result.h:56` | `ITP_RESULT_WORD_DEL_SORT` | code-header |
| `evidence:itp:api:constant-itp-result-word-exists` | `Includes/itp/result.h:46` | `ITP_RESULT_WORD_EXISTS` | code-header |
| `evidence:itp:api:constant-itp-result-word-incomplete` | `Includes/itp/result.h:50` | `ITP_RESULT_WORD_INCOMPLETE` | code-header |
| `evidence:itp:api:constant-itp-result-word-invalid-index` | `Includes/itp/result.h:44` | `ITP_RESULT_WORD_INVALID_INDEX` | code-header |
| `evidence:itp:api:constant-itp-result-word-invalid-type` | `Includes/itp/result.h:45` | `ITP_RESULT_WORD_INVALID_TYPE` | code-header |
| `evidence:itp:api:constant-itp-result-word-isnot-std` | `Includes/itp/result.h:48` | `ITP_RESULT_WORD_ISNOT_STD` | code-header |
| `evidence:itp:api:constant-itp-result-word-is-std` | `Includes/itp/result.h:47` | `ITP_RESULT_WORD_IS_STD` | code-header |
| `evidence:itp:api:constant-itp-result-word-max-words` | `Includes/itp/result.h:52` | `ITP_RESULT_WORD_MAX_WORDS` | code-header |
| `evidence:itp:api:constant-itp-result-word-not-found` | `Includes/itp/result.h:54` | `ITP_RESULT_WORD_NOT_FOUND` | code-header |
| `evidence:itp:api:constant-itp-result-word-no-words` | `Includes/itp/result.h:53` | `ITP_RESULT_WORD_NO_WORDS` | code-header |
| `evidence:itp:api:constant-itp-result-word-wrong-chars` | `Includes/itp/result.h:51` | `ITP_RESULT_WORD_WRONG_CHARS` | code-header |
| `evidence:itp:api:constant-itp-result-wrong-close` | `Includes/itp/result.h:39` | `ITP_RESULT_WRONG_CLOSE` | code-header |
| `evidence:itp:api:constant-itp-result-wrong-format` | `Includes/itp/result.h:28` | `ITP_RESULT_WRONG_FORMAT` | code-header |
| `evidence:itp:api:constant-itp-result-wrong-narqs` | `Includes/itp/result.h:37` | `ITP_RESULT_WRONG_NARQS` | code-header |
| `evidence:itp:api:constant-itp-result-wrong-partition` | `Includes/itp/result.h:31` | `ITP_RESULT_WRONG_PARTITION` | code-header |
| `evidence:itp:api:constant-itp-result-wrong-revision` | `Includes/itp/result.h:30` | `ITP_RESULT_WRONG_REVISION` | code-header |
| `evidence:itp:api:constant-itp-result-wrong-segment` | `Includes/itp/result.h:32` | `ITP_RESULT_WRONG_SEGMENT` | code-header |
| `evidence:itp:api:constant-itp-result-wrong-tamreg` | `Includes/itp/result.h:38` | `ITP_RESULT_WRONG_TAMREG` | code-header |
| `evidence:itp:api:constant-itp-result-wrong-version` | `Includes/itp/result.h:29` | `ITP_RESULT_WRONG_VERSION` | code-header |
| `evidence:itp:api:constant-itp-sealand-land` | `Includes/itp/default_words.h:32` | `ITP_SEALAND_LAND` | code-header |
| `evidence:itp:api:constant-itp-sealand-sea` | `Includes/itp/default_words.h:35` | `ITP_SEALAND_SEA` | code-header |
| `evidence:itp:api:constant-itp-stack-pos` | `Includes/itp/default_words.h:43` | `ITP_STACK_POS` | code-header |
| `evidence:itp:api:constant-itp-stack-pre` | `Includes/itp/default_words.h:40` | `ITP_STACK_PRE` | code-header |
| `evidence:itp:api:constant-itp-trc-type-dead` | `Includes/itp/default_words.h:99` | `ITP_TRC_TYPE_DEAD` | code-header |
| `evidence:itp:api:constant-itp-trc-type-dummy` | `Includes/itp/default_words.h:102` | `ITP_TRC_TYPE_DUMMY` | code-header |
| `evidence:itp:api:constant-itp-trc-type-live` | `Includes/itp/default_words.h:96` | `ITP_TRC_TYPE_LIVE` | code-header |
| `evidence:itp:api:constant-itp-trc-type-sweep` | `Includes/itp/default_words.h:111` | `ITP_TRC_TYPE_SWEEP` | code-header |
| `evidence:itp:api:constant-itp-trc-type-tbreak` | `Includes/itp/default_words.h:105` | `ITP_TRC_TYPE_TBREAK` | code-header |
| `evidence:itp:api:constant-itp-trc-type-timing` | `Includes/itp/default_words.h:114` | `ITP_TRC_TYPE_TIMING` | code-header |
| `evidence:itp:api:constant-itp-trc-type-uphole` | `Includes/itp/default_words.h:108` | `ITP_TRC_TYPE_UPHOLE` | code-header |
| `evidence:itp:api:constant-itp-trc-type-wbreak` | `Includes/itp/default_words.h:117` | `ITP_TRC_TYPE_WBREAK` | code-header |
| `evidence:itp:api:constant-itp-unit-ft` | `Includes/itp/default_words.h:48` | `ITP_UNIT_FT` | code-header |
| `evidence:itp:api:constant-itp-unit-met` | `Includes/itp/default_words.h:54` | `ITP_UNIT_MET` | code-header |
| `evidence:itp:api:constant-itp-unit-secarc` | `Includes/itp/default_words.h:51` | `ITP_UNIT_SECARC` | code-header |
| `evidence:itp:api:constant-len-surg-word` | `Includes/itp/default_words.h:194` | `LEN_SURG_WORD` | code-header |
| `evidence:itp:api:constant-line-no-word` | `Includes/itp/default_words.h:195` | `LINE_NO_WORD` | code-header |
| `evidence:itp:api:constant-long` | `Includes/itp/word.h:43` | `LONG` | code-header |
| `evidence:itp:api:constant-maxdtr-word` | `Includes/itp/default_words.h:126` | `MAXDTR_WORD` | code-header |
| `evidence:itp:api:constant-mode-read` | `Includes/itp/configuration.h:22` | `MODE_READ` | code-header |
| `evidence:itp:api:constant-mode-unknown` | `Includes/itp/configuration.h:20` | `MODE_UNKNOWN` | code-header |
| `evidence:itp:api:constant-mode-write` | `Includes/itp/configuration.h:21` | `MODE_WRITE` | code-header |
| `evidence:itp:api:constant-na-stat-word` | `Includes/itp/default_words.h:182` | `NA_STAT_WORD` | code-header |
| `evidence:itp:api:constant-nchans-word` | `Includes/itp/default_words.h:200` | `NCHANS_WORD` | code-header |
| `evidence:itp:api:constant-nmo-stat-word` | `Includes/itp/default_words.h:201` | `NMO_STAT_WORD` | code-header |
| `evidence:itp:api:constant-nskeys-word` | `Includes/itp/default_words.h:127` | `NSKEYS_WORD` | code-header |
| `evidence:itp:api:constant-numsmp-word` | `Includes/itp/default_words.h:128` | `NUMSMP_WORD` | code-header |
| `evidence:itp:api:constant-n-datum-word` | `Includes/itp/default_words.h:183` | `N_DATUM_WORD` | code-header |
| `evidence:itp:api:constant-ofb-cntr-word` | `Includes/itp/default_words.h:202` | `OFB_CNTR_WORD` | code-header |
| `evidence:itp:api:constant-ofb-no-word` | `Includes/itp/default_words.h:203` | `OFB_NO_WORD` | code-header |
| `evidence:itp:api:constant-offset-word` | `Includes/itp/default_words.h:171` | `OFFSET_WORD` | code-header |
| `evidence:itp:api:constant-overwrite-existing` | `Includes/itp/data.h:26` | `OVERWRITE_EXISTING` | code-header |
| `evidence:itp:api:constant-prexamp-word` | `Includes/itp/default_words.h:141` | `PREXAMP_WORD` | code-header |
| `evidence:itp:api:constant-rec-dep-word` | `Includes/itp/default_words.h:204` | `REC_DEP_WORD` | code-header |
| `evidence:itp:api:constant-rec-elev-word` | `Includes/itp/default_words.h:172` | `REC_ELEV_WORD` | code-header |
| `evidence:itp:api:constant-rec-h2od-word` | `Includes/itp/default_words.h:176` | `REC_H2OD_WORD` | code-header |
| `evidence:itp:api:constant-rec-nfld-word` | `Includes/itp/default_words.h:205` | `REC_NFLD_WORD` | code-header |
| `evidence:itp:api:constant-rec-sloc-word` | `Includes/itp/default_words.h:206` | `REC_SLOC_WORD` | code-header |
| `evidence:itp:api:constant-rec-stat-word` | `Includes/itp/default_words.h:179` | `REC_STAT_WORD` | code-header |
| `evidence:itp:api:constant-rec-xd-word` | `Includes/itp/default_words.h:212` | `REC_XD_WORD` | code-header |
| `evidence:itp:api:constant-rec-yd-word` | `Includes/itp/default_words.h:213` | `REC_YD_WORD` | code-header |
| `evidence:itp:api:constant-r-line-word` | `Includes/itp/default_words.h:207` | `R_LINE_WORD` | code-header |
| `evidence:itp:api:constant-samprat-word` | `Includes/itp/default_words.h:129` | `SAMPRAT_WORD` | code-header |
| `evidence:itp:api:constant-sealand-word` | `Includes/itp/default_words.h:130` | `SEALAND_WORD` | code-header |
| `evidence:itp:api:constant-seqno-word` | `Includes/itp/default_words.h:168` | `SEQNO_WORD` | code-header |
| `evidence:itp:api:constant-skewstat-word` | `Includes/itp/default_words.h:196` | `SKEWSTAT_WORD` | code-header |
| `evidence:itp:api:constant-source-word` | `Includes/itp/default_words.h:167` | `SOURCE_WORD` | code-header |
| `evidence:itp:api:constant-sou-elev-word` | `Includes/itp/default_words.h:173` | `SOU_ELEV_WORD` | code-header |
| `evidence:itp:api:constant-sou-h2od-word` | `Includes/itp/default_words.h:175` | `SOU_H2OD_WORD` | code-header |
| `evidence:itp:api:constant-sou-sloc-word` | `Includes/itp/default_words.h:208` | `SOU_SLOC_WORD` | code-header |
| `evidence:itp:api:constant-sou-stat-word` | `Includes/itp/default_words.h:178` | `SOU_STAT_WORD` | code-header |
| `evidence:itp:api:constant-sou-xd-word` | `Includes/itp/default_words.h:210` | `SOU_XD_WORD` | code-header |
| `evidence:itp:api:constant-sou-yd-word` | `Includes/itp/default_words.h:211` | `SOU_YD_WORD` | code-header |
| `evidence:itp:api:constant-srf-sloc-word` | `Includes/itp/default_words.h:209` | `SRF_SLOC_WORD` | code-header |
| `evidence:itp:api:constant-sr-azim-word` | `Includes/itp/default_words.h:214` | `SR_AZIM_WORD` | code-header |
| `evidence:itp:api:constant-stack-word` | `Includes/itp/default_words.h:131` | `STACK_WORD` | code-header |
| `evidence:itp:api:constant-s-line-word` | `Includes/itp/default_words.h:216` | `S_LINE_WORD` | code-header |
| `evidence:itp:api:constant-tape-t0-word` | `Includes/itp/default_words.h:181` | `TAPE_T0_WORD` | code-header |
| `evidence:itp:api:constant-tfull-e-word` | `Includes/itp/default_words.h:197` | `TFULL_E_WORD` | code-header |
| `evidence:itp:api:constant-tfull-s-word` | `Includes/itp/default_words.h:185` | `TFULL_S_WORD` | code-header |
| `evidence:itp:api:constant-tlive-e-word` | `Includes/itp/default_words.h:198` | `TLIVE_E_WORD` | code-header |
| `evidence:itp:api:constant-tlive-s-word` | `Includes/itp/default_words.h:184` | `TLIVE_S_WORD` | code-header |
| `evidence:itp:api:constant-tot-stat-word` | `Includes/itp/default_words.h:180` | `TOT_STAT_WORD` | code-header |
| `evidence:itp:api:constant-traceno-word` | `Includes/itp/default_words.h:164` | `TRACENO_WORD` | code-header |
| `evidence:itp:api:constant-trc-type-word` | `Includes/itp/default_words.h:157` | `TRC_TYPE_WORD` | code-header |
| `evidence:itp:api:constant-tr-fold-word` | `Includes/itp/default_words.h:158` | `TR_FOLD_WORD` | code-header |
| `evidence:itp:api:constant-unit-word` | `Includes/itp/default_words.h:132` | `UNIT_WORD` | code-header |
| `evidence:itp:api:constant-uphole-word` | `Includes/itp/default_words.h:177` | `UPHOLE_WORD` | code-header |
| `evidence:itp:api:constant-wb-time-word` | `Includes/itp/default_words.h:217` | `WB_TIME_WORD` | code-header |
| `evidence:itp:api:constant-word-type-unknown` | `Includes/itp/word.h:40` | `WORD_TYPE_UNKNOWN` | code-header |
| `evidence:itp:api:constant-xline-no-word` | `Includes/itp/default_words.h:190` | `XLINE_NO_WORD` | code-header |
| `evidence:itp:api:type-itp-config-access-mode-t` | `Includes/itp/configuration.h:31` | `itp_config_access_mode_t` | code-header |
| `evidence:itp:api:c-itp-config-build` | `Includes/itp/configuration.h:56` | `itp_config_build` | code-header |
| `evidence:itp:api:type-itp-config-open-mode-t` | `Includes/itp/configuration.h:23` | `itp_config_open_mode_t` | code-header |
| `evidence:itp:api:type-itp-config-tolerancy-t` | `Includes/itp/configuration.h:37` | `itp_config_tolerancy_t` | code-header |
| `evidence:itp:api:type-itp-configuration-t` | `Includes/itp/configuration.h:45` | `itp_configuration_t` | code-header |
| `evidence:itp:api:c-itp-data-close` | `Includes/itp/data.h:69` | `itp_data_close` | code-header |
| `evidence:itp:api:c-itp-data-create` | `Includes/itp/data.h:46` | `itp_data_create` | code-header |
| `evidence:itp:api:type-itp-data-create-behavior` | `Includes/itp/data.h:24` | `itp_data_create_behavior` | code-header |
| `evidence:itp:api:c-itp-data-find-global-word` | `Includes/itp/data.h:189` | `itp_data_find_global_word` | code-header |
| `evidence:itp:api:c-itp-data-find-header-word` | `Includes/itp/data.h:170` | `itp_data_find_header_word` | code-header |
| `evidence:itp:api:c-itp-data-find-sort-word` | `Includes/itp/data.h:207` | `itp_data_find_sort_word` | code-header |
| `evidence:itp:api:c-itp-data-get-configuration` | `Includes/itp/data.h:90` | `itp_data_get_configuration` | code-header |
| `evidence:itp:api:c-itp-data-get-descriptor` | `Includes/itp/data.h:82` | `itp_data_get_descriptor` | code-header |
| `evidence:itp:api:c-itp-data-get-global-word` | `Includes/itp/data.h:198` | `itp_data_get_global_word` | code-header |
| `evidence:itp:api:c-itp-data-get-global-word-value` | `Includes/itp/data.h:236` | `itp_data_get_global_word_value` | code-header |
| `evidence:itp:api:c-itp-data-get-header-word` | `Includes/itp/data.h:179` | `itp_data_get_header_word` | code-header |
| `evidence:itp:api:c-itp-data-get-max-regs` | `Includes/itp/data.h:293` | `itp_data_get_max_regs` | code-header |
| `evidence:itp:api:c-itp-data-get-partition-count` | `Includes/itp/data.h:74` | `itp_data_get_partition_count` | code-header |
| `evidence:itp:api:c-itp-data-get-record-size` | `Includes/itp/data.h:261` | `itp_data_get_record_size` | code-header |
| `evidence:itp:api:c-itp-data-get-revision` | `Includes/itp/data.h:160` | `itp_data_get_revision` | code-header |
| `evidence:itp:api:c-itp-data-get-sort-word` | `Includes/itp/data.h:216` | `itp_data_get_sort_word` | code-header |
| `evidence:itp:api:c-itp-data-get-sort-words` | `Includes/itp/data.h:226` | `itp_data_get_sort_words` | code-header |
| `evidence:itp:api:c-itp-data-get-version` | `Includes/itp/data.h:152` | `itp_data_get_version` | code-header |
| `evidence:itp:api:c-itp-data-has-record-kind` | `Includes/itp/data.h:281` | `itp_data_has_record_kind` | code-header |
| `evidence:itp:api:c-itp-data-is-complete` | `Includes/itp/data.h:310` | `itp_data_is_complete` | code-header |
| `evidence:itp:api:c-itp-data-is-empty` | `Includes/itp/data.h:111` | `itp_data_is_empty` | code-header |
| `evidence:itp:api:c-itp-data-is-pipe` | `Includes/itp/data.h:102` | `itp_data_is_pipe` | code-header |
| `evidence:itp:api:c-itp-data-open` | `Includes/itp/data.h:63` | `itp_data_open` | code-header |
| `evidence:itp:api:c-itp-data-read-pipe` | `Includes/itp/data.h:126` | `itp_data_read_pipe` | code-header |
| `evidence:itp:api:c-itp-data-record-new` | `Includes/itp/data.h:272` | `itp_data_record_new` | code-header |
| `evidence:itp:api:c-itp-data-set-global-word-value` | `Includes/itp/data.h:246` | `itp_data_set_global_word_value` | code-header |
| `evidence:itp:api:type-itp-data-t` | `Includes/itp/data.h:22` | `itp_data_t` | code-header |
| `evidence:itp:api:type-itp-data-trace-reader-iter` | `Includes/itp/data_trace_iterator.h:36` | `itp_data_trace_reader_iter` | code-header |
| `evidence:itp:api:c-itp-data-trace-reader-iter-free` | `Includes/itp/data_trace_iterator.h:60` | `itp_data_trace_reader_iter_free` | code-header |
| `evidence:itp:api:c-itp-data-trace-reader-iter-get` | `Includes/itp/data_trace_iterator.h:107` | `itp_data_trace_reader_iter_get` | code-header |
| `evidence:itp:api:c-itp-data-trace-reader-iter-get-partition` | `Includes/itp/data_trace_iterator.h:93` | `itp_data_trace_reader_iter_get_partition` | code-header |
| `evidence:itp:api:c-itp-data-trace-reader-iter-get-partition-trace` | `Includes/itp/data_trace_iterator.h:100` | `itp_data_trace_reader_iter_get_partition_trace` | code-header |
| `evidence:itp:api:c-itp-data-trace-reader-iter-new` | `Includes/itp/data_trace_iterator.h:53` | `itp_data_trace_reader_iter_new` | code-header |
| `evidence:itp:api:c-itp-data-trace-reader-iter-next` | `Includes/itp/data_trace_iterator.h:79` | `itp_data_trace_reader_iter_next` | code-header |
| `evidence:itp:api:c-itp-data-trace-reader-iter-position` | `Includes/itp/data_trace_iterator.h:84` | `itp_data_trace_reader_iter_position` | code-header |
| `evidence:itp:api:c-itp-data-trace-reader-iter-reset` | `Includes/itp/data_trace_iterator.h:69` | `itp_data_trace_reader_iter_reset` | code-header |
| `evidence:itp:api:type-itp-data-trace-writer-iter` | `Includes/itp/data_trace_iterator.h:37` | `itp_data_trace_writer_iter` | code-header |
| `evidence:itp:api:c-itp-data-trace-writer-iter-free` | `Includes/itp/data_trace_iterator.h:133` | `itp_data_trace_writer_iter_free` | code-header |
| `evidence:itp:api:c-itp-data-trace-writer-iter-get` | `Includes/itp/data_trace_iterator.h:172` | `itp_data_trace_writer_iter_get` | code-header |
| `evidence:itp:api:c-itp-data-trace-writer-iter-get-partition` | `Includes/itp/data_trace_iterator.h:158` | `itp_data_trace_writer_iter_get_partition` | code-header |
| `evidence:itp:api:c-itp-data-trace-writer-iter-get-partition-trace` | `Includes/itp/data_trace_iterator.h:165` | `itp_data_trace_writer_iter_get_partition_trace` | code-header |
| `evidence:itp:api:c-itp-data-trace-writer-iter-new` | `Includes/itp/data_trace_iterator.h:121` | `itp_data_trace_writer_iter_new` | code-header |
| `evidence:itp:api:c-itp-data-trace-writer-iter-next` | `Includes/itp/data_trace_iterator.h:146` | `itp_data_trace_writer_iter_next` | code-header |
| `evidence:itp:api:c-itp-data-trace-writer-iter-position` | `Includes/itp/data_trace_iterator.h:151` | `itp_data_trace_writer_iter_position` | code-header |
| `evidence:itp:api:c-itp-data-write-pipe` | `Includes/itp/data.h:138` | `itp_data_write_pipe` | code-header |
| `evidence:itp:api:c-itp-descriptor-add-global-word` | `Includes/itp/descriptor.h:233` | `itp_descriptor_add_global_word` | code-header |
| `evidence:itp:api:c-itp-descriptor-add-global-word-std` | `Includes/itp/descriptor.h:289` | `itp_descriptor_add_global_word_std` | code-header |
| `evidence:itp:api:c-itp-descriptor-add-header-word` | `Includes/itp/descriptor.h:254` | `itp_descriptor_add_header_word` | code-header |
| `evidence:itp:api:c-itp-descriptor-add-header-word-std` | `Includes/itp/descriptor.h:306` | `itp_descriptor_add_header_word_std` | code-header |
| `evidence:itp:api:c-itp-descriptor-add-sort-word` | `Includes/itp/descriptor.h:272` | `itp_descriptor_add_sort_word` | code-header |
| `evidence:itp:api:c-itp-descriptor-calculate-min-max` | `Includes/itp/descriptor.h:425` | `itp_descriptor_calculate_min_max` | code-header |
| `evidence:itp:api:c-itp-descriptor-copy` | `Includes/itp/descriptor.h:76` | `itp_descriptor_copy` | code-header |
| `evidence:itp:api:c-itp-descriptor-del-global-word` | `Includes/itp/descriptor.h:364` | `itp_descriptor_del_global_word` | code-header |
| `evidence:itp:api:c-itp-descriptor-del-header-word` | `Includes/itp/descriptor.h:377` | `itp_descriptor_del_header_word` | code-header |
| `evidence:itp:api:c-itp-descriptor-del-sort-word` | `Includes/itp/descriptor.h:389` | `itp_descriptor_del_sort_word` | code-header |
| `evidence:itp:api:c-itp-descriptor-find-global-word` | `Includes/itp/descriptor.h:140` | `itp_descriptor_find_global_word` | code-header |
| `evidence:itp:api:c-itp-descriptor-find-header-word` | `Includes/itp/descriptor.h:121` | `itp_descriptor_find_header_word` | code-header |
| `evidence:itp:api:c-itp-descriptor-find-sort-word` | `Includes/itp/descriptor.h:158` | `itp_descriptor_find_sort_word` | code-header |
| `evidence:itp:api:c-itp-descriptor-free` | `Includes/itp/descriptor.h:95` | `itp_descriptor_free` | code-header |
| `evidence:itp:api:c-itp-descriptor-get-global-word` | `Includes/itp/descriptor.h:149` | `itp_descriptor_get_global_word` | code-header |
| `evidence:itp:api:c-itp-descriptor-get-global-word-count` | `Includes/itp/descriptor.h:471` | `itp_descriptor_get_global_word_count` | code-header |
| `evidence:itp:api:c-itp-descriptor-get-global-word-value` | `Includes/itp/descriptor.h:407` | `itp_descriptor_get_global_word_value` | code-header |
| `evidence:itp:api:c-itp-descriptor-get-header-word` | `Includes/itp/descriptor.h:130` | `itp_descriptor_get_header_word` | code-header |
| `evidence:itp:api:c-itp-descriptor-get-header-word-count` | `Includes/itp/descriptor.h:478` | `itp_descriptor_get_header_word_count` | code-header |
| `evidence:itp:api:c-itp-descriptor-get-max-regs` | `Includes/itp/descriptor.h:448` | `itp_descriptor_get_max_regs` | code-header |
| `evidence:itp:api:c-itp-descriptor-get-record-size` | `Includes/itp/descriptor.h:192` | `itp_descriptor_get_record_size` | code-header |
| `evidence:itp:api:c-itp-descriptor-get-revision` | `Includes/itp/descriptor.h:111` | `itp_descriptor_get_revision` | code-header |
| `evidence:itp:api:c-itp-descriptor-get-sort-word` | `Includes/itp/descriptor.h:167` | `itp_descriptor_get_sort_word` | code-header |
| `evidence:itp:api:c-itp-descriptor-get-sort-word-count` | `Includes/itp/descriptor.h:485` | `itp_descriptor_get_sort_word_count` | code-header |
| `evidence:itp:api:c-itp-descriptor-get-sort-words` | `Includes/itp/descriptor.h:177` | `itp_descriptor_get_sort_words` | code-header |
| `evidence:itp:api:c-itp-descriptor-get-version` | `Includes/itp/descriptor.h:103` | `itp_descriptor_get_version` | code-header |
| `evidence:itp:api:c-itp-descriptor-has-record-kind` | `Includes/itp/descriptor.h:212` | `itp_descriptor_has_record_kind` | code-header |
| `evidence:itp:api:c-itp-descriptor-is-global-man` | `Includes/itp/descriptor.h:339` | `itp_descriptor_is_global_man` | code-header |
| `evidence:itp:api:c-itp-descriptor-is-global-std` | `Includes/itp/descriptor.h:317` | `itp_descriptor_is_global_std` | code-header |
| `evidence:itp:api:c-itp-descriptor-is-header-man` | `Includes/itp/descriptor.h:351` | `itp_descriptor_is_header_man` | code-header |
| `evidence:itp:api:c-itp-descriptor-is-header-std` | `Includes/itp/descriptor.h:328` | `itp_descriptor_is_header_std` | code-header |
| `evidence:itp:api:c-itp-descriptor-is-pipe` | `Includes/itp/descriptor.h:464` | `itp_descriptor_is_pipe` | code-header |
| `evidence:itp:api:c-itp-descriptor-iter-global-word` | `Includes/itp/descriptor.h:505` | `itp_descriptor_iter_global_word` | code-header |
| `evidence:itp:api:c-itp-descriptor-iter-header-word` | `Includes/itp/descriptor.h:524` | `itp_descriptor_iter_header_word` | code-header |
| `evidence:itp:api:c-itp-descriptor-iter-sort-word` | `Includes/itp/descriptor.h:543` | `itp_descriptor_iter_sort_word` | code-header |
| `evidence:itp:api:c-itp-descriptor-load` | `Includes/itp/descriptor.h:63` | `itp_descriptor_load` | code-header |
| `evidence:itp:api:c-itp-descriptor-new` | `Includes/itp/descriptor.h:53` | `itp_descriptor_new` | code-header |
| `evidence:itp:api:c-itp-descriptor-record-new` | `Includes/itp/descriptor.h:203` | `itp_descriptor_record_new` | code-header |
| `evidence:itp:api:c-itp-descriptor-save` | `Includes/itp/descriptor.h:85` | `itp_descriptor_save` | code-header |
| `evidence:itp:api:c-itp-descriptor-set-global-word-value` | `Includes/itp/descriptor.h:398` | `itp_descriptor_set_global_word_value` | code-header |
| `evidence:itp:api:c-itp-descriptor-set-pipe` | `Includes/itp/descriptor.h:456` | `itp_descriptor_set_pipe` | code-header |
| `evidence:itp:api:type-itp-descriptor-t` | `Includes/itp/descriptor.h:43` | `itp_descriptor_t` | code-header |
| `evidence:itp:api:type-itp-last-segment-marker` | `Includes/itp/configuration.h:50` | `itp_last_segment_marker` | code-header |
| `evidence:itp:api:c-itp-log-result` | `Includes/itp/result.h:83` | `itp_log_result` | code-header |
| `evidence:itp:api:type-itp-part-reader-iter` | `Includes/itp/partition_iterator.h:83` | `itp_part_reader_iter` | code-header |
| `evidence:itp:api:c-itp-part-reader-iter-detach` | `Includes/itp/partition_iterator.h:160` | `itp_part_reader_iter_detach` | code-header |
| `evidence:itp:api:c-itp-part-reader-iter-free` | `Includes/itp/partition_iterator.h:109` | `itp_part_reader_iter_free` | code-header |
| `evidence:itp:api:c-itp-part-reader-iter-get` | `Includes/itp/partition_iterator.h:149` | `itp_part_reader_iter_get` | code-header |
| `evidence:itp:api:c-itp-part-reader-iter-new` | `Includes/itp/partition_iterator.h:100` | `itp_part_reader_iter_new` | code-header |
| `evidence:itp:api:c-itp-part-reader-iter-next` | `Includes/itp/partition_iterator.h:131` | `itp_part_reader_iter_next` | code-header |
| `evidence:itp:api:c-itp-part-reader-iter-position` | `Includes/itp/partition_iterator.h:139` | `itp_part_reader_iter_position` | code-header |
| `evidence:itp:api:c-itp-part-reader-iter-reset` | `Includes/itp/partition_iterator.h:118` | `itp_part_reader_iter_reset` | code-header |
| `evidence:itp:api:type-itp-part-trace-reader-iter` | `Includes/itp/partition_trace_iterator.h:86` | `itp_part_trace_reader_iter` | code-header |
| `evidence:itp:api:c-itp-part-trace-reader-iter-free` | `Includes/itp/partition_trace_iterator.h:102` | `itp_part_trace_reader_iter_free` | code-header |
| `evidence:itp:api:c-itp-part-trace-reader-iter-get` | `Includes/itp/partition_trace_iterator.h:162` | `itp_part_trace_reader_iter_get` | code-header |
| `evidence:itp:api:c-itp-part-trace-reader-iter-get-segment` | `Includes/itp/partition_trace_iterator.h:142` | `itp_part_trace_reader_iter_get_segment` | code-header |
| `evidence:itp:api:c-itp-part-trace-reader-iter-new` | `Includes/itp/partition_trace_iterator.h:95` | `itp_part_trace_reader_iter_new` | code-header |
| `evidence:itp:api:c-itp-part-trace-reader-iter-next` | `Includes/itp/partition_trace_iterator.h:118` | `itp_part_trace_reader_iter_next` | code-header |
| `evidence:itp:api:c-itp-part-trace-reader-iter-position` | `Includes/itp/partition_trace_iterator.h:123` | `itp_part_trace_reader_iter_position` | code-header |
| `evidence:itp:api:c-itp-part-trace-reader-iter-reset` | `Includes/itp/partition_trace_iterator.h:109` | `itp_part_trace_reader_iter_reset` | code-header |
| `evidence:itp:api:type-itp-part-trace-writer-iter` | `Includes/itp/partition_trace_iterator.h:87` | `itp_part_trace_writer_iter` | code-header |
| `evidence:itp:api:c-itp-part-trace-writer-iter-free` | `Includes/itp/partition_trace_iterator.h:189` | `itp_part_trace_writer_iter_free` | code-header |
| `evidence:itp:api:c-itp-part-trace-writer-iter-get` | `Includes/itp/partition_trace_iterator.h:216` | `itp_part_trace_writer_iter_get` | code-header |
| `evidence:itp:api:c-itp-part-trace-writer-iter-get-segment` | `Includes/itp/partition_trace_iterator.h:211` | `itp_part_trace_writer_iter_get_segment` | code-header |
| `evidence:itp:api:c-itp-part-trace-writer-iter-is-full` | `Includes/itp/partition_trace_iterator.h:221` | `itp_part_trace_writer_iter_is_full` | code-header |
| `evidence:itp:api:c-itp-part-trace-writer-iter-new` | `Includes/itp/partition_trace_iterator.h:179` | `itp_part_trace_writer_iter_new` | code-header |
| `evidence:itp:api:c-itp-part-trace-writer-iter-next` | `Includes/itp/partition_trace_iterator.h:201` | `itp_part_trace_writer_iter_next` | code-header |
| `evidence:itp:api:c-itp-part-trace-writer-iter-position` | `Includes/itp/partition_trace_iterator.h:206` | `itp_part_trace_writer_iter_position` | code-header |
| `evidence:itp:api:type-itp-part-writer-iter` | `Includes/itp/partition_iterator.h:84` | `itp_part_writer_iter` | code-header |
| `evidence:itp:api:c-itp-part-writer-iter-detach` | `Includes/itp/partition_iterator.h:220` | `itp_part_writer_iter_detach` | code-header |
| `evidence:itp:api:c-itp-part-writer-iter-free` | `Includes/itp/partition_iterator.h:185` | `itp_part_writer_iter_free` | code-header |
| `evidence:itp:api:c-itp-part-writer-iter-get` | `Includes/itp/partition_iterator.h:210` | `itp_part_writer_iter_get` | code-header |
| `evidence:itp:api:c-itp-part-writer-iter-new` | `Includes/itp/partition_iterator.h:176` | `itp_part_writer_iter_new` | code-header |
| `evidence:itp:api:c-itp-part-writer-iter-next` | `Includes/itp/partition_iterator.h:195` | `itp_part_writer_iter_next` | code-header |
| `evidence:itp:api:c-itp-part-writer-iter-position` | `Includes/itp/partition_iterator.h:202` | `itp_part_writer_iter_position` | code-header |
| `evidence:itp:api:c-itp-partition-close` | `Includes/itp/partition.h:43` | `itp_partition_close` | code-header |
| `evidence:itp:api:c-itp-partition-get-min-max-record` | `Includes/itp/partition.h:124` | `itp_partition_get_min_max_record` | code-header |
| `evidence:itp:api:c-itp-partition-get-record-count` | `Includes/itp/partition.h:84` | `itp_partition_get_record_count` | code-header |
| `evidence:itp:api:c-itp-partition-get-record-counts` | `Includes/itp/partition.h:99` | `itp_partition_get_record_counts` | code-header |
| `evidence:itp:api:c-itp-partition-is-complete` | `Includes/itp/partition.h:145` | `itp_partition_is_complete` | code-header |
| `evidence:itp:api:c-itp-partition-is-last` | `Includes/itp/partition.h:71` | `itp_partition_is_last` | code-header |
| `evidence:itp:api:c-itp-partition-open` | `Includes/itp/partition.h:36` | `itp_partition_open` | code-header |
| `evidence:itp:api:c-itp-partition-remove` | `Includes/itp/partition.h:133` | `itp_partition_remove` | code-header |
| `evidence:itp:api:c-itp-partition-segment-count` | `Includes/itp/partition.h:58` | `itp_partition_segment_count` | code-header |
| `evidence:itp:api:type-itp-partition-t` | `Includes/itp/partition.h:27` | `itp_partition_t` | code-header |
| `evidence:itp:api:type-itp-record-kind` | `Includes/itp/descriptor.h:34` | `itp_record_kind` | code-header |
| `evidence:itp:api:type-itp-result-t` | `Includes/itp/result.h:68` | `itp_result_t` | code-header |
| `evidence:itp:api:type-itp-seg-reader-iter` | `Includes/itp/segment_iterator.h:87` | `itp_seg_reader_iter` | code-header |
| `evidence:itp:api:c-itp-seg-reader-iter-detach` | `Includes/itp/segment_iterator.h:169` | `itp_seg_reader_iter_detach` | code-header |
| `evidence:itp:api:c-itp-seg-reader-iter-free` | `Includes/itp/segment_iterator.h:115` | `itp_seg_reader_iter_free` | code-header |
| `evidence:itp:api:c-itp-seg-reader-iter-get` | `Includes/itp/segment_iterator.h:158` | `itp_seg_reader_iter_get` | code-header |
| `evidence:itp:api:c-itp-seg-reader-iter-new` | `Includes/itp/segment_iterator.h:104` | `itp_seg_reader_iter_new` | code-header |
| `evidence:itp:api:c-itp-seg-reader-iter-next` | `Includes/itp/segment_iterator.h:139` | `itp_seg_reader_iter_next` | code-header |
| `evidence:itp:api:c-itp-seg-reader-iter-position` | `Includes/itp/segment_iterator.h:147` | `itp_seg_reader_iter_position` | code-header |
| `evidence:itp:api:c-itp-seg-reader-iter-reset` | `Includes/itp/segment_iterator.h:124` | `itp_seg_reader_iter_reset` | code-header |
| `evidence:itp:api:type-itp-seg-trace-reader-iter` | `Includes/itp/segment_trace_iterator.h:84` | `itp_seg_trace_reader_iter` | code-header |
| `evidence:itp:api:c-itp-seg-trace-reader-iter-free` | `Includes/itp/segment_trace_iterator.h:109` | `itp_seg_trace_reader_iter_free` | code-header |
| `evidence:itp:api:c-itp-seg-trace-reader-iter-get` | `Includes/itp/segment_trace_iterator.h:136` | `itp_seg_trace_reader_iter_get` | code-header |
| `evidence:itp:api:c-itp-seg-trace-reader-iter-get-trace` | `Includes/itp/segment_trace_iterator.h:157` | `itp_seg_trace_reader_iter_get_trace` | code-header |
| `evidence:itp:api:c-itp-seg-trace-reader-iter-new` | `Includes/itp/segment_trace_iterator.h:100` | `itp_seg_trace_reader_iter_new` | code-header |
| `evidence:itp:api:c-itp-seg-trace-reader-iter-next` | `Includes/itp/segment_trace_iterator.h:128` | `itp_seg_trace_reader_iter_next` | code-header |
| `evidence:itp:api:c-itp-seg-trace-reader-iter-reset` | `Includes/itp/segment_trace_iterator.h:118` | `itp_seg_trace_reader_iter_reset` | code-header |
| `evidence:itp:api:type-itp-seg-trace-writer-iter` | `Includes/itp/segment_trace_iterator.h:85` | `itp_seg_trace_writer_iter` | code-header |
| `evidence:itp:api:c-itp-seg-trace-writer-iter-free` | `Includes/itp/segment_trace_iterator.h:189` | `itp_seg_trace_writer_iter_free` | code-header |
| `evidence:itp:api:c-itp-seg-trace-writer-iter-get` | `Includes/itp/segment_trace_iterator.h:209` | `itp_seg_trace_writer_iter_get` | code-header |
| `evidence:itp:api:c-itp-seg-trace-writer-iter-is-full` | `Includes/itp/segment_trace_iterator.h:242` | `itp_seg_trace_writer_iter_is_full` | code-header |
| `evidence:itp:api:c-itp-seg-trace-writer-iter-new` | `Includes/itp/segment_trace_iterator.h:178` | `itp_seg_trace_writer_iter_new` | code-header |
| `evidence:itp:api:c-itp-seg-trace-writer-iter-next` | `Includes/itp/segment_trace_iterator.h:201` | `itp_seg_trace_writer_iter_next` | code-header |
| `evidence:itp:api:c-itp-seg-trace-writer-iter-set-trace` | `Includes/itp/segment_trace_iterator.h:231` | `itp_seg_trace_writer_iter_set_trace` | code-header |
| `evidence:itp:api:type-itp-seg-writer-iter` | `Includes/itp/segment_iterator.h:88` | `itp_seg_writer_iter` | code-header |
| `evidence:itp:api:c-itp-seg-writer-iter-detach` | `Includes/itp/segment_iterator.h:243` | `itp_seg_writer_iter_detach` | code-header |
| `evidence:itp:api:c-itp-seg-writer-iter-free` | `Includes/itp/segment_iterator.h:198` | `itp_seg_writer_iter_free` | code-header |
| `evidence:itp:api:c-itp-seg-writer-iter-get` | `Includes/itp/segment_iterator.h:232` | `itp_seg_writer_iter_get` | code-header |
| `evidence:itp:api:c-itp-seg-writer-iter-new` | `Includes/itp/segment_iterator.h:185` | `itp_seg_writer_iter_new` | code-header |
| `evidence:itp:api:c-itp-seg-writer-iter-next` | `Includes/itp/segment_iterator.h:214` | `itp_seg_writer_iter_next` | code-header |
| `evidence:itp:api:c-itp-seg-writer-iter-position` | `Includes/itp/segment_iterator.h:222` | `itp_seg_writer_iter_position` | code-header |
| `evidence:itp:api:c-itp-segment-close-read` | `Includes/itp/segment.h:42` | `itp_segment_close_read` | code-header |
| `evidence:itp:api:c-itp-segment-close-write` | `Includes/itp/segment.h:50` | `itp_segment_close_write` | code-header |
| `evidence:itp:api:c-itp-segment-get-last-marker` | `Includes/itp/segment.h:79` | `itp_segment_get_last_marker` | code-header |
| `evidence:itp:api:c-itp-segment-get-max-record` | `Includes/itp/segment.h:178` | `itp_segment_get_max_record` | code-header |
| `evidence:itp:api:c-itp-segment-get-min-record` | `Includes/itp/segment.h:169` | `itp_segment_get_min_record` | code-header |
| `evidence:itp:api:c-itp-segment-get-record` | `Includes/itp/segment.h:102` | `itp_segment_get_record` | code-header |
| `evidence:itp:api:c-itp-segment-get-record-count` | `Includes/itp/segment.h:89` | `itp_segment_get_record_count` | code-header |
| `evidence:itp:api:c-itp-segment-get-records` | `Includes/itp/segment.h:159` | `itp_segment_get_records` | code-header |
| `evidence:itp:api:c-itp-segment-get-size` | `Includes/itp/segment.h:235` | `itp_segment_get_size` | code-header |
| `evidence:itp:api:c-itp-segment-is-full` | `Includes/itp/segment.h:226` | `itp_segment_is_full` | code-header |
| `evidence:itp:api:c-itp-segment-is-last` | `Includes/itp/segment.h:61` | `itp_segment_is_last` | code-header |
| `evidence:itp:api:c-itp-segment-is-last-partition` | `Includes/itp/segment.h:71` | `itp_segment_is_last_partition` | code-header |
| `evidence:itp:api:c-itp-segment-open` | `Includes/itp/segment.h:35` | `itp_segment_open` | code-header |
| `evidence:itp:api:c-itp-segment-pread-record` | `Includes/itp/segment.h:127` | `itp_segment_pread_record` | code-header |
| `evidence:itp:api:type-itp-segment-t` | `Includes/itp/segment.h:27` | `itp_segment_t` | code-header |
| `evidence:itp:api:c-itp-segment-write-trace` | `Includes/itp/segment.h:189` | `itp_segment_write_trace` | code-header |
| `evidence:itp:api:c-itp-segment-write-traces` | `Includes/itp/segment.h:217` | `itp_segment_write_traces` | code-header |
| `evidence:itp:api:type-itp-types` | `Includes/itp/word.h:45` | `itp_types` | code-header |
| `evidence:itp:api:c-itp-value-cmp` | `Includes/itp/word.h:152` | `itp_value_cmp` | code-header |
| `evidence:itp:api:c-itp-value-from-double` | `Includes/itp/word.h:258` | `itp_value_from_double` | code-header |
| `evidence:itp:api:c-itp-value-from-float` | `Includes/itp/word.h:246` | `itp_value_from_float` | code-header |
| `evidence:itp:api:c-itp-value-from-int` | `Includes/itp/word.h:222` | `itp_value_from_int` | code-header |
| `evidence:itp:api:c-itp-value-from-long` | `Includes/itp/word.h:234` | `itp_value_from_long` | code-header |
| `evidence:itp:api:c-itp-value-from-type` | `Includes/itp/word.h:287` | `itp_value_from_type` | code-header |
| `evidence:itp:api:type-itp-value-t` | `Includes/itp/word.h:55` | `itp_value_t` | code-header |
| `evidence:itp:api:c-itp-value-to-double` | `Includes/itp/word.h:204` | `itp_value_to_double` | code-header |
| `evidence:itp:api:c-itp-value-to-float` | `Includes/itp/word.h:189` | `itp_value_to_float` | code-header |
| `evidence:itp:api:c-itp-value-to-int` | `Includes/itp/word.h:159` | `itp_value_to_int` | code-header |
| `evidence:itp:api:c-itp-value-to-long` | `Includes/itp/word.h:174` | `itp_value_to_long` | code-header |
| `evidence:itp:api:c-itp-value-to-type` | `Includes/itp/word.h:317` | `itp_value_to_type` | code-header |
| `evidence:itp:api:c-itp-word-copy` | `Includes/itp/word.h:102` | `itp_word_copy` | code-header |
| `evidence:itp:api:c-itp-word-get-header-word-value` | `Includes/itp/word.h:117` | `itp_word_get_header_word_value` | code-header |
| `evidence:itp:api:c-itp-word-is-global-man` | `Includes/itp/word.h:86` | `itp_word_is_global_man` | code-header |
| `evidence:itp:api:c-itp-word-is-global-std` | `Includes/itp/word.h:72` | `itp_word_is_global_std` | code-header |
| `evidence:itp:api:c-itp-word-is-header-man` | `Includes/itp/word.h:93` | `itp_word_is_header_man` | code-header |
| `evidence:itp:api:c-itp-word-is-header-std` | `Includes/itp/word.h:79` | `itp_word_is_header_std` | code-header |
| `evidence:itp:api:c-itp-word-set-header-word-value` | `Includes/itp/word.h:133` | `itp_word_set_header_word_value` | code-header |
| `evidence:itp:api:type-itp-word-t` | `Includes/itp/word.h:64` | `itp_word_t` | code-header |
| `evidence:itp:api:binding-module-itp-result` | `Fontes/itp_result.i:1` | `itp_result` | binding |
| `evidence:itp:api:binding-module-itp-word` | `Fontes/itp_word.i:1` | `itp_word` | binding |
| `evidence:itp:api:binding-module-itp-configuration` | `Fontes/itp_configuration.i:1` | `itp_configuration` | binding |
| `evidence:itp:api:binding-module-itp-descriptor` | `Fontes/itp_descriptor.i:1` | `itp_descriptor` | binding |
| `evidence:itp:api:binding-module-itp-data` | `Fontes/itp_data.i:1` | `itp_data` | binding |
| `evidence:itp:api:binding-module-itp-partition` | `Fontes/itp_partition.i:1` | `itp_partition` | binding |
| `evidence:itp:api:binding-module-itp-segment` | `Fontes/itp_segment.i:1` | `itp_segment` | binding |
| `evidence:itp:api:binding-itp-word-get-header-value-int` | `Fontes/itp_word.i:90` | `itp_word_get_header_value_int` | binding |
| `evidence:itp:api:binding-itp-word-get-header-value-long` | `Fontes/itp_word.i:90` | `itp_word_get_header_value_long` | binding |
| `evidence:itp:api:binding-itp-word-get-header-value-float` | `Fontes/itp_word.i:91` | `itp_word_get_header_value_float` | binding |
| `evidence:itp:api:binding-itp-word-get-header-value-double` | `Fontes/itp_word.i:91` | `itp_word_get_header_value_double` | binding |
| `evidence:itp:api:binding-itp-word-set-header-value-int` | `Fontes/itp_word.i:95` | `itp_word_set_header_value_int` | binding |
| `evidence:itp:api:binding-itp-word-set-header-value-long` | `Fontes/itp_word.i:95` | `itp_word_set_header_value_long` | binding |
| `evidence:itp:api:binding-itp-word-set-header-value-float` | `Fontes/itp_word.i:96` | `itp_word_set_header_value_float` | binding |
| `evidence:itp:api:binding-itp-word-set-header-value-double` | `Fontes/itp_word.i:96` | `itp_word_set_header_value_double` | binding |
| `evidence:itp:api:binding-itp-descriptor-get-global-word-value-int` | `Fontes/itp_descriptor.i:76` | `itp_descriptor_get_global_word_value_int` | binding |
| `evidence:itp:api:binding-itp-descriptor-get-global-word-value-long` | `Fontes/itp_descriptor.i:76` | `itp_descriptor_get_global_word_value_long` | binding |
| `evidence:itp:api:binding-itp-descriptor-get-global-word-value-float` | `Fontes/itp_descriptor.i:77` | `itp_descriptor_get_global_word_value_float` | binding |
| `evidence:itp:api:binding-itp-descriptor-get-global-word-value-double` | `Fontes/itp_descriptor.i:77` | `itp_descriptor_get_global_word_value_double` | binding |
| `evidence:itp:api:binding-itp-descriptor-set-global-word-value-int` | `Fontes/itp_descriptor.i:81` | `itp_descriptor_set_global_word_value_int` | binding |
| `evidence:itp:api:binding-itp-descriptor-set-global-word-value-long` | `Fontes/itp_descriptor.i:81` | `itp_descriptor_set_global_word_value_long` | binding |
| `evidence:itp:api:binding-itp-descriptor-set-global-word-value-float` | `Fontes/itp_descriptor.i:82` | `itp_descriptor_set_global_word_value_float` | binding |
| `evidence:itp:api:binding-itp-descriptor-set-global-word-value-double` | `Fontes/itp_descriptor.i:82` | `itp_descriptor_set_global_word_value_double` | binding |
| `evidence:itp:api:binding-itp-word-get-header-value` | `Fontes/itp_word.i:87` | `itp_word_get_header_value` | binding |
| `evidence:itp:api:binding-itp-word-set-header-value` | `Fontes/itp_word.i:87` | `itp_word_set_header_value` | binding |
| `evidence:itp:api:binding-itp-descriptor-get-global-word-value` | `Fontes/itp_descriptor.i:73` | `itp_descriptor_get_global_word_value` | binding |
| `evidence:itp:api:binding-itp-descriptor-set-global-word-value` | `Fontes/itp_descriptor.i:73` | `itp_descriptor_set_global_word_value` | binding |
| `evidence:itp:api:binding-itp-unknown` | `Fontes/itp_word.i:22` | `ITP_UNKNOWN` | binding |
| `evidence:itp:api:binding-itp-int32` | `Fontes/itp_word.i:23` | `ITP_INT32` | binding |
| `evidence:itp:api:binding-itp-fp32` | `Fontes/itp_word.i:24` | `ITP_FP32` | binding |
| `evidence:itp:api:binding-itp-int64` | `Fontes/itp_word.i:25` | `ITP_INT64` | binding |
| `evidence:itp:api:binding-itp-fp64` | `Fontes/itp_word.i:26` | `ITP_FP64` | binding |
| `evidence:itp:api:binding-word-type-integer` | `Fontes/itp_word.i:35` | `INTEGER` | binding |
| `evidence:itp:api:binding-word-type-float` | `Fontes/itp_word.i:36` | `FLOAT` | binding |
| `evidence:itp:api:binding-word-type-long` | `Fontes/itp_word.i:37` | `LONG` | binding |
| `evidence:itp:api:binding-word-type-double` | `Fontes/itp_word.i:38` | `DOUBLE` | binding |

### Limitations do mapa JSON

- [fato observado] O mapa usa o checkout feat/leitura-posicional em HEAD 595fc12e; não houve diff tracked, havendo untracked de build, e worktrees/PRs alternativos não foram misturados.
- [fato observado] Os .f90 em Includes/itp são saídas geradas ignoradas e ausentes do HEAD; as evidências das APIs Fortran citam os .i geradores e as regras de build, não a presença dessas saídas no HEAD.
- [fato observado] Símbolos globais no arquivo sem declaração nos headers instalados não foram promovidos a public API; include guards e a macro de compatibilidade restrict também ficaram fora das constantes de domínio.
- [fato observado] Iterators podem sinalizar tanto término quanto erro por NULL ou posição 0; o writer de data documenta explicitamente que NULL não distingue os dois casos.
- [inferência] A hierarquia emprestada exige que data e os objetos-pai permaneçam vivos enquanto partitions, segments e iterators aninhados são usados; decorre dos ponteiros internos, não de contagem de referências.
- [questão aberta] Não foi estabelecido contrato de segurança para uso concorrente do mesmo data/segment/tolerant_file, nem para alterar as globais de retry; somente a exclusão por iterator está documentada.
- [questão aberta] Não foi confirmado se leituras posicionais independentes em objetos distintos são seguras em todos os caminhos, especialmente por error_count e configurações compartilhadas no processo.
- [questão aberta] A menção a BaseGeof em README não foi promovida a dependency edge: o código/CMake atuais lidos não apresentaram include ou link correspondente; cabe ao dependency-analyst procurar outros artefatos de build válidos.
- [questão aberta] Não se executou build nem testes neste mapeamento; exportações foram deduzidas de FILE_SET, install e fontes de binding, sem afirmar resultado de runtime.
