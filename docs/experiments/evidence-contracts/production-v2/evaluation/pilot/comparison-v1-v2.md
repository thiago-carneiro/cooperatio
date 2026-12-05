# Comparação factual v1 × v2

## Conclusão

As duas versões apresentam os mesmos resultados positivos nas taxas diretamente comparáveis: cobertura
10/10, zero referências inválidas no escopo medido, zero identificadores duplicados nas estruturas
verificadas e zero dependências incompletas ou inválidas no escopo estático declarado. A v2 acrescenta
metadados explícitos de digest em todos os registros de fonte e evidência de replay positivo e negativo.
Esses acréscimos não bastam para provar melhoria global: os escopos de citações e dependências diferem,
não existe evidência de replay na baseline preservada para estabelecer uma comparação pareada e a
finalização completa da v2 continua com exit 1. **Melhoria global permanece não comprovada.**

## Fontes e revisões

A baseline é a árvore v1 congelada em
[/tgdesenv/src/proj0/u4w7/src/cooperatio/docs/experiments/evidence-contracts/insumos-workspace/baseline-v1/map](/tgdesenv/src/proj0/u4w7/src/cooperatio/docs/experiments/evidence-contracts/insumos-workspace/baseline-v1/map).
A v2 é a árvore corrente somente-leitura em
[/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2).
O workspace que contém a v2 estava em `31727d106b36345ff19caf517954e5c287938d8c`; isso localiza o
checkout, e cada medida adicional é vinculada ao hash do artefato efetivamente lido. A baseline não
recebe uma revisão git presumida: são usados seus hashes preservados.

Foram lidos diretamente os resultados de coverage/citation/schema/dependency/diagram, inventários,
catálogos de APIs, grafos, snapshots de fontes e manifests das duas versões. A comparação do replay usa
os artefatos vigentes da onda 6, e a revisão corrente usa os artefatos F7 materializados na onda 8.
Nenhuma conclusão de uma comparação anterior foi reemitida como medida nova, e nenhum checker,
producer, mutante, replay ou revisão D/high foi repetido.

As medidas estruturais e os SHA-256 das fontes estão em
[/tgdesenv/src/proj0/u4w7/home2/tmp/orquestra--cf7766d0/20261203-ses_dd16/onda-9/out/comparison-metrics.json](/tgdesenv/src/proj0/u4w7/home2/tmp/orquestra--cf7766d0/20261203-ses_dd16/onda-9/out/comparison-metrics.json).
Quantidades de APIs, citações, nós e arestas aparecem somente como denominadores de escopo, nunca como
indicadores de qualidade. Quantidade de APIs, volume de texto e número de guias não são métricas desta
comparação.

## 1. Cobertura

| Medida | v1 preservada | v2 corrente | Delta e leitura |
| --- | --- | --- | --- |
| Identidades elegíveis cobertas | 10/10, 100 % | 10/10, 100 % | 0 ponto percentual |
| Elegíveis inexplicadas | 0 | 0 | sem delta |
| Pacotes incompletos | não havia medida homônima; 0 stale pending | 0 | v2 explicita a medida; não imputar delta |
| Exclusões de owner inválidas | não havia medida homônima; 0 owner exclusions | 0 | v2 explicita a medida; não imputar delta |

Fontes: [/tgdesenv/src/proj0/u4w7/src/cooperatio/docs/experiments/evidence-contracts/insumos-workspace/baseline-v1/map/checks/coverage.json](/tgdesenv/src/proj0/u4w7/src/cooperatio/docs/experiments/evidence-contracts/insumos-workspace/baseline-v1/map/checks/coverage.json),
SHA-256 `7acde7d08cbc3f1416661fa9000e75dff84a3ca8e9aafd665c3acf9a9141207f`, e
[/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/checks/coverage.json](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/checks/coverage.json),
SHA-256 `e81dfa4d58001e3932e4c231c4c393eec7296238c485b47ebe3ffbd2fa0db857`. A cobertura não
melhorou nem piorou na taxa comum; campos novos são explicitação, não prova de ganho.

## 2. Referências inválidas

