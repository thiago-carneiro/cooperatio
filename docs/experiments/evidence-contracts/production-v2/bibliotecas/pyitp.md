# pyitp — mapa de arquitetura

Canon: [production-cell-mapeamento-v2/02-canon.json](../../../production-cell-mapeamento-v2/02-canon.json)

## Identity and coverage

pyitp tem root `d69dc55f3a55eb38c02ea7c54b1d0b349744ce01` e HEAD `306c1e7bed9851f319a0b9cf348a6791d6e54cc6`.

O mapa cobre o módulo Python e seus três objetos principais, com imports relidos no HEAD.

## Layers and responsibilities

python-model encapsula dados, traces e escrita; native-bindings delimita NumPy e o módulo de extensão ITP.

O wrapper não é tratado como a project identity local itp.

## Public API

Nove APIs HEAD e zero working_delta incluem três tipos e seis operações/funções Python.

read_all_traces retorna também ItpData, cuja documentação exige close; summary retorna dict.

## Internal modules

pyitp.py mantém modelo, binding e writers em um único arquivo; _TracePushbackCursor permanece interno e fora das APIs.

Os slots de Trace e os handles de ItpData sustentam a separação entre state Python e recursos nativos.

## Dependencies

Existem exatamente duas dependências estáticas externas contratadas: pyitp→external:itp-bindings em pyitp.py:30 e pyitp→external:numpy em pyitp.py:28.

Não existe aresta pyitp→itp local neste handoff. Os providers externos usam versão e evidência de versão unknown na futura identidade global.

## Ownership and lifetime

ItpData.open_read/create_new exigem close; PartitionWriter.close libera writer e partition e é idempotente pelo flag _closed.

Trace é gerenciado pelo runtime Python e não recebe um destruidor nativo inventado.

## State and concurrency

O mapa separa estado Python, flags de close e handles nativos. Não há garantia de thread safety inferida desses campos.

PartitionWriter documenta número de partition base 1.

## Coupling and invariants

O módulo acopla arrays NumPy às operações de bytes e handles externos ITP à escrita/leitura.

Recursos nativos devem ser encerrados por close; o pyitp local nunca é ligado à project identity itp apenas pelo nome importado.

## Evidence and limitations

As contagens são head=9, working_delta=0 e total=9; o catálogo tem 13 evidências HEAD.

O handoff tem 15 registros: 13 mapper e duas import evidências externas. Nenhum grafo global ou catálogo global foi escrito.

| evidence_id | library_id | checkout | root_commit | citation | symbol | source_kind | revision | mode | sha256 | digest_policy | scope | consumers |

| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |

| `evidence:pyitp:numpy-import` | `pyitp` | `pyitp` | `d69dc55f3a55eb38c02ea7c54b1d0b349744ce01` | `pyitp.py:28` | `import numpy` | `binding` | `306c1e7bed9851f319a0b9cf348a6791d6e54cc6` | `head` | `f8f026aee6b41bca1a8c7ad8699a857de90fd91555de5b49614bae19a73fced0` | `cooperatio-sha256-utf8-sig-lf-or-raw-v1` | `declared-static-mapping` | `guide,map` |

| `evidence:pyitp:bindings-import` | `pyitp` | `pyitp` | `d69dc55f3a55eb38c02ea7c54b1d0b349744ce01` | `pyitp.py:30` | `import itp` | `binding` | `306c1e7bed9851f319a0b9cf348a6791d6e54cc6` | `head` | `f8f026aee6b41bca1a8c7ad8699a857de90fd91555de5b49614bae19a73fced0` | `cooperatio-sha256-utf8-sig-lf-or-raw-v1` | `declared-static-mapping` | `guide,map` |

| `evidence:pyitp:trace-class` | `pyitp` | `pyitp` | `d69dc55f3a55eb38c02ea7c54b1d0b349744ce01` | `pyitp.py:44` | `class Trace` | `binding` | `306c1e7bed9851f319a0b9cf348a6791d6e54cc6` | `head` | `f8f026aee6b41bca1a8c7ad8699a857de90fd91555de5b49614bae19a73fced0` | `cooperatio-sha256-utf8-sig-lf-or-raw-v1` | `declared-static-mapping` | `guide,map` |

| `evidence:pyitp:trace-state` | `pyitp` | `pyitp` | `d69dc55f3a55eb38c02ea7c54b1d0b349744ce01` | `pyitp.py:51` | `__slots__` | `binding` | `306c1e7bed9851f319a0b9cf348a6791d6e54cc6` | `head` | `f8f026aee6b41bca1a8c7ad8699a857de90fd91555de5b49614bae19a73fced0` | `cooperatio-sha256-utf8-sig-lf-or-raw-v1` | `declared-static-mapping` | `guide,map` |

