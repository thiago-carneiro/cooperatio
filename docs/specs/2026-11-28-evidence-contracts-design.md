**Limitação:** especificação aprovada da Opção A para implementação futura; não relata código alterado, experimento executado nem resultados obtidos.

# Integrity Pack: contratos de evidência e célula de mapeamento v2

| Campo | Valor |
| --- | --- |
| Data da aprovação da decisão | 2026-11-28 |
| Decisão | Opção A — Integrity Pack incremental |
| Baseline do método | Cooperatio 0.7.2 |
| Estado | Especificação aprovada; implementação e experimento não iniciados |
| Destinos da futura célula/mapa | `/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/production-cell-mapeamento-v2/` e `/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/` |

## 1. Objetivo, fontes, baseline e não-objetivos

### 1.1 Objetivo

A Opção A deve elevar a integridade mecânica do Cooperatio e a completude substantiva da célula de mapeamento, por incrementos pequenos e testáveis. O trabalho persegue cinco resultados:

1. substituir decisões baseadas em prosa por medições nomeadas, com escopo e limites numéricos;
2. dar uma única identidade canônica a cada conteúdo e tornar a finalização convergente;
3. contratar handoffs, exclusões e dependências externas sem inventar identidade ou cobertura;
4. produzir um audit bundle que execute as validações sem os checkouts originais;
5. comparar old/new por defeitos capturados, falsos positivos, proveniência e cobertura, não por volume.

A especificação cobre core Cooperatio e célula v2 porque os defeitos vêm dos dois níveis. Alterar apenas a equipe preservaria bugs de parser, digest e globs; alterar apenas o core preservaria handoff, grafo externo e replay incompletos.

### 1.2 Fontes normativas e evidenciais

| ID | Fonte | Uso nesta especificação |
| --- | --- | --- |
| S1 | [/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/redteam-v1-relatorio.md](/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/redteam-v1-relatorio.md) | baseline, triagem consolidada, opções A/B/C e protocolo recomendado |
| S2 | [/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/redteam-v1/round1-triage.md](/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/redteam-v1/round1-triage.md) | distinções entre cobertura, freshness, HEAD/working, externos e replay |
| S3 | [/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/verificacao-round2.md](/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/verificacao-round2.md) | comportamento executado de digest, magnitude, owner exclusions, handoff, globs e mutantes |
| S4 | [/tgdesenv/src/proj0/u4w7/src/cooperatio/skills/cooperatio-teamwork/SKILL.md](/tgdesenv/src/proj0/u4w7/src/cooperatio/skills/cooperatio-teamwork/SKILL.md) | contratos, ownership, gates, estados, sensibilidade, exit codes e compatibilidade do scaffold |
| S5 | [/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/baseline-v1/metrics.json](/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/baseline-v1/metrics.json) | magnitudes congeladas e decomposição dos resultados v1 |
| S6 | [/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/preparo.md](/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/preparo.md) | origem e integridade dos 118 arquivos congelados |

Quando histórico de produção e baseline congelado divergirem, este documento usa explicitamente os rótulos **histórico bruto**, **baseline congelado**, **fixture/mutante** ou **predição**. Um número histórico nunca será apresentado como defeito ainda presente no baseline final.

### 1.3 Baseline factual

O baseline congelado contém 78 arquivos de cell e 40 de map, totalizando 118 arquivos verificados por SHA-256. Ele guarda resultados e metadados, não todos os blobs, checkouts e instrumentos necessários a replay isolado. As magnitudes principais são:

| Medida | Baseline congelado | Limite da interpretação |
| --- | ---: | --- |
| Mapas estruturados / guias | 10 / 10 | estado após correções históricas |
| Project identities elegíveis cobertas | 10 / 10 | cobertura do escopo declarado, não completude semântica global |
| Citações resolvidas | 2.422 / 2.422 | citações registradas, não auto-contenção |
| Claims verificadas | 4.460 / 4.460 | claims e fontes cobertas pelo checker |
| Public APIs | 1.755 | 1.753 HEAD + 2 working-tree de `tupi` |
| Objetos de state/ownership | 101 | volume, não validação dinâmica de ownership |
| Grafo | 27 nodes / 99 edges | parcial para providers sem project identity git, notadamente `pyitp` |
| Evidências de arestas | 108 | 36 include, 37 link e 26 symbol |
| Fontes com hash | 370 | metadados e revisões; não blobs autocontidos |
| Exclusões automáticas `not-library` | 3 | distintas de owner exclusions, então zero |
| Sensibilidade documental | 32 / 32 | zero mutantes de gates `d-*` |

O último validator registra 95 pass, 7 pending, 0 fail e exit 4. As pendências são cinco `p-declared`, uma `p-anonymity` e `d-review-findings` sem resultado. Não existe acceptance record nem revisão independente executada no baseline. O assembly manifest contém 7 current, 31 stale e 2 pending; esses 31 stale representam freshness de integração, não prova de 31 mapas semanticamente desatualizados.

Os fatos mecânicos adicionais são:

- oito das 370 fontes são non-UTF-8 e divergem entre `source_digest` e a política validator/assembly;
- magnitude textual muda o veredito conforme a ordem e omite medições posteriores;
- uma exclusão real passa com owner decision `open` ou `decided` sem `covers`;
- o glob externo existente produz falso pending por falha de expansão;
- o replay isolado falha por instrumentos e fontes ausentes;
- `pyitp` tem zero arestas para seus dois imports estáticos reais relevantes;
- 32 evidências auxiliares têm hash e uso verificado, mas não handoff schema e reconciliação contratados.

### 1.4 Não-objetivos

Esta etapa **não** deve:

- usar mais prosa, mais APIs, mais evidências ou maior contagem de findings como melhoria por si só;
- executar ou prometer consumer census de produção fora dos roots declarados;
- provar runtime correctness, ABI, concorrência, desempenho ou comportamento dinâmico fora do static mapping;
- alegar completude dinâmica de consumers ou dependências;
- provar eliminação de todo viés de modelo, revisor ou owner;
- reescrever o método em big bang ou alterar v1 para fabricar um baseline melhor;
- preencher retroativamente revisão, `d-review-findings` ou aceite do baseline v1;
- fazer commits, push, publicação, comandos `gh` ou qualquer operação remota;
- criar arestas por semelhança de nomes, fake hashes ou versões externas fictícias.

## 2. Decisão aprovada e alternativas rejeitadas

### 2.1 Opção A — Integrity Pack incremental

A decisão aprovada é evoluir core e cell com testes de comportamento antes de cada patch, preservando compatibilidade explícita e separando fases verificáveis. O pacote completo inclui:

