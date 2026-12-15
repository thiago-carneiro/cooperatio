# sai_itp — mapa de arquitetura

Canon: [production-cell-mapeamento-v2/02-canon.json](../../../production-cell-mapeamento-v2/02-canon.json)

## Identity and coverage

sai_itp tem root `c68847ade5270e586db7718a68e78d6cb5ef7492` e HEAD `a7c24873ec5182cb400f757c68168ea1a5daaac6`.

A cobertura reúne entrada Websintesi e common de escrita/indexação, sem incorporar deltas working.

## Layers and responsibilities

output-entry cuida de diretório, layout e runtime; indexed-write cuida de contexto, feed/write e finalização.

O contexto opaco permanece separado dos handles tupi e uitp_indexer.

## Public API

Sete APIs HEAD e zero working_delta incluem check, factories, write/feed, finish, layout e FUNCAO_WS.

As implementações de create e finish foram citadas junto às declarações para sustentar lifetime.

## Internal modules

Comum/sai_itp.c implementa o estado e seus buffers; Websintesi/Fontes/sai_itp.c declara a integração do programa.

As funções auxiliares static de flush e alocação não foram promovidas a public API.

## Dependencies

O handoff registra sai_itp→tupi e sai_itp→xtplib_c por includes no entry, e sai_itp→uitp_indexer por Comum/sai_itp.h:12.

As direções são consumer→provider; nenhuma dependência foi deduzida do nome do contexto.

## Ownership and lifetime

sai_itp_indexer cria o contexto; finish drena o estado, finaliza indexer, apaga headers/buffers e libera o contexto.

O caller deve manter itp_data_out durante as operações que o referenciam.

## State and concurrency

feeding, feed_threads e os arrays pendentes delimitam o estado de lotes e finalização.

Não se relata quantas threads o runtime concedeu; este é um mapa estático.

## Coupling and invariants

A escrita/indexação acopla tupi, uitp_indexer e XTP ao contexto, cuja finalização deve ocorrer depois dos feeds.

O campo indexer vira NULL no finish; buffers pendentes são liberados no mesmo caminho.

## Evidence and limitations

As contagens são head=7, working_delta=0 e total=7; catálogo com 14 evidências somente HEAD.

O handoff contém 17 registros, incluindo três includes extras; nenhuma consolidação global foi executada.

| evidence_id | library_id | checkout | root_commit | citation | symbol | source_kind | revision | mode | sha256 | digest_policy | scope | consumers |

| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |

| `evidence:sai_itp:directory-check` | `sai_itp` | `sai_itp` | `c68847ade5270e586db7718a68e78d6cb5ef7492` | `Comum/sai_itp.h:20` | `check_itp_directory` | `code-header` | `a7c24873ec5182cb400f757c68168ea1a5daaac6` | `head` | `c2691bfc0cf1aa0887c3b820d4915178c5da5e791ca1949c901fb60acf4d99a1` | `cooperatio-sha256-utf8-sig-lf-or-raw-v1` | `declared-static-mapping` | `guide,map` |

| `evidence:sai_itp:context-declaration` | `sai_itp` | `sai_itp` | `c68847ade5270e586db7718a68e78d6cb5ef7492` | `Comum/sai_itp.h:27` | `sai_itp_indexer_ctx` | `code-header` | `a7c24873ec5182cb400f757c68168ea1a5daaac6` | `head` | `c2691bfc0cf1aa0887c3b820d4915178c5da5e791ca1949c901fb60acf4d99a1` | `cooperatio-sha256-utf8-sig-lf-or-raw-v1` | `declared-static-mapping` | `guide,map` |

| `evidence:sai_itp:indexer-create` | `sai_itp` | `sai_itp` | `c68847ade5270e586db7718a68e78d6cb5ef7492` | `Comum/sai_itp.h:29` | `sai_itp_indexer` | `code-header` | `a7c24873ec5182cb400f757c68168ea1a5daaac6` | `head` | `c2691bfc0cf1aa0887c3b820d4915178c5da5e791ca1949c901fb60acf4d99a1` | `cooperatio-sha256-utf8-sig-lf-or-raw-v1` | `declared-static-mapping` | `guide,map` |

| `evidence:sai_itp:trace-write` | `sai_itp` | `sai_itp` | `c68847ade5270e586db7718a68e78d6cb5ef7492` | `Comum/sai_itp.h:31` | `sai_itp_write` | `code-header` | `a7c24873ec5182cb400f757c68168ea1a5daaac6` | `head` | `c2691bfc0cf1aa0887c3b820d4915178c5da5e791ca1949c901fb60acf4d99a1` | `cooperatio-sha256-utf8-sig-lf-or-raw-v1` | `declared-static-mapping` | `guide,map` |

| `evidence:sai_itp:trace-feed` | `sai_itp` | `sai_itp` | `c68847ade5270e586db7718a68e78d6cb5ef7492` | `Comum/sai_itp.h:38` | `sai_itp_feed` | `code-header` | `a7c24873ec5182cb400f757c68168ea1a5daaac6` | `head` | `c2691bfc0cf1aa0887c3b820d4915178c5da5e791ca1949c901fb60acf4d99a1` | `cooperatio-sha256-utf8-sig-lf-or-raw-v1` | `declared-static-mapping` | `guide,map` |

