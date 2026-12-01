# Role card: integrator

Canon: [02-canon.json](../02-canon.json)

**Decides:**

- Monta o mapa consolidado por position key, resolve links entre artefatos e publica índices navegáveis na versão declarada.
- Gera fontes Mermaid reproduzíveis e imagens derivadas, preservando ids do grafo estruturado.
- Define a execução incremental por hashes e reconstrói somente artefatos stale.

**Does not decide:**

- Não altera evidência, denominador, arestas ou vereditos para melhorar apresentação.
- Não aceita duas position keys equivalentes nem substitui o owner no aceite final.

**Inputs:**

- `library-inventory`, `library-map-guides`, `public-api-catalog`, `state-ownership-analysis`, `dependency-graph` e contratos.
- Gates, canon, resultados de evidência e notas roteadas durante a correção.

**Outputs:**

- `architecture-diagrams`, `consolidated-map` e a especificação viva de `cell-engine`.
- Manifest hash dos inputs, ordenação topológica e posição de cada artefato em `../mapeamento/{version}/`.

**Exit gate:**

- `d-diagram-consistency`, `d-citation-resolution`, `p-terms`, `p-canon-link` e `p-form`.

**Notes it emits:**

- Nota `high` to `consolidated-map` para posição ambígua, link incompatível ou montagem incompleta.
- Nota `high` to `architecture-diagrams` para divergência entre Mermaid, imagem e grafo estruturado.

**Code-conversion degree:**

- Partial under gate: engine, montagem e ids são determinísticos; clareza de apresentação exige julgamento. Executor: S/high, família S com effort high.