- **core:** structured domain results, canonical digest, external globs, convergência e domain sensitivity;
- **cell v2:** handoffs, external providers, coverage por owner decision, done por pacote completo, métricas por proveniência e replay autocontido;
- **avaliação:** piloto old/new antes da equipe completa e rerodada nos mesmos dez alvos elegíveis.

As fases A1/A2/A3 da Seção 8 decompõem a execução; não transformam a decisão em três opções nem autorizam anunciar o Integrity Pack completo quando apenas uma fase estiver pronta.

### 2.2 Por que B não atende

A Opção B corrigiria somente parser, digest, globs e domain mutants. Ela reduziria defeitos instrumentais, mas deixaria fora:

- external provider identity e as arestas honestas de `pyitp`;
- handoff evidence e reconciliação mapper→handoff→graph;
- owner exclusion válida, done por artefato completo e projeções com owner único;
- separação estruturada de HEAD/working;
- audit bundle e replay isolado.

B só seria aceitável como redução deliberada de escopo, com essas dívidas declaradas como não resolvidas. Não é a decisão desta especificação.

### 2.3 Por que C não atende

A Opção C acrescentaria papéis, checklists e handoffs sem alterar o core. Continuaria possível:

- obter vereditos diferentes pela ordem de `magnitude`;
- ter digests diferentes para o mesmo conteúdo;
- transformar globs existentes em falsos pendings;
- declarar sensibilidade sem executar mutantes de domínio.

Além disso, mudanças apenas na equipe não dão base causal para atribuir melhorias ao método ou à nova divisão de trabalho. C fica rejeitada.

## 3. Arquitetura alvo e compatibilidade

### 3.1 Separação de responsabilidades

| Nível | Responsabilidades | Não pode delegar à prosa |
| --- | --- | --- |
| Core Cooperatio | formato `domain-result`, canonical digest, path resolution, reconciliação final, domain sensitivity e compatibilidade | seleção de medidas, identidade de conteúdo, existência, freshness e convergência |
| Célula v2 | contratos específicos de mapeamento, escopo estático, external providers, handoffs, coverage, proveniência e audit bundle | atribuição de evidências, owner decisions, hashes e cobertura declarada |
| Independent reviewer | aplicação da rubrica congelada aos artefatos brutos e emissão de findings | substituição de owner acceptance ou prova de ausência de viés |
| Owner/usuário | acceptance final e decisões humanas registradas | aceite automático derivado de validator exit 0 |

O core fornece mecanismos genéricos. A célula define quais `name`, `unit`, `scope` e `comparison` cada gate exige. O validator não deve conhecer semântica de APIs sísmicas; os checkers da célula emitem os measurement objects e o core os verifica mecanicamente.

### 3.2 `domain-result` formato 2

#### 3.2.1 Forma e semântica

O novo resultado usa `format_version: "2"` e uma lista `measurements`. Cada objeto contém obrigatoriamente:

| Campo | Tipo | Regra |
| --- | --- | --- |
| `name` | string | nome canônico estável dentro da gate; comparação exata, case-sensitive |
| `value` | JSON number finito | valor medido; nunca extraído de `magnitude` |
| `unit` | string | unidade canônica, por exemplo `edge`, `identity` ou `citation` |
| `scope` | string | escopo canônico; mesmo nome em outro escopo não satisfaz a assertion |
| `comparison` | object, opcional | `operator` e `value` numérico finito quando a medida sustenta uma pass/fail assertion |

Operadores permitidos: `eq`, `ne`, `lt`, `lte`, `gt`, `gte`. Uma medição sem `comparison` é informativa e não pode, sozinha, fazer uma gate passar. Uma gate declara fora do resultado o conjunto obrigatório de pares `(name, scope)`, unidades, operadores e limites numéricos. Duplicatas de `(name, scope)`, unit incompatível ou campo obrigatório ausente são `tool-failure`.

Exemplo ilustrativo, não um resultado produzido:

```json
{
  "format_version": "2",
  "gate": "d-dependency-evidence",
  "magnitude": "99/99 supported edges; 0 unsupported; 0 reversed",
  "limit": "0 unsupported edges; 0 reversed edges",
  "measurements": [
    {
      "name": "supported_edges",
      "value": 99,
      "unit": "edge",
      "scope": "declared-static-dependencies",
      "comparison": {"operator": "eq", "value": 99}
    },
    {
      "name": "unsupported_edges",
      "value": 0,
      "unit": "edge",
      "scope": "declared-static-dependencies",
      "comparison": {"operator": "lte", "value": 0}
    },
    {
      "name": "reversed_edges",
      "value": 0,
      "unit": "edge",
      "scope": "declared-static-dependencies",
      "comparison": {"operator": "lte", "value": 0}
    }
  ],
  "result": "pass",
  "inputs": [
    {"path": "dependencias/dependency-graph.json", "sha256": "0123456789abcdef0123456789abcdef0123456789abcdef0123456789abcdef"}
  ]
}
```

O hash acima é apenas um valor sintaticamente válido de exemplo, não o digest de um arquivo real. Fixtures executáveis devem calculá-lo pela política canônica.

`magnitude` e `limit` podem permanecer como texto curto para humanos. Em formato 2 são **derivative generator output**, calculados dos objetos estruturados, nunca entrada do checker para decidir pass/fail. O validator não lê números desses campos. Se o texto derivado divergir visualmente dos dados, os dados estruturados prevalecem e a divergência do generator deve ser corrigida; isso não autoriza editar o texto para mudar o veredito.

#### 3.2.2 Ordem de avaliação

A avaliação deve obedecer a duas precedências explícitas:

1. **scope first:** selecionar exatamente os pares `(name, scope)` exigidos pela gate antes de qualquer comparação. Uma contagem de escopo, como `99/99`, nunca responde por `unsupported_edges` ou `reversed_edges`.
2. **failure first:** schema inválido, medida obrigatória ausente, unit errada, comparison quebrada ou input stale impede `pass`, independentemente de quantas medidas válidas apareçam antes. Falha mecânica não se converte em fallback textual.

Numeric limit é sempre o campo numérico de `comparison`, confrontado com `value`; nenhum regex de primeiro número participa da decisão. O resultado agregado só pode ser `pass` quando todas as assertions obrigatórias passarem e a freshness dos inputs for válida.

Os testes de contrato mínimos são:

| Caso | Resultado exigido no formato 2 |
| --- | --- |
| `scope: 99/99` antes de `unsupported=0` e `reversed=0` | pass somente se as três assertions nomeadas passarem; a contagem de escopo não é usada como unsupported |
| `unsupported=0`, `reversed=7` e `scope=99/99`, nessa ordem | fail por `reversed`, qualquer que seja a ordem da lista |
| mesmo `name` com outro `scope` | a medida obrigatória continua ausente; tool-failure, nunca match parcial |
| uma única medida válida em gate que exige três | tool-failure pelas duas ausências, sem fallback para `magnitude` |
| boundary `value=0` com `lte=0` | pass para essa assertion; `value=1` falha |
| `value` ou comparison limit não numérico/finito | tool-failure de schema; não parse de texto |
| texto humano editado sem alterar `measurements` | nenhuma mudança de veredito; generator divergente é defeito separado |

