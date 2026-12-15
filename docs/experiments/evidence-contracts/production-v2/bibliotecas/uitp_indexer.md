# uitp_indexer — mapa de arquitetura

Canon: [production-cell-mapeamento-v2/02-canon.json](../../../production-cell-mapeamento-v2/02-canon.json)

## Identity and coverage

uitp_indexer tem root `cd7c4b517a8d04e3663bd41b4101f3a97648b18c` e HEAD `8c4f34777c5207570ee62c6de9c05991d1b5f2fb`.

Os quatro worktrees auxiliares compartilham essa identidade e não foram usados como fonte.

## Layers and responsibilities

index-production cria índices; ordered-access consome a lista resultante por iterator.

O feed paralelo e os módulos proc não entram nesta amostra, mantendo suas ausências como limite de cobertura.

## Public API

Nove APIs HEAD e zero working_delta cobrem init/add/finish do indexer e init/has_next/next/next_header/finish do iterator.

finish_status é mantido separado de finish void para não apagar o contrato de retorno.

## Internal modules

Includes/uitp_indexer.h declara XTP_Part e words, enquanto Includes/uitp_indexed_iter.h declara partition, lista e cursor.

Tipos internos e filtros são mencionados apenas na medida necessária para lifetime e navegação.

## Dependencies

O handoff registra uitp_indexer→tupi por Includes/uitp_indexer.h:13 e uitp_indexer→xtplib_c por Includes/uitp_indexer.h:14.

A aresta para XTP usa o header efetivamente incluído, não a semelhança com o nome da library.

## Ownership and lifetime

Indexer é finalizado por finish ou finish_status; iterator exige finish antes de qualquer free externo.

Esse finish fecha a partition, libera trace_list e zera a struct, segundo o contrato do header.

## State and concurrency

new_words, XTP_Part e has_index controlam a produção; trace_list, trace_len e current controlam a iteração.

Não se infere número de threads nem comportamento sob concorrência.

## Coupling and invariants

A escrita do índice depende de tupi e XTP, enquanto a leitura mantém a partition e o cursor durante o consumo.

O iterator não pode ser liberado por free sozinho; finish é o invariante de recurso.

## Evidence and limitations

As contagens são head=9, working_delta=0 e total=9; catálogo contém 21 evidências HEAD.

O handoff contém 23 registros, incluindo duas dependências. Nenhum feed físico ou teste de runtime foi executado.

| evidence_id | library_id | checkout | root_commit | citation | symbol | source_kind | revision | mode | sha256 | digest_policy | scope | consumers |

| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |

| `evidence:uitp_indexer:indexer-type` | `uitp_indexer` | `uitp_indexer` | `cd7c4b517a8d04e3663bd41b4101f3a97648b18c` | `Includes/uitp_indexer.h:22` | `uitp_indexer` | `code-header` | `8c4f34777c5207570ee62c6de9c05991d1b5f2fb` | `head` | `856ebdbb1c727e29e09634b82e421fa09e6d296b2a6fa0c557f35ee769f9275a` | `cooperatio-sha256-utf8-sig-lf-or-raw-v1` | `declared-static-mapping` | `guide,map` |

| `evidence:uitp_indexer:indexer-size-state` | `uitp_indexer` | `uitp_indexer` | `cd7c4b517a8d04e3663bd41b4101f3a97648b18c` | `Includes/uitp_indexer.h:23` | `new_words_size` | `code-header` | `8c4f34777c5207570ee62c6de9c05991d1b5f2fb` | `head` | `856ebdbb1c727e29e09634b82e421fa09e6d296b2a6fa0c557f35ee769f9275a` | `cooperatio-sha256-utf8-sig-lf-or-raw-v1` | `declared-static-mapping` | `guide,map` |

| `evidence:uitp_indexer:indexer-flag-state` | `uitp_indexer` | `uitp_indexer` | `cd7c4b517a8d04e3663bd41b4101f3a97648b18c` | `Includes/uitp_indexer.h:24` | `has_index` | `code-header` | `8c4f34777c5207570ee62c6de9c05991d1b5f2fb` | `head` | `856ebdbb1c727e29e09634b82e421fa09e6d296b2a6fa0c557f35ee769f9275a` | `cooperatio-sha256-utf8-sig-lf-or-raw-v1` | `declared-static-mapping` | `guide,map` |

| `evidence:uitp_indexer:indexer-xtp-state` | `uitp_indexer` | `uitp_indexer` | `cd7c4b517a8d04e3663bd41b4101f3a97648b18c` | `Includes/uitp_indexer.h:25` | `xtp_part` | `code-header` | `8c4f34777c5207570ee62c6de9c05991d1b5f2fb` | `head` | `856ebdbb1c727e29e09634b82e421fa09e6d296b2a6fa0c557f35ee769f9275a` | `cooperatio-sha256-utf8-sig-lf-or-raw-v1` | `declared-static-mapping` | `guide,map` |

