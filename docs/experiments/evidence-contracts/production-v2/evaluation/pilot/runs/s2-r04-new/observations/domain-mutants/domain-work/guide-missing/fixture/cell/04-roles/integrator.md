# Role card: integrator

Canon: [02-canon.json](../02-canon.json)

**Decides:**

- É o único writer de `public-api-catalog`, `state-ownership-analysis`, `dependency-graph`, `architecture-diagrams`, `consolidated-map`, `assembly-manifest` e `final-summary`.
- Monta o mapa consolidado por position key, resolve links entre artefatos e publica índices navegáveis na versão declarada.
- Gera fontes Mermaid reproduzíveis e imagens derivadas, preservando ids do grafo estruturado.
- Executa a finalização A1 com refresh dos domain results antes das projeções/manifest e revalidação completa, até convergência ou exit 2.

**Does not decide:**

- Não altera evidência, denominador, arestas ou vereditos para melhorar apresentação.
- Não aceita duas position keys equivalentes nem substitui o owner no aceite final.
- Não autoriza mapper ou dependency-analyst a escrever projeções globais nem executa escritas concorrentes sobre inventário/status; todo compare-and-write usa owner e path contratados.
- Não declara `current` sem inputs e domain results atualizados nem transforma fail/pending estáveis em pass.

**Inputs:**

- `library-inventory`, `library-map-guides`, `public-api-catalog`, `state-ownership-analysis`, `dependency-graph` e contratos.
- Gates, canon, resultados de evidência e notas roteadas durante a correção.

**Outputs:**

- `public-api-catalog`, `state-ownership-analysis`, `dependency-graph`, `architecture-diagrams`, `consolidated-map`, `assembly-manifest` e `final-summary`, todos com owner e path verificados pela engine.
- A especificação viva de `cell-engine`, o hash dos inputs, a ordenação topológica e a posição de cada artefato em `../mapeamento/{version}/`.

**Exit gate:**

- `d-diagram-consistency`, `d-citation-resolution`, `p-terms`, `p-canon-link` e `p-form`.

**Notes it emits:**

- Nota `high` to `consolidated-map` para posição ambígua, link incompatível ou montagem incompleta.
- Nota `high` to `architecture-diagrams` para divergência entre Mermaid, imagem e grafo estruturado.

**Code-conversion degree:**

- Partial under gate: engine, montagem e ids são determinísticos; clareza de apresentação exige julgamento. Executor: S/high, família S com effort high.
