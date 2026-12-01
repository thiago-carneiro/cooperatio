# Relatório consolidado — red team v1 da célula de mapeamento e do método Cooperatio

Status: **análise concluída; melhorias propostas, ainda não implementadas nem aprovadas**.

## 1. Objetivo e método

### 1.1 Objetivo

Avaliar duas coisas sem confundi-las:

1. a utilidade substantiva e a força probatória dos resultados arquiteturais v1;
2. as causas dos defeitos na divisão de trabalho da production cell e nos mecanismos genéricos do
   Cooperatio.

O resultado é uma triagem verificada, uma separação de causas e um desenho experimental para decidir a
próxima versão. Este relatório não edita fontes, checkouts, baseline ou Cooperatio, não reclassifica o
baseline como aceito e não apresenta como executada nenhuma das melhorias propostas.

### 1.2 Sequência de revisão

O processo usou ataques sequenciais, com verificação entre eles:

1. **Rodada 1 — GPT, ataque documental.** Um revisor adversarial recebeu o dossiê dos resultados e
   produziu 12 findings sobre completude, dependências, cobertura, proveniência e apresentação.
2. **Triagem verificada da rodada 1.** Cinco eixos foram confrontados com código, schemas, checkouts e
   sondas read-only. Isso reduziu alegações fortes da crítica, rejeitou causalidades não demonstradas e
   preservou os defeitos efetivamente sustentados. Não houve reexecução de todo o mapeamento.
3. **Rodada 2 — DeepSeek, ataque conceitual.** Sobre o estado revisto da análise anterior, outro revisor
   atacou papéis, handoffs e o método, produzindo dois findings críticos, seis importantes e três
   sugestões.
4. **Verificação técnica da rodada 2.** Sondas executáveis testaram hashes, parser de medidas, owner
   exclusions, handoff, mutantes e resolução de paths. Os testes e fixtures ficaram fora das árvores de
   produção; a verificação final conferiu 118/118 hashes do baseline.
5. **Rodada final inline.** Este consolidado reconcilia críticas, verificações e decisões de triagem,
   separa fatos observados de recomendações e registra desacordos sem convertê-los silenciosamente em
   aceites.

A sequência importa: a segunda crítica recebeu a análise revista da primeira, e a consolidação não soma
severidades nem trata repetição entre modelos como confirmação.

### 1.3 Fontes primárias deste consolidado

| Rótulo | Documento |
| --- | --- |
| R1-C | [/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/redteam-v1/round1-critique.md](/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/redteam-v1/round1-critique.md) |
| R1-T | [/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/redteam-v1/round1-triage.md](/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/redteam-v1/round1-triage.md) |
| R1-V | [/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/triagem-round1-verificacao.md](/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/triagem-round1-verificacao.md) |
| R2-C | [/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/redteam-v1/round2-critique.md](/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/redteam-v1/round2-critique.md) |
| R2-V | [/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/verificacao-round2.md](/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/verificacao-round2.md) |
| B-M | [/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/baseline-v1/metrics.json](/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/baseline-v1/metrics.json) |
| B-I | [/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/baseline-v1/map/consolidado/index.md](/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/baseline-v1/map/consolidado/index.md) |

Relatórios de produção preservados no dossiê da rodada 2 fornecem o histórico das três guias ausentes,
das citações HEAD, dos IDs duplicados e da consolidação de catálogos. Esses eventos são usados para
analisar handoffs; não são apresentados como ausências ainda existentes no baseline final.

## 2. Baseline v1

O baseline congela a célula com seus resultados produzidos e o mapa correspondente: 78 arquivos de cell e
40 de map, totalizando 118 arquivos cobertos pelo manifest de integridade. Ele não contém todos os
checkouts, fontes e auxiliares necessários para uma reexecução isolada.

### 2.1 Magnitudes congeladas