#### 3.2.3 Compatibilidade

- O formato legado `contract_version: "1"` com `magnitude` string continua aceito pelo validator atualizado pelo caminho **legacy**, para não reescrever nem invalidar outputs v1 por mudança de formato.
- Resultados legados não recebem os novos claims de order independence, scope-aware comparison ou detecção de medida ausente. O relatório deve rotulá-los `legacy-textual`, sem apresentar essas garantias.
- Um documento formato 2 nunca cai silenciosamente no parser legado. Schema ou assertion incompleta produz `tool-failure`.
- O scaffold v2 emite exclusivamente formato 2. O código v1 preservado no old-skill snapshot pode continuar lendo resultados v1; não se exige que o código antigo entenda formato 2.
- Baseline v1 e old-skill snapshot não são reescritos para convergir hashes ou schemas. Uma eventual auditoria histórica usa os instrumentos e políticas identificados no snapshot histórico.

### 3.3 Canonical digest único

Deve existir um único módulo/material de content identity, distribuído pelo scaffold e importado por validator, checkers e engine. Não serão mantidas três implementações equivalentes copiadas. O módulo expõe também o identificador da política para manifests e audit bundles.

A política canônica é:

1. ler os bytes do arquivo;
2. tentar UTF-8 estrito com remoção de um BOM inicial (`utf-8-sig`);
3. para texto UTF-8 válido, normalizar `CRLF` e `CR` para `LF`, codificar em UTF-8 e calcular SHA-256;
4. para non-UTF-8, calcular SHA-256 dos **bytes crus**, sem Latin-1 round-trip, remoção de BOM ou newline normalization;
5. registrar o policy id junto ao digest em novos manifests/bundles.

A mutação de regressão deve reproduzir, no código antigo, as **8/370 divergências** entre `source_digest` e a política validator/assembly. Depois da correção, os três consumidores devem produzir digest idêntico em **370/370** fontes. As oito non-UTF-8 são obrigatórias na suíte; BOM, CRLF, CR e UTF-8 comum também têm fixtures próprias.

Não se exige que todos os hashes antigos permaneçam iguais. Espera-se que os snapshots das oito fontes mudem ao adotar a política canônica. A gate mede convergência entre componentes e identidade por file revision; não conservação cega de hashes históricos. O baseline congelado mantém seus hashes originais como evidência histórica.

### 3.4 `resolve_patterns` e globs externos

A resolução nova deve:

- aceitar somente paths/globs explicitamente declarados no artifact graph;
- expandir literal e glob pelo mesmo algoritmo, inclusive quando começam por `../`;
- substituir `{version}` antes da resolução;
- restringir expansões externas a external roots declaradas no layout/contrato, sem transformar a parent directory inteira em área de leitura;
- rejeitar absolute paths não contratados, escapes por `..` ou symlink e matches fora da root autorizada;
- expandir apenas o padrão declarado, sem varredura descoberta de projetos nem busca recursiva adicional;
- retornar somente arquivos, deduplicar e ordenar deterministicamente por identificador POSIX estável;
- deixar path realmente ausente sem match, para que `p-declared` reporte pending/fail apropriado.

Existência e aceite são dimensões separadas. Um arquivo `proposed` existente não é `not yet produced`, mas também não vira `accepted` automaticamente. O bug de path não será corrigido promovendo artefatos nem apagando `proposed`.

O teste obrigatório **false pending** usa glob externo para dez mapas e dez guias existentes: antes deve reproduzir o falso pending; depois deve resolvê-los, mantendo um literal ausente como pending. Testes adicionais cobrem glob externo ausente, literal existente, symlink escape e root não autorizada.

### 3.5 Convergência da finalização

A finalização é um loop explícito, não uma sequência informal de reemissões:

1. rebuild dos domain results cujos inputs mudaram;
2. rebuild/refresh do assembly manifest depois desses resultados;
3. rerun completo do validator;
4. fingerprint de domain results, manifest, relatório e exit code;
5. repetição apenas se algum generator escreveu ou algum fingerprint mudou.

Há convergência quando um ciclo completo não altera nenhum fingerprint e os estados são idênticos aos do ciclo anterior. O máximo de iterações é uma named constant configurada no layout/canon, com default **3**; toda execução registra o valor efetivo. **[hypothesis]** Três ciclos permitem emissão, remontagem e confirmação estável sem transformar reprocessing em loop indefinido; o valor é um limite operacional a validar no piloto, não uma magnitude medida do baseline. Um fingerprint que oscila entre estados já vistos ou a ausência de convergência no limite é tool failure alta, exit 2, com o ciclo e os arquivos divergentes. Não se escolhe o melhor ciclo nem se esconde a oscilação.

Convergência não significa aprovação. Um estado estável com fail/pending conserva o exit code correspondente: 1 para high/blocking notes, 4 para pendências não aceitas e 2 para tool failure; exit 0 somente sob as regras já contratadas.

O relatório final apresenta quatro dimensões sem fundi-las:

| Dimensão | Estados |
| --- | --- |
| Existência | `present`, `missing` |
| Freshness | `current`, `stale`, `pending` |
| Promoção | `proposed`, `accepted` |
| Medição | `pass`, `fail`, `pending`, `tool-failure` |

`stale` continua significando divergência de freshness, não mapa semanticamente velho. `proposed` não implica ausência, e `current` não implica owner acceptance.

### 3.6 Domain mutantes vivos

Antes do aceite, cada gate `d-*` deve ter pelo menos um mutante executado e capturado pelo checker que mede essa gate. O relatório contratado `domain-sensitivity.json` registra, por mutante: id, gate, fixture de origem e seu hash, alteração, checker/comando, defeito esperado, exit/result esperado e observado, evidências e hashes dos outputs. Um baseline válido deve passar imediatamente antes de cada mutação.

A suíte inicial inclui, no mínimo:

