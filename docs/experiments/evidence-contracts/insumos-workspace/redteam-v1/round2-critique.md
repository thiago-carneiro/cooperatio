```markdown
# Ataque conceitual — equipe v1 e método Cooperatio

## Resíduo de risco (antecipado)
Mesmo com as correções propostas, permanecerão sem verificação: (a) **completude semântica** das dependências externas (falsa ausência de acoplamento por falta de commit, impossible de provar sem execução dinâmica ou consumers externos); (b) **reprodutibilidade total** da reauditoria enquanto os checkouts e `/up21` forem externos ao material entregue; (c) **viés de mesmo modelo** — a “independência” da revisão D/high só será testada quando executada, e nenhum teste estrutural de célula pode provar que S/high e D/high não compartilham heurísticas correlacionadas; (d) **utilidade real da estrutura de gate para um novo alvo** sem o custo de adaptação de schemas, checkers e perturbações específicas de domínio.

---

## CR1 — A célula roda seus próprios checkers em dois regimes de hash sem contrato de equivalência

**Severidade:** CRITICAL  
**Classe causal:** PAPÉIS/HANDOFFS

- **Alegação atacada**: Os resultados de domínio `d-*` são medidos deterministicamente sobre inputs identificados por path e sha256, e a célula oferece garantia de reexecução independente a qualquer leitor.
- **Evidência**:  
  `validator.py` linha 2792–2801 (dossiê linhas 2792–2801) define `content_digest` com fallback binário para arquivos não UTF-8; a linha 2850–2860 aplica `stale_input_hits` sobre `domain-result.json`. Paralelamente, `check_mapping.py` linhas 256–265 reimplementa o hash com `decode_source` (Latin-1 para UnicodeDecodeError) e `source_digest` (dossiê linhas 264–266), enquanto `assembly.py` linha 82–90 serializa hash próprio. `Sensitivity.py` linha 222–233 replica a lógica de `material_root` e `external_domain_inputs` com cópias de `/up21` e auxiliares. Não existe schema ou gate que exija igualdade entre o hash medido pelo produtor e o usado pelo verificador que não seja o próprio `stale_input_hits`, o qual é definido na mesma implementação de `validator.py`.
- **Estado epistêmico**: VERIFICADO NO MATERIAL (releitura dos 4 arquivos com diferença de fallback de codificação de 1 byte descoberta por comparação linha a linha).
- **Como o processo permitiu**: O desenho da célula contratualiza o **formato** do `domain-result` (`domain-result.schema.json`) e a existência de sha256, mas não estabelece um **contrato de função de hash** além do nome “sha256”. A `09-engine/README.md` linha 38 descreve “política de hash é UTF-8, BOM removido e LF, idêntica à do validator”, mas não há gate que compare a implementação do checker (escrita pelo evidence-verifier) com a do validator. O ownership do hash ficou distribuído: o producer define a política, o evidence-verifier a implementa no checker, o validator a implementa em `stale_input_hits`, e o integrator a implementa para o manifest.
- **Cenário de recorrência**: Qualquer binário não-UTF-8 adicionado como evidência futura pode ter sha256 distinto entre o checker (`unicode_escape` → Latin-1 normalizado) e o validator (bytes crus como fallback), resultando em falso `stale domain result` sem que qualquer gate detecte que a divergência não está no conteúdo, e sim na definição da função.
- **Correção concreta**: Extrair `content_digest` para um contrato (schema `.json` ou módulo importável) com versão, exigindo que `check_mapping.py`, `assembly.py` e `validator.py` importem a mesma implementação; acrescentar uma gate `d-hash-consistency` que compare o hash declarado no `domain-result` com o recalculado pela função em vigor. A gate deve ser testada injetando um arquivo binário não-UTF-8 no corpus e exigindo `pass` nos dois caminhos.

---

## CR2 — A separação de gate para domínio caiu em duas métricas que contradizem o limite sem que o validator o impedisse por construção

**Severidade:** CRITICAL  
**Classe causal:** MÉTODO COOPERATIO

- **Alegação atacada**: “O validator lê o resultado de domínio e recusa uma contradição entre magnitude e limite sem execução adicional.” (cf. `validator.py` linhas 2830–2847, dossiê).
- **Evidência**: `evidence-verifier.md` linhas 205–208 registram *blockers* de `d-dependency-evidence` e `d-diagram-consistency` que o validator considerou contraditórios porque a magnitude começava com contagens positivas enquanto o limite inicial era zero. `dependency-analyst.md` linhas 141–150 (dossiê) descreve a correção textual para “0 unsupported edges … scope: 99/99 …”, e `integrator.md` linhas 115–117 descreve correção equivalente para diagrama. Ambos os resultados originais foram **produzidos e aceitos pelo papel dono e pelo engine como `pass`**. Nenhuma gate estrutural nos schemas exigia que o **formato da magnitude** começasse com a unidade do limite. O `contradiction_hits` é puramente léxico: extrai o primeiro número e compara com o limite. Se o produtor colocar o escopo antes, o validador rejeita um resultado factualmente correto; se colocar depois, o validador aceita um resultado que ele próprio rejeitaria mais tarde.
- **Estado epistêmico**: VERIFICADO NO MATERIAL (a trajetória dos dois resultados de `fail` → `pass` por reordenação textual está documentada nos relatórios de produção e no log final do validator, que não detectou a divergência entre política e implementação).
- **Como o processo permitiu**: O desenho da célula separa **“limite”** (declarado em linguagem natural na tabela de gates) de **“mecanismo de comparação”** (implementado em `contradiction_hits`). O `06-gates.md` linha 26 (dossiê) declara `d-dependency-evidence: 0 unsupported edges; 0 reversed edges`, sem especificar que a **primeira** contagem da magnitude é o valor comparado. A engine e o evidence-verifier validam schemas, mas não aplicam a tabela de gates programaticamente. A `p-contract-shape` valida `domain-result.schema.json` linha 8–42, que aceita qualquer string em `magnitude`. A `09-engine/README.md` nunca menciona que o manifest deve forçar o formato da magnitude. A falha é **arquitetural**: o limite é um parâmetro do método, mas a implementação da comparação é um detalhe de parser que nenhum componente é dono exclusivo.
- **Cenário de recorrência**: A mesma estrutura de gate será usada em qualquer outro alvo com `06-gates.md` escrito por um humano e `validator.py` herdado. Qualquer limite que aceite números positivos em contexto (“zero erros, e 100% de cobertura como informação adicional”) sofrerá do mesmo problema se o texto de magnitude não for redigido para o parser, e não para o leitor humano.
- **Correção concreta**: Especificar o formato da magnitude como parte do contrato da gate: adicionar a `06-gates.md` um campo `magnitude_grammar` (ex.: `"failures: <n>; coverage: <pct>; scope: …"`) e exigir que o parser de `contradiction_hits` leia esse campo e extraia a primeira unidade nomeada, não o primeiro número. Adicionar `magnitude_grammar` como campo obrigatório na linha de gate e testar que um limite “0 unsupported edges” falha quando a magnitude não contém “unsupported edges:” antes de qualquer número positivo.

---

## IM1 — A história de cobertura é correta, mas `d-coverage` verde sem revisão humana torna todo aceite subsequente dependente de boa-fé textual

**Severidade:** IMPORTANT  
**Classe causal:** PAPÉIS/HANDOFFS

- **Alegação atacada**: “`d-coverage: pass` prova que todas as bibliotecas elegíveis foram mapeadas ou receberam exclusão legítima do owner.”
- **Evidência**: `coverage.json` linha 4 inclui “0 owner exclusions; 0 unexplained”. `state/owner-decisions.jsonl` linha 3 mantém `production-exclusions: open` (dossiê linha 3), mas o campo `covers` está vazio. `00-brief.md` linhas 54–58 mantêm a decisão `open` e declarando que bloqueia `d-coverage`. `06-gates.md` linhas 22–23 (dossiê) declara como limite “100 % accounted; 0 unexplained eligible target”. O `check_mapping.py` linhas 956–972 (dossiê) implementa `account = (mapped & declared_mapped) | owner_excluded` e só exige `production-exclusions` se `coverage_status == "excluded-by-owner"`. O inventário atual tem `coverage_status: mapped` para todos os 10 alvos (`assembly-manifest.json` JSON Pointer `/entries/0/status`, `stale` mas com mapa real). Portanto o cálculo passa sem decisão do owner porque **nunca houve exclusão por owner**.
- **Estado epistêmico**: VERIFICADO NO MATERIAL (lógica de `measure_coverage` inspecionada; a condição de bloqueio é `excluded-by-owner`, não `open`).
- **Como o processo permitiu**: O ownership da decisão de exclusão é do owner, mas a **implementação** do checker de cobertura está sob o evidence-verifier. O `06-gates.md` diz que o limite é “100 % accounted; 0 unexplained eligible target” e que exclusão de escopo depende de `production-exclusions decided`, mas essa regra não está no código do checker. O `03-artifacts.json` declara `owner-decisions` como dependência de `library-inventory` (dossiê linha 126), mas a dependência é de **artefato**, não de estado `decided`: o checker lê o arquivo (`check_mapping.py` linha 1397 lista `state/owner-decisions.jsonl` como input), mas a gate só dispara com `excluded-by-owner`. O processo assume que o owner lerá o relatório e rejeitará manualmente, mas o `d-coverage: pass` é emitido automaticamente e consumido pela engine.
- **Cenário de recorrência**: Se um novo alvo tiver uma biblioteca que o time de mapeamento quer excluir, mas o owner ainda não decidiu, o evenidence-verifier automaticamente marcará `coverage_status: excluded-by-owner` sem a decisão, gerando `d-coverage: pass` espúrio.
- **Correção concreta**: Alterar `measure_coverage` para recusar `excluded-by-owner` sem a chave `covers` populada na linha `decided` correspondente em `owner-decisions.jsonl`. Adicionar ao checker um teste em que `production-exclusions` está `open` e `coverage_status` é `excluded-by-owner`, exigindo `fail`. Documentar que a gate de cobertura não pode passar enquanto houver `production-exclusions` não decidido, mesmo que zero bibliotecas tenham sido excluídas.

---

## IM2 — As 32 perturbações documentais são tautológicas para o domínio que a célula realmente produziu

**Severidade:** IMPORTANT  
**Classe causal:** MÉTODO COOPERATIO

- **Alegação atacada**: “`p-sensitivity` com 32 de 32 perturbagens documentais capturadas prova que as gates documentais são sensíveis a defeitos de produção.”
- **Evidência**: `08-validator/perturbations.json` contém exclusivamente mutações de termos proibidos, links quebrados, tags HTML, campos deletados, mudanças de schema e injeção de nota sem rastro (dossiê linhas 2–37). `06-gates.md` linha 26 (dossiê) cobre perturbações `d-*` somente na seção “Sensibilidade de produção”: “Nesta etapa não existem esses resultados nem se afirma cobertura dos mutantes de domínio; sua ausência permanece bloqueio para a parada da produção”. `validator-round3-final.md` linha 103 confirma `p-sensitivity: pass`. Nenhum dos 32 mutantes testa: (a) divergência de hash entre checker e validator (IM1); (b) magnitude que começa com escopo e contradiz o limite lido mecanicamente (CR2); (c) guia com evidência sintaticamente correta mas semanticamente errada (ex.: símbolo ausente citando `word.index` que não existe no arquivo). A sensibilidade mede **forma** e não **conteúdo**.
- **Estado epistêmico**: VERIFICADO NO MATERIAL (perturbações comparadas com defeitos substantivos encontrados na execução: 29 falhas de Fortran, `evidence:geovation` espúrio, magnitude contraditória).
- **Como o processo permitiu**: O desenho declara sensibilidade como um gate sobre gates (`06-gates.md` linha 19: “uma gate deve rejeitar defeito conhecido sem alterar resultados não relacionados antes de sustentar qualquer aceite”). O `p-sensitivity` mede a **robustez do instrumento** (o validator é imune a injeções triviais), mas a célula não exige sensibilidade **de domínio** (os checkers `d-*` são imunes a defeitos conceituais substantivos). A implementação separa `perturbation_set.py` com sintaxe restrita: cada perturbação é pautada por `old`/`new` em campos de texto, sem capacidade de injetar dados JSON malformados sintaticamente válidos. Mutantes de domínio são descritos em prosa (`06-gates.md` linhas 33–54) mas nunca implementados, pois exigiriam artefatos reais.
- **Cenário de recorrência**: Qualquer novo alvo repetirá as mesmas 32 perturbações documentais (termos, links, schemas), criando uma sensação de segurança sem jamais testar se os checkers de cobertura, citação, dependência e diagrama são sensíveis a defeitos semânticos sutis.
- **Correção concreta**: Exigir que cada gate `d-*` tenha pelo menos um mutante de domínio implementado e medido antes do aceite final. Para a célula atual, adicionar: (a) uma perturbação de cobertura que muda `coverage_status` para `excluded-by-owner` sem owner decision, esperando `fail`; (b) uma perturbação de magnitude que inverte “scope: 99/99” e “0 unsupported”, esperando `fail` (a contradição deve ser detectada); (c) uma perturbação de citação que mantém sintaxe válida mas coloca um símbolo ausente do arquivo, esperando `fail`. Bloquear `d-review-findings` até que esses mutantes de domínio estejam implementados.

---

## IM3 — O handoff de evidências entre mappers e dependency-analyst foi feito por arquivos auxiliares externos à célula, sem gate de consistência do handoff

**Severidade:** IMPORTANT  
**Classe causal:** PAPÉIS/HANDOFFS

- **Alegação atacada**: “O dependency-analyst consumiu as evidências dos mappers como entradas declaradas, e as arestas foram verificadas pelo evidence-verifier independente.”
- **Evidência**: `dependency-analyst.md` linha 5 referencia o artefato contratado `dependency-graph.json`. A linha 157 referencia `dependency_graph_data.py` como fonte de evidências **adicionais** (`CUSTOM_EVIDENCE`) usadas pelo grafo. Esse arquivo não é listado em `03-artifacts.json` nem como input de nenhum artefato declarado na tabela de gates. `check_mapping.py` linha 29 importa `DEPENDENCY_DATA = "mapeamento-arquitetural/dependency-analyst/dependency_graph_data.py"` (dossiê linha 29) e a função `gather_dependency_inputs` linha 598–617 coleta essas evidências extras. Não há gate que compare a completude das evidências definidas pelo mapper com as usadas pelo analyst: `check_mapping.py` só verifica que arestas **usam** evidências conhecidas, não que toda evidência declarada pelo mapper foi incluída.
- **Estado epistêmico**: VERIFICADO NO MATERIAL (rastreamento da cadeia mapper → `CUSTOM_EVIDENCE` → `dependency_graph_data.py` → importação no checker sem contrato de cobertura bidirecional).
- **Como o processo permitiu**: O desenho declara `dependency-analyst` como papel independente, com inputs “library-inventory, library-maps, public-api-catalog, includes, definições/referências e regras de link” (`04-roles/dependency-analyst.md` linha 16–17). A introdução de um arquivo Python auxiliar com evidências não previstas nos mapas é **permitida pela ausência de um contrato de formato de handoff**: o analista pode adicionar qualquer evidência desde que passe `d-dependency-evidence`, sem que o mapper seja notificado. A célula não define um artefato intermediário “handoff-evidence.json” com as referências que o dependency-analyst promete consumir.
- **Cenário de recorrência**: Em um novo alvo, se o dependency-analyst adicionar evidências próprias (ex.: uma interpretação de link que o mapper não declarou), o evidence-verifier verificará a nova evidência, mas o mapper nunca saberá que sua cobertura está incompleta. A divergência pode crescer sem gate.
- **Correção concreta**: Criar um contrato `handoff-evidence.schema.json` que liste todas as evidências adicionais usadas pelo dependency-analyst, com `evidence_id` e mapeamento reverso para o `library_id` de origem. Exigir que o mapper ou o integrator confrontem esse arquivo com o catálogo do guia antes da próxima montagem completa. Adicionar ao `d-dependency-evidence` uma subgate de “handoff coverage”: se existir `CUSTOM_EVIDENCE` não rastreável a um `library_map`, emitir nota alta.

---

## IM4 — O validator report `p-declared` para mapas e guias como `proposed` esconde o fato de que eles existem e medem verde

**Severidade:** IMPORTANT  
**Classe causal:** PAPÉIS/HANDOFFS

- **Alegação atacada**: “Os mapas e guias são artefatos propostos e não declarados como produzidos, portanto sua existência é medida como pendente até aceitação formal.”
- **Evidência**: `validator-round3-final.md` linhas 12–13 mostram `bibliotecas/*.map.json` e `bibliotecas/*.md` com `p-declared: proposed, not yet produced | pending`. `03-artifacts.json` linha 38 (dossiê) declara `"proposed": true` para `library-maps`. `09-engine/README.md` linha 17–19 coloca ambos na ordem topológica como artefatos que **existem e são consumidos** pela montagem. `assembly-manifest.json` confirma status `stale` para todos os 10 mapas e guias, provando que o manifest os conhece e os lê. O `p-declared` mede a presença de **paths** no artifact graph: se o path existe, para artefatos `proposed`, ele deve ser mapeado como `p-declared: pass`, mas `validator.py` trata `proposed` como “não produzido ainda” independentemente da existência física.
- **Estado epistêmico**: VERIFICADO NO MATERIAL (comportamento do `p-declared` inspecionado no fluxo de `validator.py` via `pending` não aceito; a distinção `proposed` vs `resource: agent` é lida do artifact graph, mas a lógica de `pending` não consulta `proposed`).
- **Como o processo permitiu**: `03-artifacts.json` define `"resource": "agent"` e `"proposed": true`; `06-gates.md` linha 18 define `p-declared` com limite “paths ausentes, documentos não mapeados e arquivos compartilhados”. O `validator.py` implementa `p-declared` conferindo se cada path declarado existe e é único. A distinção entre “existe e passa” e “existe mas é proposed” não está no código: o status `pending` vem da tabela de artefatos, não da existência. O resultado prático é que todos os 10 mapas/10 guias, que passaram `d-citation-resolution` e `d-coverage` com zero falhas, continuam listados como “not yet produced” na saída final do validator, ao lado de artefatos que realmente não existem (`review-findings.json`). Isso enfraquece a leitura do reporte e impede distinguir “falta o artefato” de “falta o aceite”.
- **Cenário de recorrência**: Qualquer produção futura listará todos os artefatos como `proposed` até que o owner decida alterar o artifact graph, mesmo que 100% dos arquivos existam e passem em todas as gates. O reporte final sempre conterá pendências sintéticas, acostumando o leitor a ignorá-las.
- **Correção concreta**: Separar `p-declared` em duas medições: `p-declared-existence` (o arquivo contratado existe) e `p-proposed-accepted` (um artefato `proposed` com arquivo existente e gates verdes aguarda aceite). Se o arquivo existir, `p-declared` deve reportar `pass` e `p-proposed-accepted` reportar `pending` apenas uma vez por artefato, não uma vez por path. Isso preserva a intenção do “proposed” sem poluir o reporte com falsas ausências.

---

## IM5 — A revisão D/high foi planejada mas nunca executada; o método aceita o ciclo completo com revisão futura como estado legítimo

**Severidade:** IMPORTANT  
**Classe causal:** MÉTODO COOPERATIO

- **Alegação atacada**: “O desenho da célula exige revisão independente como critério de parada, e o método registra a separação planejada como suficiente até que o owner execute a revisão.”
- **Evidência**: `00-brief.md` linha 49–50 declara `nn-review`: “um revisor que não produziu artefato aplicará a rubrica congelada”. `state/owner-decisions.jsonl` linha 4 (dossiê) decide `reviewer-family` com revisor D/high de “outra família”, mas declara `"summary": "… nenhuma revisão foi executada"`. `open-notes.json` contém 19 notas, todas `high` e todas fechadas pelo mesmo papel que as gerou (`evidence-verifier/check_mapping.py`), sem intervenção do revisor independente. `round-record.jsonl` linha 2 lista 14 papéis, todos `family S/high`. O round record **não contém linha de revisão**: a avaliação independente é planejada, mas não aplicada.
- **Estado epistêmico**: VERIFICADO NO MATERIAL (decisão `decided` sem execução, zero evidência de revisor externo nos ledgers).
- **Como o processo permitiu**: A célula coloca `d-review-findings` como gate do `independent-review` (`06-gates.md` linha 26) e define o critério de parada como “não há nota `high` ou `blocking` aberta sem cobertura por decisão explícita do owner” (`00-brief.md` linha 64). O processo permite que todas as notas high sejam fechadas pelo próprio verificador (como de fato ocorreu: `notes-status.jsonl` linhas 20–37 mostram fechamento `fixed` em `v1` por correções do mapper e verificador, sem revisão). O owner pode decidir que a revisão D/high não é mais necessária, mas enquanto não decide, o estado de “planejada” equivale a “executada” para fins de gate.
- **Cenário de recorrência**: Em qualquer alvo, se o owner postergar a revisão independente e o verificador corrigir todas as notas, o ciclo será considerado completo com zero revisão externa, corroendo a premissa de independência do método.
- **Correção concreta**: Adicionar ao `d-review-findings` uma pré-condição explícita: se a decisão `reviewer-family` estiver `decided` mas o round record não contiver uma linha com `kind: production` e `reviewer_relation` diferente de `none`, a gate deve permanecer `pending` com severidade `blocking`. Isso força que a revisão seja agendada e executada, não apenas declarada. O owner ainda pode cancelar a revisão, mas precisa alterar a decisão para `decided` com `summary` indicando renúncia explícita, não apenas planejamento.

---

## IM6 — A coverage `pass` unifica identidades elegíveis, mas o schema de dependências não tem tratamento equivalente para providers sem root commit local

**Severidade:** IMPORTANT  
**Classe causal:** MÉTODO COOPERATIO

- **Alegação atacada**: “O dependency graph é completo dentro do escopo declarado: providers externos sem root commit não recebem nós, e essa ausência é documentada.”
- **Evidência**: `dependency-analyst.md` linhas 95–97 descreve explicitamente que providers externos como NumPy, SWIG, OpenMP e bindings Python não têm nós. `dependency-graph.json` (manifest entries, `current` em `dependency-evidence.json`) tem 27 nós, nenhum nó externo sem root commit. `pyitp` documenta `fan_out=0`. `consolidado/index.md` linha 601 declara “pyitp tem zero arestas no grafo, apesar de seu guia documentar o provider nanobind externo”. O validator aceita `d-dependency-evidence: pass` sem exigir que cada biblioteca tenha pelo menos um provider.
- **Estado epistêmico**: VERIFICADO NO MATERIAL (contagem explícita de nós, omissão documentada, gate verde).
- **Como o processo permitiu**: A regra de identidade em `02-canon.json` linha 170–173 exige `project identity` para deduplicação, e `dependency-edge.schema.json` exige `root_commit` de 40 hex. O desenho nunca define “identidade externa” como um tipo de nó válido (ex.: `external:numpy:1.26.0` sem commit). O `dependency-analyst` decide **não criar** aresta para provider sem root commit (`04-roles/dependency-analyst.md` linha 11–12: “Não cria aresta por nome de diretório ou semelhança de nome”). Como resultado, um wrapper Python que consome `import itp_bindings` é declarado com `fan_out=0` apesar de depender de um binding crítico. A gate de dependência verifica arestas existentes, não a **completude** do blast radius. O método aceita que a gate passe sem medir o que não pode ser representado.
- **Cenário de recorrência**: Qualquer biblioteca Python, wrapper ou projeto com dependências de runtime não versionadas em git terá `fan_out=0` e aparecerá como isolada no grafo, subestimando riscos de acoplamento e escondendo breaking changes de providers externos.
- **Correção concreta**: Adicionar ao `dependency-graph.schema.json` um campo `external_providers` (array de objetos com `provider_name`, `version_evidence` e `consumers`) para dependências não versionadas em git. Exigir que o `dependency-analyst` popule esse campo e que `d-dependency-evidence` meça sua completude contra os guias. Se o custo de schema for proibitivo, adicionar ao `d-dependency-evidence` uma subgate que exija que todo nó com `fan_out=0` tenha uma nota de limitação explicitamente ligada ao seu `library_id`, e que essa nota seja `high` e aberta até que haja evidência de completude.

---

## SG1 — O round record registra execução S/high para todos os papéis, mas não prova separação efetiva entre workers do mesmo modelo

**Severidade:** SUGGESTION  
**Classe causal:** PAPÉIS/HANDOFFS

- **Alegação atacada**: “O método mede independência pela separação de sessão ou família conforme `reviewer_relation`.”
- **Evidência**: `round-record.jsonl` linha 2 (dossiê) lista 14 papéis S/high, sendo `library-mapper` replicado 10 vezes com entrada por alvo. `02-canon.json` linha 175–176 (dossiê) declara que “revisor S/high de sessão separada é separação fraca”, mas não regula mappers. `06-gates.md` não contém gate de independência de produtores. `d-citation-resolution` foi aplicado **uma vez** sobre todos os mapas juntos pelo evidence-verifier (`evidence-verifier.md` linha 8 declara “sem amostragem”), que é também S/high.
- **Estado epistêmico**: VERIFICADO NO MATERIAL (registro de modelos, ausência de gate de diversidade de produtores).
- **Como o processo permitiu**: A célula mede a independência apenas do revisor, não dos produtores. Dez mappers paralelos do mesmo modelo podem compartilhar vieses (ex.: interpretar `XTP_Word` como dois tipos ou um). O evidence-verifier aplicado em batch pode replicar o mesmo viés. O método não exige que o verificador seja de família distinta dos mappers, apenas do revisor. Como resultado, um viés de modelo S/high na interpretação de símbolos ou classificação de APIs não é detectado internamente.
- **Cenário de recorrência**: Em qualquer alvo com muitos mappers paralelos, um defeito sistemático de interpretação (ex.: classificar todo header instalado como public API mesmo quando o build não o exporta) pode passar por todos os mappers e pelo verificador sem ser questionado, porque ambos usam o mesmo modelo ou família.
- **Correção concreta**: Adicionar ao `round-record.jsonl` uma medição opcional de diversidade: `producer_families` (quantas famílias distintas produziram artefatos neste round). Para o alvo atual, estabelecer que pelo menos uma gate de domínio deve ser verificada por um executor de família diferente dos produtores. Se isso não for economicamente viável, documentar explicitamente o risco de viés de modelo como limitação do método e registrá-lo em `lessons.md`.

---

## SG2 — O guia de engine declara “current/stale/pending” sem contrato de transição, e o manifest final ficou com 31 stale sem que o validator reportasse blocker

**Severidade:** SUGGESTION  
**Classe causal:** PAPÉIS/HANDOFFS

- **Alegação atacada**: “O assembly-manifest reflete fielmente o estado dos artefatos e o validator rejeita estados stale que indicam defeito.”
- **Evidência**: `validator-round3-final.md` linha 14–23 mostra cinco `d-*` como `pass`, incluindo `citation-resolution`. `assembly-manifest.json` JSON Pointer `/entries/0` mostra `library-inventory` como `stale` e `/entries/32` (citation-resolution) como `stale`. O `validator.py` lê o manifest como documento sob `p-contract-shape`, mas `d-*` são lidos de `domain-results`, não do manifest. O `09-engine/README.md` linhas 44–56 descreve a política de transição stale/current/pending, mas a engine é dona do manifest e o validator é dono dos resultados; não há gate que cruze os dois. Um resultado `d-citation-resolution: pass` com manifest `stale` não gera nota.
- **Estado epistêmico**: VERIFICADO NO MATERIAL (manifest com 31 stale, cinco gates `pass`, validator exit 4 por pendências documentais, zero notas sobre stale).
- **Como o processo permitiu**: A separação de ownership entre engine (manifest) e validator (resultados) é explícita em `03-artifacts.json` (linha 69–88 e 245–253). O manifest é medido por `d-schema-validation`, mas a **relação** entre estado do manifest e resultado da gate é deixada para leitura humana. O `d-citation-resolution` foi reemitido com novos hashes após correções (véase `check_mapping.py` linhas 1363–1370 que regravam `evidence-report.json` e `source-snapshots.json`, mudando os inputs do domain result), mas o manifest não foi remontado. O validator não alerta que um resultado `pass` tem seu input `stale`.
- **Cenário de recorrência**: Após qualquer correção que reemita resultados, o manifest acumulará entradas `stale` até a próxima remontagem completa. Leitores podem interpretar `stale` como defeito quando é apenas drift de input, ou ignorar `stale` e não perceber que o resultado `pass` foi medido sobre uma versão anterior.
- **Correção concreta**: Adicionar ao `d-schema-validation` uma subgate que leia o manifest e compare o `output_sha256` de cada entrada com o `sha256` do arquivo em disco, emitindo nota `medium` para cada divergência entre `status: current` e hash real. Adicionar ao validator uma regra de severidade: se um `domain-result` tiver status `current` no manifest mas seu input listar um arquivo cujo hash não confere com o do manifest, emitir nota `high`. Ambas as regras exigem que a montagem e a verificação sejam mantidas em sincronia, sem forçar uma arquitetura única.

---

## SG3 — A homologação de `independent-reviewer` permite revisor da mesma família como “separação fraca” sem gate que meça essa fraqueza

**Severidade:** SUGGESTION  
**Classe causal:** MÉTODO COOPERATIO

- **Alegação atacada**: “Revisor da mesma família é separação fraca, e revisor de outra família permanece decisão do owner. Isso é registrado e documentado.”
- **Evidência**: `04-roles/independent-reviewer.md` linha 34–35 (dossiê) declara “revisor da mesma família é separação fraca, e reviewer de outra família permanece decisão aberta do owner”. `validator.py` linhas 2676–2680 exigem `reviewer_relation` em linhas chained com reviewer, mas aceitam qualquer um dos quatro valores, incluindo `"same family, separate session"`. Nenhuma gate ajusta severidade com base nessa relação.
- **Estado epistêmico**: VERIFICADO NO MATERIAL (a fraqueza é declarada, mas não tem consequência mecânica).
- **Como o processo permitiu**: O método criou um vocabulário para declarar fraqueza, mas não acoplou essa declaração às consequências. Um revisor da mesma família pode aplicar a rubrica e gerar `d-review-findings: pass` com a mesma validade contratual que um revisor externo, desde que a relação seja declarada. O `d-review-findings` não distingue “separação fraca” de “separação forte”. O owner pode escolher “same family, separate session” por economia, e o método não ajusta automaticamente a severidade das notas ou o critério de parada.
- **Cenário de recorrência**: Em qualquer alvo em que o custo de um revisor externo seja alto, o owner escolherá `same family`, o revisor aplicará a rubrica, e o resultado será `accepted` sem que a fraqueza declarada tenha qualquer efeito sobre o veredito.
- **Correção concreta**: Adicionar ao `d-review-findings` uma regra de severidade condicional: se `reviewer_relation` for `"same family, separate session"` ou `"same model, separate route"`, toda nota `high` gerada pelo revisor deve ser tratada como `blocking` para efeito do critério de parada. Documentar que o custo da revisão fraca é a impossibilidade de `accepted` sem correção de todas as notas high. Se o owner quiser contornar, precisa decidir explicitamente em `owner-decisions` e cobrir cada nota. Isso força que a fraqueza declarada tenha preço.

---

## Resumo de causas materiais confirmadas (complemento às da análise revista da rodada 1)

- **CR1 + CR2** revelam que a definição de “determinismo” e “limite” é espalhada entre componentes (validator, checker, engine) sem um contrato de equivalência funcional, resultando em falsos positivos de contradição e potenciais falsos negativos de staleness.
- **IM1 + IM4** mostram que o estado `proposed` e a decisão de owner são tratados como barreiras documentais, mas não impedem que gates automáticas passem sem a intervenção humana que o desenho prevê.
- **IM2 + SG1** expõem que a sensibilidade do instrumento é medida apenas contra defeitos de forma, e a independência dos produtores não é testada, criando um espaço de defeitos conceituais e vieses de modelo que nenhuma gate captura.
- **IM3 + CR2** indicam que handoffs entre papéis são feitos por canais laterais (arquivos auxiliares, formatos textuais não contratados) sem que o método exija consistência bidirecional.
- **IM5 + SG3** revelam que a revisão independente é um commitment futuro não vinculante: o método não ajusta automaticamente severidades ou critérios quando ela é postergada ou enfraquecida.

---

## Conclusão da rodada 2

A célula v1 entregou um mapeamento funcional de 10 bibliotecas, com evidências massivas verificadas (2.422 citações resolvidas, 99 arestas evidenciadas, cobertura completa de identidades elegíveis). Entretanto, o **desenho do método** contém brechas estruturais que permitem que resultados passem sem:

1. Um contrato único de hashing (CR1);
2. Garantia de que o formato da magnitude é compatível com o parser do limite (CR2);
3. Exigência de revisão independente executada como condição de parada (IM5);
4. Sensibilidade de domínio além de mutações documentais triviais (IM2).

A equipe executou os handoffs com disciplina (notas roteadas, correções rastreáveis, 100% de cobertura de identidades), mas os **papéis e o método** permitiram que a montagem final ficasse com 31 artefatos `stale` sem nota, resultados de domínio `pass` com contradição textual, e 19 notas `high` fechadas pelo próprio verificador.

As correções propostas não exigem reescrever a célula: todas são adições de gates, ajustes de contrato ou regras de severidade condicional. Aplicadas, transformariam os defeitos CR1, CR2 e IM1–IM5 em falhas detectáveis **antes** da declaração de `pass` final.

**Resíduo de risco** já declarado no início: a completude semântica de dependências, a reprodutibilidade total sem checkouts congelados, o viés de modelo compartilhado entre produtores, e a utilidade real do método para novos alvos permanecem abertos.
```