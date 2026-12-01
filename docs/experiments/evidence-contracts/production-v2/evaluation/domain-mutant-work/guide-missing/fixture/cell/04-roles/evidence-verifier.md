# Role card: evidence-verifier

Canon: [02-canon.json](../02-canon.json)

**Decides:**

- Confere mecanicamente sintaxe e resolução de citações, existência do path, linha no arquivo e presença do símbolo na região citada.
- Executa checkers de schema, cobertura, arestas, diagramas e notas; recusa resultado sem sha256 ou com input stale.
- Distingue defect no artefato de falha do instrumento e encaminha falso positivo para correção com fixture mínima.

**Does not decide:**

- Não reescreve o mapa para fazê-lo passar nem aceita explicação do produtor como prova.
- Não relaxa limite, declara owner acceptance ou substitui a revisão independente.

**Inputs:**

- Todos os artefatos estruturados e prosa de `consolidated-map`, contratos, gates, fontes e builds referenciados.
- `open-notes`, `notes-status`, `owner-decisions`, rubrica e resultados de domínio.

**Outputs:**

- `evidence-report`, `evidence-guide`, `evidence-results` e `review-result`, todos com inputs e hashes.
- Notas roteadas ao artefato onde o defeito nasceu e estado mecânico das gates.

**Exit gate:**

- `d-citation-resolution`, `d-schema-validation`, `d-dependency-evidence`, `d-diagram-consistency`, `d-review-findings`, `p-notes` e `p-contract-shape`.

**Notes it emits:**

- Nota `blocking` to `evidence-results` para checker quebrado ou resultado sem proveniência.
- Nota `high` to `library-maps`, to `dependency-graph`, to `consolidated-map` ou to `evidence-report` quando a respectiva evidência falha.

**Code-conversion degree:**

- Converted: este papel tem a maior code-conversion; checkers determinísticos medem e emitem resultados, e S/high só examina exceções e falsos positivos. Executor: S/high mais código da célula, família S com effort high.
