# Mapa arquitetural consolidado v1

Canon: [02-canon.json](../../../production-cell-mapeamento/02-canon.json)

Este índice liga os artefatos medidos; não substitui as evidências dos mapas nem declara aceite. A direção de toda dependency edge é **consumer → provider**.

## Cobertura e inventário

10 project identities elegíveis possuem mapa e guia; 3 exclusões automáticas `not-library`; 26 checkouts registrados, incluindo 12 worktrees auxiliares.

O [inventário estruturado](../inventario/bibliotecas.json) e seu [relatório](../inventario/README.md) deduplicam project identities. `itp-external` permanece separado de projetos internos homônimos: suas APIs e states usam o namespace `itp-external`, inclusive para `libitp`, `libtupi`, `libuitp_indexer` e `libxtplib_c`.

## Navegação por biblioteca

| Project identity | Camadas locais e responsabilidades | APIs/states | Mapa e guia |
| --- | --- | ---: | --- |
| `ent_geovation_sai_geovation` | `entry-integration`: [fato observado] Integra cada perfil ao WebSintesi por FUNCAO_WS, lê os parâmetros do respectivo menu e coordena recursos até a finalização da conversão.; `format-conversion`: [fato observado] Converte Geovation para tupi no perfil de entrada e tupi para Geovation no perfil de saída, com batches de tamanhos diferentes e fronteiras de I/O distintas.; `input-selection-and-geometry`: [fato observado] Restringe traces por filtros compostos e, opcionalmente, converte grid Geovation para um grid temporário associado ao dado de saída; essa camada só existe no perfil de entrada.; `build-support`: [fato observado] Produz um executável por perfil, arquiva metadados tgproj em bibliotecas estáticas próprias e resolve bibliotecas WebSintesi, Geovation, tupi e demais dependências de link. | 2/9 | [JSON](../bibliotecas/ent_geovation_sai_geovation.map.json) · [guia](../bibliotecas/ent_geovation_sai_geovation.md) |
| `ent_itp` | `shared-contract`: [fato observado] Headers compartilhados para grid, time window, filtros e helpers escalares, com tipos tupi/grid na ABI.; `websintesi-input`: [fato observado] Entrada por runtime WebSintesi: parâmetros, leitura tupi, filtros, grid, time window, escrita e layout.; `parallel-index`: [fato observado] Indexação por iterator e parallel feed por rounds do OpenMP, com posições record base 1.; `build-integration`: [fato observado] Biblioteca estática Comum, frontend WebSintesi e metadados tgproj integram o produto. | 35/9 | [JSON](../bibliotecas/ent_itp.map.json) · [guia](../bibliotecas/ent_itp.md) |
| `itp` | `public-contract`: [fato observado] Modelo de valores, resultados, descriptor e hierarquia data/partition/segment exposta pelos headers FILE_SET.; `public-traversal`: [fato observado] Composição de iterators reader/writer e posições globais, sem embasar paralelismo compartilhado.; `physical-io`: [fato observado] Persistência de Descritor e segment files, filesystem, CRC, tolerância e syscalls.; `language-binding`: [fato observado] Adaptação SWIG da superfície selecionada para Fortran e instalação dos módulos gerados. | 419/17 | [JSON](../bibliotecas/itp.map.json) · [guia](../bibliotecas/itp.md) |
| `itp-external` | `snapshot-libitp`: [fato observado] Snapshot external/vendored low-level de data, descriptor, partition, segment e physical I/O.; `snapshot-libtupi`: [fato observado] Snapshot external/vendored high-level que compõe handles e iterators sobre libitp.; `snapshot-libuitp-indexer`: [fato observado] Snapshot external/vendored de criação e consumo de índices sobre ITP/XTP.; `snapshot-libxtplib-c`: [fato observado] Snapshot external/vendored do formato XTP, readers e writer em RAM.; `distribution-examples`: [fato observado] Exemplos de uso da distribuição e da ligação final, sem ampliar library identities. | 505/12 | [JSON](../bibliotecas/itp-external.map.json) · [guia](../bibliotecas/itp-external.md) |
| `pyitp` | `python-facade`: [fato observado] Classes Python para dataset, trace, escrita por partition e utilitários funcionais.; `native-itp-access`: [fato observado] Chamadas diretas ao módulo externo itp, registrado por itp_bindings e exposto por nanobind, para lifecycle, iterators, descriptors e I/O em disco/pipe.; `packaging-and-container`: [fato observado] Wheel pure Python gerado por staging, dependência de wheel nativo externo e imagem Alpine com NumPy. | 70/8 | [JSON](../bibliotecas/pyitp.map.json) · [guia](../bibliotecas/pyitp.md) |
| `sai_itp` | `shared-output-contract`: [fato observado] Biblioteca Comum para validação/remoção, escrita com índice, parallel feed e preenchimento de layout.; `websintesi-output`: [fato observado] Fluxo WebSintesi de leitura, escrita por partition, ordenação e reorder writer estagiado.; `promax-output`: [fato observado] Fluxo Promax com conversão de headers, escrita por partition e geração de grid.; `build-integration`: [fato observado] Biblioteca estática, dois frontends, OpenMP e globais tgproj compõem o produto. | 11/6 | [JSON](../bibliotecas/sai_itp.map.json) · [guia](../bibliotecas/sai_itp.md) |
| `templates` | `extension-contracts`: [fato observado] Classes base e hooks C++ definem parâmetros, algoritmo, I/O e ambientes a serem especializados pelas funções sísmicas.; `seismic-io`: [fato observado] I/O Tupi/ITP cobre traces sequenciais, gathers iterados/random, layout, pipes, índices, remote transfer e partitions físicas/lógicas.; `local-execution`: [fato observado] LocalEnvironment executa serialmente read_inputs → processing_function → write_outputs com progresso.; `distributed-execution`: [fato observado] BaseParallelEnvironment escolhe local/remoto, fatia works, sobrepõe I/O com std::thread e especializa execução por LibEngine ou Work Queue.; `distribution-and-scaffolding`: [fato observado] Build produz libtemplates estática e instala interface por pkg-config; exemplos e newproj distribuem consumidores, sem compor a biblioteca. | 211/10 | [JSON](../bibliotecas/templates.map.json) · [guia](../bibliotecas/templates.md) |
| `tupi` | `c-public-api`: Oferece a public API C/C++ instalada para lifetime do dado, I/O sequencial e random, iteradores, metadata, words, traces e errors; tipos concretos conectam a camada diretamente à ITP.; `binding-api`: Expõe a C API e adaptadores Fortran/Python; os bindings acrescentam conversão de valores e regras próprias de ownership, enquanto pyitp oferece reader/writer e views de metadata.; `positioning-internal`: Mantém por tupi_data o mapa de contagens de records por partition/segment usado em random access e consultas de posição; não implementa segment cache nem batch API.; `support-internal`: Agrupa logging com efeito em errno e especificações SWIG legadas fora da rota principal de build atual. | 260/10 | [JSON](../bibliotecas/tupi.map.json) · [guia](../bibliotecas/tupi.md) |
| `uitp_indexer` | `index-building`: Constrói e atualiza índices XTP por partition, em RAM ou com external sort, resolvendo palavras e posições de traces.; `ordered-reading`: Converte índices persistidos em sequências ordenadas e filtradas de traces e recupera posições de origem.; `provenance`: Persiste e verifica evidência de atualidade do dado-fonte sem alterar o conteúdo XTP.; `language-contracts`: Expõe status comuns e interfaces Fortran bind(c) para as operações serial e de leitura.; `delivery-and-verification`: Empacota a biblioteca e as ferramentas, declara dependências e preserva verificações de comportamento e equivalência. | 79/8 | [JSON](../bibliotecas/uitp_indexer.map.json) · [guia](../bibliotecas/uitp_indexer.md) |
| `xtplib_c` | `public-contract`: Contratos C exportados para leitura, escrita, tipos, erros e constantes do formato XTP.; `read-paths`: Readers legacy e compacto, consultas simples/ordenadas/filtradas, ranges, caches e iteração mapeada.; `write-paths`: Criação de XTP por árvore in-RAM ou external sort, planejamento de recursos e paralelismo pelo chamador.; `format-io`: Formato nativo, I/O de descriptors/values/indexes, XTP_Zones, emissão por blocos e utilitários compartilhados.; `build-export`: Integração estática, exportação de public headers e dependências de build/runtime. | 163/12 | [JSON](../bibliotecas/xtplib_c.map.json) · [guia](../bibliotecas/xtplib_c.md) |

