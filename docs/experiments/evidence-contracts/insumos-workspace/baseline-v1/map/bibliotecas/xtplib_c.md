# Mapa arquitetural: xtplib_c

Canon: [02-canon.json](../../../production-cell-mapeamento/02-canon.json)

Mapa JSON correspondente: [xtplib_c.map.json](xtplib_c.map.json).

## Identity and coverage

- [fato observado] Projeto `xtplib_c`, checkout selecionado `xtplib_c`, branch `master`, HEAD `8be9a2b1b959f5a1857d015f1e84fed976d425c3` e dirty status clean (`git status --porcelain=v1` vazio). O root commit de identidade é `80a00b0b99671d69c99a6fe25c9c08e3b3ba7bad`, distinto do HEAD (`evidence:xtplib_c:build-root`).
- [fato observado] A biblioteca estática `libxtplib_c.a` usa C11 e exporta oito headers por FILE_SET. Só `xtp_writer_omp.c` recebe flags OpenMP; o build declara `Threads::Threads` como dependência pública (`evidence:xtplib_c:build`, `evidence:xtplib_c:build-make`).
- Cobertura: 18 fontes C de produção agrupadas em 23 módulos, oito public headers, cinco camadas, 163 entradas de public API, 12 objetos de state/ownership, 22 claims de acoplamento e 210 evidências após separar forward declaration e definição de `XTP_Word`.
- O XTP associa a cada partition um diretório `Indice.NNNNNN` com `Descritor`, arquivos `<WORD>.valores` e `<WORD>.indices`; a biblioteca cria, lê e consulta esse formato sem ler os traces sísmicos propriamente ditos (`evidence:xtplib_c:format-constants`, `evidence:xtplib_c:format-descriptor`, `evidence:xtplib_c:legacy-part`).

## Layers and responsibilities

- `public-contract` reúne os oito public headers: APIs legacy/Read/Writer/OpenMP, tipos, códigos de retorno e constantes de formato. A divisão segue a FILE_SET exportada, não apenas a existência de headers privados (`evidence:xtplib_c:build`, `evidence:xtplib_c:api-core`, `evidence:xtplib_c:api-read`).
- `read-paths` inclui os readers legacy e compacto, agregação multi-partition, consultas simples e lexicográficas, ranges, cache lazy e travessia mapeada por buckets (`evidence:xtplib_c:legacy-open`, `evidence:xtplib_c:read-open`, `evidence:xtplib_c:read-query`, `evidence:xtplib_c:read-wordmap`).
- `write-paths` cobre writer in-RAM, external sort com runs e k-way merge, planejamento de memória e o hook OpenMP opcional. Ambos usam o mesmo emissor e visam bytes idênticos para os mesmos tuples (`evidence:xtplib_c:writer-spill`, `evidence:xtplib_c:api-write`, `evidence:xtplib_c:writer-openmp`).
- `format-io` concentra codec nativo, descriptors, paths, leitura em lotes, `mmap`, `XTP_Zones` e dimensionamento de blocos; `build-export` concentra produção estática e dependências de build/link (`evidence:xtplib_c:format-bytes`, `evidence:xtplib_c:io-utils`, `evidence:xtplib_c:zones-types`, `evidence:xtplib_c:build`).
- [inferência] Layers e módulos são agrupamentos de navegação sobre unidades reais de compilação; não representam targets ou namespaces formais adicionais.

## Public API

- Contagem mecânica do mapa: **163 entradas** — 110 functions C, 18 types C e 35 constants C. Include guards e a macro de deprecation não foram contados como API de domínio.
- `XTP.h` declara os tipos concretos legacy, reader agregado e por partition, writer in-RAM, helpers de estimativa/planejamento e contagem de processos do launcher (`evidence:xtplib_c:api-core`).
- `XTP_read.h` é a superfície preferida de leitura: handles opacos, abertura filtrada por words, metadata, lookup por value, ordenação simples, ranges, queries filtradas e saídas AoS/SoA (`evidence:xtplib_c:api-read`).
- `XTP_write.h` declara o writer opaco de external sort, resolução antecipada de words por id, parallel feed e o contrato `XTP_Parallel_For`; `XTP_write_omp.h` oferece o hook pronto e o relatório da equipe efetivamente concedida (`evidence:xtplib_c:api-write`, `evidence:xtplib_c:api-openmp`).
- As duas entradas públicas de `XTP_Word` são o mesmo tipo C, não `xtp_word` versus `xtp_word_t` nem dois namespaces: `type-xtp-word-forward-declaration` cobre `Includes/XTP.h:23`, enquanto `type-xtp-word-definition` cobre o layout completo em `Includes/xtp_types.h:40`. Os símbolos C permanecem `XTP_Word`; somente `api_id` e a evidência correspondente foram diferenciados (`evidence:xtplib_c:type-xtp-word-forward-declaration`, `evidence:xtplib_c:type-xtp-word-definition`).
- Leitura simples localiza values por binary search, carrega indices somente quando necessário e materializa saídas novas para o chamador. `XTP_Index` conserva `(partition, trace)` base 1; as formas lineares convertem para base 0, e as formas SoA podem substituir o vetor de partitions por `const_partition` (`evidence:xtplib_c:read-common`, `evidence:xtplib_c:read-cache`, `evidence:xtplib_c:api-read`).
- Queries filtradas ordenam os planos por seletividade, intersectam candidatos e executam LSD radix sort estável por bucket ids, preservando estabilidade lexicográfica (`evidence:xtplib_c:read-query`, `evidence:xtplib_c:read-radix`).
- Escrita externa usa records de tamanho fixo em buffer limitado, ordena runs e funde por word. Validação de `parallel_for`, parallel feed e contagem fase 1/fase 2 transforma unidades omitidas ou perda de records em erro, não em índice parcial aceito (`evidence:xtplib_c:writer-spill`, `evidence:xtplib_c:writer-parallel`, `evidence:xtplib_c:api-write`).
- [fato observado] Não há bindings Fortran no source/build principal: CMake declara a linguagem, mas `SRCS_F90` está vazio. O probe de compiler-id em `build-review` não integra fontes de produção (`evidence:xtplib_c:build-root`, `evidence:xtplib_c:build-make`).

## Internal modules

