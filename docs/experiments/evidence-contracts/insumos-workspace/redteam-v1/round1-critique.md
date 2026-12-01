## Findings

### F01 — CRITICAL
1. **ID e severidade**: F01 — CRITICAL  
2. **Alegação atacada** — “`d-citation-resolution` passou com `100.00% of 2422 citations resolved`” e o dossiê sugere completude verificável do baseline.  
3. **Evidência exata no dossiê**  
   - `/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/baseline-v1/map/checks/citation-resolution.json:7-18` — inputs do checker apontam para artefatos fora do baseline.  
   - `/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/baseline-v1/map/checks/dependency-evidence.json:7-67` — idem, múltiplos inputs externos (`/up21/...`, `/home2/tmp/...`).  
   - `/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/baseline-v1/map/evidencias/README.md:5-6` — afirma que fontes HEAD foram lidas por `git show`.  
   - `/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/redteam-v1/round1-results-context.md:3-4` — o dossiê declara que foi montado sem reexecução.  
4. **Estado epistêmico** — **VERIFICADO NO MATERIAL**. Os próprios JSON de resultados mostram dependência de inputs externos ao snapshot, então o “pass” não é reproduzível nem auditável só com este baseline.  
5. **Por que conexão, citação resolvida, cobertura ou schema não captura o defeito** — schema só valida forma; coverage conta alvos; citation-resolution apenas registra um resultado já emitido. Nenhum desses gates prova que o snapshot contém os insumos necessários para reauditar a resolução.  
6. **Cenário concreto de erro** — um mantenedor usa o baseline como base de decisão para remover uma API ou aceitar uma dependência porque “todas as citações foram resolvidas”, mas a resolução real dependia de arquivos externos não congelados no pacote; uma citação pode ter sido validada contra conteúdo que não está mais acessível ou não corresponde ao snapshot.  
7. **Correção necessária** — congelar dentro do baseline todas as fontes externas usadas pelos checkers, ou reemitir os resultados com inputs restritos ao snapshot e registrar isso explicitamente; alternativamente, rebaixar o status desses resultados para “não auditáveis a partir deste pacote”.

---

### F02 — CRITICAL
1. **ID e severidade**: F02 — CRITICAL  
2. **Alegação atacada** — O consolidado trata o grafo de dependências como medido e utilizável, embora o próprio material admita ausência material para `pyitp`.  
3. **Evidência exata no dossiê**  
   - `/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/baseline-v1/map/consolidado/index.md:70-72` — “`pyitp` tem zero arestas no grafo, apesar de seu guia documentar o provider nanobind externo: essa ausência não é complementada por inferência”.  
   - `/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/baseline-v1/map/bibliotecas/pyitp.md:34-37` — o guia afirma dependências concretas de `pyitp → itp-bindings / itp`, NumPy e stdlib.  
   - `/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/baseline-v1/map/dependencias/dependency-graph.json:105-114` — nó `pyitp` com `fan_out: 0`.  
   - `/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/baseline-v1/map/checks/dependency-evidence.json:4-6` — gate passa com “0 unsupported edges”.  
4. **Estado epistêmico** — **VERIFICADO NO MATERIAL**. Há contradição explícita entre guia e grafo para um projeto inteiro.  
5. **Por que conexão, citação resolvida, cobertura ou schema não captura o defeito** — o grafo pode ser schema-válido e consistente internamente mesmo omitindo uma biblioteca; coverage só mede presença de mapa; citation-resolution valida citações do texto, não completude do grafo global.  
6. **Cenário concreto de erro** — alguém usa o grafo para decidir ordem de build, isolamento de mudanças ou blast radius e conclui que `pyitp` é folha sem dependências, quando na prática depende de provider nativo externo e NumPy.  
7. **Correção necessária** — ou incluir `pyitp` no grafo com arestas tipadas e justificadas, ou marcar o grafo consolidado como incompleto para essa biblioteca e impedir leitura de fan-in/fan-out como panorama global fechado.

---

### F03 — CRITICAL
1. **ID e severidade**: F03 — CRITICAL  
2. **Alegação atacada** — O material apresenta `pyitp` como parte do panorama arquitetural, mas o próprio grafo consolidado exclui justamente as dependências que tornam `pyitp` arquiteturalmente relevante.  
3. **Evidência exata no dossiê**  
   - `/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/baseline-v1/map/bibliotecas/pyitp.md:15-17` — a camada nativa externa realiza operações ITP por nanobind.  
   - `/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/baseline-v1/map/bibliotecas/pyitp.md:34-37` — dependências concretas para provider externo, NumPy e stdlib.  
   - `/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/baseline-v1/map/consolidado/index.md:21` — `pyitp` é listado na navegação por biblioteca como parte do consolidado.  
   - `/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/baseline-v1/map/consolidado/index.md:70-72` — zero arestas no grafo.  
