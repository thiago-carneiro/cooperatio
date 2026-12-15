# Acoplamento e client↔provider v2

Canon: [02-canon.json](../../../production-cell-mapeamento-v2/02-canon.json)

As dependências são transcritas do grafo sem criar arestas por nome de diretório. Scopes `internal` e `external` descrevem a relação declarada pelo analyst, não uma fusão de project identities.

## Arestas consumer → provider

| Edge ID | Consumer → provider | Kind/scope | Evidence |
| --- | --- | --- | --- |
| `edge:ent-itp-to-tupi-include` | `ent_itp` → `tupi` | `include/internal` | `evidence:dependency:ent_itp:ent-itp-tupi-include` |
| `edge:geovation-to-itp-link` | `ent_geovation_sai_geovation` → `itp` | `link/internal` | `evidence:dependency:ent_geovation_sai_geovation:geovation-itp-link` |
| `edge:geovation-to-tupi-include` | `ent_geovation_sai_geovation` → `tupi` | `include/internal` | `evidence:dependency:ent_geovation_sai_geovation:geovation-tupi-include` |
| `edge:geovation-to-tupi-link` | `ent_geovation_sai_geovation` → `tupi` | `link/internal` | `evidence:dependency:ent_geovation_sai_geovation:geovation-tupi-link` |
| `edge:indexer-to-tupi-include` | `uitp_indexer` → `tupi` | `include/internal` | `evidence:dependency:uitp_indexer:indexer-tupi-include` |
| `edge:indexer-to-xtp-include` | `uitp_indexer` → `xtplib_c` | `include/internal` | `evidence:dependency:uitp_indexer:indexer-xtp-include` |
| `edge:pyitp-to-itp-bindings-import` | `pyitp` → `external:itp-bindings` | `import/external` | `evidence:dependency:pyitp:pyitp-bindings-import` |
| `edge:pyitp-to-numpy-import` | `pyitp` → `external:numpy` | `import/external` | `evidence:dependency:pyitp:pyitp-numpy-import` |
| `edge:sai-itp-to-indexer-include` | `sai_itp` → `uitp_indexer` | `include/internal` | `evidence:dependency:sai_itp:sai-itp-indexer-include` |
| `edge:sai-itp-to-tupi-include` | `sai_itp` → `tupi` | `include/internal` | `evidence:dependency:sai_itp:sai-itp-tupi-include` |
| `edge:sai-itp-to-xtp-include` | `sai_itp` → `xtplib_c` | `include/internal` | `evidence:dependency:sai_itp:sai-itp-xtp-include` |
| `edge:templates-to-tupi-include` | `templates` → `tupi` | `include/internal` | `evidence:dependency:templates:templates-tupi-include` |
| `edge:tupi-to-itp-include` | `tupi` → `itp` | `include/internal` | `evidence:dependency:tupi:tupi-itp-include` |
| `edge:tupi-to-itp-link` | `tupi` → `itp` | `link/internal` | `evidence:dependency:tupi:tupi-itp-link` |
| `edge:xtp-to-threads-link` | `xtplib_c` → `external:threads` | `link/external` | `evidence:dependency:xtplib_c:xtp-threads-link` |

## Claims de acoplamento dos mapas

## ent_geovation_sai_geovation

- `filter-representation` (`format`): A lista ligada de ranges determina a query produzida por extract_query. Evidence: `evidence:ent_geovation_sai_geovation:filter-type`, `evidence:ent_geovation_sai_geovation:filter-query-implementation`.
- `tupi-output` (`public-type`): O ponto de entrada inclui tupi/tupi.h, cria tupi_data e o build liga -ltupi. Evidence: `evidence:ent_geovation_sai_geovation:tupi-include`, `evidence:ent_geovation_sai_geovation:tupi-data-create`, `evidence:ent_geovation_sai_geovation:build-tupi-link`.

## ent_itp

- `filter-dataset` (`shared-state`): define_trace_filter recebe o dataset cujas palavras orientam os filtros. Evidence: `evidence:ent_itp:filter-type`, `evidence:ent_itp:filter-define-declaration`.
- `tupi-grid` (`public-type`): grid_words usa tupi_data e tupi_trace_header na derivação de grid. Evidence: `evidence:ent_itp:grid-compute-declaration`, `evidence:ent_itp:grid-tupi-include`.

## itp

- `libitp-build` (`build`): O target estático libitp e seu alias itp::itp são declarados no build. Evidence: `evidence:itp:build-library`.
- `one-based-records` (`format`): O header explicita primeiro record na posição 1 e último em get_record_count. Evidence: `evidence:itp:segment-one-based`.
- `partition-segment` (`public-type`): partition.c inclui o contrato de segment e itp_segment_open recebe itp_partition_t. Evidence: `evidence:itp:partition-segment-include`, `evidence:itp:segment-open`.

## itp-external

