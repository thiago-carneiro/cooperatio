# xtplib_c — mapa de arquitetura

Canon: [production-cell-mapeamento-v2/02-canon.json](../../../production-cell-mapeamento-v2/02-canon.json)

## Identity and coverage

xtplib_c tem root `80a00b0b99671d69c99a6fe25c9c08e3b3ba7bad` e HEAD `8be9a2b1b959f5a1857d015f1e84fed976d425c3`. XTP nomeia o formato, não outra identidade.

O mapa separa objetos modernos writer/read do modelo XTP_Data legado.

## Layers and responsibilities

index-writing produz o formato; index-reading oferece queries; legacy-model preserva open/destroy e word_list anteriores.

Essa separação evita atribuir campos internos aos handles opaque modernos.

## Public API

Treze APIs HEAD e zero working_delta cobrem dois tipos, operações writer/read e o par legado open/destroy.

As funções modernas xtp_read_* não são substituídas pelas deprecated; cada família permanece na citação própria.

## Internal modules

xtp_writer.c e xtp_writer_omp.c implementam a escrita; xtp_reader.c e xtp_read_query.c sustentam as consultas.

O build liga Threads::Threads no consumer xtplib_c, sem presumir versão do pacote externo.

## Dependencies

O handoff inclui xtplib_c→external:threads por Fontes/CMakeLists.txt:53, com direção consumer→provider.

Nenhuma aresta para itp foi inventada por compartilhamento do formato; dependências internas exigiriam evidência própria.

## Ownership and lifetime

writer_create/destroy e read_open/destroy delimitam handles opaque; xtp_destroy libera o modelo legado em cascata.

O destroy do writer recebe ponteiro para o handle e o zera, sem expor seus campos.

## State and concurrency

o estado moderno é opaco; somente XTP_Data expõe itp_path e word_list no mapa.

feed_begin/feed_put usam thread_id e slot, mas isso não informa quantos workers o runtime executou.

## Coupling and invariants

A escrita acopla sessões feed e Threads::Threads; a leitura mantém o handle até queries e destroy.

A identificação dos resultados por XTP_Index deve permanecer consistente com o formato consultado.

## Evidence and limitations

As contagens são head=13, working_delta=0 e total=13; catálogo contém 17 evidências HEAD.

O handoff contém 18 registros, incluindo uma dependência externa de build. Nenhum grafo global foi emitido.

| evidence_id | library_id | checkout | root_commit | citation | symbol | source_kind | revision | mode | sha256 | digest_policy | scope | consumers |

| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |

| `evidence:xtplib_c:writer-type` | `xtplib_c` | `xtplib_c` | `80a00b0b99671d69c99a6fe25c9c08e3b3ba7bad` | `Includes/XTP_write.h:29` | `XTP_Part_Writer` | `code-header` | `8be9a2b1b959f5a1857d015f1e84fed976d425c3` | `head` | `219a14852ac5e771db0d87e4dc43a1b452046b9034bfbfc48286fc79bf3d4c90` | `cooperatio-sha256-utf8-sig-lf-or-raw-v1` | `declared-static-mapping` | `guide,map` |

| `evidence:xtplib_c:writer-create` | `xtplib_c` | `xtplib_c` | `80a00b0b99671d69c99a6fe25c9c08e3b3ba7bad` | `Includes/XTP_write.h:45` | `xtp_part_writer_create` | `code-header` | `8be9a2b1b959f5a1857d015f1e84fed976d425c3` | `head` | `219a14852ac5e771db0d87e4dc43a1b452046b9034bfbfc48286fc79bf3d4c90` | `cooperatio-sha256-utf8-sig-lf-or-raw-v1` | `declared-static-mapping` | `guide,map` |

| `evidence:xtplib_c:writer-destroy` | `xtplib_c` | `xtplib_c` | `80a00b0b99671d69c99a6fe25c9c08e3b3ba7bad` | `Includes/XTP_write.h:51` | `xtp_part_writer_destroy` | `code-header` | `8be9a2b1b959f5a1857d015f1e84fed976d425c3` | `head` | `219a14852ac5e771db0d87e4dc43a1b452046b9034bfbfc48286fc79bf3d4c90` | `cooperatio-sha256-utf8-sig-lf-or-raw-v1` | `declared-static-mapping` | `guide,map` |

