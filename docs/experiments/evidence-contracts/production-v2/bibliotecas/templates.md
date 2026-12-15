# templates — mapa de arquitetura

Canon: [production-cell-mapeamento-v2/02-canon.json](../../../production-cell-mapeamento-v2/02-canon.json)

## Identity and coverage

templates tem root `afe59b9320a94eeb9f6c72ab2594d5da451a83e8` e HEAD `888a07903ba3a369ef0928036ebb19a4114fd0d2`.

O projeto é tratado como biblioteca porque expõe classes reutilizáveis e build próprio, não como simples coleção documental.

## Layers and responsibilities

io-templates abstrai acesso tupi; execution-templates compõe função e ambiente paralelo.

A herança pública é usada como evidência de contrato, sem aproximá-la de decisões de runtime.

## Public API

Oito APIs HEAD e zero working_delta incluem quatro tipos e quatro métodos de IO/processo.

As variáveis de ambiente de build só sustentam a construção e não entram como public API.

## Internal modules

BaseReaderWriterTupi concentra handles e traces; ReaderWriterTupiSeqTrace especializa a estratégia sequencial.

SeismicFunction tem configuração inline e ponteiros públicos documentados no header.

## Dependencies

O handoff declara templates→tupi pelo include real em includes/io/BaseReaderWriterTupi.h:8.

Boost e demais pacotes externos não receberam identidade ou versão nesta etapa.

## Ownership and lifetime

IO prepara handles por read/write e close libera recursos e traces, conforme o comentário do contrato.

params e io são ponteiros configurados pelo caller; não há delete correspondente evidenciado.

## State and concurrency

O estado de IO contém data_read, data_write e traces; ambiente paralelo tem ciclo prepare/process/close.

Paralelismo estático de classe não é uma medida de threads efetivas.

## Coupling and invariants

O template de IO acopla tipos tupi ao ciclo de leitura/escrita e close.

SeismicFunction espera ponteiros válidos durante configuração e execução, sem apropriação inventada.

## Evidence and limitations

As contagens são head=8, working_delta=0 e total=8; catálogo com 16 evidências no HEAD.

O handoff contém 17 registros, incluindo uma aresta estática para tupi; nenhuma projeção global foi gravada.

| evidence_id | library_id | checkout | root_commit | citation | symbol | source_kind | revision | mode | sha256 | digest_policy | scope | consumers |

| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |

| `evidence:templates:tupi-reader-class` | `templates` | `templates` | `afe59b9320a94eeb9f6c72ab2594d5da451a83e8` | `includes/io/BaseReaderWriterTupi.h:22` | `class BaseReaderWriterTupi` | `code-header` | `888a07903ba3a369ef0928036ebb19a4114fd0d2` | `head` | `2cb097b819517f6e5813448f042b0604c83aef2c5b4c473b03e8b6bc30fbfd4a` | `cooperatio-sha256-utf8-sig-lf-or-raw-v1` | `declared-static-mapping` | `guide,map` |

| `evidence:templates:tupi-include` | `templates` | `templates` | `afe59b9320a94eeb9f6c72ab2594d5da451a83e8` | `includes/io/BaseReaderWriterTupi.h:8` | `tupi/tupi.h` | `code-header` | `888a07903ba3a369ef0928036ebb19a4114fd0d2` | `head` | `2cb097b819517f6e5813448f042b0604c83aef2c5b4c473b03e8b6bc30fbfd4a` | `cooperatio-sha256-utf8-sig-lf-or-raw-v1` | `declared-static-mapping` | `guide,map` |

| `evidence:templates:reader-state` | `templates` | `templates` | `afe59b9320a94eeb9f6c72ab2594d5da451a83e8` | `includes/io/BaseReaderWriterTupi.h:39` | `data_read` | `code-header` | `888a07903ba3a369ef0928036ebb19a4114fd0d2` | `head` | `2cb097b819517f6e5813448f042b0604c83aef2c5b4c473b03e8b6bc30fbfd4a` | `cooperatio-sha256-utf8-sig-lf-or-raw-v1` | `declared-static-mapping` | `guide,map` |

| `evidence:templates:writer-state` | `templates` | `templates` | `afe59b9320a94eeb9f6c72ab2594d5da451a83e8` | `includes/io/BaseReaderWriterTupi.h:42` | `data_write` | `code-header` | `888a07903ba3a369ef0928036ebb19a4114fd0d2` | `head` | `2cb097b819517f6e5813448f042b0604c83aef2c5b4c473b03e8b6bc30fbfd4a` | `cooperatio-sha256-utf8-sig-lf-or-raw-v1` | `declared-static-mapping` | `guide,map` |

| `evidence:templates:traces-state` | `templates` | `templates` | `afe59b9320a94eeb9f6c72ab2594d5da451a83e8` | `includes/io/BaseReaderWriterTupi.h:54` | `traces` | `code-header` | `888a07903ba3a369ef0928036ebb19a4114fd0d2` | `head` | `2cb097b819517f6e5813448f042b0604c83aef2c5b4c473b03e8b6bc30fbfd4a` | `cooperatio-sha256-utf8-sig-lf-or-raw-v1` | `declared-static-mapping` | `guide,map` |

| `evidence:templates:prepare-read` | `templates` | `templates` | `afe59b9320a94eeb9f6c72ab2594d5da451a83e8` | `includes/io/BaseReaderWriterTupi.h:63` | `prepare_read` | `code-header` | `888a07903ba3a369ef0928036ebb19a4114fd0d2` | `head` | `2cb097b819517f6e5813448f042b0604c83aef2c5b4c473b03e8b6bc30fbfd4a` | `cooperatio-sha256-utf8-sig-lf-or-raw-v1` | `declared-static-mapping` | `guide,map` |