| `evidence:uitp_indexer:indexer-words-state` | `uitp_indexer` | `uitp_indexer` | `cd7c4b517a8d04e3663bd41b4101f3a97648b18c` | `Includes/uitp_indexer.h:26` | `new_words` | `code-header` | `8c4f34777c5207570ee62c6de9c05991d1b5f2fb` | `head` | `856ebdbb1c727e29e09634b82e421fa09e6d296b2a6fa0c557f35ee769f9275a` | `cooperatio-sha256-utf8-sig-lf-or-raw-v1` | `declared-static-mapping` | `guide,map` |

| `evidence:uitp_indexer:tupi-include` | `uitp_indexer` | `uitp_indexer` | `cd7c4b517a8d04e3663bd41b4101f3a97648b18c` | `Includes/uitp_indexer.h:13` | `tupi/tupi_types.h` | `code-header` | `8c4f34777c5207570ee62c6de9c05991d1b5f2fb` | `head` | `856ebdbb1c727e29e09634b82e421fa09e6d296b2a6fa0c557f35ee769f9275a` | `cooperatio-sha256-utf8-sig-lf-or-raw-v1` | `declared-static-mapping` | `guide,map` |

| `evidence:uitp_indexer:xtp-include` | `uitp_indexer` | `uitp_indexer` | `cd7c4b517a8d04e3663bd41b4101f3a97648b18c` | `Includes/uitp_indexer.h:14` | `XTP.h` | `code-header` | `8c4f34777c5207570ee62c6de9c05991d1b5f2fb` | `head` | `856ebdbb1c727e29e09634b82e421fa09e6d296b2a6fa0c557f35ee769f9275a` | `cooperatio-sha256-utf8-sig-lf-or-raw-v1` | `declared-static-mapping` | `guide,map` |

| `evidence:uitp_indexer:indexer-init` | `uitp_indexer` | `uitp_indexer` | `cd7c4b517a8d04e3663bd41b4101f3a97648b18c` | `Includes/uitp_indexer.h:31` | `uitp_indexer_init` | `code-header` | `8c4f34777c5207570ee62c6de9c05991d1b5f2fb` | `head` | `856ebdbb1c727e29e09634b82e421fa09e6d296b2a6fa0c557f35ee769f9275a` | `cooperatio-sha256-utf8-sig-lf-or-raw-v1` | `declared-static-mapping` | `guide,map` |

| `evidence:uitp_indexer:indexer-add` | `uitp_indexer` | `uitp_indexer` | `cd7c4b517a8d04e3663bd41b4101f3a97648b18c` | `Includes/uitp_indexer.h:58` | `uitp_indexer_add` | `code-header` | `8c4f34777c5207570ee62c6de9c05991d1b5f2fb` | `head` | `856ebdbb1c727e29e09634b82e421fa09e6d296b2a6fa0c557f35ee769f9275a` | `cooperatio-sha256-utf8-sig-lf-or-raw-v1` | `declared-static-mapping` | `guide,map` |

| `evidence:uitp_indexer:indexer-finish` | `uitp_indexer` | `uitp_indexer` | `cd7c4b517a8d04e3663bd41b4101f3a97648b18c` | `Includes/uitp_indexer.h:77` | `uitp_indexer_finish` | `code-header` | `8c4f34777c5207570ee62c6de9c05991d1b5f2fb` | `head` | `856ebdbb1c727e29e09634b82e421fa09e6d296b2a6fa0c557f35ee769f9275a` | `cooperatio-sha256-utf8-sig-lf-or-raw-v1` | `declared-static-mapping` | `guide,map` |

| `evidence:uitp_indexer:indexer-finish-status` | `uitp_indexer` | `uitp_indexer` | `cd7c4b517a8d04e3663bd41b4101f3a97648b18c` | `Includes/uitp_indexer.h:91` | `uitp_indexer_finish_status` | `code-header` | `8c4f34777c5207570ee62c6de9c05991d1b5f2fb` | `head` | `856ebdbb1c727e29e09634b82e421fa09e6d296b2a6fa0c557f35ee769f9275a` | `cooperatio-sha256-utf8-sig-lf-or-raw-v1` | `declared-static-mapping` | `guide,map` |

| `evidence:uitp_indexer:iterator-type` | `uitp_indexer` | `uitp_indexer` | `cd7c4b517a8d04e3663bd41b4101f3a97648b18c` | `Includes/uitp_indexed_iter.h:22` | `uitp_indexed_iterator` | `code-header` | `8c4f34777c5207570ee62c6de9c05991d1b5f2fb` | `head` | `65c585fad852132f461b67bfc472999b62b9219b9156e0f63536b1ca40d2b32e` | `cooperatio-sha256-utf8-sig-lf-or-raw-v1` | `declared-static-mapping` | `guide,map` |

| `evidence:uitp_indexer:iterator-partition-state` | `uitp_indexer` | `uitp_indexer` | `cd7c4b517a8d04e3663bd41b4101f3a97648b18c` | `Includes/uitp_indexed_iter.h:23` | `partition` | `code-header` | `8c4f34777c5207570ee62c6de9c05991d1b5f2fb` | `head` | `65c585fad852132f461b67bfc472999b62b9219b9156e0f63536b1ca40d2b32e` | `cooperatio-sha256-utf8-sig-lf-or-raw-v1` | `declared-static-mapping` | `guide,map` |