| Medida | Baseline | Leitura correta |
| --- | ---: | --- |
| Mapas estruturados / guias completos | 10 / 10 | cobertura material dos dez alvos, após correções históricas |
| Identidades elegíveis cobertas | 10 / 10 | denominador de project identities, não completude semântica global |
| Citações resolvidas | 2.422 / 2.422 | referências medidas; não auto-contenção nem prova de toda interpretação |
| Claims verificadas | 4.460 / 4.460 | checagem sobre as claims e fontes registradas |
| Public APIs | 1.755 | 1.753 HEAD + 2 working-tree de `tupi` |
| Objetos de state/ownership | 101 | volume catalogado, não validação dinâmica de ownership |
| Grafo | 27 nodes / 99 edges | grafo parcial para providers sem identidade git, notadamente `pyitp` |
| Evidências das arestas | 108 referências | 36 include, 37 link e 26 symbol |
| Fontes com hash registrado | 370 | metadados, revisões e hashes; não blobs auto-contidos |
| Exclusões automáticas `not-library` | 3 | distintas de owner exclusions, que foram zero |
| Sensibilidade documental | 32 / 32 mutantes | zero mutantes de gates `d-*` nesse conjunto |

### 2.2 Estado de fechamento

O último validator contém 102 linhas: **95 pass, 7 pending, 0 fail**, com **exit 4**. As pendências
compreendem cinco ocorrências de `p-declared`, uma de `p-anonymity` e `d-review-findings` sem resultado.
Não há `d-review-findings` no baseline, nem revisão independente ou acceptance record; portanto, não
houve aceite arquitetural final sem revisão.

O assembly manifest registra **7 current, 31 stale e 2 pending**. A verificação mostrou que esses 31
`stale` decorrem de freshness de integração — resultados reemitidos sem remontar o manifest —, não de 31
mapas desatualizados frente a seus próprios inputs. A sonda de freshness encontrou os cinco resultados de
domínio correntes na árvore original, sem divergência de inputs. Assim, `coverage: pass`, `stale` e
`pending` medem propriedades diferentes; nenhum desses valores isoladamente equivale a aceite.

Em `tupi`, o total 260 se decompõe em **258 HEAD + 2 working**; globalmente, 1.755 se decompõe em
**1.753 HEAD + 2 working**. O delta estava documentado, mas a headline mistura proveniências e o schema
não oferece uma decomposição genérica por API.

## 3. Resultados substantivos

### 3.1 O que o baseline sustenta

- Os dez alvos elegíveis têm mapa e guia reais no snapshot final. As três guias ausentes durante a
  produção foram corrigidas antes desse estado congelado.
- As citações e claims enumeradas foram medidas sem amostragem pelo checker da célula, e as arestas
  existentes têm evidência resolvida. Esses resultados não foram desqualificados pela red team.
- A ausência das dependências externas de `pyitp` no grafo foi divulgada pelo consolidado. O problema é
  de modelagem, não de contradição escondida.
- O inventário já distingue elegível para mapeamento de biblioteca exportada; `templates` tem
  implementação C++ e contratos consumíveis que sustentam sua elegibilidade.
- `itp-cli-tools` contém static libraries internas, mas instala somente o CLI. A exclusão pode permanecer
  dentro de uma política explícita de bibliotecas instaladas/exportadas, não sob a alegação falsa de que
  não existem library targets.
- As 32 perturbações documentais capturadas têm valor dentro de seu escopo. Elas não são prova de
  sensibilidade de domínio, cobertura que os próprios documentos não prometiam.

### 3.2 Defeitos confirmados que exigem correção

1. **Duas identidades de conteúdo.** O validator e o assembly usam bytes crus no fallback não UTF-8;
   `source_digest` decodifica em Latin-1 e recodifica em UTF-8. Na sonda do corpus, **8 das 370 fontes**
   eram não UTF-8 e as oito produziram hashes diferentes entre as políticas. Não foi reproduzido um falso
   `stale` por essa diferença: domain inputs e assembly já seguiam o validator. O defeito real é a
   coexistência de hashes incompatíveis para o mesmo conteúdo; a solução é uma função e política de digest
   canônicas e versionadas, compartilhadas por todos os componentes.

