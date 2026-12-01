# Role card: library-mapper

Canon: [02-canon.json](../02-canon.json)

**Decides:**

- Descreve camadas, módulos internos, public APIs, ownership, state, invariantes e pontos de acoplamento de cada biblioteca atribuída.
- Separa declaração pública, implementação e interpretação; marca limites de cobertura em vez de completar lacunas por inferência.

**Does not decide:**

- Não altera o denominador do inventário nem aceita exclusões do owner.
- Não resolve divergências de dependência global, citações inválidas ou veredito independente.

**Inputs:**

- `library-inventory` e o checkout canônico de cada alvo.
- Headers, fontes, bindings, artefatos de build e documentação usada como índice, sempre reancorada em código.

**Outputs:**

- `library-maps` e `library-map-guides`, replicáveis por biblioteca sem compartilhar rascunho entre workers.
- `public-api-catalog` e `state-ownership-analysis`, com posição e evidências estruturadas.

**Exit gate:**

- `d-coverage`, `d-citation-resolution`, `d-schema-validation`, `p-terms`, `p-canon-link` e `p-form`.

**Notes it emits:**

- Nota `high` to `library-maps` quando um módulo ou superfície não puder ser coberto com evidência.
- Nota `high` to `public-api-catalog` ou to `state-ownership-analysis` quando exportação ou lifetime permanecer ambíguo.

**Code-conversion degree:**

- Contract and gate only: o mapa exige julgamento sustentado pelos contratos; extrações e contagens podem usar ferramentas mecânicas. Executor: S/high, família S com effort high; cópias independentes por biblioteca na produção.