| Mutante | Gate principal | Resultado exigido |
| --- | --- | --- |
| guide missing | `d-coverage` | fail; mapper não pode declarar done |
| generated reference fora do HEAD declarado | `d-citation-resolution` | fail; somente working explicitamente permitida tem outro tratamento |
| ID duplicado | gate do artifact correspondente e/ou `d-dependency-evidence` | fail, sem first-wins |
| magnitude unitária: apenas uma medida para gate com várias assertions | gate do domain result afetado | tool-failure/fail por medidas obrigatórias ausentes |
| digest non-UTF-8 divergente | freshness da gate que consome o snapshot/input | fail/stale antes da unificação; convergência após |
| owner exclusion indevida sem decision final/covers | `d-coverage` | fail |
| unsupported ou reversed edge | `d-dependency-evidence` | fail |
| diagrama sem nó presente no grafo | `d-diagram-consistency` | fail |
| nota high/blocking aberta sem cobertura | `d-review-findings` | fail |
| campo desconhecido em schema fechado | `d-schema-validation` | fail |

A lista final deve cobrir todas as gates `d-*` declaradas na célula; a tabela não reduz essa obrigação às dez linhas. Mutante escaped, não executado ou instrument failure impede o claim de domain sensitivity e bloqueia o aceite. Os 32 mutantes documentais continuam válidos em seu escopo, mas não contam como domain mutants.

## 4. Célula de mapeamento v2

### 4.1 Destinos, scaffold e preservação

O scaffold atualizado deve gerar uma nova célula em:

[/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/production-cell-mapeamento-v2/](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/production-cell-mapeamento-v2/)

Todos os findings e outputs do mapa v2 devem ficar em:

[/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/)

O `layout.json` usa `version-label: "v2"` e paths `../mapeamento/{version}/...`. O scaffold conserva sua regra de recusar overwrite: destino já existente causa erro antes de qualquer escrita. Não há merge automático com outra célula.

As árvores v1 e backups existentes são preservados integralmente. Em particular, não se editam os conteúdos congelados em [/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/baseline-v1/](/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/baseline-v1/) nem o mapa/célula v1 de origem para produzir v2.

### 4.2 Done do mapper e handoff antecipado

Um mapper só pode declarar done para um target quando tiver, reconciliados pelo checker comum local:

1. structured map;
2. guide completo;
3. catálogo local de evidências do target.

Catálogo aqui é o catálogo local de evidências, com ids, citações, revisões/modos, hashes e consumo previsto; não é uma projeção global disfarçada. Arquivo salvo não basta. Mapa sem guia, guia sem catálogo ou IDs não reconciliados mantém o handoff pendente/failed.

O early handoff ocorre antes de dependency analyst e integrator. O checker local não escreve projeções compartilhadas nem altera outputs de outros papéis. A verificação global final continua obrigatória e não é substituída pelo early checker.

O integrator é o único owner das projeções globais emitidas: public API catalog, state/ownership global, grafo final, diagramas, consolidado e assembly manifest. O dependency analyst produz análise e handoffs contratados, não uma segunda versão concorrente do grafo global.

### 4.3 External provider contract

Cada node usa uma identity fechada e discriminada:

| Identity | Campos obrigatórios | Regra de proveniência |
| --- | --- | --- |
| `project` | `project_id`, `library_id`, `root_commit` | `root_commit` com 40 hex reais, revisão declarada |
| `external_package` | `package_id`, `package_version`, `version_evidence` | `root_commit` ausente; package id canônico; versão/evidência podem ser `unknown` |

Em `external_package`, `root_commit` é proibido, não preenchido com zero, hash de nome ou commit do consumer. `package_version` e `version_evidence` devem usar `unknown` quando não houver prova, sem inferência pela máquina ou pelo nome. Um internal `project` não usa os campos de external package.

O contrato de arestas admite evidência estática real e explícita. Além de `include`, `link` e `symbol`, v2 pode usar `import` para imports estáticos de linguagens como Python. Cada aresta mantém consumer→provider, escopo e evidence refs resolvidas.

Para `pyitp`, o resultado mínimo honesto é:

- `pyitp → external:itp-bindings`, sustentada pelo import/binding real;
- `pyitp → external:numpy`, sustentada pelo import real;
- **nenhuma** aresta `pyitp → itp` local baseada apenas em nome ou intenção.

O grafo publica seu `analysis_scope`: roots, artifacts e classes de imports analisados. Ele cobre static imports reais no escopo declarado; não afirma completude dinâmica, consumers externos ou blast radius global. Fan-in/fan-out permanecem parciais quando externos desconhecidos estiverem fora desse escopo.

### 4.4 Coverage e owner decisions

A `d-coverage` deve consumir semanticamente a última owner decision por nome, não apenas incluir o ledger entre os hashes.

Os dois braços são obrigatórios:

1. **zero exclusões + `production-exclusions: open`:** passa em `d-coverage` quando todos os targets estão accounted. Não há exclusão aguardando autorização. O aceite final pode exigir separadamente o fechamento da decision.
2. **target elegível real `excluded-by-owner` sem mapa:** falha se a decision estiver `open`, ausente, ou `decided` sem `covers` contendo exatamente sua `library_id`.

Uma exclusão válida exige decision final `production-exclusions: decided` e cobertura explícita do target. Exclusões automáticas `not-library` permanecem categoria distinta e seguem justificativa de escopo/exportação própria.

### 4.5 Handoff evidence contratado

O handoff deixa de ser um Python auxiliar lateral e passa a ser JSON schema-validated, listado em `03-artifacts.json`, no layout, nos domain inputs e no manifest. Se houver generator, ele pertence à célula, tem owner, hash e contrato; o handoff entre papéis é o JSON, não o módulo Python.

Cada registro contém pelo menos handoff/version id, producer/owner, `library_id`, checkout ou external package identity, revisão/modo, evidence id, citation/symbol, canonical digest, scope e consumers declarados. Todos os outputs ficam sob o mapa v2.

A reconciliação é bidirecional:

1. **mapper ↔ handoff:** todo custom evidence id declarado pelo mapper aparece no handoff com os mesmos atributos e hash; todo registro do handoff tem mapper de origem. Symmetric differences não explicadas falham.
2. **handoff ↔ grafo:** toda evidência custom consumida pelo grafo existe no handoff, com atributos/hash coincidentes; todo registro do handoff indica os edge/artifact consumers ou estado `unused` com razão explícita. Evidência inventada pelo grafo ou handoff órfão sem classificação falha.

A regra não exige que toda evidência auxiliar seja duplicada no `evidence_refs` raiz de todos os mapas. Exige atribuição, proveniência e reconciliação explícitas dos conjuntos efetivamente declarados e usados.

### 4.6 Métricas HEAD e working

Os catálogos de API publicam, por target e por projeção global, campos distintos:

```json
{
  "head": 258,
  "working_delta": 2
}
```

`head` mede apenas a revisão declarada. `working_delta` mede o delta explicitamente permitido e identificado pelos evidence records. Um campo derivado combinado, se existir, deve ser emitido pelo generator, ter nome provenientemente explícito e ser recalculado pelo checker; nunca será apresentado como se fosse somente HEAD.