| Medida | v1 preservada | v2 corrente | Delta e leitura |
| --- | --- | --- | --- |
| Citações não resolvidas/falhas | 0/2.422 | 0/183 | taxa de falha 0 % nas duas |
| Claims estruturais sem evidência | 0 | 0 | sem delta |
| Referências de evidência desconhecidas | 0 | 0 no resultado canônico | sem delta no escopo comum |
| Guias ausentes exigidas pelo checker | 0 | 0 | sem delta; não mede quantidade nem extensão |

Fontes: [/tgdesenv/src/proj0/u4w7/src/cooperatio/docs/experiments/evidence-contracts/insumos-workspace/baseline-v1/map/checks/citation-resolution.json](/tgdesenv/src/proj0/u4w7/src/cooperatio/docs/experiments/evidence-contracts/insumos-workspace/baseline-v1/map/checks/citation-resolution.json),
SHA-256 `f05ca8fbc7c74ca338fd42f9f29f421ede2f497981a50f1d4b25e8f68237426c`, e
[/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/checks/citation-resolution.json](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/checks/citation-resolution.json),
SHA-256 `9a0970d13da13df93d7c64286ffa8200f89ac2ae525d79276b67bb65bebb9071`. A queda de 2.422
para 183 citações não é delta de qualidade: são escopos declarados diferentes. A leitura atual dos 50
inputs da v2 não encontrou divergência de hash; as citações da baseline não foram reexecutadas.

## 3. Duplicatas

A recontagem estrutural procurou duplicatas de `library_id` no inventário e nos mapas, `map_path` no
inventário, `api_key` no catálogo e `node_id`/`edge_id` no grafo.

| Estrutura | Duplicatas v1 | Duplicatas v2 | Delta |
| --- | ---: | ---: | ---: |
| Identidades de inventário e mapas | 0 | 0 | 0 |
| `map_path` não nulo | 0 | 0 | 0 |
| `api_key` | 0 | 0 | 0 |
| Nós e arestas do grafo | 0 | 0 | 0 |
| Identidades `(checkout, revision, mode, path)` nos snapshots | 0 | 0 | 0 |

Checkouts agrupados ou worktrees selecionadas não foram contados como duplicatas de projeto. Totais de
APIs servem apenas para identificar o universo verificado e não sustentam superioridade de nenhuma
versão.

## 4. Proveniência

| Medida | v1 preservada | v2 corrente | Delta e leitura |
| --- | --- | --- | --- |
| Registros com checkout, revision, mode, path e SHA-256 | 370/370 | 64/64 | 100 % nos dois escopos |
| SHA-256 com formato válido | 370/370 | 64/64 | sem delta |
| Modo explícito head/working-tree | 360 head + 10 working | 55 head + 9 working | 100 % classificados nos dois |
| Política de digest explícita por registro | 0/370 | 64/64 | v2 adiciona `cooperatio-sha256-utf8-sig-lf-or-raw-v1` |
| Snapshots duplicados | 0 | 0 | sem delta |
| Estado do assembly manifest | 7 current, 31 stale, 2 pending | 70 current, 0 stale/pending | fechamento corrente; não é comparação pareada de conteúdo |

Fontes: [/tgdesenv/src/proj0/u4w7/src/cooperatio/docs/experiments/evidence-contracts/insumos-workspace/baseline-v1/map/evidencias/source-snapshots.json](/tgdesenv/src/proj0/u4w7/src/cooperatio/docs/experiments/evidence-contracts/insumos-workspace/baseline-v1/map/evidencias/source-snapshots.json)
e [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evidencias/source-snapshots.json](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evidencias/source-snapshots.json).
A ausência do campo de política na v1 não prova que seus hashes fossem inválidos; somente a v2 torna a
política explícita em cada registro. Diminuir o número de fontes citadas também não é melhoria: os
corpos de evidência têm escopo diferente. O manifest v2 amplia o grafo e fecha freshness, não sendo
comparável por quantidade de entradas.

## 5. Dependências incompletas