2. **Magnitude textual decide por ordem e por omissão.** `magnitude` é string e `contradiction_hits` lê o
   primeiro número. `scope: 99/99` antes de `0 unsupported` gera falso positivo; invertendo a ordem, o
   mesmo conteúdo passa. Além disso, `0 unsupported; 7 reversed` não gera contradição porque a segunda
   métrica não é examinada. O core deve adotar quantidades medidas estruturadas e nomeadas, por exemplo
   `measurements: [{name, value, unit}]` e `limit_assertions`, comparando por nome e falhando ruidosamente
   quando uma medida obrigatória falta. Uma nova gramática textual apenas criaria outro parser frágil.

3. **Owner exclusion pode passar sem owner.** Um alvo `excluded-by-owner` passa com decisão `open` e
   também com decisão `decided` sem `covers` correspondente. Cada exclusão real deve exigir decisão final
   que cubra sua `library_id`. O caso diferente — zero exclusões e `production-exclusions: open` —
   **deve continuar passando em `d-coverage`**: todos os alvos estão accounted e não existe exclusão
   aguardando autorização. Eventual encerramento global da decisão é requisito separado de aceite.

4. **Resolução de paths cria falso pending.** A explicação original de que `proposed` sempre permanece
   pendente foi refutada. O bug confirmado está em `resolve_patterns`, que trata paths iniciados por
   `../` como literais e não expande seus wildcards. Foi isso que transformou dez mapas e dez guias
   existentes em `proposed, not yet produced`. A correção pertence ao core: expandir globs externos com
   contenção contra escapes e testar paths existentes e ausentes. Existência e promoção podem ser
   apresentadas separadamente depois, sem confundir esse bug com a máquina de aceite.

5. **O replay isolado não é autônomo.** `source-snapshots` contém paths, revisões, modos e hashes, não o
   conteúdo; checkouts, `/up21`, o generator auxiliar e catálogos externos continuam necessários. A sonda
   isolada falhou no primeiro auxiliar ausente. Isso não falsifica o `pass` histórico: prova apenas que o
   baseline entregue não basta para reexecutá-lo. Fontes e instrumentos precisam ser congelados e o replay
   precisa ser exercitado fora das localizações originais.

6. **O grafo não representa honestamente todos os providers.** O schema exige `root_commit` com 40 hex em
   cada nó. Não há como incluir NumPy ou `itp-bindings` sem inventar identidade git, e a reação adequada
   não é criar uma aresta falsa `pyitp → itp` local. São necessárias identidades canônicas de pacotes
   externos, com version/evidence desconhecidos quando não houver prova, preservando as arestas reais
   para providers externos.

7. **Falta executar sensibilidade para cada gate de domínio.** Há 32 mutantes documentais e zero `d-*`
   nesse conjunto. Antes do aceite, cada gate `d-*` deve possuir pelo menos um mutante de domínio
   executado, capturado e ligado ao checker e às evidências; o baseline válido deve passar antes da
   mutação. O requisito formaliza uma pendência já documentada, não uma promessa quebrada.

8. **A freshness final pode divergir entre manifest e gates.** Não há uma reconciliação final única entre
   `current/stale/pending`, domain results e o relatório do validator. A correção deve tornar explícitas
   as relações e transições, sem reclassificar qualquer `stale` automaticamente como conteúdo velho.

### 3.3 Limites que não devem virar falsas acusações

- As 32 evidências adicionais de `CUSTOM_EVIDENCE` são usadas pelo grafo, têm paths e hashes nos domain
  inputs e foram verificadas; o defeito é a ausência de schema e reconciliação de cobertura/proveniência
  do handoff, não ausência total de auditoria.
- A revisão independente estava planejada para outra família, mas não executada. Sua pendência mantém o
  validator em exit 4; não houve aceite sem revisão nem falha já consumada em produção.
- Todos os produtores registrados são family S/high. Isso é uma limitação consciente com possível viés
  correlacionado, não prova automática de erro nem justificativa para impor novas famílias a uma equipe
  Sabiá solicitada pelo usuário. A revisão de outra família, quando possível, é a separação útil.