- `legacy-reader`, `legacy-part-reader` e `word-tree` mantêm o modelo SGLIB: words por nome, red-black tree de buckets por value, concatenação de partitions e destruição recursiva (`evidence:xtplib_c:legacy-tree`, `evidence:xtplib_c:word-lifecycle`).
- `read-loader` lê descriptors e `.valores`, funde bucket counts linearmente e adia `.indices` até o primeiro uso de cada word. O cache LRU contabiliza entradas anônimas, exclui mappings do teto e nunca descarrega a word que está entrando na consulta atual (`evidence:xtplib_c:read-merge`, `evidence:xtplib_c:read-cache`).
- `read-common` e `read-words` implementam binary search, conversão de posições, metadata, slices AoS/SoA e alocação das respostas; `read-query` planeja filtros e ordenação estável (`evidence:xtplib_c:read-common`, `evidence:xtplib_c:read-query`).
- `read-wordmap` mapeia `.valores` e `.indices` por partition e emite `XTP_Bucket_Run` em ordem de bucket e partition, dispensando materializar a fusão global (`evidence:xtplib_c:read-wordmap`, `evidence:xtplib_c:read-wordmap-types`).
- `read-range` usa `XTP_Zones` para podar partitions, busca as pontas em `.valores`, lê somente a faixa de `.indices` e refaz a fusão por bucket sem popular o cache inteiro (`evidence:xtplib_c:read-range`).
- `writer-core` compartilha descriptor/emitter entre in-RAM e spill; `writer-planning` lê MemTotal e parametriza buffer e async; `writer-openmp` implementa o hook sem o núcleo criar threads para sort/merge (`evidence:xtplib_c:writer-spill`, `evidence:xtplib_c:writer-plan`, `evidence:xtplib_c:writer-openmp`).
- `io-utils`, `properties`, `format-codec`, `zones`, `block-size` e utilitários vendored sustentam os dois lados. A decodificação ocorre em lotes de 65536 itens e paths longos são recusados em vez de truncados (`evidence:xtplib_c:io-utils`, `evidence:xtplib_c:properties`, `evidence:xtplib_c:format-bytes`, `evidence:xtplib_c:zones-write`, `evidence:xtplib_c:block-size`).

## Dependencies

- Direção interna: readers e writers consomem constants/codec/io-utils/properties; o reader compacto chama o cache antes de acessar índices e todos os consumidores de slices compartilham o iterador de buckets (`evidence:xtplib_c:read-cache`, `evidence:xtplib_c:read-wordmap-types`, `evidence:xtplib_c:read-common`).
- O writer spill reutiliza a árvore de words, o formato e a emissão compartilhados com in-RAM. O hook OpenMP depende da API `XTP_Parallel_For` do writer, e não o contrário (`evidence:xtplib_c:writer-spill`, `evidence:xtplib_c:api-write`, `evidence:xtplib_c:writer-openmp`).
- Externo comprovado: runtime C/POSIX, `mmap`, filesystem e Threads; OpenMP é uma dependência do hook e de seus consumidores. A suíte liga OpenMP diretamente e verifica que o núcleo não exige esse runtime (`evidence:xtplib_c:build`, `evidence:xtplib_c:build-tests`, `evidence:xtplib_c:io-mmap`).
- SGLIB é vendored e usado pelo modelo legacy/in-RAM; o Read compacto usa arrays e binary search em vez dessa árvore (`evidence:xtplib_c:sglib`, `evidence:xtplib_c:legacy-tree`, `evidence:xtplib_c:read-types`).
- [fato observado delimitado] Includes, listas de fontes e regras de link analisadas não evidenciam aresta para `itp` ou `tupi`; `itp_path` é nome de parâmetro/campo, não dependência. A direção inversa e consumidores externos ficam para o dependency-analyst/consumer census (`evidence:xtplib_c:build`, `evidence:xtplib_c:build-make`, `evidence:xtplib_c:api-core`).

## Ownership and lifetime

- `XTP_Data` e `XTP_Part` pertencem externamente ao chamador; a biblioteca possui seus arrays e grafos até `xtp_destroy`/`xtp_part_destroy`, que não liberam o struct externo (`evidence:xtplib_c:api-core`, `evidence:xtplib_c:word-lifecycle`).
- `XTP_Read_Data` e `XTP_Read_Part` são alocados pela biblioteca e destruídos pelo chamador. Metadata vive até destroy; caches entram lazy, podem sair por LRU e exigem `munmap`, `free` ou `xtp_word_map_free` conforme a representação (`evidence:xtplib_c:read-types`, `evidence:xtplib_c:read-cache`).
- `XTP_Part_Writer` possui spill state, words e runs. Destroy faz join da thread antes de liberar buffers/words e remove runs inclusive quando write não ocorreu ou falhou (`evidence:xtplib_c:writer-lifecycle`, `evidence:xtplib_c:writer-async`).
- `XTP_Write_Plan` e `XTP_OpenMP_Team_Report` são objetos opacos criados/destruídos por pares próprios e acessados por getters (`evidence:xtplib_c:writer-plan`, `evidence:xtplib_c:writer-openmp`).
- Vetores de resposta pertencem ao chamador e independem do handle após a cópia; `word_names` inclui strings individuais. O par SoA usa `xtp_read_free_soa`, e `partitions == NULL` exige leitura de `const_partition` (`evidence:xtplib_c:api-read`, `evidence:xtplib_c:read-common`).
- `XTP_Bucket_Run` empresta ponteiros da word, enquanto o iterador possui apenas seus cursores. Unload ou destroy da word termina essa referência; `xtp_bucket_iter_free` continua obrigatório (`evidence:xtplib_c:read-wordmap-types`, `evidence:xtplib_c:read-wordmap`).

## State and concurrency