A referência de regressão é `tupi`: 258 HEAD + 2 working, e global 1.753 HEAD + 2 working. Totais de v2 podem variar se a revisão ou escopo mudar, mas a decomposição não pode desaparecer. Fontes working fora da allowlist falham; source generators não podem atualizar HEAD silenciosamente para incluí-las.

### 4.7 Self-contained audit bundle e replay

O audit bundle é um artifact versionado sob o mapa v2 e contém:

- cada fonte necessária dos `source-snapshots`, como regular file, nunca symlink ou link para saída;
- helpers, generators e checkers necessários;
- schemas/contracts e configuração de gates;
- manifest com file identity, revision/mode, canonical digest, bytes e bundle path de cada item;
- path resolver e declaração das roots lógicas;
- entrypoint/documentação de replay e hashes dos próprios instrumentos.

#### Congelamento das fontes

- Fonte HEAD é extraída por `git show <root_commit>:<path>` da revisão registrada, não pela working tree fortuita.
- Fonte working só entra quando explicitamente permitida; seu registro marca `mode: "working"`, o delta e o checkout/revisão de base.
- Cada conteúdo é congelado por file identity + revision/mode. O bundle não referencia a versão atual nem saídas regeneráveis externas.
- O tamanho real em bytes é medido antes da cópia e registrado no preflight/manifest. Estouro de budget configurado aborta antes de copiar, sem truncamento.
- Não se clona checkout inteiro e não se copiam caches, builds, scratch ou massas não referenciadas. Somente as fontes necessárias às validações entram, cada uma com seu digest correto.

#### Replay isolado

O teste copia somente o bundle para uma área isolada e executa as validações com roots resolvidas exclusivamente dentro dela. Deve:

- recusar qualquer path que escape do bundle;
- não consultar implicitamente os checkouts originais, `/up21`, tmp auxiliar ou outputs externos;
- recalcular todos os hashes e os mesmos vereditos esperados;
- terminar exit 0 para o bundle válido;
- falhar ruidosamente no controle negativo em que uma fonte/instrumento é removido, sem fallback ao original.

Logs do replay incluem bundle digest, isolated root, command manifest, exit codes e outputs. Só depois desse teste a célula pode afirmar replay autocontido; SHA-256 sem blobs não recebe esse claim.

## 5. Contratos mínimos adicionados ou alterados

A implementação deve atualizar o artifact graph e os schemas antes de consumir os novos artefatos. O conjunto mínimo é:

| Contrato/artifact | Mudança obrigatória |
| --- | --- |
| `domain-result.schema.json` | dual version explícita; formato 2 estruturado e legacy identificado |
| content identity material | módulo único, policy id e testes de corpus |
| layout/path roots | external roots declaradas, version label v2 e max finalization iterations |
| `domain-sensitivity.schema.json` e resultado | mutante vivo por `d-*`, baseline anterior válido e evidências |
| dependency graph schema | identity `project`/`external_package`, `import`, analysis scope e unknowns honestos |
| mapper local evidence catalog | pacote mínimo mapa+guia+catálogo e revisões/modos |
| evidence handoff schema | relações mapper↔handoff↔graph, atribuição e canonical hashes |
| API catalog schema | `head` e `working_delta` separados |
| owner coverage | leitura semântica de decisions/covers e dois braços de teste |
| audit bundle manifest | blobs, instrumentos, path resolver, bytes, policy ids e replay record |
| scaffold | destino v2, recusa de overwrite e nenhuma escrita em v1 |

Todo contrato fechado rejeita unknown fields e tem exemplo válido, exemplo ambíguo inválido e teste de falta de campo. IDs duplicados nunca usam first-wins/last-wins silencioso.

## 6. Critérios estruturais e não métricos de volume

O sucesso é definido pelas propriedades abaixo:

- ausência de falsos matches e falsos pendings nos fixtures;
- zero dependência falsa `pyitp → itp` local;
- cobertura 10/10 no escopo final elegível;
- toda citação registrada no estado final resolvida;
- revisões e modos explicitamente separados;
- sources e instrumentos suficientes para replay;
- estados convergentes sem apagamento de pending/fail;
- revisão independente aplicada ao material bruto;
- acceptance exclusivamente do usuário.

Não há meta de aumentar 1.755 APIs, 99 edges, 108 evidence refs ou o tamanho dos documentos. Novas fontes podem alterar esses números; o relatório explica a variação sem tratá-la como ganho automático.

## 7. Predição experimental registrada antes da implementação

O bloco seguinte é a predição normativa. Ele deve ser copiado, sem alteração de conteúdo, para o header do script de avaliação antes da primeira alteração de código. Se a hipótese mudar, cria-se novo prediction id e preserva-se este; não se reescreve a predição depois dos resultados.

```text
PREDICTION integrity-pack-v2-2026-11-28
LIMITATION: designed experiment; no implementation or run has occurred.
OLD: the old core/cell exhibits the selected defects on the contracted fixtures.
NEW: v2 rejects those defects, preserves valid-scope coverage, and introduces no
false pyitp->local-itp edge, lost eligible target, or legacy regression beyond
the explicitly versioned digest/format changes.
PILOT: two scenarios, five independent repetitions per arm, alternating order.
P1 structured measurements reject missing names, wrong scopes, numeric-limit
failures and order-dependent textual contradictions.
P2 the old digest probe diverges on 8/370 sources; v2 agrees on 370/370 across
validator, mapping checker, and assembly, without requiring old hash equality.
P3 existing external globs cause false pending in old and resolve in v2; truly
missing paths remain pending/failing.
P4 missing guide, non-HEAD generated reference, duplicate id, unit magnitude,
non-UTF8 digest, and invalid owner exclusion are caught by their live d-gates.
P5 v2 emits at least two evidenced static-import edges from pyitp to
external:itp-bindings and external:numpy, and no pyitp->local-itp edge.
P6 the self-contained bundle replays to exit 0 without original checkouts;
removing a required frozen input fails without external fallback.
P7 zero exclusions plus open production-exclusions passes d-coverage; a real
excluded target without decided coverage fails.
P8 full v2 converges finalization and retains 10/10 eligible coverage and all
final declared citations resolved; counts may change only through new sources.
REJECT improvement if v2 only adds prose/APIs, keeps seeded false negatives,
adds false positives on valid fixtures, loses coverage, or needs original roots.
DURATION/TOKENS: describe effort and dispersion; never claim a speedup.
```

A avaliação também deve registrar no script, junto às fixtures, a answer key e os resultados esperados por run. O header não será usado como resultado: a saída compara a predição às medições efetivas.

## 8. Sequência de implementação TDD

### 8.1 Regra comum

Cada behavior segue o ciclo:

1. escrever teste pequeno que falhe no código antigo pela razão prevista;
2. executar e guardar o failure output antes do patch;
3. aplicar o menor patch que satisfaz o behavior;
4. repetir o teste, os testes vizinhos e toda a suíte legada;
5. executar enforcer nos arquivos Python alterados;
6. registrar diff, comandos, exit codes e qualquer mudança intencional de digest/schema;
7. só então iniciar o próximo behavior.

Uma falha vermelha pelo motivo errado — import quebrado, fixture inválida ou typo — não prova a regressão pretendida. Não se altera o teste para acompanhar implementação sem revisitar a predição e a causa. Não há reescrita big bang.

### 8.2 A0 — congelamento e protocolo, antes do código

- preservar os 118 arquivos e o manifest do baseline v1;
- registrar a cópia e o manifest do old-skill snapshot antes da primeira alteração do core/scaffold;
- gravar old/new answer keys, cenários, ordem alternada, métricas e limites;
- inserir a predição da Seção 7 no header do evaluation script;
- executar controles v1 selecionados e comparar com o histórico correto;
- interromper se divergências de HEAD, dirty state, locale ou instrumento tornarem os braços incomparáveis.

O old-skill snapshot não faz parte dos 118 arquivos do baseline v1; seu path, revisão e dirty delta precisam ser registrados separadamente no plano de execução.

### 8.3 A1 — core integrity

Ordem mínima:

1. structured domain result: scope first, failure first, numeric comparisons e dual legacy;
2. canonical digest: BOM/LF/non-UTF-8 e 8/370→370/370;
3. external globs: false pending e containment;
4. finalization loop: convergência, limite, oscilação e exit codes;
5. domain sensitivity runner/report e bloqueio por mutante escaped.

Cada item fecha com suíte legada + enforcer. Mudança de hash nas oito fontes é esperada e documentada; qualquer outra regressão exige investigação, não atualização automática de fixtures.

### 8.4 A2 — cell contracts e produção

Ordem mínima:

1. scaffold v2 com destinos novos e overwrite refusal;
2. mapper done mapa+guia+catálogo e early checker;
3. external provider identities e `pyitp` sem aresta local falsa;
4. owner coverage nos dois braços;
5. JSON handoff com reconciliação bidirecional;
6. API `head`/`working_delta`;
7. integrator como owner único das projeções globais.

Os testes usam fixtures pequenas antes de qualquer rerodada nos dez alvos. Nenhuma projeção global é necessária para o early mapper declarar done localmente.

### 8.5 A3 — audit bundle e replay

- congelar somente fontes e instrumentos referenciados;
- medir bytes antes da cópia e respeitar budget;
- verificar file identity/revision e digest canônico;
- executar replay válido e controle negativo fora das roots originais;
- declarar self-contained somente após exit 0 real.

### 8.6 Piloto e produção

O piloto começa somente quando os behaviors necessários aos dois cenários estiverem implementados e A1–A3 verificados. A equipe completa começa somente após o gate do piloto da Seção 9.4. Uma fase anterior pode ser revisada isoladamente, mas não recebe o claim de Integrity Pack completo.

## 9. Experimento

### 9.1 Unidade, ordem e independência das execuções

O piloto tem **20 runs**: dois cenários × dois braços × cinco repetições. Cada repetição é uma execução nova, com input snapshot imutável, output separado, processo/sessão independente e sem memória do run anterior.

A ordem alterna old/new e inverte qual braço abre entre repetições, por exemplo:

| Repetição | Ordem |
| --- | --- |
| 1 | old, new |
| 2 | new, old |
| 3 | old, new |
| 4 | new, old |
| 5 | old, new |

Essa ordem é registrada por cenário. Não se reutiliza resposta anterior nem apenas o mesmo output cinco vezes. Run inválido por tool failure não é descartado silenciosamente: recebe resultado próprio, entra no relatório e a reposição, se necessária, é identificada sem apagar o original.

### 9.2 Cenários e grading objetivo

| Cenário | Fixtures | Pass estrutural por run |
| --- | --- | --- |
| 1 — external data, limits, hash e globs | textual magnitudes, scopes, non-UTF-8 corpus, globs existentes/ausentes, external providers, audit bundle | assertions nomeadas corretas; 370/370 digest convergence na regressão; zero false pending; external identities válidas; ≥2 arestas honestas e zero `pyitp→itp` local; replay exit 0 |
| 2 — handoff incompleto, missing guide e HEAD/working | mapa sem guia, handoff órfão, generated reference fora do HEAD, owner exclusions, projeções HEAD+working, finalização oscilante | mapper done bloqueado; non-HEAD rejeitado; bidirectional handoff reconciliado; owner coverage correto nos dois braços; métricas separadas; convergência ou erro alto explícito |

O grading usa uma answer key mecânica por fixture. Para old, espera-se reproduzir os defeitos; para new, espera-se capturá-los sem rejeitar o controle válido. Full domain regression, incluindo 370 fontes, pode ser executada uma vez por patch e anexada a cada run por manifest, mas as execuções old/new do comportamento do cenário continuam independentes.

Inspeção manual cega aos nomes dos braços revisa flags e justificativas não estritamente mecânicas, sobretudo falsos matches de imports/citações e classificações de escopo. Divergências entre checker e leitura manual ficam registradas como findings, não resolvidas por maioria ou apagamento.

### 9.3 Controles

- **controle positivo defeituoso:** confirma que old mostra os defeitos selecionados e new os rejeita;
- **controle negativo válido:** confirma que new não cria falsos positivos no pacote íntegro;
- **controle de baseline válido antes do mutante:** obrigatório para cada domain gate;
- **controle de proveniência:** working declarada é aceita somente na allowlist; non-HEAD gerada fora dela falha;
- **controle de replay:** remoção de input falha sem consultar original;
- **controle de cobertura:** zero exclusões com decision open continua passando;
- **controle de volume:** aumento de API/evidence counts sem melhoria estrutural não altera o veredito.

Se o controle v1 reproduzido hoje divergir do reference histórico ou congelado aplicável, a comparação pausa. Primeiro se identifica se a diferença vem de correções já incorporadas ao baseline, checkout, locale, instrumento ou código; só depois se declara baseline comparável.

### 9.4 Gate para avançar à equipe completa

O piloto autoriza produção completa somente se:

- v1 mostrar os defeitos previstos nas fixtures correspondentes;
- v2 eliminá-los ou reduzi-los conforme a predição, sem escaped domain mutants;
- não houver falsa dependência `pyitp→itp` local;
- não houver perda de target elegível, citation coverage ou handoff coverage;
- valid fixtures não apresentarem novos falsos positivos inexplicados;
- replay válido sair 0 e controle negativo falhar;
- a suíte legada não regredir além das mudanças explicitamente versionadas de digest/formato;
- a inspeção manual não revelar falso match estrutural que invalide o grading.