- Zero notas `high` não significa material pronto, mas pendings e exit 4 estavam explícitos. O problema é
  de visibilidade e leitura final, não de ocultação factual.

## 4. Triagem integral da rodada 1

**Parcial** significa que o núcleo do achado tem valor, mas sua causalidade, extensão ou correção proposta
precisa ser reduzida. **Aceito com escopo** conserva o defeito sem aceitar todas as conclusões da crítica.

| ID | Destino final | Motivo e ação registrada |
| --- | --- | --- |
| F01 — baseline não autoauditável | **Aceito com escopo** | O pass histórico permanece possível e não foi falsificado; o replay não é autocontido porque fontes, auxiliares e checkouts não estão congelados no pacote. Congelar o conjunto e testar replay isolado. |
| F02 + F03 — `pyitp` isolado | **Parcial; fundidos** | Dependências reais de bindings e NumPy estão ausentes do grafo, mas a omissão foi divulgada. O schema exige `root_commit`; modelar externos sem hash ou versão fictícios e publicar a parcialidade de fan-out/blast radius. |
| F04 — coverage verde apesar de 31 stale | **Rejeitada** | `stale` no manifest não prova mapa velho; cobertura de presença e freshness de integração são medidas distintas. Não rebaixar os resultados por essa causalidade incorreta. |
| F05 — elegibilidade de `templates` | **Parcial** | A elegibilidade está correta por implementação e contratos consumíveis; apenas a justificativa resumida baseada em `project.type=lib`/`-ltemplates` é fraca isoladamente. Referenciar a evidência funcional, sem reclassificar o alvo. |
| F06 — exclusão de `itp-cli-tools` | **Aceito apenas a justificativa de fronteira** | Existem static libraries internas reais, mas só o CLI é instalado/exportado. Corrigir a justificativa para a fronteira de distribuição; não há reclassificação automática. |
| F07 — fan-in/fan-out | **Parcial** | O consolidado já diz que as métricas não medem criticidade, mas a omissão de externos torna o panorama parcial. Aproximar e reforçar o caveat; não usar fan metrics como decisão autônoma. |
| F08 — HEAD + working em `tupi` | **Parcial, apresentação** | O delta estava documentado; os totais corretos são 258 HEAD + 2 working em `tupi` e 1.753 + 2 globalmente. Separar as manchetes e estruturar proveniência quando necessário. |
| F09 — uma identity para `itp-external` | **Rejeitada** | Os quatro snapshots já são diferenciados em nós, layers, namespaces e contagens; a identity deduplicada não esconde quatro bibliotecas independentes. |
| F10 — zero notes versus pending/stale | **Parcial, visibilidade** | Exit 4 e as sete pendências estavam explícitos; não houve aceite oculto. Mostrar manifest, pendências e notas juntos para impedir uma leitura de “zero notes” como saúde global. |
| F11 — consolidado substituiria guias | **Rejeitada** | O próprio consolidado declara que não substitui os mapas e apresenta limitações e questões abertas; encurtar prosa seria opção editorial, não defeito estabelecido. |
| F12 — elegível versus exportada | **Rejeitada** | O inventário já declara que elegibilidade para mapeamento não implica exportação de public headers. Não duplicar uma distinção existente como se estivesse ausente. |

## 5. Triagem integral da rodada 2