## Camadas do grafo

| Layer | Node IDs (o grafo aponta consumer → provider) | Fan-in/fan-out |
| --- | --- | --- |
| 1 | `ent_geovation_sai_geovation:ent`, `ent_geovation_sai_geovation:sai`, `ent_itp`, `itp-external:sample-basic`, `itp-external:sample-index`, `pyitp`, `sai_itp`, `templates`, `uitp_indexer:legacy-tests` | 0/9, 0/5, 0/14, 0/3, 0/6, 0/0, 0/17, 0/20, 0/1 |
| 2 | `external:adaptador_itp`, `external:basegeof`, `external:cctools-workqueue`, `external:grid`, `external:libengine`, `itp-external:libuitp_indexer`, `templates:cli11-vendored`, `uitp_indexer` | 5/0, 6/0, 2/0, 11/0, 3/0, 2/6, 1/0, 9/9 |
| 3 | `itp-external:libtupi`, `itp-external:libxtplib_c`, `tupi`, `xtplib_c` | 6/2, 3/1, 17/3, 11/1 |
| 4 | `itp`, `itp-external:libitp`, `itp-external:sglib-vendored`, `xtplib_c:sglib-vendored` | 13/1, 6/1, 1/0, 1/0 |
| 5 | `itp-external:khash-vendored`, `itp:khash-vendored` | 1/0, 1/0 |

