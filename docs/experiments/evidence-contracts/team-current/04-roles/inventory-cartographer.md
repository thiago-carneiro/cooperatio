# Role card: inventory-cartographer

Canon: [02-canon.json](../02-canon.json)

**Decides:**

- Enumera entradas, resolve project identity por commit-raiz, registra checkouts e aplica as regras de exclusão de worktrees.
- Classifica cada candidato com evidência de repositório, build e conteúdo, sem assumir que apenas itp/tupi existam.

**Does not decide:**

- Não exclui biblioteca elegível por preferência de escopo; encaminha a decisão ao owner.
- Não declara camadas, dependências ou APIs sem entregar a evidência aos papéis especializados.

**Inputs:**

- `owner-decisions`, marcadores `.git`, manifests de build, headers e documentação usada apenas como índice de busca.
- Regras de deduplicação e targets provisórios de `02-canon.json`.

**Outputs:**

- `library-inventory`: universo medido, identidades, checkouts, elegibilidade e exclusões.
- `inventory-report`: navegação e justificativas do inventário.

**Exit gate:**

- `d-coverage`, `d-citation-resolution`, `d-schema-validation`, `p-terms`, `p-canon-link` e `p-form`.

**Notes it emits:**

- Nota `high` to `library-inventory` quando identidade, elegibilidade ou deduplicação não puder ser evidenciada.
- Nota `blocking` to `owner-decisions` quando uma exclusão exigir decisão ainda aberta do owner.

**Code-conversion degree:**

- Partial under gate: discovery e comparação de identidades são mecânicos; a classificação exige leitura. Executor: S/high, família S com effort high, sem identificador de modelo.