| ID | Destino final | Motivo e ação registrada |
| --- | --- | --- |
| CR1 — hash policies divergentes | **Aceito** | Divergência real em 8/370 fontes não UTF-8, embora sem falso `stale` reproduzido. Unificar função/política canônica para snapshots, domain inputs e manifest, com testes BOM/CRLF/Latin-1 e as oito fontes reais. |
| CR2 — magnitude contraditória por ordem | **Aceito** | O parser lê o primeiro número e ignora as demais medidas. Substituir o contrato de máquina por medições e asserções nomeadas; manter texto humano e compatibilidade explícita com o legado. |
| IM1 — owner exclusions | **Parcial** | Confirmado o bypass para exclusão real sem decisão/cobertura. Rejeitado o veto universal a `open`: zero exclusões com todos os alvos accounted deve passar em `d-coverage`. |
| IM2 — sensibilidade insuficiente | **Parcial** | São 32 mutantes documentais e zero `d-*`; não havia promessa de domain sensitivity. Exigir um mutante executado e capturado por gate `d-*` antes do aceite, sem chamar os 32 testes existentes de inúteis ou tautológicos. |
| IM3 — handoff lateral | **Parcial** | Não há schema/cobertura declarada para o handoff, mas o auxiliar tem hash e suas 32 evidências foram usadas e verificadas. Formalizar proveniência, atribuição e reconciliação usados versus declarados. |
| IM4 — `proposed` causaria pending sempre | **Rejeitada como formulada; bug core confirmado** | A causa não é promoção: `resolve_patterns` não expande corretamente paths/globs externos. Corrigir resolução e contenção; só depois avaliar apresentação separada de existência e aceite. |
| IM5 — revisão planejada equivaleria a executada | **Rejeitada** | A revisão não ocorreu, mas `d-review-findings` continua pending e o validator sai 4. Não houve aceite sem revisão nem falha consumada; manter pendência como bloqueio à parada. |
| IM6 — externos sem root commit | **Confirmado como modelagem** | O contrato omite providers sem identidade git. Introduzir identidades externas honestas e medir cobertura, sem inventar commits, versões ou arestas locais. |
| SG1 — produtores da mesma família | **Limitação consciente** | Há possível viés correlacionado entre produtores S/high, mas isso não prova defeito. Não impor famílias adicionais à equipe Sabiá; registrar a limitação e buscar revisor de outra família quando possível. |
| SG2 — manifest e gates divergentes | **Confirmado como consistência/modelagem** | Resultados reemitidos e manifest não remontado podem divergir sem nota. Acrescentar reconciliação final e apresentação conjunta, preservando a semântica específica de `stale`. |
| SG3 — elevar toda nota high a blocking | **Rejeitada** | Mudar severidade automaticamente não cria independência nem detecta falsos negativos; apenas aumenta pressão sobre achados já observados. Manter severidades por impacto e tratar a fraqueza da separação explicitamente. |

## 6. Causas na equipe de produção

### 6.1 “Done” por papel não equivalia a artefato completo

O histórico registra três guias contratados ausentes enquanto mapas e catálogos auxiliares já existiam.
Também houve IDs duplicados, citações HEAD sem suporte e catálogos globais incompletos antes das
correções. O baseline final corrigiu esses itens, mas a ordem de trabalho permitiu concluir subtarefas sem
fechar o pacote reconciliado.

**Regra v2:** um mapper só termina com **mapa + guia + catálogo de evidências reconciliados**, checker
comum local sem emissão compartilhada e relatório de limites. “Arquivo salvo” não é condição de done.

### 6.2 Verificação comum chegou tarde entre papéis

Defeitos locais foram descobertos na verificação global tardia, quando dependency analyst e integrator
já consumiam ou projetavam produtos anteriores. A verificação global final continuou necessária, mas não
bastou como primeiro feedback.

**Regra v2:** executar um checker comum antes de cada handoff para dependency analyst e integrator, sem
substituir a reexecução global. O integrator deve ser o único owner das projeções globais, para que APIs,
states, grafo e manifest não sejam projeções divergentes de intervenções concorrentes.

### 6.3 Providers externos foram omitidos por falta de identidade representável

A equipe acertou ao não inferir arestas por semelhança de nome e ao divulgar a omissão de `pyitp`. A causa
do resultado incompleto foi aplicar um modelo baseado em project identity git a pacotes externos.

**Regra v2:** usar identidade canônica de pacote, evidência de consumo e campos explicitamente desconhecidos
para versão/commit quando necessário. Jamais criar commit falso ou aresta `pyitp → itp` local por nome.

### 6.4 Escopo, existência, gates e promoção precisam de estados explícitos