As camadas acima são as listas do [grafo estruturado](../dependencias/dependency-graph.json); as camadas locais de cada projeto estão na navegação por biblioteca. Não se fundem esses dois níveis.

## Fan-in/fan-out e acoplamento

| Node | fan-in | fan-out | Evidence |
| --- | ---: | ---: | --- |
| `templates` | 0 | 20 | `evidence:templates:build:archive-rule` |
| `tupi` | 17 | 3 | `evidence:tupi:build-static-library` |
| `uitp_indexer` | 9 | 9 | `evidence:uitp_indexer:build-lib-target` |
| `sai_itp` | 0 | 17 | `evidence:sai_itp:build:archive` |
| `ent_itp` | 0 | 14 | `evidence:ent_itp:build:archive` |
| `itp` | 13 | 1 | `evidence:itp:build:target` |
| `xtplib_c` | 11 | 1 | `evidence:xtplib_c:build-root` |
| `external:grid` | 11 | 0 | `evidence:templates:dep:grid-include` |
| `ent_geovation_sai_geovation:ent` | 0 | 9 | `evidence:geovation:ent:build-exe` |
| `itp-external:libtupi` | 6 | 2 | `evidence:itp-external:libtupi:build:target` |
| `itp-external:libuitp_indexer` | 2 | 6 | `evidence:itp-external:libuitp:build:target` |
| `itp-external:libitp` | 6 | 1 | `evidence:itp-external:libitp:build:target` |
| `external:basegeof` | 6 | 0 | `evidence:templates:dep:bsg` |
| `itp-external:sample-index` | 0 | 6 | `evidence:itp-external:samples:index:link` |
| `ent_geovation_sai_geovation:sai` | 0 | 5 | `evidence:geovation:sai:build-exe` |
| `external:adaptador_itp` | 5 | 0 | `evidence:sai_itp:build:web-libs` |
| `itp-external:libxtplib_c` | 3 | 1 | `evidence:itp-external:libxtp:build:target` |
| `external:libengine` | 3 | 0 | `evidence:templates:dep:libengine-include` |
| `itp-external:sample-basic` | 0 | 3 | `evidence:itp-external:samples:basic:link` |
| `external:cctools-workqueue` | 2 | 0 | `evidence:templates:dep:workqueue-header` |
| `itp-external:khash-vendored` | 1 | 0 | `evidence:itp-external:libitp:third-party:khash-license` |
| `itp-external:sglib-vendored` | 1 | 0 | `evidence:itp-external:libxtp:third-party:sglib-license` |
| `itp:khash-vendored` | 1 | 0 | `evidence:dependency:itp:khash-include` |
| `templates:cli11-vendored` | 1 | 0 | `evidence:templates:dep:cli11` |
| `uitp_indexer:legacy-tests` | 0 | 1 | `evidence:uitp_indexer:test-legacy-basegeof` |
| `xtplib_c:sglib-vendored` | 1 | 0 | `evidence:xtplib_c:sglib` |
| `pyitp` | 0 | 0 | `evidence:pyitp:bindings:nanobind` |

