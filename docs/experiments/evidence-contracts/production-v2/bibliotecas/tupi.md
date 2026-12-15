# tupi — mapa de arquitetura

Canon: [production-cell-mapeamento-v2/02-canon.json](../../../production-cell-mapeamento-v2/02-canon.json)

## Identity and coverage

tupi tem root `0647f4acf044c922930405d6af5f5a3162eb5ec5` e HEAD `fc30525a444f9dd385e93e9f855d6ae06e85eeff`.

A cobertura contratual seleciona data/IO e trace, mantendo working_delta separado e igual a zero.

## Layers and responsibilities

data-io gerencia configuração e navegação do dataset; trace-model gerencia header/samples e lifetime.

A camada high-level conserva tipos low-level visíveis em vez de esconder essa dependência.

## Public API

Nove APIs HEAD e zero working_delta cobrem data new/delete/open/close e trace/header new/delete.

Working Python/SWIG não foi promovido ao HEAD; o delta para escopos ampliados deve ser recomputado no integrator, não presumido.

## Internal modules

tupi_types declara os objetos e seus campos; tupi_io e tupi_trace definem as operações sobre eles.

Iteradores e outros contratos ficam fora desta amostra e não são declarados inexistentes.

## Dependencies

Há evidência de include em Includes/tupi/tupi_types.h:12 e link em Fontes/CMakeLists.txt:95 para tupi→itp.

As duas evidências permanecem separadas no handoff, sem contá-las como uma aresta global nesta onda.

## Ownership and lifetime

tupi_new_data/tupi_delete_data delimitam o dataset; tupi_new_trace/tupi_delete_trace delimitam trace.

Headers têm par new/delete próprio, evitando atribuir automaticamente sua liberação ao trace sem evidência.

## State and concurrency

tupi_data contém handles, posições, modos, map e layout; tupi_trace contém header e samples.

Nenhuma informação sobre acesso concorrente foi inferida desses campos.

## Coupling and invariants

A high-level library depende dos tipos e do link itp::itp; posições correntes são 1-based.

Partitions e segments correntes devem permanecer coerentes com o dataset durante a navegação.

## Evidence and limitations

As contagens são head=9, working_delta=0 e total=9, com 20 evidências HEAD no catálogo.

O handoff contém 22 registros, incluindo include e link para itp. Não se alterou o baseline histórico nem A4_allowed.

| evidence_id | library_id | checkout | root_commit | citation | symbol | source_kind | revision | mode | sha256 | digest_policy | scope | consumers |

| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |

| `evidence:tupi:itp-word-include` | `tupi` | `tupi` | `0647f4acf044c922930405d6af5f5a3162eb5ec5` | `Includes/tupi/tupi_types.h:12` | `itp/word.h` | `code-header` | `fc30525a444f9dd385e93e9f855d6ae06e85eeff` | `head` | `ace124bd5ef5193a6e75199eea1854607cc9d26fa727a7c4c27eba0d5ecd1985` | `cooperatio-sha256-utf8-sig-lf-or-raw-v1` | `declared-static-mapping` | `guide,map` |

| `evidence:tupi:data-type` | `tupi` | `tupi` | `0647f4acf044c922930405d6af5f5a3162eb5ec5` | `Includes/tupi/tupi_types.h:143` | `tupi_data` | `code-header` | `fc30525a444f9dd385e93e9f855d6ae06e85eeff` | `head` | `ace124bd5ef5193a6e75199eea1854607cc9d26fa727a7c4c27eba0d5ecd1985` | `cooperatio-sha256-utf8-sig-lf-or-raw-v1` | `declared-static-mapping` | `guide,map` |

| `evidence:tupi:data-descriptor-state` | `tupi` | `tupi` | `0647f4acf044c922930405d6af5f5a3162eb5ec5` | `Includes/tupi/tupi_types.h:144` | `descriptor` | `code-header` | `fc30525a444f9dd385e93e9f855d6ae06e85eeff` | `head` | `ace124bd5ef5193a6e75199eea1854607cc9d26fa727a7c4c27eba0d5ecd1985` | `cooperatio-sha256-utf8-sig-lf-or-raw-v1` | `declared-static-mapping` | `guide,map` |

| `evidence:tupi:data-itp-state` | `tupi` | `tupi` | `0647f4acf044c922930405d6af5f5a3162eb5ec5` | `Includes/tupi/tupi_types.h:145` | `itp` | `code-header` | `fc30525a444f9dd385e93e9f855d6ae06e85eeff` | `head` | `ace124bd5ef5193a6e75199eea1854607cc9d26fa727a7c4c27eba0d5ecd1985` | `cooperatio-sha256-utf8-sig-lf-or-raw-v1` | `declared-static-mapping` | `guide,map` |

