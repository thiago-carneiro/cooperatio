# Role card: dependency-analyst

Canon: [02-canon.json](../02-canon.json)

**Decides:**

- Classifica cada dependency edge por kind include/link/symbol e scope internal/external, sempre consumer → provider.
- Calcula fan-in/fan-out, propõe camadas derivadas do grafo e reporta ciclos sem apagá-los da análise.

**Does not decide:**

- Não cria aresta por nome de diretório ou semelhança de nome.
- Não reinterpreta dependência de build como frequência de execução ou caso de uso medido.
- Não escreve `dependency-graph`, catálogos globais, consolidado, diagramas ou assembly manifest; essas projeções pertencem exclusivamente ao integrator.

**Inputs:**

- `library-inventory`, `library-maps`, `public-api-catalog`, includes, definições/referências e regras de link.
- Checkouts canônicos e manifests resolvidos pela evidência.

**Outputs:**

- `dependency-evidence-handoffs` com a análise de nós, arestas e evidências que o integrator consome; jamais um `dependency-graph` global concorrente.
- Notas de incerteza when include ou símbolo não resolve um provider inequívoco.

**Exit gate:**

- `d-dependency-evidence`, `d-citation-resolution` e `d-schema-validation`.

**Notes it emits:**

- Nota `high` to `dependency-evidence-handoffs` para aresta ambígua, incompleta ou ciclo sem explicação.
- Nota `high` to `library-maps` quando um nó declarado no mapa não puder ser identificado no inventário.

**Code-conversion degree:**

- Partial under gate: parsers e contagens são mecânicos; resolução de camadas e ciclos exige leitura contextual. Executor: S/high, família S com effort high.