A leitura de client↔provider, as 99 arestas e os 150 claims de acoplamento estão em [acoplamento.md](acoplamento.md). `pyitp` tem zero arestas no grafo, apesar de seu guia documentar o provider nanobind externo: essa ausência não é complementada por inferência nesta consolidação.

## Catálogos globais

A consolidação reúne as [public APIs](../apis/public-apis.json) e o [state ownership](../estado/state-ownership.json) de todos os dez mapas, preservando os `evidence_refs`:

| Project identity | APIs | States |
| --- | ---: | ---: |
| `ent_geovation_sai_geovation` | 2 | 9 |
| `ent_itp` | 35 | 9 |
| `itp` | 419 | 17 |
| `itp-external` | 505 | 12 |
| `pyitp` | 70 | 8 |
| `sai_itp` | 11 | 6 |
| `templates` | 211 | 10 |
| `tupi` | 260 | 10 |
| `uitp_indexer` | 79 | 8 |
| `xtplib_c` | 163 | 12 |
| **Total** | **1755** | **101** |

Em `xtplib_c`, `xtplib_c:type-xtp-word-forward-declaration` e `xtplib_c:type-xtp-word-definition` continuam entradas distintas do mesmo símbolo C `XTP_Word`, com assinaturas e evidências próprias.

## Diagramas e resultados

- [Camadas Mermaid](../diagramas/camadas.mmd) · [SVG](../diagramas/camadas.svg).
- [Dependências Mermaid](../diagramas/dependencias.mmd) · [SVG](../diagramas/dependencias.svg).
- [Diagram consistency](../checks/diagram-consistency.json) mede ids, arestas e hashes dos SVG.
- [Manifest de montagem](../assembly-manifest.json) registra posição, inputs, hashes e estado dos artefatos.
- Resultados de citação, schema e coverage são reemitidos pelo evidence-verifier; dependency-evidence permanece com o dependency-analyst. Um arquivo stale ou ausente não é tratado como gate verde.

## Limitações por projeto

### ent_geovation_sai_geovation

- [questão aberta] Não foi executado build nem teste; objetos, archives e executáveis pré-existentes serviram apenas para inspeção suplementar de símbolos, sem provar correspondência binária com os HEADs registrados.
- [questão aberta] A destruição e o ownership final de map_words não estão estabelecidos no adapter; g2_reader_close/g2_writer_close não foram reabertos no backend externo para inferir liberação indireta.
- [questão aberta] A thread safety de FUNCAO_WS e das bibliotecas externas não foi estabelecida. A ausência de criação local de threads não declara os backends thread-safe.
- [questão aberta] O cleanup do diretório temporário usado para o grid convertido não é visível no perfil de entrada; seu ownership posterior não foi estabelecido.
- [questão aberta] Erros retornados por tupi_write, g2_writer_write e extract_query não são propagados por FUNCAO_WS nos call sites lidos; o comportamento interno dessas funções externas não foi inferido.
- [questão aberta] Nenhum header instalado foi localizado nas regras lidas. trace_filter.h tem declarações locais, mas não foi promovido a public header sem evidência de exportação.
- [questão aberta] Dependências manifestadas apenas por PACOTE_LIBS ou G2_INFO_LINK foram distinguidas de uso direto por include/símbolo; a análise não atribuiu includes ou calls inexistentes aos adapters.
- Detalhes e evidências: [guia de ent_geovation_sai_geovation](../bibliotecas/ent_geovation_sai_geovation.md).