4. **Estado epistêmico** — **VERIFICADO NO MATERIAL**.  
5. **Por que conexão, citação resolvida, cobertura ou schema não captura o defeito** — o defeito é de utilidade substantiva: o consolidado inclui a biblioteca mas elimina suas relações estruturais mais importantes.  
6. **Cenário concreto de erro** — um arquiteto avalia se `pyitp` pode ser distribuído de forma independente do provider nativo usando apenas o consolidado e decide empacotar/implantar sem o wheel nativo ou sem compatibilizar a ABI.  
7. **Correção necessária** — representar explicitamente dependências externas não pertencentes ao tree como nós/arestas do grafo ou separar `pyitp` do consolidado global até que sua fronteira externa seja modelada.

---

### F04 — IMPORTANT
1. **ID e severidade**: F04 — IMPORTANT  
2. **Alegação atacada** — “Os 10 alvos elegíveis possuem mapa e guia reais” e a cobertura estrutural local “atinge os 10 alvos elegíveis”.  
3. **Evidência exata no dossiê**  
   - `/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/baseline-v1/map/inventario/README.md:13-15` — cobertura estrutural e mapas/guias para 10 alvos.  
   - `/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/baseline-v1/map/assembly-manifest.json` (resserializado no dossiê), entradas `library-maps` e `library-map-guides` com `"status":"stale"` para todos os mapas/guias.  
   - `/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/baseline-v1/map/checks/coverage.json:4-6` — gate passa mesmo com esse estado.  
4. **Estado epistêmico** — **VERIFICADO NO MATERIAL**. A cobertura afirma presença, mas o manifest declara desatualização maciça.  
5. **Por que conexão, citação resolvida, cobertura ou schema não captura o defeito** — coverage mede accounting do denominador, não freshness nem consistência de integração.  
6. **Cenário concreto de erro** — o owner interpreta “100% accounted” como material pronto para revisão arquitetural final, embora os artefatos centrais estejam stale em relação aos próprios inputs registrados.  
7. **Correção necessária** — separar explicitamente “cobertura de denominação” de “cobertura válida/fresca”; coverage não deve ser usado como sinal de suficiência quando mapas/guias estão stale no manifest.

---

### F05 — IMPORTANT
1. **ID e severidade**: F05 — IMPORTANT  
2. **Alegação atacada** — O inventário classifica `templates` como elegível/incluída, mas a justificativa no inventário é fraca para a decisão arquitetural mais importante: biblioteca de consumo reutilizável versus scaffold/harness de exemplos.  
3. **Evidência exata no dossiê**  
   - `/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/baseline-v1/map/inventario/README.md:27` — justificativa é basicamente `project.type = "lib"` e `-ltemplates`.  
   - `/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/baseline-v1/map/bibliotecas/templates.md:15-17` — o guia faz a afirmação mais forte de que implementa extension contracts reais, não apenas templates textuais.  
   - `/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/baseline-v1/map/bibliotecas/templates.md:17-18` — exemplos/newproj são camada de consumo/scaffolding.  
4. **Estado epistêmico** — **VERIFICADO NO MATERIAL**. Há salto entre a justificativa fraca do inventário e a tese arquitetural forte do guia.  
5. **Por que conexão, citação resolvida, cobertura ou schema não captura o defeito** — schema não exige robustez da classificação; coverage só precisa que o item esteja contado.  
6. **Cenário concreto de erro** — alguém usa apenas o inventário para priorizar revisão e conclui que `templates` é certamente uma biblioteca substantiva porque “project.type=lib”, sem perceber que a distinção entre engine reutilizável e scaffold depende de evidência funcional bem mais forte.  
7. **Correção necessária** — fortalecer no inventário a evidência da elegibilidade de `templates` com símbolos/classes/contratos consumíveis, não só metadados de build e pkg-config.

---

### F06 — IMPORTANT
1. **ID e severidade**: F06 — IMPORTANT  
2. **Alegação atacada** — O inventário exclui `itp-cli-tools` como `not-library`, mas o critério exposto é insuficiente para a possibilidade de bibliotecas internas reutilizáveis relevantes à arquitetura.  
3. **Evidência exata no dossiê**  
   - `/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/baseline-v1/map/inventario/README.md:37` — exclusão baseada em executáveis e “conjunto de ferramentas”.  
   - `/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/baseline-v1/map/inventario/bibliotecas.json:146-158` — evidências do item são só `Makefile:1` e `itpdiff/src/CMakeLists.txt:7`.  
