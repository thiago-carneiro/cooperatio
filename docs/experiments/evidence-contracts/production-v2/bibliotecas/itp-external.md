# itp-external — mapa de arquitetura

Canon: [production-cell-mapeamento-v2/02-canon.json](../../../production-cell-mapeamento-v2/02-canon.json)

## Identity and coverage

itp-external tem root `aeb1c3fc79999918e65020782df1532e52a613e7` e HEAD `5cf7f7267c32192e339e10e6deddb4d6d810e2c0`.

O README declara componentes para ler e escrever dados ITP; os quatro módulos são confirmados por seus próprios Makefiles e headers.

## Layers and responsibilities

external-itp-core reúne low-level e CRC; external-high-level reúne tupi, XTP e indexer.

Esses módulos são subcomponentes da distribuição, não identidades adicionais no inventário.

## Public API

Sete APIs HEAD e zero working_delta cobrem data open/close, CRC init/checksum e indexer init/add/finish.

Os símbolos pertencem ao pacote externo; nenhum número foi copiado dos projetos homônimos.

## Internal modules

libitp, libtupi, libxtplib_c e libuitp_indexer têm targets de archive independentes.

O contrato do indexer preserva estado XTP e usa tipos tupi na fronteira pública.

## Dependencies

A composição interna é evidenciada por build e tipos; o grafo posterior deve distinguir relações internas de uma aresta entre projetos.

Nenhuma dependência externa foi fabricada pelo nome compartilhado dos archives.

## Ownership and lifetime

O caller fecha external itp_data_t com itp_data_close e finaliza uitp_indexer após init/add.

Campos não expostos de itp_data_t ficam vazios no mapa, em vez de receber uma estrutura copiada de outro checkout.

## State and concurrency

O state explícito do indexer contém xtp_part e new_words; o handle low-level permanece opaco.

Não foi observado contrato de concorrência nos arquivos citados.

## Coupling and invariants

A distribuição mantém archives separados sob uma identidade, e as APIs do indexer acoplam tupi e XTP.

A sequência esperada do indexer é init, adds e finish, sem inventar um destruidor para outros objetos.

## Evidence and limitations

As contagens são head=7, working_delta=0 e total=7; o catálogo contém 15 evidências deste HEAD.

Não se reivindica paridade de APIs ou comportamento entre este pacote e os checkouts homônimos. O handoff contém apenas os 15 registros mapper.

| evidence_id | library_id | checkout | root_commit | citation | symbol | source_kind | revision | mode | sha256 | digest_policy | scope | consumers |

| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |

| `evidence:itp-external:external-provenance` | `itp-external` | `itp-external` | `aeb1c3fc79999918e65020782df1532e52a613e7` | `README.md:11` | `read and write itp data` | `code-source` | `5cf7f7267c32192e339e10e6deddb4d6d810e2c0` | `head` | `2967fac63067a7c90e11c10bfcb17373ed0c3f51fe885f31dbe2feee387add63` | `cooperatio-sha256-utf8-sig-lf-or-raw-v1` | `declared-static-mapping` | `guide,map` |

| `evidence:itp-external:libitp-build` | `itp-external` | `itp-external` | `aeb1c3fc79999918e65020782df1532e52a613e7` | `libitp/Makefile:8` | `libitp.a` | `build` | `5cf7f7267c32192e339e10e6deddb4d6d810e2c0` | `head` | `2ba8fe7a4aaed99800229a61e196a6cc3aa874f81b07bb37dca436fe759905a2` | `cooperatio-sha256-utf8-sig-lf-or-raw-v1` | `declared-static-mapping` | `guide,map` |

| `evidence:itp-external:external-data-type` | `itp-external` | `itp-external` | `aeb1c3fc79999918e65020782df1532e52a613e7` | `libitp/itp/data.h:27` | `itp_data_t` | `code-header` | `5cf7f7267c32192e339e10e6deddb4d6d810e2c0` | `head` | `e096e3ec0f9374fc011a20cd3cfb5b24a0dda3c06067ce7b5e45bdbebc1671e4` | `cooperatio-sha256-utf8-sig-lf-or-raw-v1` | `declared-static-mapping` | `guide,map` |

| `evidence:itp-external:external-data-open` | `itp-external` | `itp-external` | `aeb1c3fc79999918e65020782df1532e52a613e7` | `libitp/itp/data.h:68` | `itp_data_open` | `code-header` | `5cf7f7267c32192e339e10e6deddb4d6d810e2c0` | `head` | `e096e3ec0f9374fc011a20cd3cfb5b24a0dda3c06067ce7b5e45bdbebc1671e4` | `cooperatio-sha256-utf8-sig-lf-or-raw-v1` | `declared-static-mapping` | `guide,map` |

| `evidence:itp-external:external-data-close` | `itp-external` | `itp-external` | `aeb1c3fc79999918e65020782df1532e52a613e7` | `libitp/itp/data.h:74` | `itp_data_close` | `code-header` | `5cf7f7267c32192e339e10e6deddb4d6d810e2c0` | `head` | `e096e3ec0f9374fc011a20cd3cfb5b24a0dda3c06067ce7b5e45bdbebc1671e4` | `cooperatio-sha256-utf8-sig-lf-or-raw-v1` | `declared-static-mapping` | `guide,map` |

