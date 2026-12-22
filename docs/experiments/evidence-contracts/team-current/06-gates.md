# Gates: mapeamento profundo de arquitetura

Canon: [02-canon.json](02-canon.json)

A tabela atribui cada gate aos mesmos artefatos de `03-artifacts.json`. Resultados `d-*` são emitidos pelos checkers da célula sob `../mapeamento/{version}/checks/`, convertidos pelo `version-label` atual. Sem resultado, o validador mantém a gate pendente; isso não é aprovação.

| Gate | Artifact | Magnitude | Limit | Justification |
| --- | --- | --- | --- | --- |
| `p-terms` | `cell-brief`, `cell-cards`, `cell-gates`, `cell-engine`, `inventory-report`, `library-map-guides`, `consolidated-map`, `evidence-guide`, `independent-review` | ocorrências de termos proibidos fora de código e links | 0 | [brief] jargão canônico evita traduções caseiras e deriva entre todos os papéis participantes |
| `p-canon-link` | `cell-brief`, `cell-cards`, `cell-gates`, `cell-engine`, `inventory-report`, `library-map-guides`, `consolidated-map`, `evidence-guide`, `independent-review` | links canônicos resolvidos e não resolvidos | ≥ 1 resolved, 0 unresolved | [method] cada documento deve localizar suas definições sem transportar caminhos absolutos ou referências quebradas |
| `p-anonymity` | `cell-brief` | caminhos absolutos, datas, máquinas e identificadores proibidos | 0 | [method] documentos reproduzíveis não devem prender o desenho a uma máquina ou autoria específica |
| `p-form` | `cell-brief`, `cell-cards`, `cell-gates`, `cell-engine`, `inventory-report`, `library-map-guides`, `consolidated-map`, `evidence-guide`, `independent-review` | tags HTML e blocos fenced sem indicação text | 0 | [method] Markdown simples reduz ambiguidades estruturais e mantém a leitura uniforme entre artefatos |
| `p-efficacy-mark` | `cell-brief` | alegações de eficácia sem evidência ou hipótese marcada | 0 | [method] uma promessa sobre o método exige evidência verificável ou hipótese explícita antes da produção |
| `p-card` | `cell-cards` | campos ausentes e placeholders nos sete campos | 0 | [method] os sete campos tornam decisões, fronteiras e responsabilidades de cada papel verificáveis |
| `p-references` | `cell-artifacts`, `cell-cards`, `cell-gates`, `audit-replay`, `evaluation-protocol`, `objective-grading`, `pilot-runs` | owners inválidos, dependências ausentes, ciclos e divergências do mapa | 0 | [method] referências soltas e ciclos impedem a montagem reproduzível e roteamento correto das notas |
| `p-limit` | `cell-gates` | linhas com campo vazio, label ausente ou fewer than 6 words | 0 | [method] toda magnitude precisa de limite explicado por pelo menos seis palavras com origem |
| `p-contract-shape` | `cell-canon`, `cell-artifacts`, `cell-contracts`, `owner-decisions`, `round-record`, `registry`, `evidence-results`, `open-notes`, `notes-status`, `review-result`, `assembly-manifest` | violações de schema, keywords não suportadas e ledgers inválidos | 0 | [method] contratos devem aceitar somente dados não ambíguos antes que trabalho especializado seja consumido |
| `p-declared` | `cell-artifacts` | paths ausentes, documentos não mapeados e arquivos compartilhados | 0 | [method] artefatos não declarados escapam das gates e documentos compartilhados perdem um único owner |
| `p-frozen-rubric` | `cell-gates`, `independent-review`, `manual-inspection`, `production-rubric-review` | igualdade do sha256 da rubrica atual e congelada | equal | [method] mudanças posteriores na rubrica impediriam comparação mecânica entre revisões e rodadas |
| `p-sensitivity` | `instrument-validator` | cobertura por gate e pares, perturbagens perdidas e ruidosas | every gate covered, ≥ 25 % of pairs, 0 missed, 0 noisy | [method] uma gate deve rejeitar defeito conhecido sem alterar resultados não relacionados antes de sustentar qualquer aceite |
| `p-notes` | `open-notes`, `notes-status` | notas inválidas, não rastreadas e high/blocking desprotegidas | 0 invalid | [method] toda pendência precisa de destino, evidência, estado e decisão humana quando afeta requisitos não negociáveis |
| `d-citation-resolution` | `library-inventory`, `inventory-report`, `library-maps`, `library-map-guides`, `public-api-catalog`, `state-ownership-analysis`, `dependency-graph`, `consolidated-map`, `evidence-report`, `evidence-guide`, `mapper-evidence-catalogs`, `mapper-completions`, `dependency-evidence-handoffs` | percentual de citações resolvidas e claims sem evidência | 0 unresolved citations, failed claims or missing guides; 0 unreferenced structural claims | [brief] toda alegação arquitetural deve ser reaberta no arquivo e símbolo correto pelo verificador independente |
| `d-coverage` | `library-inventory`, `library-maps` | percentual de alvos elegíveis mapeados ou legitimamente excluídos | 0 unexplained eligible targets, incomplete packages or invalid exclusions | [brief] cobertura completa exige denominador deduplicado e exclusões explícitas aceitas pelo owner |
| `d-schema-validation` | `library-inventory`, `library-maps`, `public-api-catalog`, `state-ownership-analysis`, `dependency-graph`, `evidence-report`, `assembly-manifest`, `acceptance-record`, `mapper-evidence-catalogs`, `mapper-completions`, `dependency-evidence-handoffs` | documentos e campos desconhecidos inválidos por schema | 0 invalid documents; 0 unknown fields | [method] schemas fechados impedem que ambiguidades ou campos acidentais atravessem as fronteiras entre papéis |
| `d-dependency-evidence` | `dependency-graph` | arestas sem evidência ou com direção inválida | at least 1 supported edge; 0 unsupported, reversed or invalid edges, nodes or scopes | [brief] uma dependência só existe com evidência include/link/symbol e direção consumer para provider |
| `d-diagram-consistency` | `architecture-diagrams` | ids divergentes e imagens stale frente ao grafo | 0 divergent ids; 0 stale images | [hypothesis] diagramas reproduzíveis devem representar exatamente os mesmos nós e arestas estruturados |
| `d-review-findings` | `independent-review`, `open-notes` | notas altas ou bloqueantes abertas sem cobertura humana | 0 uncovered open high/blocking notes | [brief] notas graves só podem permanecer abertas com aceite explícito e rastreável do owner |