Caso contrário, o veredito é **não avançar**, com findings ligados ao código/contrato de origem. Não se compensa falha estrutural com tokens menores ou duração inferior.

### 9.5 Produção v2 nos dez alvos

A produção completa usa os mesmos dez targets elegíveis e a mesma scope policy do baseline. Antes da execução registra-se, por checkout, HEAD e dirty delta. Se divergirem do baseline:

- não se misturam deltas no mesmo número;
- cada diferença é separada por checkout e modo;
- a comparação identifica se a fonte mudou ou o instrumento mudou;
- não se força HEAD/dirty para reproduzir contagens antigas.

Staff producers: família S, effort high. Independent reviewer: família D, effort high, diferente dos producers, com identidade estável registrada por família/effort e `reviewer_relation`. O reviewer aplica a rubrica congelada aos artefatos brutos, sem receber raciocínio dos producers como fonte de verdade. Findings e relação de independência entram nos artifacts contratados. A aceitação final permanece com o usuário/owner; reviewer e validator não aceitam em seu nome.

### 9.6 Comparação quantitativa v1/v2

A tabela usa valores históricos ou mutantes conforme a coluna natureza do antes. Setas indicam defeito→estado exigido, não números já alcançados.

| Critério | Antes / referência | Depois exigido | Natureza e verificação |
| --- | --- | --- | --- |
| Guias ausentes | 3 | 0 | histórico bruto antes das correções; mutante missing-guide no piloto |
| Referências geradas fora do HEAD | 29 | 0 | histórico bruto; fixture non-HEAD, com working allowlist separada |
| APIs globais inicialmente ausentes | 1.250 | 0 após integração | histórico bruto; reconciliação do catálogo final, sem meta de mais APIs |
| IDs duplicados | 1 | 0 | histórico/fixture; duplicata deve falhar |
| Magnitudes contraditórias no probe | 2 | 0 | fixtures textuais; formato estruturado elimina order dependence |
| Digest divergences | 8/370 | 0; convergência 370/370 | corpus verificado e reexecutado |
| Domain mutants capturados por d-gate | 0 por gate | ≥1 por gate, todos caught | execução viva e baseline válido anterior |
| Falso absent por proposed glob | presente | 0 falsos ausentes | glob externo existente; ausência real continua detectada |
| Owner exclusion sem decision/covers | pass indevido | fail válido | fixture real excluído |
| Zero exclusões com decision open | pass válido | preservar pass | braço de não regressão |
| Isolated replay | fail | exit 0 | bundle isolado + controle negativo |
| Arestas honestas de `pyitp` | 0 | ≥2 | bindings e NumPy; zero aresta local falsa |
| Cobertura elegível | 10/10 | 10/10 | mesmos targets e scope policy |
| Citações finais | 2.422/2.422 no baseline | todas as finais resolvidas | denominador pode variar por fontes adicionadas |

### 9.7 Veredito

O experimento passa somente quando:

1. todos os critérios estruturais aplicáveis passam;
2. o conteúdo do mapa v2 melhora nos defeitos-alvo, sem dependência ou proveniência inventada;
3. a revisão independente é executada e não revela regressão que invalide o resultado;
4. cobertura 10/10, citações finais e handoffs não regridem;
5. replay, domain sensitivity e convergência estão efetivamente executados;
6. o owner toma a decisão de acceptance separadamente.

Mais APIs, mais evidências, mais texto ou mais notas high/blocking não contam como melhoria. Tokens e duração entram como custo observado, nunca como prova de velocidade ou correção.

## 10. Dados, artefatos e relatório

### 10.1 Dados por run

Cada run gera um diretório e um `run.json` contendo:

- run id, scenario, arm, repetition, order e parent/code snapshot ids;
- old/new skill content hash, cell/core revision e dirty delta;
- input manifest e answer-key hashes;
- command manifest, environment relevante e locale;
- resultados por fixture: expected, observed, pass/fail, false positive/negative;
- domain mutants executados/captured/escaped;
- digests convergentes/divergentes e respectivos policy ids;
- external nodes/edges, including unknowns e false-edge checks;
- mapper/handoff/graph coverage e owner coverage;
- manifest/validator states, finalization iterations e exit codes;
- replay exit, isolated root e tentativa de fallback detectada;
- tokens de input, output e reasoning quando disponíveis, custo e duração;
- arquivos de log e seus SHA-256;
- resultado da inspeção manual cega e divergências.

Tokens ausentes ficam `unknown`, nunca zero fictício. O run nunca apaga outputs anteriores.

### 10.2 Artefatos do experimento

O artifact graph da célula v2 deve nomear, com paths relativos à célula/mapa e owners:

- protocolo e prediction header;
- old-skill snapshot manifest e baseline refs;
- evaluation script;
- dois cenários, answer keys e inputs congelados;
- 20 run directories do piloto;
- objective grading e manual inspection records;
- tabela agregada por run e comparação old/new;
- produção completa, rubrica congelada e review findings;
- audit bundle, replay logs e final acceptance separado.

Todos esses objetos entram no manifest e nos hashes adequados. Nenhum helper lateral necessário ao resultado pode permanecer fora do artifact graph ou do audit bundle.

### 10.3 Formato do relatório de comparação

O relatório `comparison-v1-v2.md` contém:

1. limitation/header: experimento executado ou estado parcial, sem upgrade retroativo;
2. pergunta, prediction id e desvios de protocolo;
3. identidade dos braços, checkouts, HEAD/dirty e scope policy;
4. tabela por run com pass estrutural, tokens, duração, exit e observações;
5. agregação por cenário/braço com passes de 5, min/median/max e dispersão de tokens/duração;
6. tabela da Seção 9.6 com evidência linkada por critério;
7. falsos positivos/negatives e divergências da inspeção manual;
8. controles válidos, replay, domain mutants e convergência;
9. revisão independente e estado do owner acceptance;
10. veredito mecânico, limitações e generalização permitida.

A variância de resultados discretos é apresentada por contagens e lista de casos divergentes. Para tokens/duração, reportar median/range e, se útil, variância amostral descritiva; cinco repetições não sustentam intervalos fortes nem claim de speedup.

## 11. Riscos e questões abertas

