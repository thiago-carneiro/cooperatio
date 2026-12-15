# Mapa arquitetural consolidado v2

Canon: [02-canon.json](../../../production-cell-mapeamento-v2/02-canon.json)

Este índice liga os artefatos medidos; não substitui as evidências dos mapas nem declara aceite. A direção de toda dependency edge é **consumer → provider**.

## Cobertura e inventário

10 project identities elegíveis possuem mapa e guia; 3 exclusões automáticas `not-library`; 26 checkouts registrados, incluindo 12 worktrees auxiliares.

O [inventário estruturado](../inventario/bibliotecas.json) e seu [relatório](../inventario/README.md) deduplicam project identities. `itp-external` permanece separado de projetos internos homônimos: suas APIs e states usam o namespace `itp-external`, inclusive para `libitp`, `libtupi`, `libuitp_indexer` e `libxtplib_c`.

## Navegação por biblioteca

| Project identity | Camadas locais e responsabilidades | APIs/states | Mapa e guia |
| --- | --- | ---: | --- |
| `ent_geovation_sai_geovation` | `websintesi-entry`: Adaptar parâmetros e leitura Geovation à escrita por tupi.; `selection-filter`: Representar filtros ligados e serializar seus intervalos na query de seleção. | 3/1 | [JSON](../bibliotecas/ent_geovation_sai_geovation.map.json) · [guia](../bibliotecas/ent_geovation_sai_geovation.md) |
| `ent_itp` | `grid-mapping`: Mapear palavras de header e parâmetros para grid e projeção.; `trace-selection`: Configurar janela temporal e filtros aplicados aos traces. | 6/2 | [JSON](../bibliotecas/ent_itp.map.json) · [guia](../bibliotecas/ent_itp.md) |
| `itp` | `dataset-metadata`: Definir dataset, descritor e lifetime do objeto de alto nível.; `physical-records`: Navegar a hierarquia partition → segment e seus records. | 7/4 | [JSON](../bibliotecas/itp.map.json) · [guia](../bibliotecas/itp.md) |
| `itp-external` | `external-itp-core`: Distribuir implementação low-level e checksum para leitura e escrita ITP.; `external-high-level`: Distribuir camada tupi, índices XTP e indexer de alto nível. | 7/2 | [JSON](../bibliotecas/itp-external.map.json) · [guia](../bibliotecas/itp-external.md) |
| `pyitp` | `python-model`: Representar Trace, ItpData e o writer no modelo Python.; `native-bindings`: Delegar operações numéricas a numpy e operações ITP ao módulo externo de bindings. | 9/3 | [JSON](../bibliotecas/pyitp.map.json) · [guia](../bibliotecas/pyitp.md) |
| `sai_itp` | `output-entry`: Preparar diretório/layout e integrar a saída ao runtime Websintesi.; `indexed-write`: Escrever ou alimentar traces enquanto mantém o contexto de indexação. | 7/1 | [JSON](../bibliotecas/sai_itp.map.json) · [guia](../bibliotecas/sai_itp.md) |
| `templates` | `io-templates`: Generalizar leitura/escrita tupi e estratégias sequenciais.; `execution-templates`: Compor função sísmica e ambiente de execução paralela. | 8/2 | [JSON](../bibliotecas/templates.map.json) · [guia](../bibliotecas/templates.md) |
| `tupi` | `data-io`: Configurar datasets tupi e coordenar leitura, escrita e close.; `trace-model`: Inicializar e liberar traces e headers sobre os tipos low-level. | 9/2 | [JSON](../bibliotecas/tupi.map.json) · [guia](../bibliotecas/tupi.md) |
| `uitp_indexer` | `index-production`: Configurar palavras e alimentar a construção de índices XTP.; `ordered-access`: Percorrer traces na ordem do índice com filtros e posição corrente. | 9/2 | [JSON](../bibliotecas/uitp_indexer.map.json) · [guia](../bibliotecas/uitp_indexer.md) |
| `xtplib_c` | `index-writing`: Construir índices por writer e sessões feed com recursos opaque.; `index-reading`: Abrir índices para consulta de palavras, extremos e traces.; `legacy-model`: Preservar o contrato XTP_Data legado sem confundi-lo com os novos objetos opaque. | 13/3 | [JSON](../bibliotecas/xtplib_c.map.json) · [guia](../bibliotecas/xtplib_c.md) |

## Camadas do grafo

| Layer | Node IDs (o grafo aponta consumer → provider) | Fan-in/fan-out |
| --- | --- | --- |
| 1 | `sai_itp` | 0/3 |
| 2 | `ent_geovation_sai_geovation`, `ent_itp`, `templates`, `uitp_indexer` | 0/3, 0/1, 0/1, 1/2 |
| 3 | `pyitp`, `tupi`, `xtplib_c` | 0/2, 6/2, 2/1 |
| 4 | `external:itp-bindings`, `external:numpy`, `external:threads`, `itp`, `itp-external` | 1/0, 1/0, 1/0, 3/0, 0/0 |