| `evidence:xtplib_c:writer-feed-begin` | `xtplib_c` | `xtplib_c` | `80a00b0b99671d69c99a6fe25c9c08e3b3ba7bad` | `Includes/XTP_write.h:276` | `xtp_part_writer_feed_begin` | `code-header` | `8be9a2b1b959f5a1857d015f1e84fed976d425c3` | `head` | `219a14852ac5e771db0d87e4dc43a1b452046b9034bfbfc48286fc79bf3d4c90` | `cooperatio-sha256-utf8-sig-lf-or-raw-v1` | `declared-static-mapping` | `guide,map` |

| `evidence:xtplib_c:writer-feed-put` | `xtplib_c` | `xtplib_c` | `80a00b0b99671d69c99a6fe25c9c08e3b3ba7bad` | `Includes/XTP_write.h:279` | `xtp_part_writer_feed_put` | `code-header` | `8be9a2b1b959f5a1857d015f1e84fed976d425c3` | `head` | `219a14852ac5e771db0d87e4dc43a1b452046b9034bfbfc48286fc79bf3d4c90` | `cooperatio-sha256-utf8-sig-lf-or-raw-v1` | `declared-static-mapping` | `guide,map` |

| `evidence:xtplib_c:read-type` | `xtplib_c` | `xtplib_c` | `80a00b0b99671d69c99a6fe25c9c08e3b3ba7bad` | `Includes/XTP_read.h:14` | `XTP_Read_Data` | `code-header` | `8be9a2b1b959f5a1857d015f1e84fed976d425c3` | `head` | `fb2ed8504874ed5129f4d611b349c2c44e96d93665bf6c9a8152a33e9b43c905` | `cooperatio-sha256-utf8-sig-lf-or-raw-v1` | `declared-static-mapping` | `guide,map` |

| `evidence:xtplib_c:read-open` | `xtplib_c` | `xtplib_c` | `80a00b0b99671d69c99a6fe25c9c08e3b3ba7bad` | `Includes/XTP_read.h:40` | `xtp_read_open` | `code-header` | `8be9a2b1b959f5a1857d015f1e84fed976d425c3` | `head` | `fb2ed8504874ed5129f4d611b349c2c44e96d93665bf6c9a8152a33e9b43c905` | `cooperatio-sha256-utf8-sig-lf-or-raw-v1` | `declared-static-mapping` | `guide,map` |

| `evidence:xtplib_c:read-destroy` | `xtplib_c` | `xtplib_c` | `80a00b0b99671d69c99a6fe25c9c08e3b3ba7bad` | `Includes/XTP_read.h:118` | `xtp_read_destroy` | `code-header` | `8be9a2b1b959f5a1857d015f1e84fed976d425c3` | `head` | `fb2ed8504874ed5129f4d611b349c2c44e96d93665bf6c9a8152a33e9b43c905` | `cooperatio-sha256-utf8-sig-lf-or-raw-v1` | `declared-static-mapping` | `guide,map` |

| `evidence:xtplib_c:read-indexes` | `xtplib_c` | `xtplib_c` | `80a00b0b99671d69c99a6fe25c9c08e3b3ba7bad` | `Includes/XTP_read.h:131` | `xtp_read_get_trace_indexes` | `code-header` | `8be9a2b1b959f5a1857d015f1e84fed976d425c3` | `head` | `fb2ed8504874ed5129f4d611b349c2c44e96d93665bf6c9a8152a33e9b43c905` | `cooperatio-sha256-utf8-sig-lf-or-raw-v1` | `declared-static-mapping` | `guide,map` |

| `evidence:xtplib_c:read-min-max` | `xtplib_c` | `xtplib_c` | `80a00b0b99671d69c99a6fe25c9c08e3b3ba7bad` | `Includes/XTP_read.h:181` | `xtp_read_get_min_max` | `code-header` | `8be9a2b1b959f5a1857d015f1e84fed976d425c3` | `head` | `fb2ed8504874ed5129f4d611b349c2c44e96d93665bf6c9a8152a33e9b43c905` | `cooperatio-sha256-utf8-sig-lf-or-raw-v1` | `declared-static-mapping` | `guide,map` |

