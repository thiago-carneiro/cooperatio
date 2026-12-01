# TRIGEM REVISTA — rodada 1 (resultados v1)

Critica original: 12 achados. Cinco pontos foram verificados em código/schema/engine por subagent independente. Não há edição do baseline durante a análise.

| Finding | Destino da orquestração | Fatos que sustentam/alteram a crítica |
|---|---|---|
| F01 — baseline não autoauditável | **ACEITO, com escopo** | `source-snapshots.json` contém checkout/revision/mode/path/sha256, sem blobs. Execução isolada falha por auxiliares/checkouts/ausência de /up21. Isso não falsifica o pass histórico; mostra que a reauditoria depende de estado externo não congelado. Problema do desenho v1, agravado pela relocação cell/+map do pacote da red team. |
| F02 + F03 — pyitp isolado | **PARCIAL, fundir em uma causa** | Dependências reais (`import itp`, `import numpy`). fan_out=0 inadequado para blast radius, MAS a ausência foi divulgada no consolidado. O schema exige root_commit de 40 hex em cada node, portanto não admite provider externo sem identidade git sem falsificar hashes. Modelagem incompleta apesar da intenção: são potenciais arestas `pyitp→external:itp-bindings` e `pyitp→external:numpy`, ainda sem versão inventada. |
| F04 — coverage pass apesar de 31 stale | **REJEITAR causalidade** | stale em assembly não prova mapa desatualizado: decorre de domínio ausente/pass/input hash divergente. O manifest na cópia não foi remontado após a última reemissão. A cobertura de presença é medida distinta de frescura. |
| F05 — elegibilidade templates | **PARCIAL** | Elegibilidade está correta: há implementação C++ real e contratos consumíveis. A justificativa resumida no inventário (project.type=lib/-ltemplates) é fraca se lida sozinha, mas o guia provê evidência funcional suficiente. Não é um erro de classificação. |
| F06 — exclusão itp-cli-tools | **ACEITO quanto à justificativa, sem reclassificação automática** | Existem static libraries internas reais, porém apenas executáveis são instalados/exportados. Dizer “não há library target” é falso; a exclusão só se sustenta como política de cobertura para bibliotecas instaladas/exportadas, devendo declarar melhor essa fronteira. |
| F07 — fan-in/fan-out | **PARCIAL** | Consolidado já diz que essas métricas não medem criticidade. Ainda assim, o grafo omite provider externo de pyitp, então a leitura deve ser explicitamente parcial e não autônoma para blast radius. |
| F08 — tupi HEAD+working | **PARCIAL, apresentação** | 258 APIs HEAD +2 working em tupi; catálogo global 1.753 HEAD +2 working. Total publicado 260/1.755 e delta documentado, mas a headline deve separar baseline de delta e não depender de convenção de IDs para calcular provenience. |
| F09 — identity itp-external | **REJEITAR** | Os quatro snapshots já estão distinguidos em nodes/layers/contagens e namespace. Uma identity deduplicada não foi apresentada como quatro bibliotecas internas independentes nem obscureceu riscos. |
| F10 — zero notes vs pendings/stale | **PARCIAL, visibilidade** | Exit 4 e pendings estão explícitos; zero notes não equivale a aceite. É legítimo exigir resumo mais evidente, mas não há ocultação factual dos pendings no validator. |
| F11 — consolidado substituindo guias | **REJEITAR** | O próprio consolidado diz que não substitui os mapas e expõe limitações/aberturas. |
| F12 — elegível vs exportada | **REJEITAR** | O inventário já distingue elegibilidade para mapeamento de exportação de public library headers. |

## Causas materiais confirmadas para análise da equipe

1. Cobertura de identidades/projetos não significa completude de dependências externas: o modelo de nodes exige identidade git e o grafo fica parcial para pacotes externos não versionados localmente.
2. Reauditoria não é reproduzível a partir dos artefatos entregues sozinho: os snapshots de fonte são somente hashes/metadados e os auxiliares/checkouts continuam externos.
3. Status de montagem, cobertura, resultados de gates e estados `proposed/stale/current/pending` não têm uma leitura final unificada. Houve necessidade de reemissões e remontagens sequenciais para convergir freshness.
4. A fronteira de cobertura não é suficientemente explícita: projetos com static libraries internas mas sem instalação/exportação podem ser excluídos, desde que a justificativa/use scope seja registrado corretamente.
5. Métricas por proveniência HEAD versus working são documentadas em prosa, mas não estruturadas o bastante para totais automáticos separados.
6. Classificações fortes da red team foram desqualificadas em parte: F04/F09/F11/F12 rejeitadas; F02+F03 fundidas; várias outras permanecem apenas como parciais. Não concluir que a red team é prova de falha sem verificação.

## Limites desta análise

Não foi feita re-leitura integral de cada catálogo massivo nem consumer census de produção. As conclusões acima se restringem a modelagem e evidência disponíveis no snapshot e às cinco sondas read-only; não comprovam correção de todas as alegações substantivas dos 10 mapas.