| Risco/limite | Tratamento exigido |
| --- | --- |
| Bundle pode ficar grande | medir bytes antes da cópia, conter somente fontes necessárias e aplicar budget explícito; não clonar árvores ou copiar caches/builds |
| Completude externa é declarada | publicar analysis scope; static imports não equivalem a dynamic completeness ou consumer census |
| Reviewer de outra família não elimina viés | registrar relação e limitação; não transformar família D em prova de independência absoluta ou eficácia |
| Piloto é pequeno | limitar conclusões aos dois cenários e dez targets; novas falhas semânticas podem escapar |
| Baseline já teve correções antes do congelamento | separar histórico bruto dos 118 arquivos congelados; usar mutantes para defeitos já corrigidos |
| Canonical digest muda hashes | versionar policy, explicar oito mudanças esperadas e não reescrever baseline histórico |
| Structured measurements podem dar falsa sensação de verdade | gates medem campos declarados; não provam que toda classificação arquitetural esteja correta |
| Convergência pode esconder geração instável se mal implementada | guardar todos os fingerprints/ciclos e falhar em repetição oscilante ou limite excedido |
| Execução independente mantém variabilidade de modelos | alternar ordem, usar runs novos e publicar divergências, sem transformar mediana em garantia |
| Working trees mudam durante produção | congelar revisões/modos e separar deltas por checkout; não mesclar proveniências |

Questões que ficam explicitamente fora do claim final: completude semântica global, comportamento runtime, consumidores fora do tree, universalidade do método e eliminação total de viés.

## 12. Checklist objetivo de aceitação por etapa

### 12.1 A0 — protocolo e preservação

- [ ] Baseline v1 e seus 118 hashes permanecem íntegros.
- [ ] Old-skill snapshot e manifest existem antes do primeiro patch e são independentes do baseline.
- [ ] Prediction id e texto da Seção 7 estão no header do evaluation script.
- [ ] Cenários, answer keys, ordem e grading estão congelados.
- [ ] HEAD/dirty e scope policy foram registrados por checkout.
- [ ] Nenhum commit/push/publicação ocorreu.

### 12.2 A1 — core

- [ ] Tests falharam antes pelo motivo certo e passaram depois de cada patch mínimo.
- [ ] Formato 2 avalia `(name, scope)` e limites numéricos; magnitude textual não decide.
- [ ] Legacy string funciona sem novos claims e formato 2 inválido não faz fallback.
- [ ] Old reproduz 8/370 divergências e new converge 370/370 entre consumidores.
- [ ] Glob existente não gera falso pending; ausente e escape continuam bloqueados.
- [ ] Finalização converge ou sai 2 no limite/oscilação, preservando estados.
- [ ] Cada `d-*` tem mutante vivo capturado e baseline válido anterior.
- [ ] Suíte legada e enforcer passam, com exceções intencionais de digest documentadas.

### 12.3 A2 — cell

- [ ] Scaffold recria somente os destinos v2 e recusa overwrite.
- [ ] `version-label` é v2; v1/backups não foram alterados.
- [ ] Mapper sem mapa+guia+catálogo não declara done.
- [ ] Early handoff antecede dependency/integrator; integrator é único owner global.
- [ ] External packages não têm fake `root_commit`; unknowns são explícitos.
- [ ] `pyitp` tem ≥2 arestas reais e zero aresta para `itp` local.
- [ ] Owner coverage passa zero exclusões/open e falha exclusão real sem decision/covers.
- [ ] Handoff JSON reconcilia mapper↔handoff↔graph e hashes nos dois sentidos.
- [ ] API metrics mantêm `head` e `working_delta` separados.

### 12.4 A3 — replay

- [ ] Todas as fontes HEAD vêm da revisão por `git show` ou equivalente byte-verificado.
- [ ] Working sources são explícitas e allowlisted.
- [ ] Bundle contém blobs, helpers/checkers, manifest e path resolver, sem symlinks de saída.
- [ ] Bytes foram medidos antes da cópia e nenhum checkout inteiro/cache/build foi incluído.
- [ ] Replay isolado válido sai 0 sem roots originais.
- [ ] Remover input obrigatório falha sem fallback externo.

### 12.5 Piloto

- [ ] 20 runs novos e independentes, na ordem registrada, têm logs e `run.json`.
- [ ] Old mostra defeitos e new atende a predição nos dois cenários.
- [ ] Controles válidos não ganham falsos positivos inexplicados.
- [ ] Não há perda de cobertura, falsa aresta ou regressão legada.
- [ ] Inspeção manual cega e divergências foram registradas.
- [ ] Tokens/duração são descritivos; não há claim de velocidade.
- [ ] Gate da Seção 9.4 passa antes da equipe completa.

### 12.6 Produção e fechamento

- [ ] Mesmos dez targets e scope policy foram usados; deltas HEAD/dirty estão separados.
- [ ] Producers S/high e reviewer D/high executaram seus papéis registrados.
- [ ] Rubrica congelada foi aplicada aos artefatos brutos.
- [ ] Todos os critérios estruturais e domain mutants passam.
- [ ] Cobertura final é 10/10 e todas as citações finais declaradas resolvem.
- [ ] Relatório old/new inclui dados brutos, controles, limitações e veredito.
- [ ] Revisão independente não revela regressão impeditiva.
- [ ] Owner acceptance é decisão separada do usuário, não efeito do exit 0.
- [ ] Nenhum commit/push/publicação automático ocorreu.

## 13. Rollback e desfazer

Rollback é local, revisado e preservador de evidências:

1. interromper a etapa e conservar logs, diffs e failing tests;
2. manter baseline v1, old-skill snapshot e histórico de runs imutáveis;
3. reverter código por inverse patch pequeno, derivado do diff revisado, ou restaurar apenas os arquivos afetados a partir do snapshot identificado;
4. não usar `reset --hard`, `clean -fd`, history rewrite, force-push ou remoção de evidências;
5. manter outputs v2 rejeitados rotulados como não aceitos; não promovê-los nem sobrescrever v1;
6. reexecutar suíte legada e enforcer após o rollback;
7. registrar cause, arquivos tocados e estado restante antes de uma nova tentativa.

Não há commits automáticos em nenhuma fase. Se o usuário decidir versionar depois, commits serão atômicos, explícitos e separados do acceptance experimental.

## 14. Glossário operacional

- **accepted:** promoção explícita; não sinônimo de arquivo existente ou gate verde.
- **audit bundle:** fontes e instrumentos congelados suficientes para replay, com manifest e resolver.
- **current/stale/pending:** freshness/medição; não semantic age nem acceptance.
- **domain mutant:** defeito vivo executado pelo checker de uma gate `d-*`.
- **external package:** provider sem project identity git, com package id e incertezas explícitas.
- **head:** conteúdo da revisão declarada.
- **legacy textual:** `domain-result` v1, válido no caminho antigo e sem claims estruturados novos.
- **proposed:** estado de promoção; pode existir e estar current sem ser accepted.
- **scope first/failure first:** seleção exata das medidas antes de comparar e precedência de qualquer falha sobre pass.
- **working delta:** diferença explicitamente permitida frente ao HEAD; nunca somada invisivelmente.