| Medida | v1 preservada | v2 corrente | Delta e leitura |
| --- | --- | --- | --- |
| Arestas suportadas | 99/99 | 15/15 | 100 % nos escopos declarados |
| Arestas sem suporte | 0 | 0 | sem delta |
| Arestas invertidas | 0 | 0 | sem delta |
| Divergências fan-in/fan-out/degree | 0 | 0 | sem delta |
| Nós ou escopos inválidos | 0 ciclos/inconsistências publicadas | 0 nós e 0 escopos inválidos | sem falha no escopo medido |
| Completude dinâmica | `analysis_scope` ausente; desconhecida | `dynamic_complete=false`, census `not-run` | v2 explicita o limite; continua não comprovada |

Fontes: [/tgdesenv/src/proj0/u4w7/src/cooperatio/docs/experiments/evidence-contracts/insumos-workspace/baseline-v1/map/checks/dependency-evidence.json](/tgdesenv/src/proj0/u4w7/src/cooperatio/docs/experiments/evidence-contracts/insumos-workspace/baseline-v1/map/checks/dependency-evidence.json)
e [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/checks/dependency-evidence.json](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/checks/dependency-evidence.json).
Os gráficos têm nós e arestas diferentes por desenho e escopo; 99 contra 15 não mede regressão nem
melhoria. Ambos os resultados cobrem somente dependências estáticas declaradas. Em evidência separada,
os diagramas também têm zero ids/arestas divergentes e zero imagens stale; isso não foi replay.

## 6. Replay

Não existe diretório nem artefato de replay na baseline v1 preservada. Isso significa **evidência
ausente no corpus comparado**, não prova de que nenhum replay tenha ocorrido fora dela; o resultado
pareado para v1 é desconhecido.

A v2 possui duas camadas de evidência:

1. O small fixture registra `status=pass`, exit 0, 97 payloads, 7/7 citações e um alvo elegível, sem
   fallback externo. O controle `removed-input` registra `ReplayError`, exit 2 e `commands=[]`: a
   remoção impede execução antes de qualquer resultado positivo.
2. O replay do mapping declarado registra 6.317 payloads, 183/183 citações, 10/10 cobertura e equivalência
   semântica para citation/coverage/schema, com zero `false_current_mismatches` nas duas direções e
   `external_fallback_detected=false`.

Fontes: [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/replay/valid/replay.json](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/replay/valid/replay.json),
[/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/replay/removed-input/replay.json](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/replay/removed-input/replay.json),
[/tgdesenv/src/proj0/u4w7/home2/tmp/orquestra--cf7766d0/20261203-ses_dd16/onda-6/out/scoped-replay-coverage.json](/tgdesenv/src/proj0/u4w7/home2/tmp/orquestra--cf7766d0/20261203-ses_dd16/onda-6/out/scoped-replay-coverage.json)
e [/tgdesenv/src/proj0/u4w7/home2/tmp/orquestra--cf7766d0/20261203-ses_dd16/onda-6/out/replay-canonical-comparison-corrected.json](/tgdesenv/src/proj0/u4w7/home2/tmp/orquestra--cf7766d0/20261203-ses_dd16/onda-6/out/replay-canonical-comparison-corrected.json).
O escopo não inclui checkouts completos nem arquivos não citados. **Dependency, diagram e review não
foram replayed**: seus resultados correntes são consumidos separadamente. A revisão da onda 6 ainda
tinha 68 current + 2 pending; a materialização F7 posterior elevou o assembly a 70/70 current sem repetir
o replay.

## Desconhecidos e limites da conclusão

- Não há prova pareada de replay para v1, nem de completude dinâmica de dependências em qualquer versão.
- Não se compara qualidade por número de APIs, citações, nós, arestas, texto ou guias.
- Os novos campos v2 e o replay limitado demonstram capacidades adicionais verificáveis, não superioridade
  global do mapeamento ou do Cooperatio.
- O exit 1 da finalização completa e seus resíduos estendidos permanecem; portanto, nenhuma conclusão
  desta comparação autoriza `complete_consistent=true`, aceite do owner ou alteração de `A4_allowed`.