### ent_itp

- A superfície efetiva foi derivada dos quatro headers Comum compartilhados com frontend/testes e das regras de build; não foi localizado manifesto independente de instalação de headers.
- Não houve build, execução de testes nem nm; a separação entre public API, entry point e linkage auxiliar decorre de headers, fontes e flags rastreados.
- A análise de parallel feed cobre o caminho que abre partition 1; não generaliza o comportamento para múltiplas partitions.
- Thread safety não foi estabelecida para o TRACE_FILTER compartilhado nem para configuração global do provider. Comentários sobre sondas e igualdade byte a byte não foram tratados como resultado medido.
- Reutilização de libent_itp sem o frontend precisa resolver mod_obt_parm_grid_manual e crit_test_parm_grid_manual, declarados Comum e definidos em Websintesi/Fontes.
- Detalhes e evidências: [guia de ent_itp](../bibliotecas/ent_itp.md).

### itp

- [fato observado] O mapa usa o checkout feat/leitura-posicional em HEAD 595fc12e; não houve diff tracked, havendo untracked de build, e worktrees/PRs alternativos não foram misturados.
- [fato observado] Os .f90 em Includes/itp são saídas geradas ignoradas e ausentes do HEAD; as evidências das APIs Fortran citam os .i geradores e as regras de build, não a presença dessas saídas no HEAD.
- [fato observado] Símbolos globais no arquivo sem declaração nos headers instalados não foram promovidos a public API; include guards e a macro de compatibilidade restrict também ficaram fora das constantes de domínio.
- [fato observado] Iterators podem sinalizar tanto término quanto erro por NULL ou posição 0; o writer de data documenta explicitamente que NULL não distingue os dois casos.
- [inferência] A hierarquia emprestada exige que data e os objetos-pai permaneçam vivos enquanto partitions, segments e iterators aninhados são usados; decorre dos ponteiros internos, não de contagem de referências.
- [questão aberta] Não foi estabelecido contrato de segurança para uso concorrente do mesmo data/segment/tolerant_file, nem para alterar as globais de retry; somente a exclusão por iterator está documentada.
- [questão aberta] Não foi confirmado se leituras posicionais independentes em objetos distintos são seguras em todos os caminhos, especialmente por error_count e configurações compartilhadas no processo.
- [questão aberta] A menção a BaseGeof em README não foi promovida a dependency edge: o código/CMake atuais lidos não apresentaram include ou link correspondente; cabe ao dependency-analyst procurar outros artefatos de build válidos.
- [questão aberta] Não se executou build nem testes neste mapeamento; exportações foram deduzidas de FILE_SET, install e fontes de binding, sem afirmar resultado de runtime.
- Detalhes e evidências: [guia de itp](../bibliotecas/itp.md).

### itp-external

- Não houve compilação nem execução; sucesso de link e comportamento dinâmico não estão verificados.
- Proveniência medida por VCS: libitp corresponde a itp:R1_5_5 e libtupi a tupi:R1_6_3 após remover apenas o prelúdio literal de copyright; isso não funde project identities.
- libuitp_indexer tem 19 commits internos com 5/5 C/H idênticos e nenhum tag completo; libxtplib_c tem dois commits com 22/22 e nenhum tag completo; commit-fonte único não foi estabelecido.
- A comparação nominal de APIs com os projetos internos usa os HEADs locais detalhados no guia, não todos os releases nem produção.
- Sem install manifest: quatro Makefiles independentes, C99 e archives. export_surface=build-export preserva essa limitação.
- Em libxtplib_c, XTP.h é a superfície mínima consumida por outros snapshots; xtp_const.h, xtp_ret_codes.h, xtp_types.h e xtp_word.h foram incluídos como headers públicos distribuídos e análogos ao export interno atual.
- As 35 functions de libxtplib_c no risco de colisão contam XTP.h e xtp_word.h; os 110 nomes do projeto interno atual incluem a expansão Read/Writer.
- A busca local não encontrou referência direta a itp-external nos checkouts internos selecionados; produção remota e consumidores externos não foram pesquisados.
- Fan-in, fan-out, ciclos e o dependency graph global ficam para o dependency-analyst; as arestas comprovadas estão preservadas como consumer → provider em coupling.
- Todos os registros de thread_safety ficam not-established salvo evidência documental posterior; o shared global map permanece acoplamento explícito.
- Detalhes e evidências: [guia de itp-external](../bibliotecas/itp-external.md).