| `evidence:sai_itp:indexer-finish-declaration` | `sai_itp` | `sai_itp` | `c68847ade5270e586db7718a68e78d6cb5ef7492` | `Comum/sai_itp.h:44` | `sai_itp_indexer_finish` | `code-header` | `a7c24873ec5182cb400f757c68168ea1a5daaac6` | `head` | `c2691bfc0cf1aa0887c3b820d4915178c5da5e791ca1949c901fb60acf4d99a1` | `cooperatio-sha256-utf8-sig-lf-or-raw-v1` | `declared-static-mapping` | `guide,map` |

| `evidence:sai_itp:layout-fill` | `sai_itp` | `sai_itp` | `c68847ade5270e586db7718a68e78d6cb5ef7492` | `Comum/sai_itp.h:46` | `tupi_fill_layout` | `code-header` | `a7c24873ec5182cb400f757c68168ea1a5daaac6` | `head` | `c2691bfc0cf1aa0887c3b820d4915178c5da5e791ca1949c901fb60acf4d99a1` | `cooperatio-sha256-utf8-sig-lf-or-raw-v1` | `declared-static-mapping` | `guide,map` |

| `evidence:sai_itp:context-state` | `sai_itp` | `sai_itp` | `c68847ade5270e586db7718a68e78d6cb5ef7492` | `Comum/sai_itp.c:106` | `struct sai_itp_indexer_ctx` | `code-source` | `a7c24873ec5182cb400f757c68168ea1a5daaac6` | `head` | `7dcfe2edcceeec69212f0a8472b69e07391d56a44bf308799cd5b8e933b5b938` | `cooperatio-sha256-utf8-sig-lf-or-raw-v1` | `declared-static-mapping` | `guide,map` |

| `evidence:sai_itp:indexer-finish-implementation` | `sai_itp` | `sai_itp` | `c68847ade5270e586db7718a68e78d6cb5ef7492` | `Comum/sai_itp.c:228` | `sai_itp_indexer_finish` | `code-source` | `a7c24873ec5182cb400f757c68168ea1a5daaac6` | `head` | `7dcfe2edcceeec69212f0a8472b69e07391d56a44bf308799cd5b8e933b5b938` | `cooperatio-sha256-utf8-sig-lf-or-raw-v1` | `declared-static-mapping` | `guide,map` |

| `evidence:sai_itp:indexer-create-implementation` | `sai_itp` | `sai_itp` | `c68847ade5270e586db7718a68e78d6cb5ef7492` | `Comum/sai_itp.c:258` | `sai_itp_indexer` | `code-source` | `a7c24873ec5182cb400f757c68168ea1a5daaac6` | `head` | `7dcfe2edcceeec69212f0a8472b69e07391d56a44bf308799cd5b8e933b5b938` | `cooperatio-sha256-utf8-sig-lf-or-raw-v1` | `declared-static-mapping` | `guide,map` |

| `evidence:sai_itp:websintesi-entry` | `sai_itp` | `sai_itp` | `c68847ade5270e586db7718a68e78d6cb5ef7492` | `Websintesi/Fontes/sai_itp.c:51` | `FUNCAO_WS` | `code-source` | `a7c24873ec5182cb400f757c68168ea1a5daaac6` | `head` | `67c0f7d0ea450dabacfecbd168ebe7c244c89fac3e3c2c26aa2ca2fdf17e8d30` | `cooperatio-sha256-utf8-sig-lf-or-raw-v1` | `declared-static-mapping` | `guide,map` |

| `evidence:sai_itp:tupi-include` | `sai_itp` | `sai_itp` | `c68847ade5270e586db7718a68e78d6cb5ef7492` | `Websintesi/Fontes/sai_itp.c:19` | `tupi/tupi.h` | `code-header` | `a7c24873ec5182cb400f757c68168ea1a5daaac6` | `head` | `67c0f7d0ea450dabacfecbd168ebe7c244c89fac3e3c2c26aa2ca2fdf17e8d30` | `cooperatio-sha256-utf8-sig-lf-or-raw-v1` | `declared-static-mapping` | `guide,map` |

| `evidence:sai_itp:xtp-include` | `sai_itp` | `sai_itp` | `c68847ade5270e586db7718a68e78d6cb5ef7492` | `Websintesi/Fontes/sai_itp.c:20` | `XTP.h` | `code-header` | `a7c24873ec5182cb400f757c68168ea1a5daaac6` | `head` | `67c0f7d0ea450dabacfecbd168ebe7c244c89fac3e3c2c26aa2ca2fdf17e8d30` | `cooperatio-sha256-utf8-sig-lf-or-raw-v1` | `declared-static-mapping` | `guide,map` |

| `evidence:sai_itp:indexer-include` | `sai_itp` | `sai_itp` | `c68847ade5270e586db7718a68e78d6cb5ef7492` | `Comum/sai_itp.h:12` | `uitp_indexer.h` | `code-header` | `a7c24873ec5182cb400f757c68168ea1a5daaac6` | `head` | `c2691bfc0cf1aa0887c3b820d4915178c5da5e791ca1949c901fb60acf4d99a1` | `cooperatio-sha256-utf8-sig-lf-or-raw-v1` | `declared-static-mapping` | `guide,map` |
