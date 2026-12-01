# Planejamento de próximos passos para ITP/TUPI

- **Data:** 2026-11-27.
- **Status:** proposta de planejamento; não é ADR nem roadmap formalmente aprovado.
- **Escopo deste documento:** fechamento limitado do `petrobrasbr-exp/tupi#90`, estudo da base de clientes e marcos para decisões posteriores. Não inclui execução do estudo, implementação ou escolha de uma nova API.

## 1. Fontes e níveis de evidência

- **Fato da conversa:** posição registrada em `/tgdesenv/src/proj0/u4w7/.orquestra/pipeline/conversa-rodrigo-itp-tupi-20261127.txt`, lida integralmente. Mensagens nomeadas são de Rodrigo Coacci, autor das bibliotecas; mensagens sem nome são de Thiago. A própria fonte registra que as direções discutidas não constituem decisão formal em ADR.
- **Fato desta sessão:** informações sobre `tupi#90`, `itp#89` e os findings de review fornecidas no briefing desta sessão. Não foram revalidadas para a produção deste documento.
- **Proposta:** critérios de execução, medidas, amostragem, entregáveis e governança detalhados abaixo são propostas deste planejamento, salvo quando atribuídos explicitamente à conversa.
- **Documento companheiro:** `/tgdesenv/src/proj0/u4w7/src/itp/docs/referencia-arquitetura-itp-tupi.md`. A arquitetura atual e sua justificativa permanecem nele; aqui ficam somente decisões futuras, dependências e próximos passos.

## 2. Objetivo e premissas

O objetivo imediato é concluir o trabalho já aberto sem ampliar seu escopo e transformar a direção discutida com o autor em um estudo mensurável da base de clientes. Decisões de longo prazo ficam condicionadas às evidências desse estudo e à decisão do grupo de arquitetura sobre o formato.

### Premissas oriundas da conversa

1. **Duas camadas devem coexistir:** uma camada simples para casos triviais e uma camada de baixo nível, “capo aberto”, para controle e performance.
2. **A TUPI não deve ser expandida para cobrir casos complexos.** Ela historicamente acumulou funcionalidades e estados ao tentar atender além do escopo simples.
3. **A guideline decisiva é: “caso ficou complicado, mude de camada”.** A camada simples deve ter escopo funcional fixo e limitado, não mecanismos para escapar desse limite.
4. **Batch mode e iteradores de segmento pertencem ao baixo nível.** Não devem ser usados como argumento para transformar a camada simples em uma nova API geral.
5. **Segment cache/read-ahead pode continuar na TUPI.** Um equivalente na ITP, se vier a existir, deve ser uma API opcional com objeto de estado independente; não deve introduzir estado escondido no núcleo. O problema apontado pelo autor não é a existência de estado em si, mas muito estado mutável, disjunto e compartilhado.
6. **APIs novas dependem da decisão sobre o formato.** Criar agora uma substituta de alto nível pode gerar trabalho descartável se o grupo de arquitetura decidir substituir o formato ITP.

A expressão “99%” ou “99,9%” usada na conversa representa a intenção de atender a grande maioria dos casos triviais com um desenho mínimo. Ela não é uma cobertura medida nem uma meta validada.

## 3. Horizonte imediato: concluir `tupi#90` sem ampliar o PR

Segundo os fatos desta sessão, o PR introduz segment cache LRU na TUPI. Seis findings do review foram analisados e submetidos a red team. A ordem proposta de resolução é:

