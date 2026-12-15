# itp — mapa de arquitetura

Canon: [production-cell-mapeamento-v2/02-canon.json](../../../production-cell-mapeamento-v2/02-canon.json)

## Identity and coverage

itp tem root `2823a4759a1c3893adab361cddce7b6213d3019e` e HEAD `595fc12e0fc5e74ff54b46c66f99906e0be857d4`; o artefato produzido é libitp.

O mapa reabre os contratos data, descriptor, partition e segment, mais sua composição física.

## Layers and responsibilities

dataset-metadata cobre os objetos de configuração e formato; physical-records cobre a navegação partition → segment → record.

Os tipos opacos não são tratados como headers privados exportados.

## Public API

Sete APIs HEAD e zero working_delta foram registradas, com declaração em Includes/itp.

A amostra preserva create/open/close/free dos objetos centrais e não tenta competir com o catálogo global posterior.

## Internal modules

data.c inclui itp/partition.h; partition.c inclui itp/segment.h; segment.c resolve records e arquivos de segment.

A direção das referências internas permanece consumer → provider, sem transformar o nome libitp em outra identidade.

## Dependencies

O handoff contém as evidências mapper; a consolidação de arestas entre módulos e projetos fica para o grafo do integrator.

Nenhuma aresta externa foi inventada a partir de includes de sistema.

## Ownership and lifetime

Os contratos em pares open/close e new/free delimitam ownership do caller.

itp_segment_t mantém contexto da partition; o mapa não escolhe close_read ou close_write sem registrar o modo.

## State and concurrency

state cobre dataset, descriptor, partition e segment e seus vínculos. A seção não declara exclusão mútua nem thread safety.

A posição inicial 1 é parte do formato público de acesso a records.

## Coupling and invariants

A cadeia dataset → partition → segment deve preservar os objetos provedores durante os handles derivados.

O build declara add_library(${lib_name} STATIC) e alias itp::itp, sustentando a distinção entre projeto e artefato.

## Evidence and limitations

As contagens são head=7, working_delta=0 e total=7. O catálogo tem 16 evidências e o handoff não adiciona arestas ainda não integradas.

O guia não reivindica cobertura dinâmica nem todas as 1-based APIs além da citação explícita de segment.

| evidence_id | library_id | checkout | root_commit | citation | symbol | source_kind | revision | mode | sha256 | digest_policy | scope | consumers |

| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |

| `evidence:itp:data-type` | `itp` | `itp` | `2823a4759a1c3893adab361cddce7b6213d3019e` | `Includes/itp/data.h:22` | `itp_data_t` | `code-header` | `595fc12e0fc5e74ff54b46c66f99906e0be857d4` | `head` | `08c3de124d76f84d2bf14f63cceb5d724fb94918a44aea4185315fe5fa8fb90e` | `cooperatio-sha256-utf8-sig-lf-or-raw-v1` | `declared-static-mapping` | `guide,map` |

| `evidence:itp:data-open` | `itp` | `itp` | `2823a4759a1c3893adab361cddce7b6213d3019e` | `Includes/itp/data.h:63` | `itp_data_open` | `code-header` | `595fc12e0fc5e74ff54b46c66f99906e0be857d4` | `head` | `08c3de124d76f84d2bf14f63cceb5d724fb94918a44aea4185315fe5fa8fb90e` | `cooperatio-sha256-utf8-sig-lf-or-raw-v1` | `declared-static-mapping` | `guide,map` |

| `evidence:itp:data-close` | `itp` | `itp` | `2823a4759a1c3893adab361cddce7b6213d3019e` | `Includes/itp/data.h:69` | `itp_data_close` | `code-header` | `595fc12e0fc5e74ff54b46c66f99906e0be857d4` | `head` | `08c3de124d76f84d2bf14f63cceb5d724fb94918a44aea4185315fe5fa8fb90e` | `cooperatio-sha256-utf8-sig-lf-or-raw-v1` | `declared-static-mapping` | `guide,map` |

| `evidence:itp:descriptor-type` | `itp` | `itp` | `2823a4759a1c3893adab361cddce7b6213d3019e` | `Includes/itp/descriptor.h:43` | `itp_descriptor_t` | `code-header` | `595fc12e0fc5e74ff54b46c66f99906e0be857d4` | `head` | `3add55340d87ba0ba6d18d76f5c66fcbe34e7079233a0a4e35aa0835f7ec5d77` | `cooperatio-sha256-utf8-sig-lf-or-raw-v1` | `declared-static-mapping` | `guide,map` |

| `evidence:itp:descriptor-new` | `itp` | `itp` | `2823a4759a1c3893adab361cddce7b6213d3019e` | `Includes/itp/descriptor.h:53` | `itp_descriptor_new` | `code-header` | `595fc12e0fc5e74ff54b46c66f99906e0be857d4` | `head` | `3add55340d87ba0ba6d18d76f5c66fcbe34e7079233a0a4e35aa0835f7ec5d77` | `cooperatio-sha256-utf8-sig-lf-or-raw-v1` | `declared-static-mapping` | `guide,map` |

| `evidence:itp:descriptor-free` | `itp` | `itp` | `2823a4759a1c3893adab361cddce7b6213d3019e` | `Includes/itp/descriptor.h:95` | `itp_descriptor_free` | `code-header` | `595fc12e0fc5e74ff54b46c66f99906e0be857d4` | `head` | `3add55340d87ba0ba6d18d76f5c66fcbe34e7079233a0a4e35aa0835f7ec5d77` | `cooperatio-sha256-utf8-sig-lf-or-raw-v1` | `declared-static-mapping` | `guide,map` |