O caso `itp-cli-tools` misturou biblioteca interna com biblioteca instalada/exportada; os totais HEAD e
working dependeram de prosa e IDs; mapas produzidos, gates verdes e aceite pelo owner aparecem lado a lado
sem uma leitura final convergente.

**Regra v2:** declarar scope de cobertura e promoção, separar biblioteca interna de superfície exportada e
manter estados distintos: **artefato produzido**, **gates verdes**, **freshness reconciliada** e
**aceite pelo owner**. Publicar totais HEAD e working separados.

### 6.5 Evidência identificada não foi transformada em pacote autocontido

A disciplina de `git show`, paths e hashes é útil, mas insuficiente para independência de replay. Os
auxiliares laterais também mostram que proveniência precisa incluir instrumentos, não apenas fontes.

**Regra v2:** congelar fontes HEAD/working usadas, auxiliares, checkers, contratos e resolução de roots, e
executar replay isolado com saída separada. Hashes sem blobs não são auto-contenção.

### 6.6 Independência precisa de execução, não só de designação

O baseline contém produção S/high e decisão por revisor D/high, mas nenhum registro de execução desse
revisor. A revisão desta red team adicionou modelos e verificação, mas não retroativamente criou
`d-review-findings` para o baseline.

**Regra v2:** revisão independente deve aplicar a rubrica ao material bruto e registrar achados e relação
de independência; usar outra família quando possível. Pendência de execução não pode ser aceite. Compartilhar
família entre produtores é limitação a declarar, não prova automática de defeito.

## 7. Causas no Cooperatio

1. **Contratos de máquina baseados em prosa.** `magnitude` e `limit` permitem ordem, omissão e parser
   ambíguo. O core precisa de medidas e asserções estruturadas, mantendo prosa apenas para leitura humana.
2. **Primitivas duplicadas sem contrato funcional.** Cada componente implementou digest à sua maneira.
   “SHA-256” nomeia algoritmo, mas não normalização, encoding e fallback. Uma biblioteca canônica e
   versionada precisa ser compartilhada por validator, checker e assembly.
3. **Semântica incompleta de paths.** Globs externos existentes foram tratados como literais. O core
   precisa unificar resolução segura de literal/glob, existência e escopo permitido.
4. **Pouca reconciliação entre visões de estado.** Artifact graph, domain results, assembly manifest e
   validator podem estar individualmente válidos e coletivamente incoerentes. Uma verificação final deve
   cruzar existência, hashes, freshness, pendings e promoção sem confundir seus significados.
5. **Sensibilidade genérica não cobre sensibilidade de domínio.** O executor documental rejeita mutantes
   `d-*`, mas o aceite ainda deve exigir evidência estruturada de sensibilidade para cada domain gate.
6. **Modelo de identidade exclui dependências reais.** Exigir commit de todo node impede representar
   pacotes, runtimes e bibliotecas externas. O contrato genérico deve suportar providers externos e suas
   incertezas sem degradar proveniência.
7. **Independência declarada não é medida de ausência de viés.** Relação entre modelos pode ser
   registrada, mas não há transformação de severidade que prove independência. Melhorar diversidade,
   material e replay é mais informativo que promover `high` para `blocking` automaticamente.

Esses defeitos justificam alterações no core; somente adicionar papéis ou checklists à cell não corrige
hash, parser ou glob e não permite atribuir uma melhoria ao método com segurança causal.

## 8. Opções de melhoria

### 8.1 Opção A — Integrity Pack incremental (recomendada)

Evoluir core e cell em pequenas etapas com TDD, sem rewrite do método:

**Core Cooperatio**

- adotar `measurements` e `limit_assertions` estruturados, com compatibilidade explícita para resultados
  legados e erro ruidoso para medida obrigatória ausente;
- extrair digest canônico, versionado e compartilhado, cobrindo non-UTF-8, BOM e newlines;
- corrigir `resolve_patterns` para globs e paths externos com contenção de segurança;
- reconciliar manifest, domain results e estado final do validator;
- exigir mutante de domínio executado e capturado para cada gate `d-*` antes do aceite.