1. **Tornar os testes novos visíveis no CI.** Os 11 testes novos não têm a tag `[REGULAR]`; por isso, o fluxo C do CI não os executa. Primeiro deve-se garantir que o CI efetivamente execute os testes que sustentam o PR.
2. **Sincronizar iterador e cache, com ownership e drain explícitos.** O iterador não sincroniza o cache em leitura random de dados que não são pipe nem online. O close também drena o cache depois do teste de estado. A correção deve explicitar a posse dos objetos e o momento válido do drain, em vez de acrescentar outro acoplamento implícito entre estados.
3. **Tornar o cleanup pós-erro idempotente.** Um segmento retido após erro exige ownership explícito e cleanup idempotente para impedir double free. Esse contrato precisa ser verificável pelos testes de erro, não apenas pela inspeção do caminho feliz.
4. **Trocar `FAIL` por `FAIL_CHECK` no destrutor.** O ajuste evita que uma falha durante destruição seja tratada como falha fatal do teste, preservando a finalidade do destrutor.
5. **Isolar as fixtures no caminho CTest paralelo.** As fixtures compartilhadas foram identificadas como problema somente nesse caminho. A correção deve ser proporcional: independência onde o paralelismo do CTest a exige, sem reescrita ampla e desnecessária das demais fixtures.

Como critério de fechamento, propõe-se exigir evidência de que os testes novos rodam no CI, de que os cenários random não-pipe/não-online estão cobertos e de que drain, cleanup pós-erro e destruição não introduzem double free ou dependência acidental de execução serial.

**Fora do escopo do PR:** o leak pré-existente atribuído à ITP nesta sessão deve ser registrado e investigado separadamente, com reprodução e correção próprias. Ele não deve ser misturado ao `tupi#90`, pois isso ampliaria a superfície de revisão e dificultaria atribuir regressões.

### Processo para PRs obsoletos

O `petrobrasbr-exp/itp#89` foi fechado por obsolescência após a introdução de batch mode, conforme fato desta sessão. Na conversa, o próprio autor pediu que fechamentos nessa situação passem a incluir comentário explicando o motivo. A regra operacional é: ao fechar um PR obsoleto, registrar qual mudança o tornou obsoleto e apontar a substituição quando ela existir.

## 4. Próximo passo: plano de estudo da base de clientes

Na conversa, Thiago propôs identificar o padrão de acesso dos “99,9%” e podar o desenho até um mínimo; Rodrigo respondeu favoravelmente. Isso registra concordância com a realização do levantamento, não aprovação formal de uma API, de um roadmap ou de um percentual de cobertura.

**Este plano ainda não foi executado.** O objetivo é medir casos de uso antes de propor qualquer API nova.

### 4.1 Perguntas que o estudo deve responder

1. Quais produtos e aplicações usam somente TUPI, somente ITP ou ambas, em produção e em desenvolvimento?
2. Qual é o denominador deduplicado de clientes reais, separando produtos, checkouts, versões antigas, código gerado e testes?
3. Quais casos de uso concretos cada cliente implementa: leitura/escrita sequencial traço a traço, batch mode, acesso random, navegação por partição/segmento, pipe, online, manipulação de descritor/header ou combinação desses padrões?
4. Por que clientes que começam na TUPI também acessam a ITP: falta de funcionalidade, necessidade de performance, manipulação genérica de descritor/header, código legado ou outra razão demonstrável?
5. Quais padrões são realmente triviais e recorrentes o bastante para compor o núcleo mínimo da camada simples?
6. Quais casos devem permanecer explicitamente na camada baixa, e qual é a justificativa de exclusão de cada um?
7. Que cobertura um desenho mínimo alcançaria, tanto em número de clientes quanto em casos de uso, sem contar desconhecidos como cobertos?
8. Onde estão os pontos de maior acoplamento e custo de migração, incluindo pressupostos sobre formato, partições, segmentos e semântica de acesso?
9. Quais conclusões permanecem válidas nas alternativas de manter ou substituir o formato, e quais dependem dessa decisão?

### 4.2 Fontes e triangulação

| Fonte ou recurso | Uso proposto | Limite que deve ser declarado |
|---|---|---|
| `/tgadmin/build` | Identificar clientes e chamadas em produtos atualmente presentes na árvore de produção/build. | Presença no build não prova frequência de execução nem representa código ainda não implantado. |
| Comando `hound` | Encontrar clientes no GitLab interno, inclusive código de desenvolvimento ausente da árvore de produção. | Resultado textual precisa ser lido no contexto; um match de símbolo não é, por si, um caso de uso. |
| `orquestra-index_index_deps_query` | Obter dependências forward/reverse e blast radius estrutural de produtos como TUPI e ITP. | Dependência de build/include não demonstra chamada efetiva nem padrão de acesso. |
| Amostras representativas de código | Reconstruir fluxos reais, do entry point às chamadas ITP/TUPI, e classificar os casos de uso. | A amostra precisa declarar estratos, exclusões e o universo que não conseguiu cobrir. |

