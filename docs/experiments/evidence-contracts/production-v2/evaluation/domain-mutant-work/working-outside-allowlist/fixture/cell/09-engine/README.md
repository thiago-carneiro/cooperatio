# Assembly engine: mapeamento profundo de arquitetura

Canon: [02-canon.json](../02-canon.json)

## Estado desta especificação

A engine v2 está implementada por `assembly.py` e `check_diagrams.py`. A montagem reúne os catálogos, marca a cobertura estrutural, gera os diagramas e o consolidado, mede `d-diagram-consistency` e grava o manifest. Ela não executa nem reescreve resultados dos demais owners: arquivos com resultado ausente, stale ou `fail` ficam `pending` ou `stale` no manifest. Os testes `test_assembly.py` e `test_check_diagrams.py` cobrem projeção, divergência, rebuild stale e no-op.

## Ordem topológica e posição

O layout usa `version-label: v2`. Toda ocorrência de `{version}` é substituída somente depois da validação do grafo; não há concatenação de input externo em comandos de shell. Paths são relativos à célula e resolvem para `../mapeamento/v2/` nesta versão.

| Sequência | Artifact | Position key | Destino relativo à célula |
| --- | --- | --- | --- |
| 1 | `owner-decisions` | `v2:owner-decisions` | `state/owner-decisions.jsonl` |
| 2 | `library-inventory` | `v2:library-inventory` | `../mapeamento/{version}/inventario/bibliotecas.json` |
| 3 | `inventory-report` | `v2:inventory-report` | `../mapeamento/{version}/inventario/README.md` |
| 4 | `library-maps` | `v2:{library_id}:map` | `../mapeamento/{version}/bibliotecas/{library_id}.map.json` |
| 5 | `library-map-guides` | `v2:{library_id}:guide` | `../mapeamento/{version}/bibliotecas/{library_id}.md` |
| 6 | `public-api-catalog` | `v2:public-api-catalog` | `../mapeamento/{version}/apis/public-apis.json` |
| 6 | `state-ownership-analysis` | `v2:state-ownership-analysis` | `../mapeamento/{version}/estado/state-ownership.json` |
| 7 | `dependency-graph` | `v2:dependency-graph` | `../mapeamento/{version}/dependencias/dependency-graph.json` |
| 8 | `architecture-diagrams` | `v2:{diagram_id}` | `../mapeamento/{version}/diagramas/{diagram_id}.{mmd,svg}` |
| 9 | `consolidated-map` | `v2:{section_id}` | `../mapeamento/{version}/consolidado/{section_id}.md` |
| 10 | `evidence-report` | `v2:evidence-report` | `../mapeamento/{version}/evidencias/evidence-report.json` |
| 11 | `evidence-guide` | `v2:evidence-guide` | `../mapeamento/{version}/evidencias/README.md` |
| 12 | `evidence-results` | `v2:checks:{gate_id}` | `../mapeamento/{version}/checks/{gate_id}.json` |
| 13 | `assembly-manifest` | `v2:assembly-manifest` | `../mapeamento/{version}/assembly-manifest.json` |
| 14 | `independent-review` | `v2:independent-review` | `../mapeamento/{version}/revisao/independente.md` |
| 15 | `open-notes` e `notes-status` | `v2:notes` | `open-notes.json` e `state/notes-status.jsonl` |
| 16 | `review-result` | `v2:checks:d-review-findings` | `../mapeamento/{version}/checks/review-findings.json` |
| 17 | `acceptance-record` | `v2:owner-acceptance` | `../mapeamento/{version}/owner/acceptance.json` |

A mesma sequência numérica em campos independentes indica execução paralelizável. `library-mapper` pode ter um worker por biblioteca, mas nenhum worker escreve fora do par `library_id` resolvido pelo inventário. Dois artefatos com a mesma position key são tool failure antes de qualquer escrita.

## Montagem incremental por hashes

A política de hash é UTF-8, BOM removido e LF, idêntica à do validator. O manifest registra `artifact`, `path`, `position_key`, todos os inputs com sha256, output sha256 e `current`, `stale` ou `pending`.

```text
load artifact graph and validate that it is acyclic
resolve {version} from layout.version-label
for artifact in topological_order:
    inputs = every declared dependency plus schema and canon
    if any required input is missing:
        mark artifact pending and do not produce its dependents
        continue
    input_fingerprint = sha256(canonical JSON of sorted input paths and hashes)
    if output exists and previous fingerprint equals input_fingerprint:
        reuse output and mark current
    else:
        mark stale, invoke the artifact owner, validate output schema
        run every assigned gate and recompute output_sha256
    if artifact changes:
        mark every transitive dependent stale
write assembly-manifest only after all produced hashes are current
```

A engine nunca confia em mtime, confiança do modelo ou texto anterior para decidir `current`. Um owner não declarado, position key ambígua, hash divergente depois da escrita ou gate sem resultado impede `current`; a saída não é promovida silenciosamente.

## Notas e correções

Uma nota aponta ao artefato onde o defeito nasceu, não ao último artefato que a expôs:

| Defeito | Artifact de destino | Rebuild mínimo |
| --- | --- | --- |
| identidade ou exclusão inválida | `library-inventory` | inventário e todos os dependentes |
| path/linha/símbolo errado no mapa | `library-maps` | mapa, catálogo/estado, grafo, consolidado e evidências |
| aresta sem include/link/symbol | `dependency-graph` | grafo, diagramas, consolidado e evidências |
| diagrama com nó divergente | `architecture-diagrams` | diagramas, consolidado e evidências |
| checker ou leitura stale incorreta | `cell-engine` ou `instrument-validator` | instrumento e todos os resultados, com fixture reprodutora |
| finding de clareza ou acoplamento na prosa | `library-map-guides` ou `consolidated-map` | documento afetado e evidências/revisão |
| nota grave sem owner acceptance | `open-notes` e `owner-decisions` | estado da nota, `review-result` e aceite |

Notas não são dependências do grafo: evitam um ciclo produção → revisão → correção. Uma rodada de correção reexecuta a mesma ordem topológica, acrescenta estado aos ledgers e mantém o hash da rubrica inalterado.

## Diagramas reproduzíveis

Nós e arestas são ordenados por id antes de emitir Mermaid. `camadas.mmd` deriva das camadas e `dependencias.mmd` deriva das arestas dirigidas consumer → provider. Imagens `.svg` são produzidas pelo mesmo comando versionado e ficam stale quando a fonte muda. Markdown referencia arquivos; não incorpora uma segunda transcrição manual do grafo.

## Determinismo e versionamento

Ordem JSON, lista de IDs e links são estáveis independentemente de hash seed e locale. `--determinism` mede o validator duas vezes; a engine de produção deverá ter teste equivalente comparando o manifest e outputs bytes após duas montagens. Uma mudança de versão reutiliza somente artefatos cujos hashes, position keys e paths versionados ainda sejam válidos. Nesta fase só `v2` existe como rótulo de desenho; isso não declara que a saída `v2` foi produzida.