- Handles Read parecem `const` publicamente, mas suas words e `cache_clock` mudam no carregamento lazy. Handles distintos podem operar em paralelo; o mesmo handle exige sincronização externa ou warm-up serial de cada word consultada. Metadata não carrega índices (`evidence:xtplib_c:api-read`, `evidence:xtplib_c:read-cache`).
- `g_cache_limit_memo` memoiza `XTP_READ_CACHE_MAX_BYTES` sem lock, com reset explícito para testes. Mudanças posteriores do ambiente não alteram o teto até invalidação; não houve prova dinâmica de concorrência sobre essa global (`evidence:xtplib_c:read-global`).
- Sort e merge não criam threads. `XTP_Parallel_For` deve executar cada unit exatamente uma vez, terminar tudo antes de retornar e nunca compartilhar um worker entre units simultâneas; a biblioteca detecta omissão, repetição e worker inválido, mas depende do contrato para concorrência do worker (`evidence:xtplib_c:api-write`, `evidence:xtplib_c:writer-parallel`).
- Parallel feed usa slots calculados previamente e thread_id distinto por produtor. A thread criada pela biblioteca limita-se a escrever runs; join fornece a fronteira para obter o código de erro e evitar que state/buffers morram antes dela (`evidence:xtplib_c:writer-spill`, `evidence:xtplib_c:writer-async`).
- Processos podem escrever partitions distintas do mesmo dado, mas não a mesma partition, pois os nomes temporários por word colidem. `XTP_Zones` também é escrito por partition para evitar coordenação (`evidence:xtplib_c:api-write`, `evidence:xtplib_c:zones-types`).

## Coupling and invariants

- Cada `.valores` guarda pares `(double, long long)` ordenados por value; bucket length vem da diferença de offsets, com o último fechado por `totalTracos * 8`. `.indices` contém trace indexes em sequência (`evidence:xtplib_c:format-descriptor`, `evidence:xtplib_c:read-merge`, `evidence:xtplib_c:legacy-part`).
- Codec e mapeamento pressupõem representação nativa de oito bytes, sem byte swap; portanto, formato, spill runs, `XTP_Zones` e `mmap` compartilham o acoplamento à endianness/representação nativa (`evidence:xtplib_c:format-bytes`, `evidence:xtplib_c:read-wordmap`).
- O lookup legacy usa comparator com tolerância `DBL_EPSILON`; external sort impõe P1 e recusa valores distintos próximos o suficiente para tornar essa ordem não reproduzível. Isso evita divergência silenciosa entre os writers (`evidence:xtplib_c:legacy-tree`, `evidence:xtplib_c:writer-spill`).
- Tipos concretos legacy expõem ABI/layout no consumidor; os handles novos opaco/opaque preservam liberdade de evolução interna. A Saída SoA evita o padding de `XTP_Index` sem alterar o contrato antigo (`evidence:xtplib_c:api-types`, `evidence:xtplib_c:api-read`).
- O descriptor é o marcador de índice completo: é removido antes da reescrita; data files e novo descriptor usam nomes parciais e rename. Falha deixa a partition sem descriptor, deliberadamente sem restaurar o anterior (`evidence:xtplib_c:writer-commit`, `evidence:xtplib_c:format-writer`).
- `XTP_Zones` apenas super-aproxima a faixa e continua opcional. Ausência, truncamento do cabeçalho ou versão desconhecida seguem sem poda; o filtro por value continua obrigatório (`evidence:xtplib_c:zones-read`, `evidence:xtplib_c:read-range`).
- Erros operacionais seguem `XTP_RET_CODE`, com classes específicas para allocation, descriptor, I/O, spill e `parallel_for`; fallbacks de `mmap` e `XTP_Zones` são exceções explícitas (`evidence:xtplib_c:api-retcodes`, `evidence:xtplib_c:read-cache`, `evidence:xtplib_c:zones-read`).

## Evidence and limitations

### Classificação

- **Fato observado**: alegações com os identificadores de evidência deste mapa resolvíveis no checkout/HEAD declarados.
- **Inferência**: somente o agrupamento em layers/modules e a fronteira de leitura arquitetural; não houve inferência de novas APIs ou dependências.
- **Questões abertas**: comportamento concorrente não foi testado dinamicamente, consumidores externos/arestas reversas não foram medidos e a resolução global continua sendo responsabilidade do evidence-verifier.
- Não houve build, testes, benchmarks ou análise de corridas nesta tarefa. A cobertura é estática e focalizada em fontes, headers e regras de build.

### Catálogo de evidências deste mapa

Root commit comum: `80a00b0b99671d69c99a6fe25c9c08e3b3ba7bad`; checkout: `xtplib_c`; HEAD declarado: `8be9a2b1b959f5a1857d015f1e84fed976d425c3`. As 210 linhas cumprem `citation`, `symbol` e `source_kind` de `evidence.schema.json`.