- `distribution-modules` (`build`): Os quatro diretórios produzem archives distintos dentro da mesma project identity externa. Evidence: `evidence:itp-external:libitp-build`, `evidence:itp-external:libtupi-build`, `evidence:itp-external:indexer-build`, `evidence:itp-external:xtp-build`.
- `indexer-tupi-types` (`public-type`): As assinaturas do indexer recebem tipos tupi e mantêm XTP_Part no state. Evidence: `evidence:itp-external:indexer-type`, `evidence:itp-external:indexer-init`, `evidence:itp-external:indexer-add`.

## pyitp

- `external-bindings` (`other`): O import `itp as _itp` prova pyitp→external:itp-bindings e não uma dependência pyitp→itp local. Evidence: `evidence:pyitp:bindings-import`.
- `numpy-samples` (`public-type`): Trace e writers usam numpy.ndarray/conversões; a aresta consumer→provider é pyitp→external:numpy. Evidence: `evidence:pyitp:numpy-import`, `evidence:pyitp:trace-class`.
- `resource-lifetime` (`shared-state`):  close explicitamente delimita recursos nativos de PartitionWriter e ItpData. Evidence: `evidence:pyitp:partition-writer-close`, `evidence:pyitp:data-close`.

## sai_itp

- `indexer-provider` (`public-type`): O contrato inclui uitp_indexer.h e o contexto contém uitp_indexer. Evidence: `evidence:sai_itp:indexer-include`, `evidence:sai_itp:context-state`.
- `pending-state` (`threading`): O contexto mantém feeding, feed_threads e buffers pendentes até o finish. Evidence: `evidence:sai_itp:context-state`, `evidence:sai_itp:indexer-finish-implementation`.
- `tupi-xtp-write` (`io`): O entry inclui tupi e XTP e as APIs recebem tipos tupi para escrita e indexação. Evidence: `evidence:sai_itp:tupi-include`, `evidence:sai_itp:xtp-include`, `evidence:sai_itp:trace-write`, `evidence:sai_itp:trace-feed`.

## templates

- `function-io` (`shared-state`): SeismicFunction mantém params e IOSeismicFunction, usados pela execução. Evidence: `evidence:templates:function-configure`, `evidence:templates:function-state`.
- `parallel-lifecycle` (`other`): O ambiente separa prepare, process e close no contrato do template. Evidence: `evidence:templates:parallel-class`, `evidence:templates:parallel-process`, `evidence:templates:parallel-close`.
- `tupi-io` (`public-type`): BaseReaderWriterTupi inclui tupi/tupi.h e mantém tupi_data e tupi_trace no state. Evidence: `evidence:templates:tupi-include`, `evidence:templates:reader-state`, `evidence:templates:writer-state`.

## tupi

- `itp-foundation` (`public-type`): tupi_types inclui contratos itp e tupi_data contém descriptor/data/partition/segment low-level. Evidence: `evidence:tupi:itp-word-include`, `evidence:tupi:data-descriptor-state`, `evidence:tupi:data-itp-state`, `evidence:tupi:data-partition-state`, `evidence:tupi:data-segment-state`.
- `itp-link` (`build`): O target tupi liga publicamente itp::itp. Evidence: `evidence:tupi:build-itp-link`.
- `one-based-navigation` (`format`): num_partition, num_segment e num_record são posições 1-based no modelo. Evidence: `evidence:tupi:data-one-based`.

## uitp_indexer

- `iterator-tupi-owner` (`io`): O iterator contém uma partition tupi e a fecha no finish antes de qualquer free externo. Evidence: `evidence:uitp_indexer:iterator-partition-state`, `evidence:uitp_indexer:iterator-finish`.
- `ordered-cursor` (`format`): trace_list, trace_len e current determinam a posição da leitura indexada. Evidence: `evidence:uitp_indexer:iterator-list-state`, `evidence:uitp_indexer:iterator-length-state`, `evidence:uitp_indexer:iterator-current-state`, `evidence:uitp_indexer:iterator-next`.
- `tupi-xtp-index` (`public-type`): O indexer inclui tipos tupi e XTP.h e mantém XTP_Part diretamente no state. Evidence: `evidence:uitp_indexer:tupi-include`, `evidence:uitp_indexer:xtp-include`, `evidence:uitp_indexer:indexer-xtp-state`.

## xtplib_c

- `feed-writer` (`threading`): feed_begin e feed_put levam thread_id/slot ao writer; nenhum número efetivo de threads é inferido. Evidence: `evidence:xtplib_c:writer-feed-begin`, `evidence:xtplib_c:writer-feed-put`.
- `read-query-model` (`format`): A leitura consulta valores e preserva XTP_Index como identificação dos traces retornados. Evidence: `evidence:xtplib_c:read-indexes`, `evidence:xtplib_c:read-query`.
- `thread-build` (`build`): A biblioteca liga Threads::Threads para o mecanismo de escrita assíncrona. Evidence: `evidence:xtplib_c:build-thread-link`.

## Limites desta leitura

Fan-in/fan-out não mede criticidade, desempenho ou legitimidade do acoplamento. Ciclos declarados no grafo são dados estruturais; esta versão contém 0 ciclos. As limitações específicas ficam nos guias ligados pelo [índice consolidado](index.md), e as gates pendentes não são convertidas em aceite.
