# ent_geovation_sai_geovation — mapa de arquitetura

Canon: [production-cell-mapeamento-v2/02-canon.json](../../../production-cell-mapeamento-v2/02-canon.json)

## Identity and coverage

A project identity compartilhada tem root `cb2d1f381149185d0062da14b1bc5a54a68f85ab`; este pacote congela somente o HEAD `0bfc01128c93ebb49053ce1fe99f2b3b7cc31554` de `ent_geovation`.

O mapa cobre o ponto de entrada Websintesi e o módulo trace_filter. O segundo checkout da mesma identidade não é contado nem usado como atalho de evidência.

## Layers and responsibilities

A camada `websintesi-entry` integra parâmetros e saída por tupi; `selection-filter` encapsula a representação de filtros e a query.

As public APIs ficam separadas das funções apenas implementadas, e o módulo de entrada não é confundido com a biblioteca low-level itp.

## Public API

Foram registradas três APIs HEAD e zero working_delta: FUNCAO_WS, new_trace_filter e delete_trace_filter.

A construção e destruição do filtro têm declaração em `Websintesi/Fontes/trace_filter.h:17` e `Websintesi/Fontes/trace_filter.h:19`, com implementações correspondentes.

## Internal modules

`ent_geovation.c` contém a integração, enquanto `trace_filter.c` implementa a lista ligada e a serialização da seleção.

extract_query aparece em `Websintesi/Fontes/trace_filter.c:117`; sua ausência da lista de APIs é decisão de escopo baseada no header, não negação da função.

## Dependencies

A direção é consumer → provider. Há evidência de include em `Websintesi/Fontes/ent_geovation.c:17` e link em `Websintesi/Fontes/set_ambiente.sh:51` para tupi.

O handoff contém registros extras para as arestas estáticas; nenhum grafo global foi escrito nesta etapa.

## Ownership and lifetime

new_trace_filter aloca um nó, define next e inicializa range como NULL. delete_trace_filter percorre nós e ranges, liberando strings e estruturas.

Por isso o mapa atribui ao caller a ownership da cadeia retornada, sem inferir ownership para tupi_data além da criação evidenciada.

## State and concurrency

O state coberto é trace_filter com key, range e next mutáveis. Não foi observado contrato de threads nos trechos citados; nenhuma garantia de thread safety é declarada.

A query é formada a partir do estado da lista, portanto mutações anteriores à serialização alteram o resultado.

## Coupling and invariants

O acoplamento com tupi está sustentado por include, chamada de criação e link. A representação do filtro acopla key/range/next à query final.

A destruição deve alcançar todos os nós e ranges da cadeia; a implementação iterativa é a evidência desse invariante.

## Evidence and limitations

Todas as contagens são HEAD=3 e working_delta=0; fontes working e o checkout sai_geovation não foram incorporados.

Não se afirma completude dinâmica, cobertura de todos os consumers ou exaustividade de APIs fora dos headers inspecionados. A tabela abaixo reconcilia mapa, guia, catálogo e handoff.

| evidence_id | library_id | checkout | root_commit | citation | symbol | source_kind | revision | mode | sha256 | digest_policy | scope | consumers |

| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |

| `evidence:ent_geovation_sai_geovation:filter-type` | `ent_geovation_sai_geovation` | `ent_geovation` | `cb2d1f381149185d0062da14b1bc5a54a68f85ab` | `Websintesi/Fontes/trace_filter.h:11` | `trace_filter` | `code-header` | `0bfc01128c93ebb49053ce1fe99f2b3b7cc31554` | `head` | `3241ef7282aa435227cd882a7660265d509421b6202a087aae7d6f7ec4b6a204` | `cooperatio-sha256-utf8-sig-lf-or-raw-v1` | `declared-static-mapping` | `guide,map` |

| `evidence:ent_geovation_sai_geovation:filter-new-declaration` | `ent_geovation_sai_geovation` | `ent_geovation` | `cb2d1f381149185d0062da14b1bc5a54a68f85ab` | `Websintesi/Fontes/trace_filter.h:17` | `new_trace_filter` | `code-header` | `0bfc01128c93ebb49053ce1fe99f2b3b7cc31554` | `head` | `3241ef7282aa435227cd882a7660265d509421b6202a087aae7d6f7ec4b6a204` | `cooperatio-sha256-utf8-sig-lf-or-raw-v1` | `declared-static-mapping` | `guide,map` |

| `evidence:ent_geovation_sai_geovation:filter-delete-declaration` | `ent_geovation_sai_geovation` | `ent_geovation` | `cb2d1f381149185d0062da14b1bc5a54a68f85ab` | `Websintesi/Fontes/trace_filter.h:19` | `delete_trace_filter` | `code-header` | `0bfc01128c93ebb49053ce1fe99f2b3b7cc31554` | `head` | `3241ef7282aa435227cd882a7660265d509421b6202a087aae7d6f7ec4b6a204` | `cooperatio-sha256-utf8-sig-lf-or-raw-v1` | `declared-static-mapping` | `guide,map` |