**Cell v2**

- criar schema de external providers sem identidade git fictícia e medir sua cobertura;
- contratar handoff de evidências com proveniência, inputs declarados e reconciliação usados/declarados;
- tornar done por artefato completo, com checkers antes dos handoffs e integrator único das projeções;
- congelar fontes e instrumentos para replay autocontido;
- manter separados produção, gates, freshness e aceite, além de HEAD/working totals;
- validar owner exclusions sem bloquear indevidamente o caso de zero exclusões.

**Por que recomendada:** trata os mecanismos causais confirmados e a incompletude substantiva sem trocar
uma arquitetura funcional por uma reescrita ampla. Cada etapa tem oráculo de regressão independente.

### 8.2 Opção B — Minimal correctness patch

Alterar somente core para structured measurements, canonical digest, glob resolution e domain mutants.

**Vantagens:** menor custo e menor superfície de mudança; elimina quatro classes objetivas de defeito.

**Limitações:** não resolve a modelagem de `pyitp`, replay autocontido, handoff completo nem o problema
de done/mapa substantivo. É válida apenas se o usuário restringir explicitamente o escopo a correções de
instrumentação e registrar os demais itens como dívidas, não como resolvidos.

### 8.3 Opção C — Redesenho apenas da equipe, sem mudar core

Acrescentaria papéis, checklists e handoffs preservando validator e primitivas atuais.

**Decisão recomendada: rejeitar.** Os bugs de digest, parser e glob permanecem e continuariam capazes de
emitir estados enganosos. Além disso, sem mudança controlada no core não haveria base para atribuir uma
melhoria ao método ou à nova divisão de trabalho.

## 9. Desenho experimental recomendado antes da implementação

O experimento deve testar propriedades estruturais e defeitos conhecidos, não “qualidade” por volume de
prosa ou número de APIs e não desempenho/velocidade.

### 9.1 Congelamento e protocolo

1. Preservar baseline v1 e snapshot da old skill com manifests de hash, sem editar o material congelado.
2. Registrar antecipadamente no script de cada cenário a predição, os mutantes, os resultados esperados,
   os controles e os critérios de rejeição.
3. Repetir hoje os controles v1 selecionados. Se os resultados medidos divergirem das magnitudes
   congeladas, **interromper e investigar antes de atribuir qualquer delta à v2**. Diferenças de checkout,
   locale ou instrumento devem ser resolvidas ou transformadas em novo baseline declarado.
4. Isolar cada mutante e cada braço; resultados ficam em arquivos versionados junto à análise, com logs,
   HEADs, comandos, custos e tokens.

### 9.2 Predições falsificáveis

A v2 deve:

1. detectar os mutantes de guias ausentes, unsupported HEAD citations, IDs duplicados e catálogo
   incompleto, e não reportar esses defeitos no baseline válido;
2. rejeitar magnitude com primeiro número contraditório e também segunda medida inválida, pelo nome da
   métrica, independentemente da ordem;
3. produzir o mesmo digest canônico nos oito casos reais non-UTF-8 em snapshots, domain inputs e manifest;
4. resolver o glob externo existente e deixar de marcar seus mapas/guias como falsamente pendentes,
   mantendo ausência real como pending/fail apropriado;
5. representar `pyitp` com arestas honestas a providers externos e **sem** aresta falsa ao `itp` local;
6. executar replay isolado com fontes, auxiliares e instrumentos congelados e saída independente;
7. falhar owner exclusion sem decisão/cobertura, mas passar zero exclusões com decisão `open`;
8. exigir e capturar pelo menos um mutante de domínio por gate `d-*`, com o baseline válido passando antes
   de cada mutação;
9. reconciliar manifest e resultados de domínio sem transformar automaticamente `stale` em mapa velho;
10. manter os dez alvos elegíveis no escopo, sem perda de cobertura.

### 9.3 Critérios de falsificação e controle negativo