4. **Estado epistêmico** — **VERIFICADO NO MATERIAL**. A exclusão existe; a base apresentada é só de targets executáveis.  
5. **Por que conexão, citação resolvida, cobertura ou schema não captura o defeito** — o gate de coverage aceita exclusões automáticas `not-library`; ele não testa se a política de exclusão foi substancialmente demonstrada.  
6. **Cenário concreto de erro** — uma equipe procura lógica compartilhada de diff/conversão/indexação e a ignora porque o inventário já “provou” que o repositório é só CLI, quando pode haver módulos reutilizáveis não examinados.  
7. **Correção necessária** — delimitar a exclusão como “não mapeado como library target de topo” ou provar que não há superfície/artefato reutilizável relevante além dos executáveis.

---

### F07 — IMPORTANT
1. **ID e severidade**: F07 — IMPORTANT  
2. **Alegação atacada** — O material usa fan-in/fan-out como panorama consolidado, mas admite explicitamente que isso não mede criticidade e ainda convive com omissões materiais no grafo.  
3. **Evidência exata no dossiê**  
   - `/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/baseline-v1/map/consolidado/index.md:40-72` — tabela de fan-in/fan-out e leitura de acoplamento.  
   - `/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/baseline-v1/map/consolidado/index.md:72` — admite ausência de `pyitp`.  
   - `/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/baseline-v1/map/consolidado/acoplamento.md:293-295` — “Fan-in/fan-out não mede criticidade…”.  
4. **Estado epistêmico** — **VERIFICADO NO MATERIAL**.  
5. **Por que conexão, citação resolvida, cobertura ou schema não captura o defeito** — o problema não é sintático; é de risco de interpretação do consolidado.  
6. **Cenário concreto de erro** — priorização de refactor por “maior fan-in” ou “folhas sem dependência” baseada numa métrica que o próprio pacote sabe ser incompleta/insuficiente.  
7. **Correção necessária** — rebaixar a centralidade dessas tabelas no consolidado ou rotular de forma ostensiva que são métricas estruturais parciais, não base decisória autônoma.

---

### F08 — IMPORTANT
1. **ID e severidade**: F08 — IMPORTANT  
2. **Alegação atacada** — O guia de `tupi` introduz duas APIs Python “working-tree-only” dentro da contagem total de public API do projeto.  
3. **Evidência exata no dossiê**  
   - `/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/baseline-v1/map/bibliotecas/tupi.md:11-13` — working-tree-only e contagem total de 260 APIs.  
   - `/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/baseline-v1/map/bibliotecas/tupi.md:33-39` — a superfície Python total inclui 27 bindings, “incluindo os dois locais `python-working*`”.  
4. **Estado epistêmico** — **VERIFICADO NO MATERIAL**.  
5. **Por que conexão, citação resolvida, cobertura ou schema não captura o defeito** — o mapa pode ser internamente consistente, mas mistura baseline HEAD com working-tree state na headline de API total.  
6. **Cenário concreto de erro** — um consumidor entende que `tupi` já oferece `header_minmax` no baseline congelado, quando essa superfície depende de working tree dirty e não do HEAD arquitetural base.  
7. **Correção necessária** — separar formalmente a contagem baseline da contagem working-tree delta; não somar APIs locais à headline principal do projeto.

---

### F09 — IMPORTANT
1. **ID e severidade**: F09 — IMPORTANT  
2. **Alegação atacada** — O material trata `itp-external` como uma única project identity elegível e ao mesmo tempo como distribuição de quatro bibliotecas distintas, o que confunde unidade de cobertura com unidade arquitetural.  
3. **Evidência exata no dossiê**  
   - `/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/baseline-v1/map/inventario/README.md:24` — “distribuição snapshot de quatro bibliotecas; incluída como uma project identity própria”.  
   - `/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/baseline-v1/map/bibliotecas/itp-external.md:15-18` — uma identity contém quatro snapshots independentes.  
   - `/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/baseline-v1/map/consolidado/index.md:11` — o consolidado reforça a separação de namespace interno/externo.  
4. **Estado epistêmico** — **INFERÊNCIA**. O material é claro sobre a escolha, mas a consequência é confusa para decisões por biblioteca.  
5. **Por que conexão, citação resolvida, cobertura ou schema não captura o defeito** — coverage e inventory contam identities, não avaliam se a granularidade de identity atende a decisões arquiteturais.  
6. **Cenário concreto de erro** — um owner decide “manter cobertura de 10/10 bibliotecas” e acredita que `itp-external` é um alvo comparável a `itp` ou `tupi`, quando na prática concentra quatro superfícies e quatro riscos de colisão.  
7. **Correção necessária** — manter a identity deduplicada, mas acrescentar no inventário um nível explícito de sub-bibliotecas arquiteturais para decisões e métricas comparáveis.