### pyitp

- Não houve build, import, execução de testes nem inspeção binária. O código-fonte da extensão nanobind e a wheel publicada não estão neste checkout; exports nativos, GIL e ownership interno C permanecem fora da evidência.
- A working tree tem somente docs/resumo_técnico/ untracked; não há modificações rastreadas. O mapa usa os arquivos do HEAD 306c1e7bed9851f319a0b9cf348a6791d6e54cc6 e não usa os documentos untracked.
- O README não descreve fielmente todo o HEAD: traces_batched está ausente; gathers devolve somente a família, não tupla (chave, família); stack_gather exige objeto com len e monta np.stack, não média incremental de iterator. As entradas do mapa seguem pyitp.py, não essas promessas.
- A wheel gerada reexporta sete nomes; read_all_traces é pública no módulo-fonte mas não no __init__ gerado. A contagem de public API separa essa diferença, sem afirmar compatibilidade com versões anteriores.
- Ownership dos descriptors temporários desc_copy/desc em falhas parciais de create_from/create_new não é determinável somente pelo wrapper; não foi inferido um destructor inexistente no fonte.
- Não se mediu consumo de memória, desempenho, comportamento de pipe nem thread safety. Comentários sobre buffer/cópia são registrados como contrato do código, não como benchmark.
- Detalhes e evidências: [guia de pyitp](../bibliotecas/pyitp.md).

### sai_itp

- Escopo exclusivo do HEAD a7c24873ec5182cb400f757c68168ea1a5daaac6. A working tree diverge em Comum/sai_itp.c, Comum/sai_itp.h, Websintesi/Fontes/sai_itp.c e Testes/val_reorder_engine.c, além de Obj/ untracked; essas alterações não entram no mapa.
- A divergência registrada por git diff --stat é de 419 inserções e 13 remoções nos quatro arquivos rastreados; nenhum conteúdo modificado foi usado como evidência do HEAD.
- A superfície efetiva decorre de Comum/sai_itp.h consumido pelos dois frontends/testes e dos links; nenhum manifesto independente de instalação de header foi localizado.
- Não houve build, execução de testes nem nm; entry points, símbolos globais sem header e public API foram separados por fonte e build.
- Thread safety do mesmo contexto e do handle tupi compartilhado no flush fica not established. O mapa registra o padrão de batch, não uma garantia de concorrência externa.
- Após a primeira troca de partition o parallel feed não retoma; não se afirma parallel indexing multi-partition. Resultados de sondas e números de desempenho em comentários não foram tratados como medição.
- Detalhes e evidências: [guia de sai_itp](../bibliotecas/sai_itp.md).

### templates