| `evidence:xtplib_c:read-query` | `xtplib_c` | `xtplib_c` | `80a00b0b99671d69c99a6fe25c9c08e3b3ba7bad` | `Includes/XTP_read.h:264` | `xtp_read_query_trace_indexes` | `code-header` | `8be9a2b1b959f5a1857d015f1e84fed976d425c3` | `head` | `fb2ed8504874ed5129f4d611b349c2c44e96d93665bf6c9a8152a33e9b43c905` | `cooperatio-sha256-utf8-sig-lf-or-raw-v1` | `declared-static-mapping` | `guide,map` |

| `evidence:xtplib_c:legacy-data-type` | `xtplib_c` | `xtplib_c` | `80a00b0b99671d69c99a6fe25c9c08e3b3ba7bad` | `Includes/XTP.h:42` | `XTP_Data` | `code-header` | `8be9a2b1b959f5a1857d015f1e84fed976d425c3` | `head` | `713c1f5c04bbac28f07ccd85a056f69472ecaf54044e6befa2c256f4bb602295` | `cooperatio-sha256-utf8-sig-lf-or-raw-v1` | `declared-static-mapping` | `guide,map` |

| `evidence:xtplib_c:legacy-data-path` | `xtplib_c` | `xtplib_c` | `80a00b0b99671d69c99a6fe25c9c08e3b3ba7bad` | `Includes/XTP.h:44` | `itp_path` | `code-header` | `8be9a2b1b959f5a1857d015f1e84fed976d425c3` | `head` | `713c1f5c04bbac28f07ccd85a056f69472ecaf54044e6befa2c256f4bb602295` | `cooperatio-sha256-utf8-sig-lf-or-raw-v1` | `declared-static-mapping` | `guide,map` |

| `evidence:xtplib_c:legacy-data-words` | `xtplib_c` | `xtplib_c` | `80a00b0b99671d69c99a6fe25c9c08e3b3ba7bad` | `Includes/XTP.h:48` | `word_list` | `code-header` | `8be9a2b1b959f5a1857d015f1e84fed976d425c3` | `head` | `713c1f5c04bbac28f07ccd85a056f69472ecaf54044e6befa2c256f4bb602295` | `cooperatio-sha256-utf8-sig-lf-or-raw-v1` | `declared-static-mapping` | `guide,map` |

| `evidence:xtplib_c:legacy-open` | `xtplib_c` | `xtplib_c` | `80a00b0b99671d69c99a6fe25c9c08e3b3ba7bad` | `Includes/XTP.h:77` | `xtp_open` | `code-header` | `8be9a2b1b959f5a1857d015f1e84fed976d425c3` | `head` | `713c1f5c04bbac28f07ccd85a056f69472ecaf54044e6befa2c256f4bb602295` | `cooperatio-sha256-utf8-sig-lf-or-raw-v1` | `declared-static-mapping` | `guide,map` |

| `evidence:xtplib_c:legacy-destroy` | `xtplib_c` | `xtplib_c` | `80a00b0b99671d69c99a6fe25c9c08e3b3ba7bad` | `Includes/XTP.h:86` | `xtp_destroy` | `code-header` | `8be9a2b1b959f5a1857d015f1e84fed976d425c3` | `head` | `713c1f5c04bbac28f07ccd85a056f69472ecaf54044e6befa2c256f4bb602295` | `cooperatio-sha256-utf8-sig-lf-or-raw-v1` | `declared-static-mapping` | `guide,map` |

| `evidence:xtplib_c:build-thread-link` | `xtplib_c` | `xtplib_c` | `80a00b0b99671d69c99a6fe25c9c08e3b3ba7bad` | `Fontes/CMakeLists.txt:53` | `Threads::Threads` | `build` | `8be9a2b1b959f5a1857d015f1e84fed976d425c3` | `head` | `bfec79569e9826e0348d725c795d6fc0e2f235fb5831e5a260825573f67d0e5b` | `cooperatio-sha256-utf8-sig-lf-or-raw-v1` | `declared-static-mapping` | `guide,map` |