Os seguintes recursos foram confirmados no workspace e podem apoiar o estudo, sem que isso implique executá-los agora:

- `consumer-census`: `/tgdesenv/src/proj0/u4w7/src/lib-update-safety/skills/consumer-census/SKILL.md`, para busca de consumidores reais e impacto em biblioteca compartilhada;
- `major-library-update-safety`: `/tgdesenv/src/proj0/u4w7/src/lib-update-safety/skills/major-library-update-safety/SKILL.md`, para tratar risco de mudança em uma base com muitos consumidores;
- `domain-modeling`: `/u/u4w7/.config/opencode/skills/domain-modeling/SKILL.md`, para fixar a linguagem dos casos de uso e das guidelines de camada;
- `evidence-collector`: `/u/u4w7/.config/opencode/skills/evidence-collector/SKILL.md`, para manter rastreabilidade das fontes consultadas.

A triangulação é obrigatória: nenhuma fonte isolada deve ser apresentada como censo completo. Qualquer uso futuro de serviços externos ou comandos autenticados depende das permissões aplicáveis; ele não faz parte desta etapa documental.

### 4.3 Unidade de análise

A unidade principal deve ser o **caso de uso real de um produto**, não a ocorrência isolada de um símbolo. Cada registro deve conter, no mínimo:

- produto, aplicação ou entry point, linguagem e fonte onde foi encontrado;
- camada utilizada e trecho/cadeia de chamadas que comprova o acesso;
- modo de leitura/escrita e padrão de navegação;
- uso de TUPI, ITP ou ambas, com a razão evidenciada para eventual acesso direto à ITP;
- manipulação de descritor/header e demais necessidades que pressionam o encapsulamento;
- sensibilidade conhecida a performance e acoplamento ao formato;
- evidência usada na classificação, incertezas e distinção entre fato observado e inferência.

Símbolos e dependências funcionam como índices para localizar candidatos. A classificação só é concluída após ler o fluxo que dá significado àquelas chamadas.

### 4.4 Cobertura, amostragem e exclusões

Propõe-se o seguinte procedimento:

1. Formar o universo inicial pela união dos clientes encontrados nas fontes, deduplicando produtos, clones, versões e artefatos gerados.
2. Classificar primeiro os clientes de maior fan-out e os representantes de cada combinação de camada e padrão de acesso encontrada.
3. Amostrar cada estrato restante, mantendo representados produtos em C, C++, Fortran e demais linguagens efetivamente encontradas; não presumir a distribuição antes da medição.
4. Expandir a leitura quando surgir um novo padrão de acesso, uma nova causa de acesso direto à ITP ou divergência entre as fontes.
5. Registrar desconhecidos como **não classificados**, nunca como casos simples ou cobertos.

A cobertura deve ser publicada com denominador explícito: clientes classificados sobre clientes no universo de análise, além da cobertura de cada conjunto mínimo candidato. Se houver pesos por importância ou uso, sua origem deve ser auditável; não se deve inventar peso de execução a partir de contagem de matches.

São candidatos à exclusão do denominador principal: código da própria TUPI/ITP, testes e exemplos internos, código gerado, cópias vendored e versões substituídas. Toda exclusão deve ser listada com a razão. Código em desenvolvimento e clientes complexos não podem ser excluídos apenas porque contrariam o desenho desejado; devem entrar no universo ou aparecer como limitação explícita.

O estudo estará pronto para revisão quando todos os estratos identificados tiverem evidência, a taxa de novos padrões tiver se estabilizado nas últimas amostras e o resíduo desconhecido estiver quantificado. Não se fixa antecipadamente um percentual artificial de cobertura.

### 4.5 Medidas necessárias antes de propor API