- Não houve build, testes, nm nem inspeção de libtemplates.a: não existe diretório lib/ neste checkout. Exportação ABI decorre de lib.inc/includes, -ltemplates e definições/declarações C++; não se mediu symbol table nem compatibilidade binária.
- A working tree tem docs/resumo_técnico/ e obs_u4w7.md untracked, e master está 47 commits atrás de origin/master. Não há modificações rastreadas. O mapa descreve somente o HEAD 888a07903ba3a369ef0928036ebb19a4114fd0d2, sem consultar a rede nem as revisões posteriores.
- As 13 fontes C++ de src foram lidas por responsabilidade e por todos os pontos usados nas alegações; não se executou call graph dinâmico. Os 228 arquivos fonte/script de examples/newproj foram classificados como consumer code/scaffolding por manifesto e amostras ancoradas, não mapeados como implementação da biblioteca.
- Protected virtual methods não foram contados como public API; eles permanecem extension surface para subclasses, mas esta contagem cobre tipos e métodos públicos, mais macros/enums e funções de namespace. Campos públicos são cobertos por state/coupling.
- Cleanup de XTP_Data em get_part_count, outer filter.words e alguns early returns não está demonstrado pelos pares vistos; o mapa registra essas lacunas sem declarar que os providers não liberam recursos indiretamente.
- Thread safety não foi estabelecida para um mesmo environment/reader/writer nem para providers. std::thread, detached thread e omp critical foram descritos pelo que protegem no código, sem benchmark nem execução concorrente.
- pkg-config não resolve @VERSION@ no template-fonte e nenhum pack_lib foi executado. Dependências transitivas no ambiente final não foram resolvidas; somente include/link/symbol observados são afirmados.
- Detalhes e evidências: [guia de templates](../bibliotecas/templates.md).

### tupi

- Checkout medido sem rede nem PR: branch tutorial_fixes, HEAD fc30525a444f9dd385e93e9f855d6ae06e85eeff e project root 0647f4acf044c922930405d6af5f5a3162eb5ec5. Working tree estava dirty com 7 arquivos tracked modificados (Fontes/python/README-dev.md, build.sh, install.sh, itp/itp.py, itp/itp_core.py, tupi.i e Fontes/tgmake_gera.sh), 14 documentos untracked em Docs/resumo_técnico e 4 arquivos untracked em um dataset de Testes/Dados/Out.
- O baseline estrutural C/C++/Fortran é o HEAD identificado; os arquivos nativos usados não estavam modificados. Working-tree state separado: Fontes/python/tupi.i substitui o stub tupi_get_minmax_header_words do HEAD pela função get_minmax_header_words e itp.py acrescenta ItpReader.header_minmax; somente essas duas entradas Python do mapa são exclusivas da working tree e estão prefixadas python-working ou identificadas aqui. As demais modificações não introduziram APIs mapeadas.
- Não houve evidência de segment cache no HEAD nem na working tree pesquisada. Em particular, nenhum conteúdo de PR foi presumido: tupi_data_map armazena apenas contagens para posicionamento e não dados de segment. A pesquisa lexical por segment.?cache, batch e lote em Fontes e Includes retornou zero ocorrências; esse check é uma limitação de cobertura lexical, não prova sobre branches ou PRs.
- Nenhuma batch API para traces está declarada nas public APIs mapeadas nem implementada nos módulos de I/O lidos. Loops de agregação minmax e mapas de posição não foram reclassificados como batch.
- OPEN — intenção versus exportação: tupi_cleanup.h declara-se privado e tupi_has_metadata/tupi_check_metadata/tupi_get_metadata_path são comentados internal, mas o build instala os headers e C exporta os símbolos. Foram incluídos na superfície pública efetiva; os três metadata helpers são omitidos pelo binding Fortran.
- O arquivo estático existente associado ao HEAD contém símbolos globais sem declaração em public headers: tupi_{init,calculate,update,clear}_data_map, tupi_data_map_{start_of,end,first,last}, tupi_exec_metadata, tupi_validate_err_code, tupi_partition_read_direct_kind, tupi_read_direct_kind, tupi_segment_read_direct, tupi_segment_read_direct_header, tupi_segment_read_direct_samples e tupi_segment_read_direct_kind; foram tratados como internal/link-visible, não como public API declarada. Esse binário não foi reconstruído nesta tarefa.
- OPEN — word_ids de tupi_get_sorting_ids é malloc-owned pelo caller C e o wrapper Fortran expõe o mesmo ponteiro via c_f_pointer; nenhuma operação pública específica de liberação foi encontrada no adaptador lido.
- OPEN — tupi_err_msg declara const char* na public API, mas a implementação lida imprime e não tem return; não se atribui válida referência/lifetime de string a esse símbolo.
- Paralelismo foi mapeado apenas quanto ao desenho producer/partition visível no código e no teste com fork. O teste lido define num_parts=1; nenhuma conclusão de escalabilidade, atomicidade multiwriter ou thread-safety foi medida.
- Não foram executados build, testes, SWIG ou benchmarks e não se inspecionou PR/rede. A enumeração binária usou somente artefato local já existente e tags curtas do HEAD; build scripts, fontes e headers são as evidências primárias do mapa.
- A cobertura arquitetural limita-se a fontes mantidos, headers, bindings, build e teste específico de parallel write; exemplos, documentação, datasets, binários gerados e caches de ferramentas não foram promovidos a evidência de comportamento adicional.
- Detalhes e evidências: [guia de tupi](../bibliotecas/tupi.md).