A hipótese de melhoria é rejeitada se a v2 apenas acrescentar texto, schemas ou APIs e mantiver esses
defeitos, piorar proveniência, perder qualquer um dos dez alvos, criar dependência falsa `pyitp → itp`
local ou depender de paths originais no replay.

Também não constitui melhoria elevar indiscriminadamente severidades: o teste deve medir falsos negativos
por mutantes e falsos positivos no baseline válido, não simplesmente quantidade de blocking/high gerada.
Se o controle v1 reproduzido hoje divergir das métricas congeladas, a comparação fica inválida até que a
causa seja compreendida.

### 9.4 Pilotos old/new

1. Selecionar dois cenários pequenos, com material e mutantes preservados antes da execução.
2. Rodar old skill e new skill em **5 repetições por braço**, com ordem alternada entre os braços.
3. Medir, por cenário e repetição: mutantes capturados, falsos positivos, reconciliação de fontes, arestas
   externas corretas, alvos mantidos, sucesso do replay e concordância do veredito.
4. Fazer leitura manual cega aos nomes dos braços dos flags e das justificativas sempre que a métrica não
   for estritamente mecânica; preservar divergências entre leitura e checker.
5. Não avaliar velocidade. Os outputs são pass/fail e contagens discretas; dispersão e casos divergentes
   devem ser listados, sem inventar um noise floor percentual de benchmark temporal.
6. Só avançar para o mapa completo se a new skill satisfizer os requisitos estruturais nos dois cenários.

### 9.5 Rerodada no escopo completo

Após o piloto, repetir o mapeamento no mesmo escopo e checkouts quando possível, registrando HEADs,
working-tree deltas e eventuais substituições. Exigir gates `d-*` verdes, mutantes correspondentes e revisor
de outra família quando disponível.

Comparar v1/v2 por:

- presença ou eliminação dos defeitos conhecidos;
- completude e honestidade da proveniência;
- falsos positivos e falsos negativos em fixtures;
- independência do replay;
- reconciliação de estados e revisão efetivamente executada.

Nunca comparar por “mais APIs” ou maior volume de documentação. Registrar custos e tokens por braço; isso
caracteriza esforço, não estabelece superioridade de velocidade. Duas situações e cinco repetições limitam
qualquer generalização, e revisão externa posterior reduz, mas não elimina, viés de modelo.

## 10. Resíduos e perguntas ainda abertas

- **Consumer completeness fora do tree:** nenhum consumer census de produção foi feito; ausência no grafo
  não prova ausência de consumidores externos.
- **Runtime e dynamic claims:** as sondas verificaram mecanismos e evidências estáticas, não comportamento
  dinâmico, compatibilidade ABI, corridas ou desempenho do software mapeado.
- **Auto-contenção total dos checkouts:** só será fato depois de congelar o material e executar o replay
  fora das localizações originais. A proposta ainda não foi implementada.
- **Revisão independente:** não houve execução registrada no baseline; qualquer ganho de independência da
  futura cell v2 permanece hipótese até uma rodada efetiva com material bruto e registros completos.
- **Ausência de `d-review-findings`:** o baseline não contém esse resultado e permanece sem acceptance
  record. Não se deve preencher retroativamente essa lacuna com a red team descrita aqui.
- **Completude semântica:** citações resolvidas e schemas verdes não provam que toda classificação dos
  catálogos massivos esteja correta, nem que o grafo contenha todos os acoplamentos.
- **Generalidade experimental:** os dois pilotos propostos podem testar os defeitos escolhidos, mas não
  provar utilidade universal do método para novos domínios ou custo de adaptação em outros alvos.

## 11. Decisão proposta

Submeter a **Opção A — Integrity Pack incremental** à aprovação, com a Opção B disponível somente para
escopo deliberadamente reduzido. Antes de qualquer implementação, congelar o protocolo experimental, as
predições e os controles. O valor esperado da v2 é tornar defeitos hoje verificados impossíveis de passar
silenciosamente e tornar a proveniência/replay auditáveis; nenhum desses benefícios é apresentado como já
obtido.