- número deduplicado de clientes por categoria: somente TUPI, somente ITP e ambas;
- distribuição dos casos de uso e padrões de acesso, com fontes e incertezas;
- razões medidas para o vazamento de encapsulamento TUPI → ITP;
- cobertura e exclusões de um conjunto mínimo candidato, sem transformar o candidato em proposta de implementação;
- lista de casos que exigem a camada baixa e justificativa funcional para cada um;
- pontos de acoplamento ao formato e componentes de custo de migração;
- limitações de cobertura por fonte e tamanho do resíduo não classificado.

Os números mencionados na conversa — “200 e poucos” clientes TUPI e cerca de 190 que também usariam ITP — são apenas pistas para o estudo. O levantamento original não foi anexado; portanto, esses valores estão **[unverified]** e não devem ser reutilizados como denominador auditado.

### 4.6 Entregáveis e revisão

1. Protocolo do estudo, fontes consultadas e regras de deduplicação/exclusão.
2. Inventário de clientes com evidência e estado de classificação.
3. Catálogo de casos de uso reais, incluindo uma amostra representativa das cadeias de chamadas.
4. Matriz de cobertura do conjunto mínimo candidato, explicitando desconhecidos e casos excluídos.
5. Relatório de acoplamento, riscos de migração e guideline preliminar de escolha de camada.
6. Revisão com Rodrigo Coacci: validar a classificação dos casos, o corte trivial/complexo, as exclusões e a interpretação da cobertura. Essa revisão não deve ser apresentada como aprovação automática de uma nova API.

## 5. Marcos de decisão, não cronograma

Não há datas ou estimativas aprovadas. A sequência é definida por dependências de evidência:

- **Marco A — concluir `tupi#90`:** terminar somente as correções dentro do escopo do PR e comprovar que o CI executa os testes relevantes.
- **Marco B — concluir o levantamento:** publicar inventário, casos de uso e cobertura medida, com revisão do autor das bibliotecas.
- **Marco C — decidir o futuro do formato:** o grupo de arquitetura deve decidir se continua com ITP ou se substitui o formato antes que uma nova API de alto nível seja desenhada.
- **Marco D — escolher a direção da camada simples:** somente com A–C disponíveis, decidir entre manter a TUPI mínima, trocar o motor da ITP mantendo sua API ou criar uma nova API de alto nível — preferencialmente C++, conforme a preferência expressa pelo autor — restrita aos casos triviais cobertos pelo estudo.

| Decisão pendente | Evidência necessária | Quem decide | Estado |
|---|---|---|---|
| A. Aceitar o fechamento do escopo de `tupi#90` | Testes novos executados no CI; findings resolvidos; ownership/drain/cleanup cobertos; leak ITP separado | Mantenedor do PR | Em andamento, conforme fatos desta sessão |
| Leak pré-existente na ITP | Reprodução independente, diagnosis e evidência de correção fora do PR | Mantenedor da ITP | Pendente; fora de `tupi#90` |
| B. Validar o recorte mínimo derivado da base | Cobertura com denominador, catálogo de casos, exclusões e resíduo desconhecido | Mantenedor conduz; autor das bibliotecas revisa o recorte | Estudo aceito informalmente na conversa; não iniciado |
| Guideline de escolha entre camadas | Casos medidos e definição explícita de quando mudar de camada | Autor das bibliotecas e arquitetura | Pendente do Marco B |
| C. Continuar ou substituir o formato | Análise e decisão do grupo de arquitetura; acoplamentos medidos pelo estudo | Grupo de arquitetura | Em discussão; sem decisão formal registrada |
| D. Manter TUPI mínima, trocar motor da ITP ou criar nova API C++ | Marcos A–C, cobertura de casos triviais, viabilidade de compatibilidade e custo de migração | Autor das bibliotecas e arquitetura; mantenedor delimita a execução | Bloqueada principalmente pelo Marco C |

## 6. Opções e trade-offs

### Duas opções apresentadas pelo autor para uma mudança de formato