As camadas acima são as listas do [grafo estruturado](../dependencias/dependency-graph.json); as camadas locais de cada projeto estão na navegação por biblioteca. Não se fundem esses dois níveis.

## Fan-in/fan-out e acoplamento

| Node | fan-in | fan-out | Evidence |
| --- | ---: | ---: | --- |
| `tupi (tupi)` | 6 | 2 | `evidence:dependency:ent_geovation_sai_geovation:geovation-tupi-include`, `evidence:dependency:ent_geovation_sai_geovation:geovation-tupi-link`, `evidence:dependency:ent_itp:ent-itp-tupi-include`, `evidence:dependency:sai_itp:sai-itp-tupi-include`, `evidence:dependency:templates:templates-tupi-include`, `evidence:dependency:tupi:tupi-itp-include`, `evidence:dependency:tupi:tupi-itp-link`, `evidence:dependency:uitp_indexer:indexer-tupi-include` |
| `ent_geovation_sai_geovation (ent_geovation_sai_geovation)` | 0 | 3 | `evidence:dependency:ent_geovation_sai_geovation:geovation-itp-link`, `evidence:dependency:ent_geovation_sai_geovation:geovation-tupi-include`, `evidence:dependency:ent_geovation_sai_geovation:geovation-tupi-link` |
| `itp (itp)` | 3 | 0 | `evidence:dependency:ent_geovation_sai_geovation:geovation-itp-link`, `evidence:dependency:tupi:tupi-itp-include`, `evidence:dependency:tupi:tupi-itp-link` |
| `sai_itp (sai_itp)` | 0 | 3 | `evidence:dependency:sai_itp:sai-itp-indexer-include`, `evidence:dependency:sai_itp:sai-itp-tupi-include`, `evidence:dependency:sai_itp:sai-itp-xtp-include` |
| `uitp_indexer (uitp_indexer)` | 1 | 2 | `evidence:dependency:sai_itp:sai-itp-indexer-include`, `evidence:dependency:uitp_indexer:indexer-tupi-include`, `evidence:dependency:uitp_indexer:indexer-xtp-include` |
| `xtplib_c (xtplib_c)` | 2 | 1 | `evidence:dependency:sai_itp:sai-itp-xtp-include`, `evidence:dependency:uitp_indexer:indexer-xtp-include`, `evidence:dependency:xtplib_c:xtp-threads-link` |
| `pyitp (pyitp)` | 0 | 2 | `evidence:dependency:pyitp:pyitp-bindings-import`, `evidence:dependency:pyitp:pyitp-numpy-import` |
| `ent_itp (ent_itp)` | 0 | 1 | `evidence:dependency:ent_itp:ent-itp-tupi-include` |
| `external:itp-bindings (itp-bindings)` | 1 | 0 | `evidence:dependency:pyitp:pyitp-bindings-import` |
| `external:numpy (numpy)` | 1 | 0 | `evidence:dependency:pyitp:pyitp-numpy-import` |
| `external:threads (threads)` | 1 | 0 | `evidence:dependency:xtplib_c:xtp-threads-link` |
| `templates (templates)` | 0 | 1 | `evidence:dependency:templates:templates-tupi-include` |
| `itp-external (itp-external)` | 0 | 0 | `evidence:itp-external:external-provenance` |

A leitura de client↔provider e as 15 arestas evidenciadas estão em [acoplamento.md](acoplamento.md), junto aos claims dos mapas. O escopo declarado do grafo cobre imports estáticos identificados no código; `dynamic_complete=false` e `consumer_census=not-run` não permitem inferir completude dinâmica ou uma ausência global de consumidores.

## Catálogos globais

A consolidação reúne as [public APIs](../apis/public-apis.json) e o [state ownership](../estado/state-ownership.json) de todos os dez mapas, preservando os `evidence_refs`:

| Project identity | APIs (HEAD + working = total) | States |
| --- | ---: | ---: |
| `ent_geovation_sai_geovation` | 3 + 0 = 3 | 1 |
| `ent_itp` | 6 + 0 = 6 | 2 |
| `itp` | 7 + 0 = 7 | 4 |
| `itp-external` | 7 + 0 = 7 | 2 |
| `pyitp` | 9 + 0 = 9 | 3 |
| `sai_itp` | 7 + 0 = 7 | 1 |
| `templates` | 8 + 0 = 8 | 2 |
| `tupi` | 9 + 0 = 9 | 2 |
| `uitp_indexer` | 9 + 0 = 9 | 2 |
| `xtplib_c` | 13 + 0 = 13 | 3 |
| **Total** | **78 + 0 = 78** | **22** |

Em `xtplib_c`, `xtplib_c:type-xtp-word-forward-declaration` e `xtplib_c:type-xtp-word-definition` continuam entradas distintas do mesmo símbolo C `XTP_Word`, com assinaturas e evidências próprias.

## Diagramas e resultados