## Leitura operacional das gates de domínio

### `d-citation-resolution`

O checker percorre `evidence_refs`, recusa claim estrutural sem pelo menos uma referência, resolve cada `citation` no checkout e commit declarados, exige path relativo existente e linha inteira dentro do arquivo. Quando `symbol` não é null, procura sua declaração ou ocorrência contextual na região indicada; não aceita simples coincidência em comentário de outro módulo. O relatório conserva falhas e pendentes e grava sha256 de todos os inputs exigidos pela linha da gate. Mutante de sensibilidade planejado: alterar somente o número de uma linha existente para fora do arquivo e exigir `fail`.

### `d-coverage`

O denominador usa project identity elegível e descarta duplicatas conforme `02-canon.json`, sem contar checkouts como bibliotecas. Um alvo é accounted somente com mapa válido ou exclusão automática documentada de worktree/não-biblioteca; exclusão de biblioteca elegível exige `production-exclusions` decidida e referência correspondente. O checker confronta `map_path` com arquivos reais e publica denominador, mapeados, cada classe de exclusão e desconhecidos. Mutante planejado: remover o mapa de um alvo elegível sem decisão e exigir `fail`.

### `d-schema-validation`

O checker valida cada JSON contra o contrato da sua `schema` no artefact graph, sem atualizar o conteúdo para fazê-lo passar. Também verifica campos desconhecidos recursivamente, enums, padrões e campos obrigatórios; relações entre artefatos ficam nas gates especializadas. A suíte de contratos prova um exemplo válido, um exemplo ambíguo inválido e um campo desconhecido por schema. Mutante de domínio planejado: acrescentar um campo desconhecido e exigir `fail`.

### `d-dependency-evidence`

Cada aresta precisa de `edge_id` único, consumer e provider declarados, direção consumer → provider, `kind` coerente com a evidência e pelo menos uma referência resolvida pela `d-citation-resolution`. O checker recalcula fan-in/fan-out, compara-os aos números publicados e reporta ciclos sem apagá-los; um ciclo não vira dependência sem evidência. Nome de pasta, similaridade de texto ou documento de intenção não geram aresta. Mutantes planejados: retirar `evidence_refs` e inverter consumer/provider mantendo a citação original; ambos devem falhar.

### `d-diagram-consistency`

O integrador emite `.mmd` e `.svg` a partir da mesma ordenação topológica do grafo estruturado. O checker compara ids de nós e arestas das fontes Mermaid com os ids do grafo, rejeita posição duplicada e confirma que cada imagem foi reconstruída depois da fonte e registrada no manifest hash. A comparação não julga estética; a rubrica trata legibilidade. Mutante planejado: retirar um nó do `.mmd` sem mudar o grafo e exigir `fail`.

### `d-review-findings`

O checker lê `open-notes`, o último estado por referência e as últimas decisões do owner. Toda nota `high` ou `blocking` aberta precisa de cobertura explícita por decisão `decided`, com referência `notes:<n>` exata, independentemente de afetar um id `nn-*`. Resultado sem nota, ledger ou decisão necessária fica `tool-failure`; correções fecham notas apenas por novas linhas append-only. Mutante planejado: manter uma nota `high` aberta sem cobertura e exigir `fail`.

## Sensibilidade de produção

As perturbagens documentais em `08-validator/perturbations.json` cobrem toda gate builtin atribuída exceto a própria `p-sensitivity`. Cada gate `d-*` terá seu mutante executado pelo respectivo checker depois que esse checker existir e houver artefatos reais de mapeamento. Nesta etapa não existem esses resultados nem se afirma cobertura dos mutantes de domínio; sua ausência permanece bloqueio para a parada da produção, sem alterar o significado da sensibilidade documental medida agora.

## Aceites e pendências desta etapa

Os paths `proposed` e todos os resultados `d-*` devem ficar pendentes porque a produção não começou. A ausência de forbidden list torna `p-anonymity` parcialmente pendente na metade de identificadores; somente esse id pode receber aceite de chamada. Qualquer outro pendente impede exit 0 e será reportado literalmente. O critério de parada final não aceita pendência `d-*` nem um alvo `proposed` simplesmente como condição permanente: o owner decide exceções no `acceptance-record`, e o validator continua mostrando o que não foi medido.

### Size ranges

| Document | Minimum | Maximum |
| --- | --- | --- |