| `evidence:itp:partition-type` | `itp` | `itp` | `2823a4759a1c3893adab361cddce7b6213d3019e` | `Includes/itp/partition.h:27` | `itp_partition_t` | `code-header` | `595fc12e0fc5e74ff54b46c66f99906e0be857d4` | `head` | `894e6b4a2c167590be431a5fc39b48948637c349fbdc74b72d4233286c11f568` | `cooperatio-sha256-utf8-sig-lf-or-raw-v1` | `declared-static-mapping` | `guide,map` |

| `evidence:itp:partition-open` | `itp` | `itp` | `2823a4759a1c3893adab361cddce7b6213d3019e` | `Includes/itp/partition.h:36` | `itp_partition_open` | `code-header` | `595fc12e0fc5e74ff54b46c66f99906e0be857d4` | `head` | `894e6b4a2c167590be431a5fc39b48948637c349fbdc74b72d4233286c11f568` | `cooperatio-sha256-utf8-sig-lf-or-raw-v1` | `declared-static-mapping` | `guide,map` |

| `evidence:itp:partition-close` | `itp` | `itp` | `2823a4759a1c3893adab361cddce7b6213d3019e` | `Includes/itp/partition.h:43` | `itp_partition_close` | `code-header` | `595fc12e0fc5e74ff54b46c66f99906e0be857d4` | `head` | `894e6b4a2c167590be431a5fc39b48948637c349fbdc74b72d4233286c11f568` | `cooperatio-sha256-utf8-sig-lf-or-raw-v1` | `declared-static-mapping` | `guide,map` |

| `evidence:itp:partition-segment-include` | `itp` | `itp` | `2823a4759a1c3893adab361cddce7b6213d3019e` | `Fontes/partition.c:9` | `itp/segment.h` | `code-header` | `595fc12e0fc5e74ff54b46c66f99906e0be857d4` | `head` | `a03982f77401f7a0b729b19c234ad002401810a5722c4d0b00fc953f9afb40f0` | `cooperatio-sha256-utf8-sig-lf-or-raw-v1` | `declared-static-mapping` | `guide,map` |

| `evidence:itp:partition-open-state` | `itp` | `itp` | `2823a4759a1c3893adab361cddce7b6213d3019e` | `Fontes/partition.c:73` | `part.data` | `code-source` | `595fc12e0fc5e74ff54b46c66f99906e0be857d4` | `head` | `a03982f77401f7a0b729b19c234ad002401810a5722c4d0b00fc953f9afb40f0` | `cooperatio-sha256-utf8-sig-lf-or-raw-v1` | `declared-static-mapping` | `guide,map` |

| `evidence:itp:segment-open-state` | `itp` | `itp` | `2823a4759a1c3893adab361cddce7b6213d3019e` | `Fontes/segment.c:77` | `self->part` | `code-source` | `595fc12e0fc5e74ff54b46c66f99906e0be857d4` | `head` | `fdec38064558f586c24d9d0a98377147dd5008edbdcc9affcc60aaec0fc139db` | `cooperatio-sha256-utf8-sig-lf-or-raw-v1` | `declared-static-mapping` | `guide,map` |

| `evidence:itp:segment-type` | `itp` | `itp` | `2823a4759a1c3893adab361cddce7b6213d3019e` | `Includes/itp/segment.h:27` | `itp_segment_t` | `code-header` | `595fc12e0fc5e74ff54b46c66f99906e0be857d4` | `head` | `78dc6a4f9ea6ca2fc791500aa0f48f5aeaf98d30f052349857f178a3e55ef2b7` | `cooperatio-sha256-utf8-sig-lf-or-raw-v1` | `declared-static-mapping` | `guide,map` |

| `evidence:itp:segment-open` | `itp` | `itp` | `2823a4759a1c3893adab361cddce7b6213d3019e` | `Includes/itp/segment.h:35` | `itp_segment_open` | `code-header` | `595fc12e0fc5e74ff54b46c66f99906e0be857d4` | `head` | `78dc6a4f9ea6ca2fc791500aa0f48f5aeaf98d30f052349857f178a3e55ef2b7` | `cooperatio-sha256-utf8-sig-lf-or-raw-v1` | `declared-static-mapping` | `guide,map` |

| `evidence:itp:segment-one-based` | `itp` | `itp` | `2823a4759a1c3893adab361cddce7b6213d3019e` | `Includes/itp/segment.h:94` | `posição 1` | `code-header` | `595fc12e0fc5e74ff54b46c66f99906e0be857d4` | `head` | `78dc6a4f9ea6ca2fc791500aa0f48f5aeaf98d30f052349857f178a3e55ef2b7` | `cooperatio-sha256-utf8-sig-lf-or-raw-v1` | `declared-static-mapping` | `guide,map` |

| `evidence:itp:build-library` | `itp` | `itp` | `2823a4759a1c3893adab361cddce7b6213d3019e` | `Fontes/CMakeLists.txt:36` | `add_library` | `build` | `595fc12e0fc5e74ff54b46c66f99906e0be857d4` | `head` | `5f95dff7cb127d1d5092fe7469c5d35f0b7d7b0d6b474af7f5501b6d2fd57e6f` | `cooperatio-sha256-utf8-sig-lf-or-raw-v1` | `declared-static-mapping` | `guide,map` |