| `evidence:uitp_indexer:iterator-list-state` | `uitp_indexer` | `uitp_indexer` | `cd7c4b517a8d04e3663bd41b4101f3a97648b18c` | `Includes/uitp_indexed_iter.h:24` | `trace_list` | `code-header` | `8c4f34777c5207570ee62c6de9c05991d1b5f2fb` | `head` | `65c585fad852132f461b67bfc472999b62b9219b9156e0f63536b1ca40d2b32e` | `cooperatio-sha256-utf8-sig-lf-or-raw-v1` | `declared-static-mapping` | `guide,map` |

| `evidence:uitp_indexer:iterator-length-state` | `uitp_indexer` | `uitp_indexer` | `cd7c4b517a8d04e3663bd41b4101f3a97648b18c` | `Includes/uitp_indexed_iter.h:25` | `trace_len` | `code-header` | `8c4f34777c5207570ee62c6de9c05991d1b5f2fb` | `head` | `65c585fad852132f461b67bfc472999b62b9219b9156e0f63536b1ca40d2b32e` | `cooperatio-sha256-utf8-sig-lf-or-raw-v1` | `declared-static-mapping` | `guide,map` |

| `evidence:uitp_indexer:iterator-current-state` | `uitp_indexer` | `uitp_indexer` | `cd7c4b517a8d04e3663bd41b4101f3a97648b18c` | `Includes/uitp_indexed_iter.h:26` | `current` | `code-header` | `8c4f34777c5207570ee62c6de9c05991d1b5f2fb` | `head` | `65c585fad852132f461b67bfc472999b62b9219b9156e0f63536b1ca40d2b32e` | `cooperatio-sha256-utf8-sig-lf-or-raw-v1` | `declared-static-mapping` | `guide,map` |

| `evidence:uitp_indexer:iterator-init` | `uitp_indexer` | `uitp_indexer` | `cd7c4b517a8d04e3663bd41b4101f3a97648b18c` | `Includes/uitp_indexed_iter.h:60` | `uitp_indexed_iterator_init` | `code-header` | `8c4f34777c5207570ee62c6de9c05991d1b5f2fb` | `head` | `65c585fad852132f461b67bfc472999b62b9219b9156e0f63536b1ca40d2b32e` | `cooperatio-sha256-utf8-sig-lf-or-raw-v1` | `declared-static-mapping` | `guide,map` |

| `evidence:uitp_indexer:iterator-has-next` | `uitp_indexer` | `uitp_indexer` | `cd7c4b517a8d04e3663bd41b4101f3a97648b18c` | `Includes/uitp_indexed_iter.h:63` | `uitp_indexed_iterator_has_next` | `code-header` | `8c4f34777c5207570ee62c6de9c05991d1b5f2fb` | `head` | `65c585fad852132f461b67bfc472999b62b9219b9156e0f63536b1ca40d2b32e` | `cooperatio-sha256-utf8-sig-lf-or-raw-v1` | `declared-static-mapping` | `guide,map` |

| `evidence:uitp_indexer:iterator-next` | `uitp_indexer` | `uitp_indexer` | `cd7c4b517a8d04e3663bd41b4101f3a97648b18c` | `Includes/uitp_indexed_iter.h:65` | `uitp_indexed_iterator_next` | `code-header` | `8c4f34777c5207570ee62c6de9c05991d1b5f2fb` | `head` | `65c585fad852132f461b67bfc472999b62b9219b9156e0f63536b1ca40d2b32e` | `cooperatio-sha256-utf8-sig-lf-or-raw-v1` | `declared-static-mapping` | `guide,map` |

| `evidence:uitp_indexer:iterator-next-header` | `uitp_indexer` | `uitp_indexer` | `cd7c4b517a8d04e3663bd41b4101f3a97648b18c` | `Includes/uitp_indexed_iter.h:67` | `uitp_indexed_iterator_next_header` | `code-header` | `8c4f34777c5207570ee62c6de9c05991d1b5f2fb` | `head` | `65c585fad852132f461b67bfc472999b62b9219b9156e0f63536b1ca40d2b32e` | `cooperatio-sha256-utf8-sig-lf-or-raw-v1` | `declared-static-mapping` | `guide,map` |

| `evidence:uitp_indexer:iterator-finish` | `uitp_indexer` | `uitp_indexer` | `cd7c4b517a8d04e3663bd41b4101f3a97648b18c` | `Includes/uitp_indexed_iter.h:76` | `uitp_indexed_iterator_finish` | `code-header` | `8c4f34777c5207570ee62c6de9c05991d1b5f2fb` | `head` | `65c585fad852132f461b67bfc472999b62b9219b9156e0f63536b1ca40d2b32e` | `cooperatio-sha256-utf8-sig-lf-or-raw-v1` | `declared-static-mapping` | `guide,map` |
