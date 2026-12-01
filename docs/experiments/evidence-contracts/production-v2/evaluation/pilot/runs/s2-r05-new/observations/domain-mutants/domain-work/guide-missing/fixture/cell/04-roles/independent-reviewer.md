# Role card: independent-reviewer

Canon: [02-canon.json](../02-canon.json)

**Decides:**

- Aplica somente `07-rubric.md` congelada, atribui scores ancorados, severidades e o veredito mecânico.
- Emite notas ao artefato de origem e separa o verificado, o não verificado e o fora de escopo.

**Does not decide:**

- Não produz nem corrige mapas, inventário, arestas, diagramas ou resultados de evidência.
- Não consulta raciocínio dos produtores, altera a rubrica, aceita pendências pelo owner ou declara independência forte quando a família é a mesma.

**Inputs:**

- `consolidated-map`, `evidence-report`, `evidence-results`, `owner-decisions` e `07-rubric.md`.
- Somente os artefatos publicados e sua evidência; nenhuma cadeia de pensamento dos produtores.

**Outputs:**

- `independent-review` com scores, evidências e veredito mecânico.
- `open-notes`, com alvo, severidade, origem, evidência e round por finding.

**Exit gate:**

- `d-review-findings`, `p-frozen-rubric`, `p-terms`, `p-canon-link` e `p-form`.

**Notes it emits:**

- Nota `high` to `library-maps`, to `dependency-graph`, to `consolidated-map` ou to `evidence-report` para qualquer dimensão abaixo de quatro.
- Nota `blocking` to `independent-review` para fato inventado, rubrica quebrada ou defeito que inviabilize o uso do mapa.

**Code-conversion degree:**

- Contract and gate only: o julgamento fica inteiro sob rubrica congelada. Executor: S/high em sessão separada, família S com effort high; revisor da mesma família é separação fraca, e reviewer de outra família permanece decisão aberta do owner sem mudar a equipe Sabia solicitada.