| `evidence:templates:prepare-write` | `templates` | `templates` | `afe59b9320a94eeb9f6c72ab2594d5da451a83e8` | `includes/io/BaseReaderWriterTupi.h:69` | `prepare_write` | `code-header` | `888a07903ba3a369ef0928036ebb19a4114fd0d2` | `head` | `2cb097b819517f6e5813448f042b0604c83aef2c5b4c473b03e8b6bc30fbfd4a` | `cooperatio-sha256-utf8-sig-lf-or-raw-v1` | `declared-static-mapping` | `guide,map` |

| `evidence:templates:reader-close` | `templates` | `templates` | `afe59b9320a94eeb9f6c72ab2594d5da451a83e8` | `includes/io/BaseReaderWriterTupi.h:115` | `close` | `code-header` | `888a07903ba3a369ef0928036ebb19a4114fd0d2` | `head` | `2cb097b819517f6e5813448f042b0604c83aef2c5b4c473b03e8b6bc30fbfd4a` | `cooperatio-sha256-utf8-sig-lf-or-raw-v1` | `declared-static-mapping` | `guide,map` |

| `evidence:templates:sequential-class` | `templates` | `templates` | `afe59b9320a94eeb9f6c72ab2594d5da451a83e8` | `includes/io/ReaderWriterTupiSeqTrace.h:7` | `class ReaderWriterTupiSeqTrace` | `code-header` | `888a07903ba3a369ef0928036ebb19a4114fd0d2` | `head` | `eb0db50d542e4cfa3e490168d1c8982d0e0a571a64f5b905e700c62583c114f9` | `cooperatio-sha256-utf8-sig-lf-or-raw-v1` | `declared-static-mapping` | `guide,map` |

| `evidence:templates:parallel-class` | `templates` | `templates` | `afe59b9320a94eeb9f6c72ab2594d5da451a83e8` | `includes/environment/BaseParallelEnvironment.h:44` | `class BaseParallelEnvironment` | `code-header` | `888a07903ba3a369ef0928036ebb19a4114fd0d2` | `head` | `806fcca664b43ee352f88d2c1e3d436e7f87ff903d510136a8d153cf003ddf05` | `cooperatio-sha256-utf8-sig-lf-or-raw-v1` | `declared-static-mapping` | `guide,map` |

| `evidence:templates:parallel-process` | `templates` | `templates` | `afe59b9320a94eeb9f6c72ab2594d5da451a83e8` | `includes/environment/BaseParallelEnvironment.h:109` | `process` | `code-header` | `888a07903ba3a369ef0928036ebb19a4114fd0d2` | `head` | `806fcca664b43ee352f88d2c1e3d436e7f87ff903d510136a8d153cf003ddf05` | `cooperatio-sha256-utf8-sig-lf-or-raw-v1` | `declared-static-mapping` | `guide,map` |

| `evidence:templates:parallel-close` | `templates` | `templates` | `afe59b9320a94eeb9f6c72ab2594d5da451a83e8` | `includes/environment/BaseParallelEnvironment.h:115` | `close` | `code-header` | `888a07903ba3a369ef0928036ebb19a4114fd0d2` | `head` | `806fcca664b43ee352f88d2c1e3d436e7f87ff903d510136a8d153cf003ddf05` | `cooperatio-sha256-utf8-sig-lf-or-raw-v1` | `declared-static-mapping` | `guide,map` |

| `evidence:templates:function-class` | `templates` | `templates` | `afe59b9320a94eeb9f6c72ab2594d5da451a83e8` | `includes/function/SeismicFunction.h:12` | `class SeismicFunction` | `code-header` | `888a07903ba3a369ef0928036ebb19a4114fd0d2` | `head` | `ce0cf80e88c191d04b8f646782fad943a1883a5164a35d9de39060454e93b91d` | `cooperatio-sha256-utf8-sig-lf-or-raw-v1` | `declared-static-mapping` | `guide,map` |

| `evidence:templates:function-configure` | `templates` | `templates` | `afe59b9320a94eeb9f6c72ab2594d5da451a83e8` | `includes/function/SeismicFunction.h:26` | `configure` | `code-header` | `888a07903ba3a369ef0928036ebb19a4114fd0d2` | `head` | `ce0cf80e88c191d04b8f646782fad943a1883a5164a35d9de39060454e93b91d` | `cooperatio-sha256-utf8-sig-lf-or-raw-v1` | `declared-static-mapping` | `guide,map` |

| `evidence:templates:function-state` | `templates` | `templates` | `afe59b9320a94eeb9f6c72ab2594d5da451a83e8` | `includes/function/SeismicFunction.h:78` | `params` | `code-header` | `888a07903ba3a369ef0928036ebb19a4114fd0d2` | `head` | `ce0cf80e88c191d04b8f646782fad943a1883a5164a35d9de39060454e93b91d` | `cooperatio-sha256-utf8-sig-lf-or-raw-v1` | `declared-static-mapping` | `guide,map` |

| `evidence:templates:library-build` | `templates` | `templates` | `afe59b9320a94eeb9f6c72ab2594d5da451a83e8` | `src/tgmake_gera.sh:23` | `make` | `build` | `888a07903ba3a369ef0928036ebb19a4114fd0d2` | `head` | `3e69d3b0204f48db2bbac834aec00f82401a083b694d81678eda12fc5539ef06` | `cooperatio-sha256-utf8-sig-lf-or-raw-v1` | `declared-static-mapping` | `guide,map` |