| `evidence:pyitp:partition-writer-class` | `pyitp` | `pyitp` | `d69dc55f3a55eb38c02ea7c54b1d0b349744ce01` | `pyitp.py:97` | `class PartitionWriter` | `binding` | `306c1e7bed9851f319a0b9cf348a6791d6e54cc6` | `head` | `f8f026aee6b41bca1a8c7ad8699a857de90fd91555de5b49614bae19a73fced0` | `cooperatio-sha256-utf8-sig-lf-or-raw-v1` | `declared-static-mapping` | `guide,map` |

| `evidence:pyitp:partition-writer-close` | `pyitp` | `pyitp` | `d69dc55f3a55eb38c02ea7c54b1d0b349744ce01` | `pyitp.py:149` | `def close` | `binding` | `306c1e7bed9851f319a0b9cf348a6791d6e54cc6` | `head` | `f8f026aee6b41bca1a8c7ad8699a857de90fd91555de5b49614bae19a73fced0` | `cooperatio-sha256-utf8-sig-lf-or-raw-v1` | `declared-static-mapping` | `guide,map` |

| `evidence:pyitp:data-class` | `pyitp` | `pyitp` | `d69dc55f3a55eb38c02ea7c54b1d0b349744ce01` | `pyitp.py:224` | `class ItpData` | `binding` | `306c1e7bed9851f319a0b9cf348a6791d6e54cc6` | `head` | `f8f026aee6b41bca1a8c7ad8699a857de90fd91555de5b49614bae19a73fced0` | `cooperatio-sha256-utf8-sig-lf-or-raw-v1` | `declared-static-mapping` | `guide,map` |

| `evidence:pyitp:data-state` | `pyitp` | `pyitp` | `d69dc55f3a55eb38c02ea7c54b1d0b349744ce01` | `pyitp.py:234` | `def __init__` | `binding` | `306c1e7bed9851f319a0b9cf348a6791d6e54cc6` | `head` | `f8f026aee6b41bca1a8c7ad8699a857de90fd91555de5b49614bae19a73fced0` | `cooperatio-sha256-utf8-sig-lf-or-raw-v1` | `declared-static-mapping` | `guide,map` |

| `evidence:pyitp:data-open-read` | `pyitp` | `pyitp` | `d69dc55f3a55eb38c02ea7c54b1d0b349744ce01` | `pyitp.py:252` | `def open_read` | `binding` | `306c1e7bed9851f319a0b9cf348a6791d6e54cc6` | `head` | `f8f026aee6b41bca1a8c7ad8699a857de90fd91555de5b49614bae19a73fced0` | `cooperatio-sha256-utf8-sig-lf-or-raw-v1` | `declared-static-mapping` | `guide,map` |

| `evidence:pyitp:data-create-new` | `pyitp` | `pyitp` | `d69dc55f3a55eb38c02ea7c54b1d0b349744ce01` | `pyitp.py:432` | `def create_new` | `binding` | `306c1e7bed9851f319a0b9cf348a6791d6e54cc6` | `head` | `f8f026aee6b41bca1a8c7ad8699a857de90fd91555de5b49614bae19a73fced0` | `cooperatio-sha256-utf8-sig-lf-or-raw-v1` | `declared-static-mapping` | `guide,map` |

| `evidence:pyitp:data-close` | `pyitp` | `pyitp` | `d69dc55f3a55eb38c02ea7c54b1d0b349744ce01` | `pyitp.py:1318` | `def close` | `binding` | `306c1e7bed9851f319a0b9cf348a6791d6e54cc6` | `head` | `f8f026aee6b41bca1a8c7ad8699a857de90fd91555de5b49614bae19a73fced0` | `cooperatio-sha256-utf8-sig-lf-or-raw-v1` | `declared-static-mapping` | `guide,map` |

| `evidence:pyitp:read-all-traces` | `pyitp` | `pyitp` | `d69dc55f3a55eb38c02ea7c54b1d0b349744ce01` | `pyitp.py:1352` | `def read_all_traces` | `binding` | `306c1e7bed9851f319a0b9cf348a6791d6e54cc6` | `head` | `f8f026aee6b41bca1a8c7ad8699a857de90fd91555de5b49614bae19a73fced0` | `cooperatio-sha256-utf8-sig-lf-or-raw-v1` | `declared-static-mapping` | `guide,map` |

| `evidence:pyitp:summary-function` | `pyitp` | `pyitp` | `d69dc55f3a55eb38c02ea7c54b1d0b349744ce01` | `pyitp.py:1450` | `def summary` | `binding` | `306c1e7bed9851f319a0b9cf348a6791d6e54cc6` | `head` | `f8f026aee6b41bca1a8c7ad8699a857de90fd91555de5b49614bae19a73fced0` | `cooperatio-sha256-utf8-sig-lf-or-raw-v1` | `declared-static-mapping` | `guide,map` |