| `evidence:tupi:data-partition-state` | `tupi` | `tupi` | `0647f4acf044c922930405d6af5f5a3162eb5ec5` | `Includes/tupi/tupi_types.h:146` | `current_partition` | `code-header` | `fc30525a444f9dd385e93e9f855d6ae06e85eeff` | `head` | `ace124bd5ef5193a6e75199eea1854607cc9d26fa727a7c4c27eba0d5ecd1985` | `cooperatio-sha256-utf8-sig-lf-or-raw-v1` | `declared-static-mapping` | `guide,map` |

| `evidence:tupi:data-segment-state` | `tupi` | `tupi` | `0647f4acf044c922930405d6af5f5a3162eb5ec5` | `Includes/tupi/tupi_types.h:147` | `current_segment` | `code-header` | `fc30525a444f9dd385e93e9f855d6ae06e85eeff` | `head` | `ace124bd5ef5193a6e75199eea1854607cc9d26fa727a7c4c27eba0d5ecd1985` | `cooperatio-sha256-utf8-sig-lf-or-raw-v1` | `declared-static-mapping` | `guide,map` |

| `evidence:tupi:data-one-based` | `tupi` | `tupi` | `0647f4acf044c922930405d6af5f5a3162eb5ec5` | `Includes/tupi/tupi_types.h:155` | `1-based` | `code-header` | `fc30525a444f9dd385e93e9f855d6ae06e85eeff` | `head` | `ace124bd5ef5193a6e75199eea1854607cc9d26fa727a7c4c27eba0d5ecd1985` | `cooperatio-sha256-utf8-sig-lf-or-raw-v1` | `declared-static-mapping` | `guide,map` |

| `evidence:tupi:data-control-state` | `tupi` | `tupi` | `0647f4acf044c922930405d6af5f5a3162eb5ec5` | `Includes/tupi/tupi_types.h:172` | `data_state` | `code-header` | `fc30525a444f9dd385e93e9f855d6ae06e85eeff` | `head` | `ace124bd5ef5193a6e75199eea1854607cc9d26fa727a7c4c27eba0d5ecd1985` | `cooperatio-sha256-utf8-sig-lf-or-raw-v1` | `declared-static-mapping` | `guide,map` |

| `evidence:tupi:trace-type` | `tupi` | `tupi` | `0647f4acf044c922930405d6af5f5a3162eb5ec5` | `Includes/tupi/tupi_types.h:217` | `tupi_trace` | `code-header` | `fc30525a444f9dd385e93e9f855d6ae06e85eeff` | `head` | `ace124bd5ef5193a6e75199eea1854607cc9d26fa727a7c4c27eba0d5ecd1985` | `cooperatio-sha256-utf8-sig-lf-or-raw-v1` | `declared-static-mapping` | `guide,map` |

| `evidence:tupi:new-data` | `tupi` | `tupi` | `0647f4acf044c922930405d6af5f5a3162eb5ec5` | `Includes/tupi/tupi_io.h:32` | `tupi_new_data` | `code-header` | `fc30525a444f9dd385e93e9f855d6ae06e85eeff` | `head` | `f253be5dfc010fb71ca45181fb4108186891241381e1dd441918aca140b2e9a8` | `cooperatio-sha256-utf8-sig-lf-or-raw-v1` | `declared-static-mapping` | `guide,map` |

| `evidence:tupi:delete-data` | `tupi` | `tupi` | `0647f4acf044c922930405d6af5f5a3162eb5ec5` | `Includes/tupi/tupi_io.h:61` | `tupi_delete_data` | `code-header` | `fc30525a444f9dd385e93e9f855d6ae06e85eeff` | `head` | `f253be5dfc010fb71ca45181fb4108186891241381e1dd441918aca140b2e9a8` | `cooperatio-sha256-utf8-sig-lf-or-raw-v1` | `declared-static-mapping` | `guide,map` |

| `evidence:tupi:open-read` | `tupi` | `tupi` | `0647f4acf044c922930405d6af5f5a3162eb5ec5` | `Includes/tupi/tupi_io.h:108` | `tupi_open_read` | `code-header` | `fc30525a444f9dd385e93e9f855d6ae06e85eeff` | `head` | `f253be5dfc010fb71ca45181fb4108186891241381e1dd441918aca140b2e9a8` | `cooperatio-sha256-utf8-sig-lf-or-raw-v1` | `declared-static-mapping` | `guide,map` |