---

### F10 — IMPORTANT
1. **ID e severidade**: F10 — IMPORTANT  
2. **Alegação atacada** — O último validator exibe 0 notes blocking/high/medium/low, o que pode ser lido como saúde geral, embora haja sete pendências materiais e 31 artefatos stale no manifest.  
3. **Evidência exata no dossiê**  
   - `/tgdesenv/src/proj0/u4w7/home2/tmp/mapeamento-arquitetural/validator-round3-final.md:115-116` — pendings não aceitos.  
   - `/tgdesenv/src/proj0/u4w7/home2/tmp/mapeamento-arquitetural/validator-round3-final.md:133-135` — zero notes.  
   - `/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/redteam-v1/round1-results-context.md:16-17` — manifest `current / stale / pending = 7 / 31 / 2`.  
4. **Estado epistêmico** — **VERIFICADO NO MATERIAL**.  
5. **Por que conexão, citação resolvida, cobertura ou schema não captura o defeito** — o validator separa “notes” de “pending/stale”; isso deixa um falso conforto se o leitor olhar só severidades.  
6. **Cenário concreto de erro** — um decisor usa apenas a linha “0 blocking/high” para considerar a rodada encerrada, ignorando que a execução ainda sai 4 e a maior parte da montagem está stale.  
7. **Correção necessária** — explicitar no consolidado/summary que ausência de notes não equivale a material pronto; destacar pendings/staleness com a mesma visibilidade das severidades.

---

### F11 — SUGGESTION
1. **ID e severidade**: F11 — SUGGESTION  
2. **Alegação atacada** — O consolidado diz que “este índice liga os artefatos medidos; não substitui as evidências dos mapas”, mas ainda embute prosa longa por biblioteca que parece síntese decisória final.  
3. **Evidência exata no dossiê**  
   - `/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/baseline-v1/map/consolidado/index.md:5`  
   - `/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/baseline-v1/map/consolidado/index.md:15-26`  
4. **Estado epistêmico** — **INFERÊNCIA**. Não é contradição formal, mas há risco de uso indevido.  
5. **Por que conexão, citação resolvida, cobertura ou schema não captura o defeito** — é problema de legibilidade e governança de leitura, não de citação.  
6. **Cenário concreto de erro** — um leitor consulta só o consolidado para decidir integração entre `templates`, `tupi` e `uitp_indexer` sem perceber nuances e questões abertas dos guias individuais.  
7. **Correção necessária** — tornar cada linha do consolidado mais explicitamente provisória/resumo e destacar campos “questões abertas principais” por biblioteca.

---

### F12 — SUGGESTION
1. **ID e severidade**: F12 — SUGGESTION  
2. **Alegação atacada** — O inventário usa “elegível” para projetos como `ent_itp`, `sai_itp` e `ent_geovation_sai_geovation` mesmo quando o próprio inventário admite que a elegibilidade “não declara exportação”.  
3. **Evidência exata no dossiê**  
   - `/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/baseline-v1/map/inventario/README.md:22,26,45`  
3. **Estado epistêmico** — **VERIFICADO NO MATERIAL**.  
5. **Por que conexão, citação resolvida, cobertura ou schema não captura o defeito** — a taxonomia do inventário não é testada pelos gates além de contagem/cobertura.  
6. **Cenário concreto de erro** — o termo “elegível” é lido como “biblioteca exportada/reutilizável”, quando em alguns casos significa mais “projeto com funções reutilizáveis ou componente de integração”.  
7. **Correção necessária** — separar “elegível para mapeamento” de “surface library exportada” no vocabulário do inventário.

---

## Não decidível com este dossiê

- Se as contagens totais de `public-apis.json` e `state-ownership.json` escondem classificações erradas em registros não amostrados; o dossiê só traz sumários derivados e amostras, não os catálogos integrais.
- Se as arestas `evidence:dependency:*` do grafo realmente apontam para definições corretas em todos os casos; o JSON mostra os refs, mas nem todas as fontes integrais dessas evidências externas estão reproduzidas no dossiê.
- Se os 10 `*.map.json` contêm inconsistências estruturais finas não refletidas nos guias; os JSON integrais não foram incluídos.
- Se os SVG/Mermaid omitem semanticamente algo importante além do que o checker `diagram-consistency` mede; os arquivos não foram reproduzidos integralmente no dossiê.