- [Camadas Mermaid](../diagramas/camadas.mmd) · [SVG](../diagramas/camadas.svg).
- [Dependências Mermaid](../diagramas/dependencias.mmd) · [SVG](../diagramas/dependencias.svg).
- [Diagram consistency](../checks/diagram-consistency.json) mede ids, arestas e hashes dos SVG.
- [Manifest de montagem](../assembly-manifest.json) registra posição, inputs, hashes e estado dos artefatos.
- Resultados de citação, schema e coverage são reemitidos pelo evidence-verifier; dependency-evidence permanece com o dependency-analyst. Um arquivo stale ou ausente não é tratado como gate verde.

## Limitações por projeto

### ent_geovation_sai_geovation

- Cobertura HEAD apenas do checkout ent_geovation; o perfil sai_geovation permanece registrado no inventário, mas não foi misturado nesta revisão.
- A superfície pública listada é a encontrada nos headers inspecionados; não há claim de completude dinâmica ou consumer census.
- extract_query foi lido como implementação, sem promovê-lo a public API porque sua declaração não aparece no header inspecionado.
- Detalhes e evidências: [guia de ent_geovation_sai_geovation](../bibliotecas/ent_geovation_sai_geovation.md).

### ent_itp

- O mapa cobre os três módulos Comum inspecionados no HEAD declarado; não afirma cobertura dos demais componentes Websintesi.
- time_window_write usa assinatura resumida com reticências no texto do mapa; a declaração exata permanece na citação.
- Não há análise dinâmica de concorrência nem consumer census.
- Detalhes e evidências: [guia de ent_itp](../bibliotecas/ent_itp.md).

### itp

- A lista de sete APIs é uma amostra estrutural dos contratos essenciais, como os demais mapeamentos v2; não substitui o catálogo global do integrator.
- O estado opaco é descrito pelos campos observados nas implementações e tipos públicos, sem expor private_types.h como public API.
- Não há claim de thread safety, comportamento runtime ou cobertura de consumers externos.
- Detalhes e evidências: [guia de itp](../bibliotecas/itp.md).

### itp-external

- Este target mapeia o checkout de distribuição como identidade própria, sem contar libitp, libtupi, libxtplib_c ou libuitp_indexer como novas project identities.
- A amostra de APIs não está sincronizada por conteúdo com os projetos homônimos; toda citação pertence ao HEAD de itp-external.
- Não há inferência de equivalência de versões, comportamento runtime ou cobertura dos quatro módulos fora dos arquivos citados.
- Detalhes e evidências: [guia de itp-external](../bibliotecas/itp-external.md).

### pyitp

- A análise cobre imports ast.Import da classe estática declarada em pyitp.py; não afirma completude de imports dinâmicos ou consumers.
- package_version e version_evidence dos pacotes externos permanecem unknown até a projeção global; nenhuma versão foi inferida do ambiente.
- As assinaturas longas são resumidas com reticências; as linhas citadas são a fonte normativa.
- Detalhes e evidências: [guia de pyitp](../bibliotecas/pyitp.md).

### sai_itp

- O mapa usa o HEAD a7c24873 e não as modificações working de Comum/sai_itp.c, Comum/sai_itp.h, Testes ou Websintesi.
- A presença do estado de threading não mede o número efetivo de threads nem prova comportamento dinâmico; a configuração runtime está fora do escopo.
- A lista de APIs é uma amostra dos contratos de escrita/indexação, sem consumer census.
- Detalhes e evidências: [guia de sai_itp](../bibliotecas/sai_itp.md).

### templates

- O mapa cobre os templates essenciais de IO, função e ambiente; não cataloga o CLI11.hpp de terceiros como API própria.
- Classes abstratas e métodos virtuais são mapeadas estaticamente; despacho dinâmico e implementações externas não estão no escopo.
- Não se presume ownership destrutiva de params/io porque o header não a declara.
- Detalhes e evidências: [guia de templates](../bibliotecas/templates.md).

### tupi

- Somente o HEAD fc30525a entra neste target; modificações working de Python, SWIG e build ficam fora da contagem e do conteúdo.
- A amostra de nove APIs essenciais não é o catálogo API global do integrator; não se compara seu total com o baseline histórico combinado de 260.
- O mapa estático não prova thread safety, comportamento de retry ou semântica de consumers externos.
- Detalhes e evidências: [guia de tupi](../bibliotecas/tupi.md).

### uitp_indexer

- O mapa cobre os contratos de indexer e indexed iterator no HEAD 8c4f3477; outros feed/proc APIs não são declarados inexistentes.
- Precondições documentadas por assert não são avaliadas como runtime checks; NDEBUG e comportamento dinâmico ficam fora do claim.
- Não houve execução de testes C++ nem medição de threads nesta produção documental.
- Detalhes e evidências: [guia de uitp_indexer](../bibliotecas/uitp_indexer.md).

### xtplib_c

- O mapa cobre as famílias XTP_write, XTP_read e o modelo legado essencial; outras APIs auxiliares não são declaradas inexistentes.
- Assinaturas longas de feed são resumidas com reticências; as citações são a fonte exata.
- Não há medida de paralelismo efetivo, spill I/O, desempenho ou cobertura dinâmica de consumers.
- Detalhes e evidências: [guia de xtplib_c](../bibliotecas/xtplib_c.md).