| `evidence:tupi:open-write` | `tupi` | `tupi` | `0647f4acf044c922930405d6af5f5a3162eb5ec5` | `Includes/tupi/tupi_io.h:156` | `tupi_open_write` | `code-header` | `fc30525a444f9dd385e93e9f855d6ae06e85eeff` | `head` | `f253be5dfc010fb71ca45181fb4108186891241381e1dd441918aca140b2e9a8` | `cooperatio-sha256-utf8-sig-lf-or-raw-v1` | `declared-static-mapping` | `guide,map` |

| `evidence:tupi:data-close` | `tupi` | `tupi` | `0647f4acf044c922930405d6af5f5a3162eb5ec5` | `Includes/tupi/tupi_io.h:188` | `tupi_close` | `code-header` | `fc30525a444f9dd385e93e9f855d6ae06e85eeff` | `head` | `f253be5dfc010fb71ca45181fb4108186891241381e1dd441918aca140b2e9a8` | `cooperatio-sha256-utf8-sig-lf-or-raw-v1` | `declared-static-mapping` | `guide,map` |

| `evidence:tupi:new-trace` | `tupi` | `tupi` | `0647f4acf044c922930405d6af5f5a3162eb5ec5` | `Includes/tupi/tupi_trace.h:25` | `tupi_new_trace` | `code-header` | `fc30525a444f9dd385e93e9f855d6ae06e85eeff` | `head` | `15f1b6f2f446f5ecfec85baf0c17b6710281490f1882da0cde4b99379542d05f` | `cooperatio-sha256-utf8-sig-lf-or-raw-v1` | `declared-static-mapping` | `guide,map` |

| `evidence:tupi:delete-trace` | `tupi` | `tupi` | `0647f4acf044c922930405d6af5f5a3162eb5ec5` | `Includes/tupi/tupi_trace.h:50` | `tupi_delete_trace` | `code-header` | `fc30525a444f9dd385e93e9f855d6ae06e85eeff` | `head` | `15f1b6f2f446f5ecfec85baf0c17b6710281490f1882da0cde4b99379542d05f` | `cooperatio-sha256-utf8-sig-lf-or-raw-v1` | `declared-static-mapping` | `guide,map` |

| `evidence:tupi:new-trace-header` | `tupi` | `tupi` | `0647f4acf044c922930405d6af5f5a3162eb5ec5` | `Includes/tupi/tupi_trace.h:41` | `tupi_new_trace_header` | `code-header` | `fc30525a444f9dd385e93e9f855d6ae06e85eeff` | `head` | `15f1b6f2f446f5ecfec85baf0c17b6710281490f1882da0cde4b99379542d05f` | `cooperatio-sha256-utf8-sig-lf-or-raw-v1` | `declared-static-mapping` | `guide,map` |

| `evidence:tupi:delete-trace-header` | `tupi` | `tupi` | `0647f4acf044c922930405d6af5f5a3162eb5ec5` | `Includes/tupi/tupi_trace.h:59` | `tupi_delete_trace_header` | `code-header` | `fc30525a444f9dd385e93e9f855d6ae06e85eeff` | `head` | `15f1b6f2f446f5ecfec85baf0c17b6710281490f1882da0cde4b99379542d05f` | `cooperatio-sha256-utf8-sig-lf-or-raw-v1` | `declared-static-mapping` | `guide,map` |

| `evidence:tupi:build-library` | `tupi` | `tupi` | `0647f4acf044c922930405d6af5f5a3162eb5ec5` | `Fontes/CMakeLists.txt:23` | `add_library` | `build` | `fc30525a444f9dd385e93e9f855d6ae06e85eeff` | `head` | `0e66dd7b3d0d59bddb2d6d1fb1305ae4e93fdd458094a456dbde165a49a9f570` | `cooperatio-sha256-utf8-sig-lf-or-raw-v1` | `declared-static-mapping` | `guide,map` |

| `evidence:tupi:build-itp-link` | `tupi` | `tupi` | `0647f4acf044c922930405d6af5f5a3162eb5ec5` | `Fontes/CMakeLists.txt:95` | `itp::itp` | `build` | `fc30525a444f9dd385e93e9f855d6ae06e85eeff` | `head` | `0e66dd7b3d0d59bddb2d6d1fb1305ae4e93fdd458094a456dbde165a49a9f570` | `cooperatio-sha256-utf8-sig-lf-or-raw-v1` | `declared-static-mapping` | `guide,map` |