### uitp_indexer

- O catálogo global de evidências ainda não existe nesta etapa; as references do mapa são determinísticas e o relatório auxiliar do mapper preserva citation, symbol, source_kind e root_commit para resolução posterior.
- A validação executada nesta produção foi local e estática: schema, integridade estrutural, existência dos source_files e resolução de cada citation na linha citada. Nenhum binário foi reconstruído e nenhum teste foi executado; o build_xtp3 existente é anterior às fontes inspecionadas e não foi usado como evidência de execução.
- A superfície Fortran é mais estreita que a C: não declara feed, provenance, variantes custom nem uitp_indexed_iterator_get_trace_index; uitp_indexer_finish_status também não tem wrapper nos dois módulos inspecionados.
- A âncora Processamentos compara soma de bytes e mtime, não conteúdo; coincidência dessas medidas não distingue datasets diferentes, e reanchor depende da garantia externa de equivalência e quiescência.
- Não foi encontrado um contrato público uniforme para desempate entre traces com todas as palavras iguais: os caminhos qsort e counting sort têm propriedades diferentes e o mapeamento não eleva uma ordem incidental a especificação.
- A thread-safety fora dos contratos explícitos não foi generalizada: o iterador tem estado global temporário em init, o serial compartilha structs mutáveis e a tupi exige handles por thread; comportamento de inserções concorrentes na mesma partition de XTP não foi estabelecido pelo código deste checkout.
- Detalhes e evidências: [guia de uitp_indexer](../bibliotecas/uitp_indexer.md).

### xtplib_c

- Evidência de checkout: branch master; HEAD 8be9a2b1b959f5a1857d015f1e84fed976d425c3; dirty status clean (git status --porcelain=v1 vazio). root_commit é a project identity 80a00b0b99671d69c99a6fe25c9c08e3b3ba7bad, não o HEAD.
- Cobertura: leitura focalizada dos oito public headers, 18 fontes C e utilitários internos, regras CMake/Make e testes de build; nenhum teste executado, benchmark reproduzido ou consumer census realizado nesta tarefa.
- Inferência de modelagem: layers e module_ids são agrupamentos arquiteturais do mapper sobre unidades reais de compilação; não representam targets separados nem namespaces formais do projeto.
- Questão aberta: os IDs evidence:xtplib_c:* serão resolvidos no catálogo global pelo evidence-verifier; este artefato não cria esse catálogo nem altera resultados compartilhados de outras fases.
- Questão aberta: não houve validação dinâmica de concorrência; em particular, a interação entre handles paralelos e a memoização global do cache foi estabelecida apenas por leitura do código.
- Questão aberta: a pesquisa de dependências está restrita às fontes/public headers/build de xtplib_c; não mede consumidores externos nem arestas na direção inversa.
- Questão aberta: inclusão de macros públicas limita-se ao formato/limites/enum; include guards e a macro de deprecation não foram promovidos a itens independentes de public API.
- Evidência de escopo Fortran: o único arquivo Fortran localizado é probe de compiler-id em build-review e não entra nos source lists; não havia bindings Fortran a mapear.
- Detalhes e evidências: [guia de xtplib_c](../bibliotecas/xtplib_c.md).