| `evidence:itp-external:crc-type` | `itp-external` | `itp-external` | `aeb1c3fc79999918e65020782df1532e52a613e7` | `libitp/checksum.h:26` | `itp_crc_t` | `code-header` | `5cf7f7267c32192e339e10e6deddb4d6d810e2c0` | `head` | `9f1a86e50bc544b1beeecf458b2c87299e8bba0e186320cda07cac39064f1a55` | `cooperatio-sha256-utf8-sig-lf-or-raw-v1` | `declared-static-mapping` | `guide,map` |

| `evidence:itp-external:crc-init` | `itp-external` | `itp-external` | `aeb1c3fc79999918e65020782df1532e52a613e7` | `libitp/checksum.h:28` | `itp_crc_init` | `code-header` | `5cf7f7267c32192e339e10e6deddb4d6d810e2c0` | `head` | `9f1a86e50bc544b1beeecf458b2c87299e8bba0e186320cda07cac39064f1a55` | `cooperatio-sha256-utf8-sig-lf-or-raw-v1` | `declared-static-mapping` | `guide,map` |

| `evidence:itp-external:crc-checksum` | `itp-external` | `itp-external` | `aeb1c3fc79999918e65020782df1532e52a613e7` | `libitp/checksum.h:30` | `itp_crc_checksum` | `code-header` | `5cf7f7267c32192e339e10e6deddb4d6d810e2c0` | `head` | `9f1a86e50bc544b1beeecf458b2c87299e8bba0e186320cda07cac39064f1a55` | `cooperatio-sha256-utf8-sig-lf-or-raw-v1` | `declared-static-mapping` | `guide,map` |

| `evidence:itp-external:libtupi-build` | `itp-external` | `itp-external` | `aeb1c3fc79999918e65020782df1532e52a613e7` | `libtupi/Makefile:8` | `libtupi.a` | `build` | `5cf7f7267c32192e339e10e6deddb4d6d810e2c0` | `head` | `34ba19649b272f91f362bc48937a2d41a35bc579bb6f0d0e762a0941ecd210cd` | `cooperatio-sha256-utf8-sig-lf-or-raw-v1` | `declared-static-mapping` | `guide,map` |

| `evidence:itp-external:indexer-type` | `itp-external` | `itp-external` | `aeb1c3fc79999918e65020782df1532e52a613e7` | `libuitp_indexer/uitp_indexer.h:22` | `uitp_indexer` | `code-header` | `5cf7f7267c32192e339e10e6deddb4d6d810e2c0` | `head` | `a1fe8344b8062f96e986f4ba41c150807df7d7bd6eec18c7d6159754c6fc1915` | `cooperatio-sha256-utf8-sig-lf-or-raw-v1` | `declared-static-mapping` | `guide,map` |

| `evidence:itp-external:indexer-init` | `itp-external` | `itp-external` | `aeb1c3fc79999918e65020782df1532e52a613e7` | `libuitp_indexer/uitp_indexer.h:30` | `uitp_indexer_init` | `code-header` | `5cf7f7267c32192e339e10e6deddb4d6d810e2c0` | `head` | `a1fe8344b8062f96e986f4ba41c150807df7d7bd6eec18c7d6159754c6fc1915` | `cooperatio-sha256-utf8-sig-lf-or-raw-v1` | `declared-static-mapping` | `guide,map` |

| `evidence:itp-external:indexer-add` | `itp-external` | `itp-external` | `aeb1c3fc79999918e65020782df1532e52a613e7` | `libuitp_indexer/uitp_indexer.h:56` | `uitp_indexer_add` | `code-header` | `5cf7f7267c32192e339e10e6deddb4d6d810e2c0` | `head` | `a1fe8344b8062f96e986f4ba41c150807df7d7bd6eec18c7d6159754c6fc1915` | `cooperatio-sha256-utf8-sig-lf-or-raw-v1` | `declared-static-mapping` | `guide,map` |

| `evidence:itp-external:indexer-finish` | `itp-external` | `itp-external` | `aeb1c3fc79999918e65020782df1532e52a613e7` | `libuitp_indexer/uitp_indexer.h:60` | `uitp_indexer_finish` | `code-header` | `5cf7f7267c32192e339e10e6deddb4d6d810e2c0` | `head` | `a1fe8344b8062f96e986f4ba41c150807df7d7bd6eec18c7d6159754c6fc1915` | `cooperatio-sha256-utf8-sig-lf-or-raw-v1` | `declared-static-mapping` | `guide,map` |

| `evidence:itp-external:indexer-build` | `itp-external` | `itp-external` | `aeb1c3fc79999918e65020782df1532e52a613e7` | `libuitp_indexer/Makefile:8` | `libuitp_indexer.a` | `build` | `5cf7f7267c32192e339e10e6deddb4d6d810e2c0` | `head` | `691374cd6e718eff2129617125e6f5776a286cdce99e6837bab4a194b5652897` | `cooperatio-sha256-utf8-sig-lf-or-raw-v1` | `declared-static-mapping` | `guide,map` |

| `evidence:itp-external:xtp-build` | `itp-external` | `itp-external` | `aeb1c3fc79999918e65020782df1532e52a613e7` | `libxtplib_c/Makefile:8` | `libxtplib_c.a` | `build` | `5cf7f7267c32192e339e10e6deddb4d6d810e2c0` | `head` | `cd67481cc255a66de62ee60b87f5ade7e9849afdf85381199e60aea6cf9f5221` | `cooperatio-sha256-utf8-sig-lf-or-raw-v1` | `declared-static-mapping` | `guide,map` |