| Opção | Benefício potencial | Custo ou risco a avaliar |
|---|---|---|
| **1. Trocar o motor da ITP mantendo a API** | Preservar a API de baixo nível e reduzir mudanças nos clientes que já usam a camada “capo aberto”. | É preciso demonstrar compatibilidade semântica e de performance; manter a API não elimina o custo de validar clientes nem simplifica automaticamente a TUPI. |
| **2. Criar outra API no estilo TUPI somente para casos triviais** | Substituir gradualmente o alto nível por um desenho com escopo funcional limitado; o autor prefere C++ e redução do contato direto dos clientes simples com a ITP. | Exige migração, nova superfície de suporte e disciplina para não repetir a expansão da TUPI; começá-la antes da decisão de formato pode desperdiçar o trabalho. |

Como alternativa de continuidade, **manter a TUPI mínima** evita criar outra API e preserva investimentos existentes, mas mantém sua herança de complexidade e estados. Essa é uma síntese deste planejamento a partir da conversa, não uma terceira opção formalmente proposta pelo autor para troca de formato.

### Por que a camada alta agnóstica sobre o baixo nível foi rejeitada

Na conversa, Rodrigo rejeitou uma abstração alta genérica sobre qualquer baixo nível porque, em sua avaliação, generalização reduz o controle necessário sobre detalhes de performance. A alternativa defendida foi oferecer APIs bem pensadas, flexíveis e compostáveis, permitindo abstrações pequenas e específicas para cada problema.

Isso não impede que a **camada simples** seja genérica dentro de um recorte pequeno e trivial. O ponto rejeitado é prometer uma camada alta universal que preserve, ao mesmo tempo, simplicidade e controle fino de performance. Essa posição é atribuída ao autor; não é apresentada como impossibilidade técnica universal demonstrada por benchmark.

### Risco de iniciar uma API nova antes da decisão de formato

Uma API desenhada agora poderia incorporar conceitos do formato atual, exigir uma segunda migração ou criar abstrações inadequadas para o formato substituto. Por isso, o estudo de clientes deve medir necessidades sem antecipar o desenho, e a decisão de implementação deve esperar o Marco C.

## 7. Riscos e questões abertas

| Risco ou questão | Consequência | Tratamento proposto |
|---|---|---|
| Base grande e parcialmente desconhecida | Alterações podem quebrar clientes fora dos repositórios das bibliotecas | Censo multi-fonte, amostras por estratos e cobertura com denominador explícito |
| Vazamento de encapsulamento TUPI → ITP | Clientes aparentemente simples continuam acoplados ao baixo nível e ao formato | Medir as razões do acesso direto em cada caso; não presumir que todas sejam iguais |
| Custo de migração desconhecido | Uma nova API pode parecer atraente e ser inviável na prática | Mapear pontos de acoplamento e componentes de custo antes da proposta |
| Ausência de guideline de camada | A camada simples volta a absorver casos complexos | Formalizar “caso ficou complicado, mude de camada” com exemplos medidos |
| Escopo da camada simples | “Simples” pode virar flexibilidade ilimitada em vez de funcionalidade limitada | Fixar uma lista fechada de casos atendidos e justificar toda inclusão/exclusão |
| Viés das fontes e resíduo desconhecido | Cobertura alta aparente sem representatividade real | Publicar limitações, interseção das fontes e clientes não classificados |
| Documentação atual e direção futura | Recomendações antigas podem continuar incentivando expansão indevida | Revisar guidelines somente após o recorte ser validado, sem apresentar a direção como já aprovada |

## 8. Anti-objetivos explícitos

- Expandir a TUPI até cobrir todos os clientes e padrões de acesso.
- Introduzir mais estado mutável compartilhado ou escondido no núcleo da ITP/TUPI.
- Transformar o `tupi#90` em redesign arquitetural ou incorporar o leak pré-existente da ITP.
- Propor redesign, nomes ou assinaturas de API antes das medições e da decisão sobre o formato.
- Usar contagem de símbolos como substituto da análise de casos de uso reais.
- Tratar “99%” ou “99,9%” como cobertura comprovada.
- Assumir que as direções discutidas têm aprovação formal, cronograma ou compromisso de implementação.
- Apagar ou contornar casos complexos para melhorar artificialmente a cobertura da camada simples.
