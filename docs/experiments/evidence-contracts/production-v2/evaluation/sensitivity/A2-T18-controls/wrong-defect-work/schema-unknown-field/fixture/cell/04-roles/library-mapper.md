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

- `library-maps`, `library-map-guides` e `mapper-evidence-catalogs`, replicáveis por biblioteca sem compartilhar rascunho entre workers.
- `mapper-completions`: somente `handoffs/<library_id>.completion.json`, emitido por `check_mapper.py` com os três outputs existentes, válidos e reconciliados localmente.
- O guia completo contém as nove seções do modelo e uma tabela de declarações com os mesmos ids, citações, símbolos, revisões/modos, hashes, escopo e consumers do catálogo local.
- Não escreve projeções globais: public APIs, state/ownership, dependências, consolidado e assembly manifest pertencem aos seus papéis proprietários.

**Exit gate:**

- `d-coverage`, `d-citation-resolution`, `d-schema-validation`, `p-terms`, `p-canon-link` e `p-form`.
- Done local exige `status="done"` no early handoff antes de dependency analysis ou integrator; mapa JSON isolado nunca é suficiente.

**Notes it emits:**

- Nota `high` to `library-maps` quando um módulo ou superfície não puder ser coberto com evidência.
- Nota `high` to `library-map-guides` ou to `mapper-evidence-catalogs` quando declaração, lifetime ou reconciliação permanecer ambígua.

**Code-conversion degree:**

- Contract and gate only: o mapa exige julgamento sustentado pelos contratos; extrações e contagens podem usar ferramentas mecânicas. Executor: S/high, família S com effort high; cópias independentes por biblioteca na produção.