| Evidence ID | Citation | Symbol | Source kind |
| --- | --- | --- | --- |
| `evidence:xtplib_c:api-core` | `Includes/XTP.h:42` | `XTP_Data` | code-header |
| `evidence:xtplib_c:api-openmp` | `Includes/XTP_write_omp.h:27` | `XTP_OpenMP_Team_Report` | code-header |
| `evidence:xtplib_c:api-read` | `Includes/XTP_read.h:14` | `XTP_Read_Data` | code-header |
| `evidence:xtplib_c:api-retcodes` | `Includes/xtp_ret_codes.h:8` | `XTP_RET_CODE` | code-header |
| `evidence:xtplib_c:api-types` | `Includes/xtp_types.h:40` | `XTP_Word` | code-header |
| `evidence:xtplib_c:api-word` | `Includes/xtp_word.h:13` | `xtp_word_new` | code-header |
| `evidence:xtplib_c:api-write` | `Includes/XTP_write.h:29` | `XTP_Part_Writer` | code-header |
| `evidence:xtplib_c:api-xtp-bucket-new` | `Includes/xtp_word.h:14` | `xtp_bucket_new` | code-header |
| `evidence:xtplib_c:api-xtp-destroy` | `Includes/XTP.h:86` | `xtp_destroy` | code-header |
| `evidence:xtplib_c:api-xtp-find-or-add-word-value` | `Includes/xtp_word.h:15` | `xtp_find_or_add_word_value` | code-header |
| `evidence:xtplib_c:api-xtp-get-min-max` | `Includes/XTP.h:202` | `xtp_get_min_max` | code-header |
| `evidence:xtplib_c:api-xtp-get-num-word-values` | `Includes/XTP.h:115` | `xtp_get_num_word_values` | code-header |
| `evidence:xtplib_c:api-xtp-get-trace-indexes` | `Includes/XTP.h:102` | `xtp_get_trace_indexes` | code-header |
| `evidence:xtplib_c:api-xtp-get-word-values` | `Includes/XTP.h:128` | `xtp_get_word_values` | code-header |
| `evidence:xtplib_c:api-xtp-get-word-values-map` | `Includes/XTP.h:373` | `xtp_get_word_values_map` | code-header |
| `evidence:xtplib_c:api-xtp-get-words` | `Includes/XTP.h:140` | `xtp_get_words` | code-header |
| `evidence:xtplib_c:api-xtp-has-word` | `Includes/XTP.h:151` | `xtp_has_word` | code-header |
| `evidence:xtplib_c:api-xtp-index-cmp` | `Includes/XTP.h:357` | `xtp_index_cmp` | code-header |
| `evidence:xtplib_c:api-xtp-node-process-count` | `Includes/XTP.h:567` | `xtp_node_process_count` | code-header |
| `evidence:xtplib_c:api-xtp-open` | `Includes/XTP.h:77` | `xtp_open` | code-header |
| `evidence:xtplib_c:api-xtp-openmp-default-workers` | `Includes/XTP_write_omp.h:80` | `xtp_openmp_default_workers` | code-header |
| `evidence:xtplib_c:api-xtp-openmp-parallel-for` | `Includes/XTP_write_omp.h:68` | `xtp_openmp_parallel_for` | code-header |
| `evidence:xtplib_c:api-xtp-openmp-team-report-create` | `Includes/XTP_write_omp.h:37` | `xtp_openmp_team_report_create` | code-header |
| `evidence:xtplib_c:api-xtp-openmp-team-report-destroy` | `Includes/XTP_write_omp.h:40` | `xtp_openmp_team_report_destroy` | code-header |
| `evidence:xtplib_c:api-xtp-openmp-team-report-largest-team` | `Includes/XTP_write_omp.h:52` | `xtp_openmp_team_report_largest_team` | code-header |
| `evidence:xtplib_c:api-xtp-openmp-team-report-oversubscribed-regions` | `Includes/XTP_write_omp.h:61` | `xtp_openmp_team_report_oversubscribed_regions` | code-header |
| `evidence:xtplib_c:api-xtp-openmp-team-report-regions` | `Includes/XTP_write_omp.h:43` | `xtp_openmp_team_report_regions` | code-header |
| `evidence:xtplib_c:api-xtp-openmp-team-report-short-regions` | `Includes/XTP_write_omp.h:46` | `xtp_openmp_team_report_short_regions` | code-header |
| `evidence:xtplib_c:api-xtp-openmp-team-report-smallest-cpu-count` | `Includes/XTP_write_omp.h:56` | `xtp_openmp_team_report_smallest_cpu_count` | code-header |
| `evidence:xtplib_c:api-xtp-openmp-team-report-smallest-team` | `Includes/XTP_write_omp.h:49` | `xtp_openmp_team_report_smallest_team` | code-header |
| `evidence:xtplib_c:api-xtp-part-create` | `Includes/XTP.h:297` | `xtp_part_create` | code-header |
| `evidence:xtplib_c:api-xtp-part-destroy` | `Includes/XTP.h:223` | `xtp_part_destroy` | code-header |
| `evidence:xtplib_c:api-xtp-part-get-min-max` | `Includes/XTP.h:288` | `xtp_part_get_min_max` | code-header |
| `evidence:xtplib_c:api-xtp-part-get-trace-indexes` | `Includes/XTP.h:239` | `xtp_part_get_trace_indexes` | code-header |
| `evidence:xtplib_c:api-xtp-part-get-word-values` | `Includes/XTP.h:252` | `xtp_part_get_word_values` | code-header |
| `evidence:xtplib_c:api-xtp-part-get-words` | `Includes/XTP.h:264` | `xtp_part_get_words` | code-header |
| `evidence:xtplib_c:api-xtp-part-has-word` | `Includes/XTP.h:275` | `xtp_part_has_word` | code-header |
| `evidence:xtplib_c:api-xtp-part-open` | `Includes/XTP.h:214` | `xtp_part_open` | code-header |
| `evidence:xtplib_c:api-xtp-part-read-destroy` | `Includes/XTP_read.h:335` | `xtp_part_read_destroy` | code-header |
| `evidence:xtplib_c:api-xtp-part-read-get-min-max` | `Includes/XTP_read.h:398` | `xtp_part_read_get_min_max` | code-header |
| `evidence:xtplib_c:api-xtp-part-read-get-num-word-values` | `Includes/XTP_read.h:357` | `xtp_part_read_get_num_word_values` | code-header |
| `evidence:xtplib_c:api-xtp-part-read-get-ordered-trace-indexes` | `Includes/XTP_read.h:411` | `xtp_part_read_get_ordered_trace_indexes` | code-header |
| `evidence:xtplib_c:api-xtp-part-read-get-range-trace-indexes` | `Includes/XTP_read.h:426` | `xtp_part_read_get_range_trace_indexes` | code-header |
| `evidence:xtplib_c:api-xtp-part-read-get-trace-indexes` | `Includes/XTP_read.h:348` | `xtp_part_read_get_trace_indexes` | code-header |
| `evidence:xtplib_c:api-xtp-part-read-get-word-values` | `Includes/XTP_read.h:369` | `xtp_part_read_get_word_values` | code-header |
| `evidence:xtplib_c:api-xtp-part-read-get-words` | `Includes/XTP_read.h:380` | `xtp_part_read_get_words` | code-header |
| `evidence:xtplib_c:api-xtp-part-read-has-word` | `Includes/XTP_read.h:388` | `xtp_part_read_has_word` | code-header |
| `evidence:xtplib_c:api-xtp-part-read-open` | `Includes/XTP_read.h:328` | `xtp_part_read_open` | code-header |
| `evidence:xtplib_c:api-xtp-part-read-query-trace-indexes` | `Includes/XTP_read.h:445` | `xtp_part_read_query_trace_indexes` | code-header |
| `evidence:xtplib_c:api-xtp-part-read-traces-len` | `Includes/XTP_read.h:454` | `xtp_part_read_traces_len` | code-header |
| `evidence:xtplib_c:api-xtp-part-set-index` | `Includes/XTP.h:320` | `xtp_part_set_index` | code-header |
| `evidence:xtplib_c:api-xtp-part-set-index-single` | `Includes/XTP.h:349` | `xtp_part_set_index_single` | code-header |
| `evidence:xtplib_c:api-xtp-part-set-min-max` | `Includes/XTP.h:307` | `xtp_part_set_min_max` | code-header |
| `evidence:xtplib_c:api-xtp-part-set-path` | `Includes/XTP.h:328` | `xtp_part_set_path` | code-header |
| `evidence:xtplib_c:api-xtp-part-write` | `Includes/XTP.h:338` | `xtp_part_write` | code-header |
| `evidence:xtplib_c:api-xtp-part-writer-create` | `Includes/XTP_write.h:45` | `xtp_part_writer_create` | code-header |
| `evidence:xtplib_c:api-xtp-part-writer-declare-word` | `Includes/XTP_write.h:209` | `xtp_part_writer_declare_word` | code-header |
| `evidence:xtplib_c:api-xtp-part-writer-declare-word-unchecked` | `Includes/XTP_write.h:216` | `xtp_part_writer_declare_word_unchecked` | code-header |
| `evidence:xtplib_c:api-xtp-part-writer-destroy` | `Includes/XTP_write.h:51` | `xtp_part_writer_destroy` | code-header |
| `evidence:xtplib_c:api-xtp-part-writer-feed-begin` | `Includes/XTP_write.h:276` | `xtp_part_writer_feed_begin` | code-header |
| `evidence:xtplib_c:api-xtp-part-writer-feed-end` | `Includes/XTP_write.h:282` | `xtp_part_writer_feed_end` | code-header |
| `evidence:xtplib_c:api-xtp-part-writer-feed-put` | `Includes/XTP_write.h:279` | `xtp_part_writer_feed_put` | code-header |
| `evidence:xtplib_c:api-xtp-part-writer-feed-round-end` | `Includes/XTP_write.h:281` | `xtp_part_writer_feed_round_end` | code-header |
| `evidence:xtplib_c:api-xtp-part-writer-set-async-runs` | `Includes/XTP_write.h:169` | `xtp_part_writer_set_async_runs` | code-header |
| `evidence:xtplib_c:api-xtp-part-writer-set-index-by-id` | `Includes/XTP_write.h:220` | `xtp_part_writer_set_index_by_id` | code-header |
| `evidence:xtplib_c:api-xtp-part-writer-set-index-single` | `Includes/XTP_write.h:225` | `xtp_part_writer_set_index_single` | code-header |
| `evidence:xtplib_c:api-xtp-part-writer-set-min-max` | `Includes/XTP_write.h:229` | `xtp_part_writer_set_min_max` | code-header |
| `evidence:xtplib_c:api-xtp-part-writer-set-parallel-for` | `Includes/XTP_write.h:136` | `xtp_part_writer_set_parallel_for` | code-header |
| `evidence:xtplib_c:api-xtp-part-writer-use-openmp` | `Includes/XTP_write_omp.h:88` | `xtp_part_writer_use_openmp` | code-header |
| `evidence:xtplib_c:api-xtp-part-writer-write` | `Includes/XTP_write.h:286` | `xtp_part_writer_write` | code-header |
| `evidence:xtplib_c:api-xtp-partition-offset` | `Includes/XTP.h:166` | `xtp_partition_offset` | code-header |
| `evidence:xtplib_c:api-xtp-read-destroy` | `Includes/XTP_read.h:118` | `xtp_read_destroy` | code-header |
| `evidence:xtplib_c:api-xtp-read-estimate-open-mem` | `Includes/XTP_read.h:93` | `xtp_read_estimate_open_mem` | code-header |
| `evidence:xtplib_c:api-xtp-read-estimate-query-mem` | `Includes/XTP_read.h:111` | `xtp_read_estimate_query_mem` | code-header |
| `evidence:xtplib_c:api-xtp-read-free-soa` | `Includes/XTP_read.h:494` | `xtp_read_free_soa` | code-header |
| `evidence:xtplib_c:api-xtp-read-get-min-max` | `Includes/XTP_read.h:181` | `xtp_read_get_min_max` | code-header |
| `evidence:xtplib_c:api-xtp-read-get-num-word-values` | `Includes/XTP_read.h:140` | `xtp_read_get_num_word_values` | code-header |
| `evidence:xtplib_c:api-xtp-read-get-ordered-linear-indexes` | `Includes/XTP_read.h:210` | `xtp_read_get_ordered_linear_indexes` | code-header |
| `evidence:xtplib_c:api-xtp-read-get-ordered-trace-indexes` | `Includes/XTP_read.h:196` | `xtp_read_get_ordered_trace_indexes` | code-header |
| `evidence:xtplib_c:api-xtp-read-get-ordered-trace-indexes-soa` | `Includes/XTP_read.h:524` | `xtp_read_get_ordered_trace_indexes_soa` | code-header |
| `evidence:xtplib_c:api-xtp-read-get-range-linear-indexes` | `Includes/XTP_read.h:244` | `xtp_read_get_range_linear_indexes` | code-header |
| `evidence:xtplib_c:api-xtp-read-get-range-trace-indexes` | `Includes/XTP_read.h:227` | `xtp_read_get_range_trace_indexes` | code-header |
| `evidence:xtplib_c:api-xtp-read-get-range-trace-indexes-soa` | `Includes/XTP_read.h:540` | `xtp_read_get_range_trace_indexes_soa` | code-header |
| `evidence:xtplib_c:api-xtp-read-get-trace-indexes` | `Includes/XTP_read.h:131` | `xtp_read_get_trace_indexes` | code-header |
| `evidence:xtplib_c:api-xtp-read-get-trace-indexes-soa` | `Includes/XTP_read.h:509` | `xtp_read_get_trace_indexes_soa` | code-header |
| `evidence:xtplib_c:api-xtp-read-get-word-values` | `Includes/XTP_read.h:152` | `xtp_read_get_word_values` | code-header |
| `evidence:xtplib_c:api-xtp-read-get-words` | `Includes/XTP_read.h:163` | `xtp_read_get_words` | code-header |
| `evidence:xtplib_c:api-xtp-read-has-word` | `Includes/XTP_read.h:171` | `xtp_read_has_word` | code-header |
| `evidence:xtplib_c:api-xtp-read-open` | `Includes/XTP_read.h:40` | `xtp_read_open` | code-header |
| `evidence:xtplib_c:api-xtp-read-open-words` | `Includes/XTP_read.h:66` | `xtp_read_open_words` | code-header |
| `evidence:xtplib_c:api-xtp-read-partition-offset` | `Includes/XTP_read.h:294` | `xtp_read_partition_offset` | code-header |
| `evidence:xtplib_c:api-xtp-read-query-linear-indexes` | `Includes/XTP_read.h:284` | `xtp_read_query_linear_indexes` | code-header |
| `evidence:xtplib_c:api-xtp-read-query-trace-indexes` | `Includes/XTP_read.h:264` | `xtp_read_query_trace_indexes` | code-header |
| `evidence:xtplib_c:api-xtp-read-traces-len` | `Includes/XTP_read.h:301` | `xtp_read_traces_len` | code-header |
| `evidence:xtplib_c:api-xtp-read-traces-len-part` | `Includes/XTP_read.h:309` | `xtp_read_traces_len_part` | code-header |
| `evidence:xtplib_c:api-xtp-traces-len` | `Includes/XTP.h:177` | `xtp_traces_len` | code-header |
| `evidence:xtplib_c:api-xtp-traces-len-part` | `Includes/XTP.h:189` | `xtp_traces_len_part` | code-header |
| `evidence:xtplib_c:api-xtp-word-get-num-values` | `Includes/xtp_word.h:17` | `xtp_word_get_num_values` | code-header |
| `evidence:xtplib_c:api-xtp-word-get-trace-indexes` | `Includes/xtp_word.h:19` | `xtp_word_get_trace_indexes` | code-header |
| `evidence:xtplib_c:api-xtp-word-get-values` | `Includes/xtp_word.h:18` | `xtp_word_get_values` | code-header |
| `evidence:xtplib_c:api-xtp-word-get-words` | `Includes/xtp_word.h:16` | `xtp_word_get_words` | code-header |
| `evidence:xtplib_c:api-xtp-word-has-word` | `Includes/xtp_word.h:20` | `xtp_word_has_word` | code-header |
| `evidence:xtplib_c:api-xtp-word-list-destroy` | `Includes/xtp_word.h:21` | `xtp_word_list_destroy` | code-header |
| `evidence:xtplib_c:api-xtp-word-new` | `Includes/xtp_word.h:13` | `xtp_word_new` | code-header |
| `evidence:xtplib_c:api-xtp-write-estimate-mem` | `Includes/XTP.h:419` | `xtp_write_estimate_mem` | code-header |
| `evidence:xtplib_c:api-xtp-write-max-spill-buffer` | `Includes/XTP.h:549` | `xtp_write_max_spill_buffer` | code-header |
| `evidence:xtplib_c:api-xtp-write-plan` | `Includes/XTP.h:451` | `xtp_write_plan` | code-header |
| `evidence:xtplib_c:api-xtp-write-plan-async-runs` | `Includes/XTP.h:526` | `xtp_write_plan_async_runs` | code-header |
| `evidence:xtplib_c:api-xtp-write-plan-destroy` | `Includes/XTP.h:461` | `xtp_write_plan_destroy` | code-header |
| `evidence:xtplib_c:api-xtp-write-plan-inram-fits` | `Includes/XTP.h:504` | `xtp_write_plan_inram_fits` | code-header |
| `evidence:xtplib_c:api-xtp-write-plan-inram-peak-bytes` | `Includes/XTP.h:468` | `xtp_write_plan_inram_peak_bytes` | code-header |
| `evidence:xtplib_c:api-xtp-write-plan-node-processes` | `Includes/XTP.h:511` | `xtp_write_plan_node_processes` | code-header |
| `evidence:xtplib_c:api-xtp-write-plan-node-ram-bytes` | `Includes/XTP.h:475` | `xtp_write_plan_node_ram_bytes` | code-header |
| `evidence:xtplib_c:api-xtp-write-plan-recommended-spill-bytes` | `Includes/XTP.h:489` | `xtp_write_plan_recommended_spill_bytes` | code-header |
| `evidence:xtplib_c:api-xtp-write-plan-spill-peak-bytes` | `Includes/XTP.h:496` | `xtp_write_plan_spill_peak_bytes` | code-header |
| `evidence:xtplib_c:api-xtp-write-plan-usable-bytes` | `Includes/XTP.h:482` | `xtp_write_plan_usable_bytes` | code-header |
| `evidence:xtplib_c:api-xtp-write-plan-usable-per-process-bytes` | `Includes/XTP.h:518` | `xtp_write_plan_usable_per_process_bytes` | code-header |
| `evidence:xtplib_c:block-size` | `Fontes/xtp_block_size.c:75` | `xtp_index_block_size` | code-source |
| `evidence:xtplib_c:build` | `Fontes/CMakeLists.txt:35` | `structural` | build |
| `evidence:xtplib_c:build-make` | `Fontes/Makefile.mk:8` | `structural` | build |
| `evidence:xtplib_c:build-root` | `CMakeLists.txt:6` | `xtplib_c` | build |
| `evidence:xtplib_c:build-tests` | `Testes/CMakeLists.txt:43` | `xtp_tests` | build |
| `evidence:xtplib_c:constant-descriptor-file-name` | `Includes/xtp_const.h:15` | `DESCRIPTOR_FILE_NAME` | code-header |
| `evidence:xtplib_c:constant-descriptor-file-path-format` | `Includes/xtp_const.h:17` | `DESCRIPTOR_FILE_PATH_FORMAT` | code-header |
| `evidence:xtplib_c:constant-index-directory-format` | `Includes/xtp_const.h:11` | `INDEX_DIRECTORY_FORMAT` | code-header |
| `evidence:xtplib_c:constant-index-directory-path-format` | `Includes/xtp_const.h:12` | `INDEX_DIRECTORY_PATH_FORMAT` | code-header |
| `evidence:xtplib_c:constant-index-directory-prefix` | `Includes/xtp_const.h:7` | `INDEX_DIRECTORY_PREFIX` | code-header |
| `evidence:xtplib_c:constant-indexes-file-name` | `Includes/xtp_const.h:20` | `INDEXES_FILE_NAME` | code-header |
| `evidence:xtplib_c:constant-indexes-file-path-format` | `Includes/xtp_const.h:23` | `INDEXES_FILE_PATH_FORMAT` | code-header |
| `evidence:xtplib_c:constant-number-of-traces-prop` | `Includes/xtp_const.h:32` | `NUMBER_OF_TRACES_PROP` | code-header |
| `evidence:xtplib_c:constant-number-of-words-prop` | `Includes/xtp_const.h:29` | `NUMBER_OF_WORDS_PROP` | code-header |
| `evidence:xtplib_c:constant-partition-name-prop` | `Includes/xtp_const.h:38` | `PARTITION_NAME_PROP` | code-header |
| `evidence:xtplib_c:constant-values-file-name` | `Includes/xtp_const.h:19` | `VALUES_FILE_NAME` | code-header |
| `evidence:xtplib_c:constant-values-file-path-format` | `Includes/xtp_const.h:22` | `VALUES_FILE_PATH_FORMAT` | code-header |
| `evidence:xtplib_c:constant-version-prop` | `Includes/xtp_const.h:26` | `VERSION_PROP` | code-header |
| `evidence:xtplib_c:constant-word-name-prop` | `Includes/xtp_const.h:35` | `WORD_NAME_PROP` | code-header |
| `evidence:xtplib_c:constant-xtp-err-cannot-create-dir` | `Includes/xtp_ret_codes.h:15` | `XTP_ERR_CANNOT_CREATE_DIR` | code-header |
| `evidence:xtplib_c:constant-xtp-err-invalid-argument` | `Includes/xtp_ret_codes.h:20` | `XTP_ERR_INVALID_ARGUMENT` | code-header |
| `evidence:xtplib_c:constant-xtp-err-invalid-descriptor` | `Includes/xtp_ret_codes.h:19` | `XTP_ERR_INVALID_DESCRIPTOR` | code-header |
| `evidence:xtplib_c:constant-xtp-err-io` | `Includes/xtp_ret_codes.h:14` | `XTP_ERR_IO` | code-header |
| `evidence:xtplib_c:constant-xtp-err-malloc` | `Includes/xtp_ret_codes.h:11` | `XTP_ERR_MALLOC` | code-header |
| `evidence:xtplib_c:constant-xtp-err-parallel-for` | `Includes/xtp_ret_codes.h:29` | `XTP_ERR_PARALLEL_FOR` | code-header |
| `evidence:xtplib_c:constant-xtp-err-spill-corrupt` | `Includes/xtp_ret_codes.h:25` | `XTP_ERR_SPILL_CORRUPT` | code-header |
| `evidence:xtplib_c:constant-xtp-err-spill-dir` | `Includes/xtp_ret_codes.h:23` | `XTP_ERR_SPILL_DIR` | code-header |
| `evidence:xtplib_c:constant-xtp-err-spill-fd-limit` | `Includes/xtp_ret_codes.h:28` | `XTP_ERR_SPILL_FD_LIMIT` | code-header |
| `evidence:xtplib_c:constant-xtp-err-spill-io` | `Includes/xtp_ret_codes.h:24` | `XTP_ERR_SPILL_IO` | code-header |
| `evidence:xtplib_c:constant-xtp-err-spill-p1-violation` | `Includes/xtp_ret_codes.h:26` | `XTP_ERR_SPILL_P1_VIOLATION` | code-header |
| `evidence:xtplib_c:constant-xtp-err-spill-unsupported` | `Includes/xtp_ret_codes.h:27` | `XTP_ERR_SPILL_UNSUPPORTED` | code-header |
| `evidence:xtplib_c:constant-xtp-err-trace-count` | `Includes/xtp_ret_codes.h:17` | `XTP_ERR_TRACE_COUNT` | code-header |
| `evidence:xtplib_c:constant-xtp-err-unsup-version` | `Includes/xtp_ret_codes.h:18` | `XTP_ERR_UNSUP_VERSION` | code-header |
| `evidence:xtplib_c:constant-xtp-err-value-not-found` | `Includes/xtp_ret_codes.h:12` | `XTP_ERR_VALUE_NOT_FOUND` | code-header |
| `evidence:xtplib_c:constant-xtp-err-word-count` | `Includes/xtp_ret_codes.h:16` | `XTP_ERR_WORD_COUNT` | code-header |
| `evidence:xtplib_c:constant-xtp-err-word-not-found` | `Includes/xtp_ret_codes.h:13` | `XTP_ERR_WORD_NOT_FOUND` | code-header |
| `evidence:xtplib_c:constant-xtp-max-path-length` | `Includes/xtp_const.h:40` | `XTP_MAX_PATH_LENGTH` | code-header |
| `evidence:xtplib_c:constant-xtp-max-word-desc-size` | `Includes/xtp_const.h:42` | `XTP_MAX_WORD_DESC_SIZE` | code-header |
| `evidence:xtplib_c:constant-xtp-success` | `Includes/xtp_ret_codes.h:10` | `XTP_SUCCESS` | code-header |
| `evidence:xtplib_c:constant-xtp-version` | `Includes/xtp_const.h:4` | `XTP_VERSION` | code-header |
| `evidence:xtplib_c:dyn-array` | `Fontes/dyn_array.c:19` | `append` | code-source |
| `evidence:xtplib_c:format-bytes` | `Fontes/byte_ops.c:16` | `double_to_byte_array` | code-source |
| `evidence:xtplib_c:format-constants` | `Includes/xtp_const.h:11` | `INDEX_DIRECTORY_FORMAT` | code-header |
| `evidence:xtplib_c:format-descriptor` | `Fontes/xtp_io_utils.c:125` | `xtp_io_parse_descriptor_metadata` | code-source |
| `evidence:xtplib_c:format-writer` | `Fontes/xtp_writer.c:2459` | `create_descriptor` | code-source |
| `evidence:xtplib_c:io-mmap` | `Fontes/xtp_io_utils.c:293` | `xtp_map_whole` | code-source |
| `evidence:xtplib_c:io-utils` | `Fontes/xtp_io_utils.c:189` | `xtp_io_decode_indexes_buffered` | code-source |
| `evidence:xtplib_c:legacy-open` | `Fontes/xtp_reader.c:88` | `xtp_open` | code-source |
| `evidence:xtplib_c:legacy-part` | `Fontes/xtp_part_reader.c:283` | `xtp_part_open` | code-source |
| `evidence:xtplib_c:legacy-tree` | `Fontes/xtp_find.c:43` | `SGLIB_DEFINE_RBTREE_FUNCTIONS` | code-source |
| `evidence:xtplib_c:logging` | `Fontes/dbg.h:20` | `log_err` | code-header |
| `evidence:xtplib_c:properties` | `Fontes/properties.h:14` | `properties` | code-header |
| `evidence:xtplib_c:read-cache` | `Fontes/xtp_read_loader.c:680` | `xtp_read_ensure_word_loaded` | code-source |
| `evidence:xtplib_c:read-common` | `Fontes/xtp_read_common.c:21` | `lower_bound_values` | code-source |
| `evidence:xtplib_c:read-global` | `Fontes/xtp_read_loader.c:586` | `g_cache_limit_memo` | code-source |
| `evidence:xtplib_c:read-merge` | `Fontes/xtp_read_loader.c:51` | `merge_bucket_counts` | code-source |
| `evidence:xtplib_c:read-open` | `Fontes/xtp_read_loader.c:1113` | `xtp_read_open` | code-source |
| `evidence:xtplib_c:read-query` | `Fontes/xtp_read_query.c:383` | `query_positions` | code-source |
| `evidence:xtplib_c:read-radix` | `Fontes/xtp_read_query.c:296` | `sort_candidate_positions_by_words` | code-source |
| `evidence:xtplib_c:read-range` | `Fontes/xtp_read_range.c:559` | `xtp_read_range_direct` | code-source |
| `evidence:xtplib_c:read-types` | `Fontes/xtp_read_internal.h:11` | `XTP_Read_Word` | code-header |
| `evidence:xtplib_c:read-wordmap` | `Fontes/xtp_read_wordmap.c:140` | `xtp_bucket_iter_next` | code-source |
| `evidence:xtplib_c:read-wordmap-types` | `Fontes/xtp_read_wordmap.h:79` | `XTP_Bucket_Iter` | code-header |
| `evidence:xtplib_c:sglib` | `Fontes/sglib.h:1890` | `SGLIB_DEFINE_RBTREE_PROTOTYPES` | code-header |
| `evidence:xtplib_c:type-bucket-node` | `Includes/xtp_types.h:22` | `Bucket_Node` | code-header |
| `evidence:xtplib_c:type-xtp-bucket` | `Includes/xtp_types.h:12` | `XTP_Bucket` | code-header |
| `evidence:xtplib_c:type-xtp-data` | `Includes/XTP.h:42` | `XTP_Data` | code-header |
| `evidence:xtplib_c:type-xtp-index` | `Includes/XTP.h:63` | `XTP_Index` | code-header |
| `evidence:xtplib_c:type-xtp-openmp-team-report` | `Includes/XTP_write_omp.h:27` | `XTP_OpenMP_Team_Report` | code-header |
| `evidence:xtplib_c:type-xtp-parallel-body` | `Includes/XTP_write.h:55` | `XTP_Parallel_Body` | code-header |
| `evidence:xtplib_c:type-xtp-parallel-for` | `Includes/XTP_write.h:116` | `XTP_Parallel_For` | code-header |
| `evidence:xtplib_c:type-xtp-part` | `Includes/XTP.h:32` | `XTP_Part` | code-header |
| `evidence:xtplib_c:type-xtp-part-writer` | `Includes/XTP_write.h:29` | `XTP_Part_Writer` | code-header |
| `evidence:xtplib_c:type-xtp-raw-data` | `Includes/xtp_types.h:33` | `XTP_Raw_Data` | code-header |
| `evidence:xtplib_c:type-xtp-read-data` | `Includes/XTP_read.h:14` | `XTP_Read_Data` | code-header |
| `evidence:xtplib_c:type-xtp-read-filter` | `Includes/XTP_read.h:17` | `XTP_Read_Filter` | code-header |
| `evidence:xtplib_c:type-xtp-read-part` | `Includes/XTP_read.h:15` | `XTP_Read_Part` | code-header |
| `evidence:xtplib_c:type-xtp-ret-code` | `Includes/xtp_ret_codes.h:8` | `XTP_RET_CODE` | code-header |
| `evidence:xtplib_c:type-xtp-word-forward-declaration` | `Includes/XTP.h:23` | `XTP_Word` | code-header |
| `evidence:xtplib_c:type-xtp-word-definition` | `Includes/xtp_types.h:40` | `XTP_Word` | code-header |
| `evidence:xtplib_c:type-xtp-word-list` | `Includes/XTP.h:25` | `XTP_Word_List` | code-header |
| `evidence:xtplib_c:type-xtp-write-plan` | `Includes/XTP.h:385` | `XTP_Write_Plan` | code-header |
| `evidence:xtplib_c:word-lifecycle` | `Fontes/xtp_word.c:160` | `xtp_word_list_destroy` | code-source |
| `evidence:xtplib_c:writer-async` | `Fontes/xtp_writer.c:1320` | `spill_run_writer_main` | code-source |
| `evidence:xtplib_c:writer-commit` | `Fontes/xtp_writer.c:2293` | `part_write` | code-source |
| `evidence:xtplib_c:writer-lifecycle` | `Fontes/xtp_writer.c:3039` | `xtp_part_writer_destroy` | code-source |
| `evidence:xtplib_c:writer-openmp` | `Fontes/xtp_writer_omp.c:146` | `xtp_openmp_parallel_for` | code-source |
| `evidence:xtplib_c:writer-parallel` | `Fontes/xtp_writer.c:674` | `spill_run_units` | code-source |
| `evidence:xtplib_c:writer-plan` | `Fontes/xtp_writer.c:3377` | `XTP_Write_Plan` | code-source |
| `evidence:xtplib_c:writer-spill` | `Fontes/xtp_writer.c:487` | `XTP_Spill_State` | code-source |
| `evidence:xtplib_c:zones-read` | `Fontes/xtp_zones.c:233` | `xtp_zones_open` | code-source |
| `evidence:xtplib_c:zones-types` | `Fontes/xtp_zones.h:138` | `XTP_Zones` | code-header |
| `evidence:xtplib_c:zones-write` | `Fontes/xtp_zones.c:127` | `xtp_zones_write` | code-source |