| `evidence:ent_geovation_sai_geovation:filter-new-implementation` | `ent_geovation_sai_geovation` | `ent_geovation` | `cb2d1f381149185d0062da14b1bc5a54a68f85ab` | `Websintesi/Fontes/trace_filter.c:17` | `new_trace_filter` | `code-source` | `0bfc01128c93ebb49053ce1fe99f2b3b7cc31554` | `head` | `70cb5e95ec96aae42e5f9db964bdf750eaf888140570cc847eb95ace8b42d5d5` | `cooperatio-sha256-utf8-sig-lf-or-raw-v1` | `declared-static-mapping` | `guide,map` |

| `evidence:ent_geovation_sai_geovation:filter-delete-implementation` | `ent_geovation_sai_geovation` | `ent_geovation` | `cb2d1f381149185d0062da14b1bc5a54a68f85ab` | `Websintesi/Fontes/trace_filter.c:25` | `delete_trace_filter` | `code-source` | `0bfc01128c93ebb49053ce1fe99f2b3b7cc31554` | `head` | `70cb5e95ec96aae42e5f9db964bdf750eaf888140570cc847eb95ace8b42d5d5` | `cooperatio-sha256-utf8-sig-lf-or-raw-v1` | `declared-static-mapping` | `guide,map` |

| `evidence:ent_geovation_sai_geovation:filter-query-implementation` | `ent_geovation_sai_geovation` | `ent_geovation` | `cb2d1f381149185d0062da14b1bc5a54a68f85ab` | `Websintesi/Fontes/trace_filter.c:117` | `extract_query` | `code-source` | `0bfc01128c93ebb49053ce1fe99f2b3b7cc31554` | `head` | `70cb5e95ec96aae42e5f9db964bdf750eaf888140570cc847eb95ace8b42d5d5` | `cooperatio-sha256-utf8-sig-lf-or-raw-v1` | `declared-static-mapping` | `guide,map` |

| `evidence:ent_geovation_sai_geovation:entry-point` | `ent_geovation_sai_geovation` | `ent_geovation` | `cb2d1f381149185d0062da14b1bc5a54a68f85ab` | `Websintesi/Fontes/ent_geovation.c:31` | `FUNCAO_WS` | `code-source` | `0bfc01128c93ebb49053ce1fe99f2b3b7cc31554` | `head` | `c64638280c2228b1f58c7c7315a8065e72bd66e3b5ee1a12868875a53d385839` | `cooperatio-sha256-utf8-sig-lf-or-raw-v1` | `declared-static-mapping` | `guide,map` |

| `evidence:ent_geovation_sai_geovation:tupi-include` | `ent_geovation_sai_geovation` | `ent_geovation` | `cb2d1f381149185d0062da14b1bc5a54a68f85ab` | `Websintesi/Fontes/ent_geovation.c:17` | `tupi/tupi.h` | `code-header` | `0bfc01128c93ebb49053ce1fe99f2b3b7cc31554` | `head` | `c64638280c2228b1f58c7c7315a8065e72bd66e3b5ee1a12868875a53d385839` | `cooperatio-sha256-utf8-sig-lf-or-raw-v1` | `declared-static-mapping` | `guide,map` |

| `evidence:ent_geovation_sai_geovation:tupi-data-create` | `ent_geovation_sai_geovation` | `ent_geovation` | `cb2d1f381149185d0062da14b1bc5a54a68f85ab` | `Websintesi/Fontes/ent_geovation.c:214` | `tupi_new_data` | `code-source` | `0bfc01128c93ebb49053ce1fe99f2b3b7cc31554` | `head` | `c64638280c2228b1f58c7c7315a8065e72bd66e3b5ee1a12868875a53d385839` | `cooperatio-sha256-utf8-sig-lf-or-raw-v1` | `declared-static-mapping` | `guide,map` |

| `evidence:ent_geovation_sai_geovation:build-tupi-link` | `ent_geovation_sai_geovation` | `ent_geovation` | `cb2d1f381149185d0062da14b1bc5a54a68f85ab` | `Websintesi/Fontes/set_ambiente.sh:51` | `-ltupi` | `build` | `0bfc01128c93ebb49053ce1fe99f2b3b7cc31554` | `head` | `652e44cb145a0c2e9d24f45024f7345f77171e3582dd62ccc0fa9c0e0e07b503` | `cooperatio-sha256-utf8-sig-lf-or-raw-v1` | `declared-static-mapping` | `guide,map` |
