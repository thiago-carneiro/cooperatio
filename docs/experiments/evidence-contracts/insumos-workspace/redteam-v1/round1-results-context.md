# Dossiê da rodada 1 — resultados arquiteturais v1 congelados

Ataque à substância dos resultados. As fontes primárias deste dossiê são as cópias congeladas sob `/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/baseline-v1/`; não houve reexecução de checker, releitura de checkout ou atualização de mapa durante a montagem.

**Convenção de evidência:** seções `FONTE INTEGRAL` reproduzem todas as linhas com um prefixo de numeração. A seção do manifest usa resserialização JSON apenas de whitespace. Tabelas e blocos marcados `SUMÁRIO DERIVADO` foram calculados diretamente dos JSON congelados; amostras são registros integrais na ordem persistida e não pretendem ser estatisticamente representativas. Fatos dessas seções não devem ser citados como se fossem prosa original.

**Estado final versus histórico:** o validator incluído ao final é `validator-round3-final.md`. O manifest registra freshness de montagem, não aceite arquitetural nem revisão independente. Ausências listadas como `pending` não contadas como falha pelo validator continuam ausências materiais.

## Magnitudes congeladas — SUMÁRIO DERIVADO

| Medida | Valor verificado |
| --- | ---: |
| Mapas estruturados / guias | 10 / 10 |
| Identidades elegíveis cobertas | 10 / 10 |
| Citações resolvidas | 2.422 / 2.422 |
| Claims verificadas | 4.460 / 4.460 |
| Public APIs | 1.755 |
| Objetos de state/ownership | 101 |
| Grafo | 27 nodes / 99 edges |
| Referências de evidência das arestas | 108 |
| Paths de fonte com SHA registrado | 370 |
| Validator: linhas `pass` / `pending` / `fail` | 95 / 7 / 0 |
| Validator: exit code | 4 |
| Manifest: `current` / `stale` / `pending` | 7 / 31 / 2 |
| Último validator: notas blocking/high/medium/low | 0 / 0 / 0 / 0 |

Fonte das contagens: `/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/baseline-v1/metrics.json`; as fontes integrais necessárias para conferir as magnitudes aparecem abaixo. A revisão independente e o aceite não foram produzidos no snapshot.

## Célula — 00-brief.md

**FONTE INTEGRAL:** `/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/baseline-v1/cell/00-brief.md`  
**SHA-256:** `be8dd7b247820ce332f7b890e52c6d67d1ac1f95cfdf75307a2b294995a788d6`  
Prefixos `linha:` acrescentados; nenhuma linha da fonte foi omitida.

````markdown
     1: # Brief: mapeamento profundo de arquitetura das bibliotecas ITP
     2: 
     3: Canon: [02-canon.json](02-canon.json)
     4: 
     5: Target: produzir, na versão `v1`, um mapeamento profundo, navegável e verificável da arquitetura das bibliotecas presentes no tree, com inventário deduplicado, camadas, APIs públicas, módulos internos, dependências, ownership, estado e pontos de acoplamento.
     6: Audience: mantenedores, grupo de arquitetura e agentes futuros que precisem localizar evidências antes de alterar ou consumir essas bibliotecas.
     7: Languages: pt
     8: 
     9: ## Escopo desta etapa
    10: 
    11: Esta etapa cria e valida somente o desenho da production cell. Não produz inventário final, mapas, catálogos, diagramas, resultados de domínio nem revisão do mapeamento. A saída futura ficará sob `../mapeamento/{version}/`, resolvida pela engine a partir desta célula; a pasta não precisa existir agora.
    12: 
    13: ### Universo inicial de candidatos
    14: 
    15: A inspeção local de marcadores de repositório encontrou os seguintes candidatos, que o `inventory-cartographer` deverá confirmar, classificar e medir antes da produção dos mapas:
    16: 
    17: | Identidade canônica provisória | Checkouts presentes | Tratamento no desenho |
    18: | --- | --- | --- |
    19: | `ent_geovation` / `sai_geovation` | `ent_geovation`, `sai_geovation` | mesma identidade de projeto, dois checkouts sem sufixo de worktree; mapear perfis de checkout quando necessário, sem contar duas bibliotecas |
    20: | `ent_itp` | `ent_itp` | candidato elegível |
    21: | `itp` | `itp` | candidato elegível |
    22: | `itp-cli-tools` | `itp-cli-tools` | candidato elegível, cuja classe biblioteca/ferramenta será evidenciada |
    23: | `itp-external` | `itp-external` | candidato elegível, cuja fronteira de código externo será evidenciada |
    24: | `makeover` | `makeover` | candidato a classificar, sem elegibilidade presumida |
    25: | `pyitp` | `pyitp` | candidato elegível |
    26: | `sai_itp` | `sai_itp` | candidato elegível |
    27: | `templates` | `templates` | candidato a classificar, sem elegibilidade presumida |
    28: | `tupi` | `tupi` | candidato elegível |
    29: | `uitp_indexer` | `uitp_indexer` | candidato elegível |
    30: | `xtplib_c` | `xtplib_c` | candidato elegível |
    31: 
    32: O repositório de documentação `docs` é fonte documental, não alvo de biblioteca. Estão excluídos por regra como duplicatas de checkout, e não por esquecimento nem por decisão de escopo do owner: toda entrada cujo nome termina em `_worktree`, o contêiner `worktrees/` e seus descendentes. No snapshot usado para o desenho, isso alcança explicitamente:
    33: 
    34: - `ent_itp__ent_itp-opaque-feed_worktree`;
    35: - `itp__itp_base_wt_worktree`, `itp__itp_fix_worktree_worktree` e `itp__itp-pr77-preserve-assert_worktree`;
    36: - `sai_itp__sai_itp-opaque-feed_worktree`;
    37: - `tupi__tupi-pr28-lote_worktree`;
    38: - `uitp_indexer__uitp_indexer-bench_worktree`, `uitp_indexer__uitp_indexer-dev_worktree`, `uitp_indexer__uitp_indexer-master-medicao_worktree` e `uitp_indexer__uitp_indexer-pr28_worktree`;
    39: - `xtplib_c__xtplib_c-bench-ef1dc33_worktree` e `xtplib_c__xtplib_c-pr11_worktree`.
    40: 
    41: A classificação “biblioteca elegível”, “ferramenta”, “template”, “somente documentação” ou “excluído” será derivada pelo inventário, com evidência. Eventuais exclusões de alvos elegíveis por escopo de produção dependem do owner.
    42: 
    43: ## Non-negotiables
    44: 
    45: - `nn-evidence`: toda alegação estrutural deve citar evidência verificável de código ou artefato de build no contrato `path:line` e, quando pertinente, símbolo; prosa de agente, memória e documentação sem rechecagem não sustentam fato.
    46: - `nn-coverage`: o inventário deve medir cobertura e exclusões sobre identidades de projeto; worktrees e checkouts repetidos não contam como bibliotecas novas, e desconhecidos não contam como cobertos.
    47: - `nn-dependencies`: dependências internas e externas devem ser distinguidas por include, link ou uso de símbolo, na direção consumidor → provedor; nome de pasta não é evidência de aresta.
    48: - `nn-jargon`: a prosa será em pt-BR com jargão técnico em inglês e vocabulário canônico; traduções caseiras de `segment cache` e demais jargões são proibidas.
    49: - `nn-review`: um revisor que não produziu artefato aplicará a rubrica congelada; execução com modelos Sabia de raciocínio profundo não é evidência de qualidade, e revisor da mesma família é separação fraca.
    50: - `nn-stop`: a parada depende de gates verdes, cobertura medida e pendências formalmente aceitas pelo owner, nunca de uma avaliação de que o material “parece completo”.
    51: 
    52: ## Owner decisions
    53: 
    54: | Decision | Status | Blocks |
    55: | --- | --- | --- |
    56: | `final-round-budget` | open | orçamento definitivo e encerramento da produção |
    57: | `reviewer-family` | open | seleção do `independent-reviewer` e registro de `reviewer_relation`; manter família externa como opção sem alterar a equipe Sabia solicitada |
    58: | `production-exclusions` | open | exclusões de bibliotecas elegíveis em`library-inventory`, `d-coverage` e `d-review-findings` |
    59: 
    60: ## Budget and stopping criterion
    61: 
    62: - `[hypothesis]` orçamento de desenho: uma rodada de produção, uma revisão independente e uma revisão de correção; o orçamento final permanece com o owner.
    63: - Máximo provisório por artefato: uma produção, uma revisão e uma correção; excesso escala ao owner sob `final-round-budget`.
    64: - Stop when: todos os artefatos exigidos existem e satisfazem seus contratos; todas as gates documentais e de domínio estão verdes; `d-coverage` fecha o denominador; não há nota `high` ou `blocking` aberta sem cobertura por decisão explícita do owner; o owner aceita o veredito e as pendências remanescentes.
    65: - Não parar quando faltar resultado de domínio, houver resíduo desconhecido não quantificado, dependência sem evidência, citação não resolvida ou pendência recusada pelo validador.
    66: - A validade do método neste alvo só será avaliada pela primeira rodada de revisão; o desenho, por si só, não a valida.
````

## Célula — 01-sources-of-truth.md

**FONTE INTEGRAL:** `/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/baseline-v1/cell/01-sources-of-truth.md`  
**SHA-256:** `dece75526d66758b76be92b6c03878d77ba93b54ce6bba6dce74bcf69ec115c8`  
Prefixos `linha:` acrescentados; nenhuma linha da fonte foi omitida.

````markdown
     1: # Sources of truth: mapeamento profundo de arquitetura
     2: 
     3: Canon: [02-canon.json](02-canon.json)
     4: 
     5: Cada tipo de conteúdo tem uma fonte primária e um consumidor declarado. A hierarquia não transforma um documento em fato: documentação existente orienta a busca, mas qualquer fato sobre o estado atual precisa ser reancorado no código ou no build. O writer e qualquer LLM nunca são fonte de verdade; seus textos são artefatos a verificar.
     6: 
     7: | Content type | Source that errs least | Who consults it | Forbidden as a source |
     8: | --- | --- | --- | --- |
     9: | identidade de projeto e checkout | marcador `.git`, commit-raiz, common directory e checkout real, confrontados sem elegê-los por nome | `inventory-cartographer`, `evidence-verifier` | nome do diretório, memória, deduplicação apenas por string |
    10: | fatos de código e módulos | fontes e headers do checkout, com `path:line` e símbolo | `library-mapper`, `evidence-verifier` | prosa de agente, resumo anterior sem código, memória |
    11: | superfície de API pública | headers exportados, declarações de binding e regras de instalação/exportação do build | `library-mapper`, `integrator`, `evidence-verifier` | lista lembrada, documentação isolada, prefixo de símbolo sem declaração |
    12: | fatos de dependência por include | diretivas de include resolvidas até o arquivo provedor | `dependency-analyst`, `evidence-verifier` | nome de pasta, proximidade de diretórios, menção em prosa |
    13: | fatos de dependência por link | Makefile, CMake, tgmake e demais artefatos de build que ligam consumidor e provedor | `dependency-analyst`, `evidence-verifier` | configuração presumida, documento que apenas recomenda flags |
    14: | fatos de dependência por símbolo | definição e referência/cadeia de chamada localizadas em código | `dependency-analyst`, `evidence-verifier` | coincidência lexical sem contexto de definição e uso |
    15: | classificação interno/externo | proveniência do checkout e evidência de link/include/símbolo, registradas na aresta | `dependency-analyst` | estar ou não sob o mesmo diretório, convenção de nome |
    16: | ownership e estado | definições de structs/objects e implementações de create/open/init/close/finalize/free, campos mutáveis e acessos | `library-mapper`, `evidence-verifier` | convenção esperada, intuição sobre ciclo de vida, documento isolado |
    17: | decisões humanas vigentes | `state/owner-decisions.jsonl`, em sua última linha por decisão | owner, `integrator`, `independent-reviewer` | conversa, inferência de aprovação, decisão escrita por um papel |
    18: | intenções e direções discutidas | registro da conversa em `../../../../../.orquestra/pipeline/conversa-rodrigo-itp-tupi-20261127.txt` | `inventory-cartographer`, `library-mapper` | tratá-las como fatos de código, decisão formal ou roadmap aprovado |
    19: | referências arquiteturais anteriores | `../../referencia-arquitetura-itp-tupi.md`, `../../planejamento-proximos-passos-itp-tupi.md`, `../../itp-low-level.md`, `../../tupi-high-level.md`, `../../io-tupi-libitp-oportunidades.md` e `../../../itp/Docs/Design.md` | todos os produtores, como índices de busca | aceitar seus fatos atuais sem reabrir a evidência primária |
    20: | nomenclatura canônica | `02-canon.json`, seguido pelo glossário técnico do repositório quando a fonte primária usa outro termo | todos os papéis | tradução caseira, memória lexical, preferência estilística de um agente |
    21: | números de cobertura, fan-in, fan-out e pendências | resultados computados pelos checkers a partir dos artefatos estruturados, com inputs e sha256 | `dependency-analyst`, `evidence-verifier`, `integrator` | número copiado de prosa, estimativa, contagem manual sem resultado reproduzível |
    22: | resultados de domínio | arquivos `domain-result.schema.json` emitidos pelos checkers da própria célula | `evidence-verifier`, validator, `independent-reviewer` | marcação manual de aprovação, confiança do modelo, resultado sem hashes |
    23: | veredito e severidades | relatório do `independent-reviewer` segundo `07-rubric.md`, mais notas estruturadas | owner, `integrator` | recomendação informal do produtor, rubrica alterada depois da revisão |
    24: 
    25: ## Regras de leitura
    26: 
    27: 1. Uma fonte documental responde “onde procurar”; só código, build ou resultado medido responde “o que existe agora”.
    28: 2. Uma aresta pode ter mais de uma evidência, mas precisa de pelo menos uma válida e tipada; evidência divergente vira nota, não é apagada.
    29: 3. A conversa alimenta perguntas sobre camadas, composibilidade e estado mutável; não cria APIs, contagens ou dependências.
    30: 4. O writer não arbitra conflitos entre fontes: registra incerteza e emite nota ao artefato de origem.
    31: 5. Uma ferramenta generativa nunca fornece texto canônico nem número; a engine produz montagens e o checker produz medidas.
    32: 6. Fontes externas ao tree não são necessárias nesta rodada de desenho; se uma rodada futura as usar, respeita as permissões e registra os limites da cobertura.
````

## Célula — 02-canon.json

**FONTE INTEGRAL:** `/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/baseline-v1/cell/02-canon.json`  
**SHA-256:** `5f659c20cb085231e6400b15f1ec51a65e03543f4924110fd0a02aeeeb99cead`  
Prefixos `linha:` acrescentados; nenhuma linha da fonte foi omitida.

````json
     1: {
     2:   "target": "Mapeamento profundo de arquitetura das bibliotecas ITP",
     3:   "note": "Fonte canônica de nomes, variantes e regras; não contém fatos arquiteturais presumidos nem números de priors.",
     4:   "version": "v1",
     5:   "sections": [
     6:     {
     7:       "name": "canonical numbers",
     8:       "owner": "evidence-verifier",
     9:       "version": "v1",
    10:       "state": "ready; vazia porque o desenho não introduz fatos numéricos independentes"
    11:     },
    12:     {
    13:       "name": "accepted variants",
    14:       "owner": "integrator",
    15:       "version": "v1",
    16:       "state": "ready"
    17:     },
    18:     {
    19:       "name": "names and terms",
    20:       "owner": "integrator",
    21:       "version": "v1",
    22:       "state": "ready"
    23:     },
    24:     {
    25:       "name": "rules",
    26:       "owner": "evidence-verifier",
    27:       "version": "v1",
    28:       "state": "ready"
    29:     },
    30:     {
    31:       "name": "canonical projects",
    32:       "owner": "inventory-cartographer",
    33:       "version": "v1",
    34:       "state": "initial snapshot for production confirmation"
    35:     }
    36:   ],
    37:   "canonical numbers": [],
    38:   "accepted variants": [
    39:     {
    40:       "variant": "partição",
    41:       "holds where": "somente em citação literal da fonte; a prosa nova usa partition",
    42:       "why": "mantém o jargão técnico em inglês sem alterar citações"
    43:     },
    44:     {
    45:       "variant": "segmento",
    46:       "holds where": "somente em citação literal da fonte; a prosa nova usa segment",
    47:       "why": "evita criar um segundo termo para a mesma entidade"
    48:     },
    49:     {
    50:       "variant": "registro",
    51:       "holds where": "somente em citação literal da fonte; a prosa nova usa record",
    52:       "why": "mantém a distinção entre record e trace explícita"
    53:     },
    54:     {
    55:       "variant": "traço",
    56:       "holds where": "somente em citação literal da fonte; a prosa nova usa trace",
    57:       "why": "preserva a fonte sem transportar a variante para a prosa"
    58:     },
    59:     {
    60:       "variant": "libitp",
    61:       "holds where": "nome da biblioteca produzida pelo projeto canônico itp",
    62:       "why": "distingue a identidade do projeto do artefato de link"
    63:     },
    64:     {
    65:       "variant": "XTP",
    66:       "holds where": "formato de índice associado ao projeto canônico xtplib_c",
    67:       "why": "nome técnico já consagrado, não uma nova biblioteca"
    68:     }
    69:   ],
    70:   "names and terms": [
    71:     {
    72:       "name": "project identity",
    73:       "prefer": "identidade derivada do commit-raiz, separada do caminho do checkout",
    74:       "gloss marker": "unidade de deduplicação do inventário"
    75:     },
    76:     {
    77:       "name": "checkout",
    78:       "prefer": "caminho real de uma instância de trabalho associada a uma project identity",
    79:       "gloss marker": "unidade de leitura de código e build"
    80:     },
    81:     {
    82:       "name": "worktree",
    83:       "prefer": "checkout auxiliar identificado por common directory e pela regra de sufixo _worktree",
    84:       "gloss marker": "nunca incrementa o denominador de bibliotecas"
    85:     },
    86:     {
    87:       "name": "itp",
    88:       "prefer": "itp; libitp somente para o artefato de biblioteca",
    89:       "gloss marker": "projeto low-level, sem excluir outros alvos do inventário"
    90:     },
    91:     {
    92:       "name": "tupi",
    93:       "prefer": "tupi",
    94:       "gloss marker": "projeto high-level, sem tratá-lo como única camada acima de itp"
    95:     },
    96:     {
    97:       "name": "xtplib_c",
    98:       "prefer": "xtplib_c; XTP para o formato de índice",
    99:       "gloss marker": "projeto e formato são chaves diferentes"
   100:     },
   101:     {
   102:       "name": "partition",
   103:       "prefer": "partition",
   104:       "gloss marker": "entidade canônica; partição apenas em citação literal"
   105:     },
   106:     {
   107:       "name": "segment",
   108:       "prefer": "segment",
   109:       "gloss marker": "entidade canônica; segmento apenas em citação literal"
   110:     },
   111:     {
   112:       "name": "record",
   113:       "prefer": "record",
   114:       "gloss marker": "unidade física de I/O; não confundir com trace"
   115:     },
   116:     {
   117:       "name": "trace",
   118:       "prefer": "trace",
   119:       "gloss marker": "unidade sísmica; não confundir com record"
   120:     },
   121:     {
   122:       "name": "public API",
   123:       "prefer": "public API",
   124:       "gloss marker": "superfície declarada e exportada, provada por header/binding/build"
   125:     },
   126:     {
   127:       "name": "internal module",
   128:       "prefer": "internal module",
   129:       "gloss marker": "unidade de implementação distinta da public API"
   130:     },
   131:     {
   132:       "name": "dependency edge",
   133:       "prefer": "dependency edge de consumer para provider",
   134:       "gloss marker": "aresta dirigida consumer → provider com evidência tipada"
   135:     },
   136:     {
   137:       "name": "ownership",
   138:       "prefer": "ownership",
   139:       "gloss marker": "responsabilidade por criar, reter, liberar e delimitar lifetime"
   140:     },
   141:     {
   142:       "name": "state",
   143:       "prefer": "state",
   144:       "gloss marker": "campos e invariantes que alteram comportamento ou lifetime"
   145:     },
   146:     {
   147:       "name": "segment cache",
   148:       "prefer": "segment cache",
   149:       "gloss marker": "jargão técnico em inglês; nunca traduzir de forma caseira"
   150:     },
   151:     {
   152:       "name": "evidence",
   153:       "prefer": "evidence",
   154:       "gloss marker": "citação path:line, símbolo ou fato de build resolvível"
   155:     },
   156:     {
   157:       "name": "position key",
   158:       "prefer": "library_id + artifact_kind + version para posição final; edge_id único para arestas",
   159:       "gloss marker": "chave determinística de montagem, sem nomes ambíguos"
   160:     },
   161:     {
   162:       "name": "executor",
   163:       "prefer": "família S com effort high, escrito como S/high",
   164:       "gloss marker": "modelos Sabia de raciocínio profundo; nunca registrar identificador de modelo"
   165:     }
   166:   ],
   167:   "rules": [
   168:     "A prosa é pt-BR e o jargão técnico permanece em inglês; identificadores de código são transcritos sem tradução.",
   169:     "Toda alegação estrutural usa evidence com path relativo ao root canônico do checkout, line inteira positiva e symbol quando a afirmação depende de símbolo.",
   170:     "Uma dependência aponta do consumer para o provider e declara kind include, link ou symbol, mais scope internal ou external.",
   171:     "Inventário e cobertura contam project identity; checkouts ficam registrados separadamente e worktrees são excluídos por regra.",
   172:     "Desconhecido não é coberto; exclusão automática por duplicata é distinta de exclusão de escopo aceita pelo owner.",
   173:     "A prosa de conversa registra intenção, nunca fato atual de código nem aprovação formal.",
   174:     "Nenhum documento durável contém caminho absoluto, hostname, nome de usuário ou data de autoria.",
   175:     "Cada resultado medido traz magnitude, limite, resultado e sha256 dos inputs; ausência de execução fica pendente.",
   176:     "Papéis usam S/high no desenho; o round record registra apenas family/effort e reviewer_relation, nunca identificador de modelo.",
   177:     "Revisor de outra família permanece opção aberta do owner; revisor S/high de sessão separada é separação fraca, não independência forte.",
   178:     "Diagramas mantêm fontes Mermaid .mmd e imagens geradas separadas da prosa, com ids que correspondem ao grafo estruturado.",
   179:     "Notas apontam para o artefato em que o defeito nasceu; uma regressão escapada recebe gate antes da correção definitiva."
   180:   ],
   181:   "canonical projects": [
   182:     {
   183:       "canonical_identity": "ent_geovation / sai_geovation",
   184:       "checkouts": ["ent_geovation", "sai_geovation"],
   185:       "treatment": "uma identidade compartilhada com dois perfis de checkout"
   186:     },
   187:     {"canonical_identity": "ent_itp", "checkouts": ["ent_itp"], "treatment": "candidato"},
   188:     {"canonical_identity": "itp", "checkouts": ["itp"], "treatment": "candidato"},
   189:     {"canonical_identity": "itp-cli-tools", "checkouts": ["itp-cli-tools"], "treatment": "candidato a classificar"},
   190:     {"canonical_identity": "itp-external", "checkouts": ["itp-external"], "treatment": "candidato com proveniência a explicitar"},
   191:     {"canonical_identity": "makeover", "checkouts": ["makeover"], "treatment": "candidato a classificar"},
   192:     {"canonical_identity": "pyitp", "checkouts": ["pyitp"], "treatment": "candidato"},
   193:     {"canonical_identity": "sai_itp", "checkouts": ["sai_itp"], "treatment": "candidato"},
   194:     {"canonical_identity": "templates", "checkouts": ["templates"], "treatment": "candidato a classificar"},
   195:     {"canonical_identity": "tupi", "checkouts": ["tupi"], "treatment": "candidato"},
   196:     {"canonical_identity": "uitp_indexer", "checkouts": ["uitp_indexer"], "treatment": "candidato"},
   197:     {"canonical_identity": "xtplib_c", "checkouts": ["xtplib_c"], "treatment": "candidato"}
   198:   ],
   199:   "excluded checkout rules": [
   200:     "Qualquer entrada com sufixo _worktree é duplicata auxiliar e não incrementa o denominador.",
   201:     "O contêiner worktrees/ e todos os seus descendentes são auxiliares e não incrementam o denominador.",
   202:     "A coincidência de project identity entre checkouts não cria uma nova biblioteca, mesmo sem sufixo _worktree."
   203:   ],
   204:   "terms to avoid": [
   205:     "pátio",
   206:     "pátio de segmentos",
   207:     "pipeline",
   208:     "quality gate",
   209:     "checkpoint",
   210:     "feedback",
   211:     "iteration",
   212:     "bible"
   213:   ],
   214:   "instantiation table rows": [
   215:     "Library identity",
   216:     "Project root commit",
   217:     "Checkout profile",
   218:     "Eligibility",
   219:     "Exclusion reason",
   220:     "Source paths",
   221:     "Public headers",
   222:     "Build artifacts",
   223:     "Internal modules",
   224:     "External dependencies",
   225:     "Ownership model",
   226:     "State model"
   227:   ],
   228:   "mandatory sections": [
   229:     "Identity and coverage",
   230:     "Layers and responsibilities",
   231:     "Public API",
   232:     "Internal modules",
   233:     "Dependencies",
   234:     "Ownership and lifetime",
   235:     "State and concurrency",
   236:     "Coupling and invariants",
   237:     "Evidence and limitations"
   238:   ],
   239:   "role card fields": [
   240:     "Decides",
   241:     "Does not decide",
   242:     "Inputs",
   243:     "Outputs",
   244:     "Exit gate",
   245:     "Notes it emits",
   246:     "Code-conversion degree"
   247:   ],
   248:   "origin labels": ["[method]", "[brief]", "[hypothesis]"],
   249:   "method components": [
   250:     "artifact graph",
   251:     "role card",
   252:     "contract",
   253:     "gate",
   254:     "note",
   255:     "canon",
   256:     "validator",
   257:     "independent review",
   258:     "instrument",
   259:     "stopping criterion",
   260:     "gate sensitivity test"
   261:   ],
   262:   "prior-statement triggers": [
   263:     "reference case",
   264:     "reference-case",
   265:     "prior instance",
   266:     "of the case",
   267:     "the executed instance"
   268:   ],
   269:   "efficacy triggers": [
   270:     "pays off",
   271:     "pays for itself",
   272:     "the method found",
   273:     "the method caught",
   274:     "the method prevented",
   275:     "would have caught",
   276:     "would have been caught",
   277:     "found the blocker",
   278:     "found the error",
   279:     "the method prevents",
   280:     "the method finds",
   281:     "the method catches",
   282:     "the gates caught",
   283:     "the gate caught",
   284:     "the validator found",
   285:     "the review found",
   286:     "err less",
   287:     "the only way",
   288:     "observed in practice",
   289:     "every rule below was born",
   290:     "none was"
   291:   ],
   292:   "documents outside the artifact list": [
   293:     "01-sources-of-truth.md",
   294:     "07-rubric.md",
   295:     "lessons.md",
   296:     "08-validator/*.md"
   297:   ],
   298:   "recorded facts": []
   299: }
````

## Inventário — inventario/README.md

**FONTE INTEGRAL:** `/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/baseline-v1/map/inventario/README.md`  
**SHA-256:** `d34bf2834f8f5f00dfe46bb96a090316ff60447265c07f88c895cc5b4c2fa3b8`  
Prefixos `linha:` acrescentados; nenhuma linha da fonte foi omitida.

````markdown
     1: # Inventário deduplicado das bibliotecas ITP
     2: 
     3: Canon: [02-canon.json](../../../production-cell-mapeamento/02-canon.json)
     4: 
     5: Este inventário cobre as entradas reais da raiz de descoberta. Cada `path` de checkout no catálogo estruturado é relativo a essa raiz; cada citação é relativa ao checkout selecionado. A deduplicação usa o commit-raiz como project identity, não o nome do diretório.
     6: 
     7: ## Cobertura estrutural
     8: 
     9: - 13 project identities representam 26 checkouts reais.
    10: - 12 checkouts auxiliares terminados em `_worktree` ficam registrados nos projetos correspondentes, sem incrementar o denominador.
    11: - O contêiner `worktrees/` está vazio nesta inspeção e não constitui projeto.
    12: - `sai_geovation` é um segundo perfil de checkout da mesma project identity de `ent_geovation`; não é uma segunda biblioteca.
    13: - Os 10 alvos elegíveis possuem mapa e guia reais; 3 projetos são excluídos estruturalmente por não serem bibliotecas.
    14: - Nenhum alvo elegível foi excluído pelo owner. `production-exclusions` e `final-round-budget` permanecem abertas; `reviewer-family` foi decidida para revisor D/high independente, ainda não executado.
    15: - A cobertura estrutural local atinge os 10 alvos elegíveis. Os resultados oficiais `d-citation-resolution`, `d-schema-validation` e `d-coverage` serão reemitidos pelo evidence-verifier após a integração; os resultados anteriores permanecem stale até essa execução.
    16: 
    17: ## Alvos elegíveis
    18: 
    19: | Library ID | Tipo de artefato e inclusão | Justificativa e evidence |
    20: | --- | --- | --- |
    21: | `ent_geovation_sai_geovation` | Projeto de I/O com componente comum arquivado; incluído uma única vez com os perfis `ent_geovation` e `sai_geovation` | A regra de build arquiva `COMUM_PRODUTO` (`Comum/Makefile:36`). Os dois checkouts compartilham o mesmo commit-raiz e são mantidos como perfis distintos. |
    22: | `ent_itp` | Projeto de entrada com funções reutilizáveis; incluído | Header declara a função `mod_ini_grid_manual` (`Comum/itp_grid.h:54`). O worktree auxiliar fica no mesmo projeto. |
    23: | `itp` | Biblioteca low-level; incluída | O build declara o projeto `itp` (`CMakeLists.txt:3`). Três worktrees auxiliares ficam no mesmo projeto. |
    24: | `itp-external` | Distribuição snapshot de quatro bibliotecas; incluída como uma project identity própria | Os builds produzem `libitp.a` (`libitp/Makefile:8`), `libtupi.a` (`libtupi/Makefile:8`), `libuitp_indexer.a` (`libuitp_indexer/Makefile:8`) e `libxtplib_c.a` (`libxtplib_c/Makefile:8`). A onda de mapas deve preservar a distinção entre snapshots distribuídos e os projetos internos homônimos. |
    25: | `pyitp` | Wrapper Python reutilizável sobre os bindings de ITP; incluído | O módulo expõe a classe `ItpData` (`pyitp.py:224`). |
    26: | `sai_itp` | Projeto de saída com funções reutilizáveis; incluído | Header declara `check_itp_directory` (`Comum/sai_itp.h:20`). O worktree auxiliar fica no mesmo projeto. |
    27: | `templates` | Biblioteca de apoio a funções geofísicas; incluída, não descartada como simples material de apoio | A configuração declara `project.type = "lib"` (`.tgproj/tgproj.conf:25`) e o pkg-config define link com `-ltemplates` (`.tgproj/templates.pc:22`). |
    28: | `tupi` | Biblioteca high-level; incluída | O build declara o projeto `tupi` (`CMakeLists.txt:3`). O worktree auxiliar fica no mesmo projeto. |
    29: | `uitp_indexer` | Biblioteca de indexação; incluída | O build declara o projeto `uitp_indexer` (`CMakeLists.txt:6`). Quatro worktrees auxiliares ficam no mesmo projeto. |
    30: | `xtplib_c` | Biblioteca do formato de índice XTP; incluída | O build declara o projeto `xtplib_c` (`CMakeLists.txt:6`). Dois worktrees auxiliares ficam no mesmo projeto. |
    31: 
    32: ## Exclusões estruturais
    33: 
    34: | Library ID | Classe | Motivo da exclusão e evidence |
    35: | --- | --- | --- |
    36: | `docs` | Suporte documental e instrumentos da documentação | A raiz não apresenta manifesto de biblioteca nem superfície destinada a consumidores ITP. O código encontrado é o validator de suporte à production cell (`arquitetura/production-cell-mapeamento/08-validator/validator.py:4809`). Exclusão por `not-library`, sem decisão do owner. |
    37: | `itp-cli-tools` | Conjunto de ferramentas de linha de comando | O build enumera quatro executáveis em `TOOLS` (`Makefile:1`), e `itpdiff` é declarado por `add_executable` (`itpdiff/src/CMakeLists.txt:7`). A existência de código modular não transforma o conjunto de aplicativos em alvo de biblioteca. |
    38: | `makeover` | Harness executável de pré-PoCs e benchmarks | O build produz o executável `prepoc` (`CMakeLists.txt:44`). As bibliotecas instrumentais e os backends de vendors pertencem ao harness de medição, não a uma biblioteca ITP reutilizável no escopo deste mapa. |
    39: 
    40: ## Fechamento estrutural e pendências de verificação
    41: 
    42: 1. Os 10 `library_id` elegíveis têm `coverage_status: mapped`; isso registra a presença dos mapas, não o aceite final nem a revisão independente.
    43: 2. Mapear `ent_geovation` e `sai_geovation` como perfis do mesmo projeto, sem duplicar identidade nem apagar diferenças de entrada e saída.
    44: 3. Tratar os quatro componentes de `itp-external` como snapshots da distribuição e evidenciar sua relação com `itp`, `tupi`, `uitp_indexer` e `xtplib_c`; não fundir projetos por semelhança de nomes.
    45: 4. Verificar em `ent_itp`, `sai_itp` e `ent_geovation_sai_geovation` quais headers são public API e quais são internal modules; a elegibilidade do inventário não declara exportação.
    46: 5. Manter `production-exclusions` e `final-round-budget` abertas. A decisão `reviewer-family` não autoriza executar a revisão nem altera as exclusões de escopo.
````

## Inventário — inventario/bibliotecas.json

**FONTE INTEGRAL:** `/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/baseline-v1/map/inventario/bibliotecas.json`  
**SHA-256:** `eefe69eb6e31be9e1b12451052f177c427df6b61e6bb49c7fdbf86d71b470ebd`  
Prefixos `linha:` acrescentados; nenhuma linha da fonte foi omitida.

````json
     1: {
     2:   "contract_version": "1",
     3:   "version": "v1",
     4:   "projects": [
     5:     {
     6:       "library_id": "docs",
     7:       "canonical_name": "docs",
     8:       "root_commit": "9fefd2b511e7f6265f6b3cecc583e9829253cfb8",
     9:       "checkouts": [
    10:         {
    11:           "path": "docs",
    12:           "worktree": false,
    13:           "selected": true
    14:         }
    15:       ],
    16:       "eligibility": "not-library",
    17:       "coverage_status": "excluded-by-not-library",
    18:       "map_path": null,
    19:       "exclusion_kind": "not-library",
    20:       "owner_decision": null,
    21:       "evidence": [
    22:         {
    23:           "citation": "arquitetura/production-cell-mapeamento/08-validator/validator.py:4809",
    24:           "symbol": "main",
    25:           "source_kind": "code-source",
    26:           "root_commit": "9fefd2b511e7f6265f6b3cecc583e9829253cfb8"
    27:         }
    28:       ]
    29:     },
    30:     {
    31:       "library_id": "ent_geovation_sai_geovation",
    32:       "canonical_name": "ent_geovation / sai_geovation",
    33:       "root_commit": "cb2d1f381149185d0062da14b1bc5a54a68f85ab",
    34:       "checkouts": [
    35:         {
    36:           "path": "ent_geovation",
    37:           "worktree": false,
    38:           "selected": true
    39:         },
    40:         {
    41:           "path": "sai_geovation",
    42:           "worktree": false,
    43:           "selected": false
    44:         }
    45:       ],
    46:       "eligibility": "eligible",
    47:       "coverage_status": "mapped",
    48:       "map_path": "bibliotecas/ent_geovation_sai_geovation.map.json",
    49:       "exclusion_kind": "none",
    50:       "owner_decision": null,
    51:       "evidence": [
    52:         {
    53:           "citation": "Comum/Makefile:36",
    54:           "symbol": "COMUM_PRODUTO",
    55:           "source_kind": "build",
    56:           "root_commit": "cb2d1f381149185d0062da14b1bc5a54a68f85ab"
    57:         }
    58:       ]
    59:     },
    60:     {
    61:       "library_id": "ent_itp",
    62:       "canonical_name": "ent_itp",
    63:       "root_commit": "79a490cb8a33cc09c0be7a711467fbce249dc773",
    64:       "checkouts": [
    65:         {
    66:           "path": "ent_itp",
    67:           "worktree": false,
    68:           "selected": true
    69:         },
    70:         {
    71:           "path": "ent_itp__ent_itp-opaque-feed_worktree",
    72:           "worktree": true,
    73:           "selected": false
    74:         }
    75:       ],
    76:       "eligibility": "eligible",
    77:       "coverage_status": "mapped",
    78:       "map_path": "bibliotecas/ent_itp.map.json",
    79:       "exclusion_kind": "none",
    80:       "owner_decision": null,
    81:       "evidence": [
    82:         {
    83:           "citation": "Comum/itp_grid.h:54",
    84:           "symbol": "mod_ini_grid_manual",
    85:           "source_kind": "code-header",
    86:           "root_commit": "79a490cb8a33cc09c0be7a711467fbce249dc773"
    87:         }
    88:       ]
    89:     },
    90:     {
    91:       "library_id": "itp",
    92:       "canonical_name": "itp",
    93:       "root_commit": "2823a4759a1c3893adab361cddce7b6213d3019e",
    94:       "checkouts": [
    95:         {
    96:           "path": "itp",
    97:           "worktree": false,
    98:           "selected": true
    99:         },
   100:         {
   101:           "path": "itp__itp_base_wt_worktree",
   102:           "worktree": true,
   103:           "selected": false
   104:         },
   105:         {
   106:           "path": "itp__itp_fix_worktree_worktree",
   107:           "worktree": true,
   108:           "selected": false
   109:         },
   110:         {
   111:           "path": "itp__itp-pr77-preserve-assert_worktree",
   112:           "worktree": true,
   113:           "selected": false
   114:         }
   115:       ],
   116:       "eligibility": "eligible",
   117:       "coverage_status": "mapped",
   118:       "map_path": "bibliotecas/itp.map.json",
   119:       "exclusion_kind": "none",
   120:       "owner_decision": null,
   121:       "evidence": [
   122:         {
   123:           "citation": "CMakeLists.txt:3",
   124:           "symbol": "itp",
   125:           "source_kind": "build",
   126:           "root_commit": "2823a4759a1c3893adab361cddce7b6213d3019e"
   127:         }
   128:       ]
   129:     },
   130:     {
   131:       "library_id": "itp-cli-tools",
   132:       "canonical_name": "itp-cli-tools",
   133:       "root_commit": "f17ae1efc020a63a9faf7d92803c332a87ca8c14",
   134:       "checkouts": [
   135:         {
   136:           "path": "itp-cli-tools",
   137:           "worktree": false,
   138:           "selected": true
   139:         }
   140:       ],
   141:       "eligibility": "not-library",
   142:       "coverage_status": "excluded-by-not-library",
   143:       "map_path": null,
   144:       "exclusion_kind": "not-library",
   145:       "owner_decision": null,
   146:       "evidence": [
   147:         {
   148:           "citation": "Makefile:1",
   149:           "symbol": "TOOLS",
   150:           "source_kind": "build",
   151:           "root_commit": "f17ae1efc020a63a9faf7d92803c332a87ca8c14"
   152:         },
   153:         {
   154:           "citation": "itpdiff/src/CMakeLists.txt:7",
   155:           "symbol": "itpdiff",
   156:           "source_kind": "build",
   157:           "root_commit": "f17ae1efc020a63a9faf7d92803c332a87ca8c14"
   158:         }
   159:       ]
   160:     },
   161:     {
   162:       "library_id": "itp-external",
   163:       "canonical_name": "itp-external",
   164:       "root_commit": "aeb1c3fc79999918e65020782df1532e52a613e7",
   165:       "checkouts": [
   166:         {
   167:           "path": "itp-external",
   168:           "worktree": false,
   169:           "selected": true
   170:         }
   171:       ],
   172:       "eligibility": "eligible",
   173:       "coverage_status": "mapped",
   174:       "map_path": "bibliotecas/itp-external.map.json",
   175:       "exclusion_kind": "none",
   176:       "owner_decision": null,
   177:       "evidence": [
   178:         {
   179:           "citation": "libitp/Makefile:8",
   180:           "symbol": "libitp.a",
   181:           "source_kind": "build",
   182:           "root_commit": "aeb1c3fc79999918e65020782df1532e52a613e7"
   183:         },
   184:         {
   185:           "citation": "libtupi/Makefile:8",
   186:           "symbol": "libtupi.a",
   187:           "source_kind": "build",
   188:           "root_commit": "aeb1c3fc79999918e65020782df1532e52a613e7"
   189:         },
   190:         {
   191:           "citation": "libuitp_indexer/Makefile:8",
   192:           "symbol": "libuitp_indexer.a",
   193:           "source_kind": "build",
   194:           "root_commit": "aeb1c3fc79999918e65020782df1532e52a613e7"
   195:         },
   196:         {
   197:           "citation": "libxtplib_c/Makefile:8",
   198:           "symbol": "libxtplib_c.a",
   199:           "source_kind": "build",
   200:           "root_commit": "aeb1c3fc79999918e65020782df1532e52a613e7"
   201:         }
   202:       ]
   203:     },
   204:     {
   205:       "library_id": "makeover",
   206:       "canonical_name": "makeover",
   207:       "root_commit": "a53c9357ea2be5abad63b14f83aaebf3ebd9173c",
   208:       "checkouts": [
   209:         {
   210:           "path": "makeover",
   211:           "worktree": false,
   212:           "selected": true
   213:         }
   214:       ],
   215:       "eligibility": "not-library",
   216:       "coverage_status": "excluded-by-not-library",
   217:       "map_path": null,
   218:       "exclusion_kind": "not-library",
   219:       "owner_decision": null,
   220:       "evidence": [
   221:         {
   222:           "citation": "CMakeLists.txt:44",
   223:           "symbol": "prepoc",
   224:           "source_kind": "build",
   225:           "root_commit": "a53c9357ea2be5abad63b14f83aaebf3ebd9173c"
   226:         }
   227:       ]
   228:     },
   229:     {
   230:       "library_id": "pyitp",
   231:       "canonical_name": "pyitp",
   232:       "root_commit": "d69dc55f3a55eb38c02ea7c54b1d0b349744ce01",
   233:       "checkouts": [
   234:         {
   235:           "path": "pyitp",
   236:           "worktree": false,
   237:           "selected": true
   238:         }
   239:       ],
   240:       "eligibility": "eligible",
   241:       "coverage_status": "mapped",
   242:       "map_path": "bibliotecas/pyitp.map.json",
   243:       "exclusion_kind": "none",
   244:       "owner_decision": null,
   245:       "evidence": [
   246:         {
   247:           "citation": "pyitp.py:224",
   248:           "symbol": "ItpData",
   249:           "source_kind": "code-source",
   250:           "root_commit": "d69dc55f3a55eb38c02ea7c54b1d0b349744ce01"
   251:         }
   252:       ]
   253:     },
   254:     {
   255:       "library_id": "sai_itp",
   256:       "canonical_name": "sai_itp",
   257:       "root_commit": "c68847ade5270e586db7718a68e78d6cb5ef7492",
   258:       "checkouts": [
   259:         {
   260:           "path": "sai_itp",
   261:           "worktree": false,
   262:           "selected": true
   263:         },
   264:         {
   265:           "path": "sai_itp__sai_itp-opaque-feed_worktree",
   266:           "worktree": true,
   267:           "selected": false
   268:         }
   269:       ],
   270:       "eligibility": "eligible",
   271:       "coverage_status": "mapped",
   272:       "map_path": "bibliotecas/sai_itp.map.json",
   273:       "exclusion_kind": "none",
   274:       "owner_decision": null,
   275:       "evidence": [
   276:         {
   277:           "citation": "Comum/sai_itp.h:20",
   278:           "symbol": "check_itp_directory",
   279:           "source_kind": "code-header",
   280:           "root_commit": "c68847ade5270e586db7718a68e78d6cb5ef7492"
   281:         }
   282:       ]
   283:     },
   284:     {
   285:       "library_id": "templates",
   286:       "canonical_name": "templates",
   287:       "root_commit": "afe59b9320a94eeb9f6c72ab2594d5da451a83e8",
   288:       "checkouts": [
   289:         {
   290:           "path": "templates",
   291:           "worktree": false,
   292:           "selected": true
   293:         }
   294:       ],
   295:       "eligibility": "eligible",
   296:       "coverage_status": "mapped",
   297:       "map_path": "bibliotecas/templates.map.json",
   298:       "exclusion_kind": "none",
   299:       "owner_decision": null,
   300:       "evidence": [
   301:         {
   302:           "citation": ".tgproj/tgproj.conf:25",
   303:           "symbol": "project.type",
   304:           "source_kind": "build",
   305:           "root_commit": "afe59b9320a94eeb9f6c72ab2594d5da451a83e8"
   306:         },
   307:         {
   308:           "citation": ".tgproj/templates.pc:22",
   309:           "symbol": "-ltemplates",
   310:           "source_kind": "build",
   311:           "root_commit": "afe59b9320a94eeb9f6c72ab2594d5da451a83e8"
   312:         }
   313:       ]
   314:     },
   315:     {
   316:       "library_id": "tupi",
   317:       "canonical_name": "tupi",
   318:       "root_commit": "0647f4acf044c922930405d6af5f5a3162eb5ec5",
   319:       "checkouts": [
   320:         {
   321:           "path": "tupi",
   322:           "worktree": false,
   323:           "selected": true
   324:         },
   325:         {
   326:           "path": "tupi__tupi-pr28-lote_worktree",
   327:           "worktree": true,
   328:           "selected": false
   329:         }
   330:       ],
   331:       "eligibility": "eligible",
   332:       "coverage_status": "mapped",
   333:       "map_path": "bibliotecas/tupi.map.json",
   334:       "exclusion_kind": "none",
   335:       "owner_decision": null,
   336:       "evidence": [
   337:         {
   338:           "citation": "CMakeLists.txt:3",
   339:           "symbol": "tupi",
   340:           "source_kind": "build",
   341:           "root_commit": "0647f4acf044c922930405d6af5f5a3162eb5ec5"
   342:         }
   343:       ]
   344:     },
   345:     {
   346:       "library_id": "uitp_indexer",
   347:       "canonical_name": "uitp_indexer",
   348:       "root_commit": "cd7c4b517a8d04e3663bd41b4101f3a97648b18c",
   349:       "checkouts": [
   350:         {
   351:           "path": "uitp_indexer",
   352:           "worktree": false,
   353:           "selected": true
   354:         },
   355:         {
   356:           "path": "uitp_indexer__uitp_indexer-bench_worktree",
   357:           "worktree": true,
   358:           "selected": false
   359:         },
   360:         {
   361:           "path": "uitp_indexer__uitp_indexer-dev_worktree",
   362:           "worktree": true,
   363:           "selected": false
   364:         },
   365:         {
   366:           "path": "uitp_indexer__uitp_indexer-master-medicao_worktree",
   367:           "worktree": true,
   368:           "selected": false
   369:         },
   370:         {
   371:           "path": "uitp_indexer__uitp_indexer-pr28_worktree",
   372:           "worktree": true,
   373:           "selected": false
   374:         }
   375:       ],
   376:       "eligibility": "eligible",
   377:       "coverage_status": "mapped",
   378:       "map_path": "bibliotecas/uitp_indexer.map.json",
   379:       "exclusion_kind": "none",
   380:       "owner_decision": null,
   381:       "evidence": [
   382:         {
   383:           "citation": "CMakeLists.txt:6",
   384:           "symbol": "uitp_indexer",
   385:           "source_kind": "build",
   386:           "root_commit": "cd7c4b517a8d04e3663bd41b4101f3a97648b18c"
   387:         }
   388:       ]
   389:     },
   390:     {
   391:       "library_id": "xtplib_c",
   392:       "canonical_name": "xtplib_c",
   393:       "root_commit": "80a00b0b99671d69c99a6fe25c9c08e3b3ba7bad",
   394:       "checkouts": [
   395:         {
   396:           "path": "xtplib_c",
   397:           "worktree": false,
   398:           "selected": true
   399:         },
   400:         {
   401:           "path": "xtplib_c__xtplib_c-bench-ef1dc33_worktree",
   402:           "worktree": true,
   403:           "selected": false
   404:         },
   405:         {
   406:           "path": "xtplib_c__xtplib_c-pr11_worktree",
   407:           "worktree": true,
   408:           "selected": false
   409:         }
   410:       ],
   411:       "eligibility": "eligible",
   412:       "coverage_status": "mapped",
   413:       "map_path": "bibliotecas/xtplib_c.map.json",
   414:       "exclusion_kind": "none",
   415:       "owner_decision": null,
   416:       "evidence": [
   417:         {
   418:           "citation": "CMakeLists.txt:6",
   419:           "symbol": "xtplib_c",
   420:           "source_kind": "build",
   421:           "root_commit": "80a00b0b99671d69c99a6fe25c9c08e3b3ba7bad"
   422:         }
   423:       ]
   424:     }
   425:   ]
   426: }
````

## Guia completo — ent_geovation_sai_geovation

**FONTE INTEGRAL:** `/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/baseline-v1/map/bibliotecas/ent_geovation_sai_geovation.md`  
**SHA-256:** `87703bbaccc35d48421687935292af549e1ba2f546406b7ac10436f60af40859`  
Prefixos `linha:` acrescentados; nenhuma linha da fonte foi omitida.

````markdown
     1: # Mapa arquitetural: ent_geovation / sai_geovation
     2: 
     3: Canon: [02-canon.json](../../../production-cell-mapeamento/02-canon.json)
     4: 
     5: Mapa JSON correspondente: [ent_geovation_sai_geovation.map.json](ent_geovation_sai_geovation.map.json).
     6: 
     7: ## Identity and coverage
     8: 
     9: - [fato observado] Uma única project identity, `ent_geovation_sai_geovation`, cobre dois checkouts e um root commit comum, `cb2d1f381149185d0062da14b1bc5a54a68f85ab`. Eles permanecem perfis distintos e não duas bibliotecas independentes.
    10: - [fato observado] Perfil `ent_geovation`: branch `fix/missing-xtplib_c-link`, HEAD `0bfc01128c93ebb49053ce1fe99f2b3b7cc31554`, dirty status vazio. Perfil `sai_geovation`: branch `master`, HEAD `1a7c232897d552c26ab3df14c768d69e4f1de682`, dirty status vazio. Os dados vêm de consultas git locais read-only.
    11: - [fato observado] O build configura um executável WebSintesi por perfil e uma static library de suporte por checkout. `libent_geovation.a` e `libsai_geovation.a` arquivam os objetos de `Comum`; os adapters são ligados diretamente aos executáveis (`evidence:geovation:ent:build-exe`, `evidence:geovation:sai:build-exe`, `evidence:geovation:ent:build-comum`, `evidence:geovation:sai:build-comum`).
    12: - Cobertura de produção: entradas lidas `ent_geovation.c`, `trace_filter.c`, `sai_geovation.c`, quatro headers locais, fontes de metadados e regras tgproj/Makefile dos dois checkouts. O mapa contém **4 camadas, 8 módulos, 2 public APIs, 9 objetos de state, 8 acoplamentos e 59 referências de evidência**.
    13: - A diferença de HEAD não foi convertida em defeito. Ela explica a dependência extra `xtplib_c` do perfil de entrada, enquanto o perfil de saída permanece com uma lista de link própria (`evidence:geovation:ent:link-core`, `evidence:geovation:sai:link-core`).
    14: 
    15: ## Layers and responsibilities
    16: 
    17: - [fato observado] `entry-integration`: cada executável recebe o mesmo macro entrypoint `FUNCAO_WS`, mas com implementação e parâmetros próprios. O perfil de entrada configura metadata e saída tupi; o de saída prepara leitura sequencial tupi (`evidence:geovation:ent:entry`, `evidence:geovation:ent:open-output`, `evidence:geovation:sai:entry`, `evidence:geovation:sai:open-read`).
    18: - [fato observado] `format-conversion`: entrada lê Geovation e grava tupi; saída lê tupi e grava Geovation. O descriptor do `tupi_data` é o contrato compartilhado com o backend Geovation (`evidence:geovation:ent:reader-init`, `evidence:geovation:ent:write`, `evidence:geovation:sai:writer-open`, `evidence:geovation:sai:write-batch`).
    19: - [fato observado] `input-selection-and-geometry`: somente a entrada acrescenta seleção por palavras/ranges, opção somente-headers, metadata de aquisição, `TRC_TYPE`, header summary e conversão opcional de grid (`evidence:geovation:ent:filter-query`, `evidence:geovation:ent:header-only`, `evidence:geovation:ent:metadata`, `evidence:geovation:ent:grid-read`, `evidence:geovation:ent:summary`).
    20: - [fato observado] `build-support`: os fontes `Comum/tgproj_constantes.c` fornecem metadados globais para tglog; as regras comuns não compilam os adapters para as static libraries (`evidence:geovation:ent:project-constants`, `evidence:geovation:sai:project-constants`, `evidence:geovation:ent:build-comum`, `evidence:geovation:sai:build-comum`).
    21: 
    22: ## Public API
    23: 
    24: - A superfície externa comprovada contém **duas funções de integração**: `void FUNCAO_WS(void)` em `ent_geovation` e a mesma assinatura em `sai_geovation`. São entrypoints de executáveis separados, não dois métodos de uma única biblioteca C (`evidence:geovation:ent:entry`, `evidence:geovation:sai:entry`).
    25: - **Zero public headers instalados/exportados foram evidenciados.** `ent_geovation.h` só contém include guard e `sai_geovation.h` está vazio. `trace_filter.h` declara tipos e duas operações locais de lifecycle, mas não possui regra de exportação (`evidence:geovation:ent:header`, `evidence:geovation:sai:header`, `evidence:geovation:ent:filter-types`, `evidence:geovation:ent:build-exe`, `evidence:geovation:sai:build-exe`).
    26: - A inspeção read-only suplementar por `nm` dos objetos pré-existentes mostrou `funcao_ws_` nos dois objetos de adapter e símbolos globais para helpers como `set_global_word` e `extract_trace_filter`. Linkage global sem header/exportação não os promoveu a public API; esses binários não foram reconstruídos nesta análise (`evidence:geovation:ent:entry`, `evidence:geovation:sai:entry`, `evidence:geovation:ent:set-global-word`, `evidence:geovation:ent:filter-parse`).
    27: - Fluxo de entrada: parâmetros WebSintesi → `tupi_new_data` → metadata/header-only/grid → `g2_reader_init` com query e descriptor → abertura pipe/disco → batches Geovation → `tupi_write` por trace → summary e cleanup (`evidence:geovation:ent:data-init`, `evidence:geovation:ent:reader-init`, `evidence:geovation:ent:open-output`, `evidence:geovation:ent:reader-batch`, `evidence:geovation:ent:write`, `evidence:geovation:ent:data-cleanup`).
    28: - Fluxo de saída: parâmetros/mapfile → `tupi_new_data` → `tupi_open_read` → `g2_writer_open` com descriptor → batches de leitura tupi → `g2_writer_write` por batch → cleanup (`evidence:geovation:sai:data-init`, `evidence:geovation:sai:open-read`, `evidence:geovation:sai:writer-open`, `evidence:geovation:sai:read-batch`, `evidence:geovation:sai:write-batch`, `evidence:geovation:sai:data-cleanup`).
    29: 
    30: ## Internal modules
    31: 
    32: - `ent-lifecycle` e `sai-lifecycle` concentram parâmetros, recursos e finalização em `FUNCAO_WS`; os headers homônimos não carregam interface reutilizável (`evidence:geovation:ent:entry`, `evidence:geovation:sai:entry`, `evidence:geovation:ent:header`, `evidence:geovation:sai:header`).
    33: - `ent-conversion` reutiliza 100000 `tupi_trace` entre chamadas de `g2_reader_read`, chama `tupi_write` por trace e acumula valores de header para `ihs_print_summary` (`evidence:geovation:ent:batch-size`, `evidence:geovation:ent:batch-alloc`, `evidence:geovation:ent:reader-batch`, `evidence:geovation:ent:write`, `evidence:geovation:ent:summary`).
    34: - `sai-conversion` reutiliza 1000 `tupi_trace`, interrompe o preenchimento no fim do dado e passa o tamanho real `i` do último batch a `g2_writer_write` (`evidence:geovation:sai:batch-size`, `evidence:geovation:sai:read-batch`, `evidence:geovation:sai:write-batch`).
    35: - `ent-filter` agrupa cada entrada em conjuntos key/min/max/inc. Ranges da mesma chave viram `OR`; chaves diferentes viram `AND`. `delete_trace_filter` percorre as duas listas ligadas e libera strings, ranges e filtros (`evidence:geovation:ent:filter-parse`, `evidence:geovation:ent:filter-query`, `evidence:geovation:ent:filter-delete`).
    36: - `ent-grid` executa `grid_LeGrid_geovation`, cria diretório com `mkdtemp`, grava com `grid_GravaGrid` e copia o path resultante para `itp_out.grid_path` (`evidence:geovation:ent:grid-read`, `evidence:geovation:ent:grid-temp`, `evidence:geovation:ent:grid-write`).
    37: - `ent-build-support` e `sai-build-support` tratam compilação e deploy como perfis relacionados, porém separados: a entrada exclui `websintesi/linux64e7` do deploy e a saída não declara exceção (`evidence:geovation:ent:deploy`, `evidence:geovation:sai:deploy`).
    38: 
    39: ## Dependencies
    40: 
    41: A direção é sempre **consumer → provider**. “Externo” abaixo significa externo à identidade compartilhada; tupi e os demais projetos do tree não foram absorvidos pelos adapters.
    42: 
    43: | Consumer | Provider | Evidência de include/símbolo | Evidência adicional de link |
    44: | --- | --- | --- | --- |
    45: | `ent-lifecycle` | WebSintesi / tglog | `WS_obtParamStr`, `WS_critRet` (`evidence:geovation:ent:params`) | `ws_pgm`, `tglog`, `ws_utils` (`evidence:geovation:ent:link-core`) |
    46: | `ent-conversion` | `itp_geovation` / `g2_reader` | `g2_reader_init`, `g2_reader_read`, `g2_reader_close` (`evidence:geovation:ent:reader-init`, `evidence:geovation:ent:reader-batch`, `evidence:geovation:ent:reader-close`) | `itp_geovation` (`evidence:geovation:ent:link-core`) |
    47: | `ent-conversion`, `ent-lifecycle` | tupi | `tupi_new_data`, `tupi_write`, `tupi_open_write*` (`evidence:geovation:ent:data-init`, `evidence:geovation:ent:write`, `evidence:geovation:ent:open-output`) | `tupi`, `itp` (`evidence:geovation:ent:link-core`) |
    48: | `ent-grid` | grid | `grid_LeGrid_geovation`, `grid_GravaGrid` (`evidence:geovation:ent:include-grid`, `evidence:geovation:ent:grid-read`, `evidence:geovation:ent:grid-write`) | `grid`, `CONVPROJCOOR` (`evidence:geovation:ent:link-core`) |
    49: | `ent-conversion` | `itp_header_summary_lib` | `ihs_append_trace_header_values` (`evidence:geovation:ent:include-summary`, `evidence:geovation:ent:summary`) | `itp_header_summary_lib`, `xtplib_c`; o último é evidência somente de link no adapter (`evidence:geovation:ent:link-core`) |
    50: | `sai-conversion` | `itp_geovation` / `g2_writer` | `g2_writer_open`, `g2_writer_write`, `g2_writer_close` (`evidence:geovation:sai:writer-open`, `evidence:geovation:sai:write-batch`, `evidence:geovation:sai:writer-close`) | `itp_geovation` (`evidence:geovation:sai:link-core`) |
    51: | `sai-conversion`, `sai-lifecycle` | tupi | `tupi_new_data`, `tupi_open_read`, `tupi_read`, `tupi_delete_data` (`evidence:geovation:sai:data-init`, `evidence:geovation:sai:open-read`, `evidence:geovation:sai:read-batch`, `evidence:geovation:sai:data-cleanup`) | `tupi`, `itp` (`evidence:geovation:sai:link-core`) |
    52: | `ent-filter` | WebSintesi | `WS_aborta` para range min > max (`evidence:geovation:ent:filter-parse`) | Base comum de link (`evidence:geovation:ent:link-core`) |
    53: 
    54: - Ambos herdam o conjunto Geovation resolvido por `G2_INFO_LINK`, além de `BaseGeof`, `utilsc`, `utilsf`, `utilsf90` e runtime de compilação/link. Essas entradas são arestas de link; nem todas têm uso direto por include/símbolo nos adapters (`evidence:geovation:ent:link-core`, `evidence:geovation:sai:link-core`).
    55: - C/POSIX fornece alocação, strings, streams, filesystem e `mkdtemp`. Não foi inferida dependência para outro projeto da mesma identidade: entrada não chama `sai_geovation.c` e saída não chama `ent_geovation.c` (`evidence:geovation:ent:grid-temp`, `evidence:geovation:ent:batch-alloc`, `evidence:geovation:sai:batch-alloc`).
    56: 
    57: ## Ownership and lifetime
    58: 
    59: - Cada `tupi_data` é stack-allocated no respectivo `FUNCAO_WS`; `tupi_new_data` e `tupi_delete_data` delimitam os recursos associados. `g2_reader`/`g2_writer` têm pares explícitos de open/close, executados antes da destruição do dado (`evidence:geovation:ent:data-init`, `evidence:geovation:ent:reader-close`, `evidence:geovation:ent:data-cleanup`, `evidence:geovation:sai:data-init`, `evidence:geovation:sai:writer-close`, `evidence:geovation:sai:data-cleanup`).
    60: - Os arrays de traces pertencem ao frame do adapter. Todos os elementos são inicializados antes do loop, destruídos individualmente e só então o array é liberado (`evidence:geovation:ent:batch-alloc`, `evidence:geovation:ent:batch-cleanup`, `evidence:geovation:sai:batch-alloc`, `evidence:geovation:sai:batch-cleanup`).
    61: - `trace_filter` possui ownership recursivo local: a operação de delete libera as três strings de cada range antes dos nós. O caller a executa no fim quando `flagSelectTraces` está ativo (`evidence:geovation:ent:filter-delete`, `evidence:geovation:ent:filter-cleanup`).
    62: - [questão aberta] Os `map_words` dos dois perfis são alocados e carregados pelo adapter, mas nenhuma operação local de destruição aparece no caminho lido. Não se presumiu free indireto no backend Geovation (`evidence:geovation:ent:mapfile`, `evidence:geovation:ent:end`, `evidence:geovation:sai:mapfile`, `evidence:geovation:sai:end`).
    63: - [questão aberta] O diretório temporário do grid permanece sem cleanup visível no adapter; o responsável por sua remoção não ficou estabelecido (`evidence:geovation:ent:grid-temp`, `evidence:geovation:ent:grid-write`, `evidence:geovation:ent:end`).
    64: 
    65: ## State and concurrency
    66: 
    67: - O estado explícito da entrada contém metadata, query, reader, trace buffer, `samples_size`, `grid_path`, `layout.num_traces` e dados do summary. O estado da saída contém leitura sequencial, writer, modo pipe/disco e trace buffer (`evidence:geovation:ent:metadata`, `evidence:geovation:ent:reader-batch`, `evidence:geovation:ent:grid-write`, `evidence:geovation:sai:pipe`, `evidence:geovation:sai:read-batch`).
    68: - `set_global_word` não mantém global de processo: ele grava uma global word no objeto tupi recebido por ponteiro. Os metadados globais tgproj ficam em `Comum`, fora do estado mutável dos adapters (`evidence:geovation:ent:set-global-word`, `evidence:geovation:ent:project-constants`, `evidence:geovation:sai:project-constants`).
    69: - [fato observado] A execução visível é sequencial nos dois perfis. Não há criação local de threads, fork, MPI ou região paralela nos fontes lidos; `g2_reader_read`, `tupi_read` e as escritas ocorrem em loops lineares (`evidence:geovation:ent:reader-batch`, `evidence:geovation:sai:read-batch`, `evidence:geovation:sai:write-batch`).
    70: - [questão aberta] Thread safety e reentrância não foram estabelecidos para `FUNCAO_WS`, backend Geovation, tupi, mapfile ou summary. Flags de link/runtime não demonstram paralelismo útil nem segurança concorrente.
    71: 
    72: ## Coupling and invariants
    73: 
    74: - O acoplamento central é semântico: o mesmo descriptor orienta o mapeamento de headers Geovation e tupi nos dois sentidos (`evidence:geovation:ent:reader-init`, `evidence:geovation:sai:writer-open`).
    75: - Os tamanhos de batch não são intercambiáveis sem reavaliar memória e comportamento de backend. Entrada aloca 100000 traces e escreve individualmente; saída aloca 1000 e escreve o batch inteiro (`evidence:geovation:ent:batch-size`, `evidence:geovation:ent:write`, `evidence:geovation:sai:batch-size`, `evidence:geovation:sai:write-batch`).
    76: - O modo pipe/disco da entrada é selecionado antes da abertura; o da saída é consultado após `tupi_open_read`. O nome `flag_use_pipe` declarado na saída não controla esse fluxo (`evidence:geovation:ent:open-output`, `evidence:geovation:sai:open-read`, `evidence:geovation:sai:pipe`).
    77: - Parâmetros e falhas fatais dependem de `WS_critRet`/`WS_aborta`; helpers tupi também usam `tupi_hoe` ou `TUPI_SUCCESS`. `FUNCAO_WS` retorna `void`, portanto os call sites não formam uma C return-code API unificada (`evidence:geovation:ent:params`, `evidence:geovation:ent:set-global-word`, `evidence:geovation:sai:data-error`, `evidence:geovation:sai:read-error`).
    78: - [questão aberta] `extract_query` tem retorno de contagem/erro e `tupi_write`/`g2_writer_write` têm efeitos externos, mas os retornos desses call sites não são verificados pelo adapter. Isso limita a descrição de propagação de erros; não foi classificado como bug sem execução ou contrato reaberto dos providers (`evidence:geovation:ent:filter-query`, `evidence:geovation:ent:filter-use`, `evidence:geovation:ent:write`, `evidence:geovation:sai:write-batch`).
    79: 
    80: ## Evidence and limitations
    81: 
    82: ### Classificação e método
    83: 
    84: - **Fato observado**: alegações acompanhadas por referências completas listadas no catálogo abaixo, resolvíveis no checkout indicado. **Questão aberta**: limitação explicitada sem inferir comportamento a partir de nome de função ou pasta.
    85: - Não houve build, execução ou teste de dados. A leitura de símbolos dos objetos pré-existentes foi apenas uma checagem suplementar de exportação física; nenhuma evidência durável depende exclusivamente desses binários.
    86: - A cobertura limitou-se ao código/build dos dois adapters. Não se inferiram lifetime, thread safety, error handling ou ownership interno de `g2_reader`, `g2_writer`, tupi e `itp_header_summary_lib` além dos call sites citados.
    87: - Permanecem abertos: destruição de `map_words`, remoção do diretório temporário de grid, propagação ignorada de alguns retornos e comportamento concorrente. Nenhuma divergência entre os perfis foi tratada como defeito sem evidência adicional.
    88: 
    89: ### Catálogo de evidências deste mapa
    90: 
    91: Root commit comum: `cb2d1f381149185d0062da14b1bc5a54a68f85ab`. Cada citação é relativa ao checkout declarado; símbolo `null` indica evidência estrutural ou de build.
    92: 
    93: | Evidence ID | Checkout | Citation | Symbol | Source kind |
    94: | --- | --- | --- | --- | --- |
    95: | `evidence:geovation:ent:entry` | ent_geovation | `Websintesi/Fontes/ent_geovation.c:31` | `FUNCAO_WS` | code-source |
    96: | `evidence:geovation:sai:entry` | sai_geovation | `Websintesi/Fontes/sai_geovation.c:12` | `FUNCAO_WS` | code-source |
    97: | `evidence:geovation:ent:params` | ent_geovation | `Websintesi/Fontes/ent_geovation.c:76` | `WS_obtParamStr` | code-source |
    98: | `evidence:geovation:sai:params` | sai_geovation | `Websintesi/Fontes/sai_geovation.c:37` | `WS_obtParamStr` | code-source |
    99: | `evidence:geovation:ent:metadata` | ent_geovation | `Websintesi/Fontes/ent_geovation.c:225` | `set_global_word` | code-source |
   100: | `evidence:geovation:ent:open-output` | ent_geovation | `Websintesi/Fontes/ent_geovation.c:269` | `null` | code-source |
   101: | `evidence:geovation:ent:data-init` | ent_geovation | `Websintesi/Fontes/ent_geovation.c:214` | `tupi_new_data` | code-source |
   102: | `evidence:geovation:ent:data-cleanup` | ent_geovation | `Websintesi/Fontes/ent_geovation.c:318` | `tupi_delete_data` | code-source |
   103: | `evidence:geovation:ent:header-only` | ent_geovation | `Websintesi/Fontes/ent_geovation.c:216` | `null` | code-source |
   104: | `evidence:geovation:ent:reader-init` | ent_geovation | `Websintesi/Fontes/ent_geovation.c:261` | `g2_reader_init` | code-source |
   105: | `evidence:geovation:ent:reader-batch` | ent_geovation | `Websintesi/Fontes/ent_geovation.c:292` | `g2_reader_read` | code-source |
   106: | `evidence:geovation:ent:reader-close` | ent_geovation | `Websintesi/Fontes/ent_geovation.c:311` | `g2_reader_close` | code-source |
   107: | `evidence:geovation:ent:write` | ent_geovation | `Websintesi/Fontes/ent_geovation.c:298` | `tupi_write` | code-source |
   108: | `evidence:geovation:ent:summary` | ent_geovation | `Websintesi/Fontes/ent_geovation.c:299` | `ihs_append_trace_header_values` | code-source |
   109: | `evidence:geovation:ent:grid-read` | ent_geovation | `Websintesi/Fontes/ent_geovation.c:238` | `grid_LeGrid_geovation` | code-source |
   110: | `evidence:geovation:ent:grid-temp` | ent_geovation | `Websintesi/Fontes/ent_geovation.c:244` | `mkdtemp` | code-source |
   111: | `evidence:geovation:ent:grid-write` | ent_geovation | `Websintesi/Fontes/ent_geovation.c:256` | `grid_GravaGrid` | code-source |
   112: | `evidence:geovation:ent:filter-types` | ent_geovation | `Websintesi/Fontes/trace_filter.h:11` | `trace_filter` | code-header |
   113: | `evidence:geovation:ent:filter-new` | ent_geovation | `Websintesi/Fontes/trace_filter.c:17` | `new_trace_filter` | code-source |
   114: | `evidence:geovation:ent:filter-parse` | ent_geovation | `Websintesi/Fontes/trace_filter.c:57` | `extract_trace_filter` | code-source |
   115: | `evidence:geovation:ent:filter-query` | ent_geovation | `Websintesi/Fontes/trace_filter.c:117` | `extract_query` | code-source |
   116: | `evidence:geovation:ent:filter-use` | ent_geovation | `Websintesi/Fontes/ent_geovation.c:151` | `extract_query` | code-source |
   117: | `evidence:geovation:ent:filter-delete` | ent_geovation | `Websintesi/Fontes/trace_filter.c:25` | `delete_trace_filter` | code-source |
   118: | `evidence:geovation:ent:filter-cleanup` | ent_geovation | `Websintesi/Fontes/ent_geovation.c:321` | `delete_trace_filter` | code-source |
   119: | `evidence:geovation:ent:set-global-word` | ent_geovation | `Websintesi/Fontes/ent_geovation.c:23` | `set_global_word` | code-source |
   120: | `evidence:geovation:ent:batch-size` | ent_geovation | `Websintesi/Fontes/ent_geovation.c:73` | `traces_per_iter` | code-source |
   121: | `evidence:geovation:ent:batch-alloc` | ent_geovation | `Websintesi/Fontes/ent_geovation.c:277` | `malloc` | code-source |
   122: | `evidence:geovation:ent:batch-cleanup` | ent_geovation | `Websintesi/Fontes/ent_geovation.c:314` | `tupi_delete_trace` | code-source |
   123: | `evidence:geovation:ent:mapfile` | ent_geovation | `Websintesi/Fontes/ent_geovation.c:137` | `load_map_words` | code-source |
   124: | `evidence:geovation:ent:end` | ent_geovation | `Websintesi/Fontes/ent_geovation.c:326` | `null` | code-source |
   125: | `evidence:geovation:sai:data-init` | sai_geovation | `Websintesi/Fontes/sai_geovation.c:73` | `tupi_new_data` | code-source |
   126: | `evidence:geovation:sai:open-read` | sai_geovation | `Websintesi/Fontes/sai_geovation.c:78` | `tupi_open_read` | code-source |
   127: | `evidence:geovation:sai:pipe` | sai_geovation | `Websintesi/Fontes/sai_geovation.c:84` | `tupi_is_pipe` | code-source |
   128: | `evidence:geovation:sai:data-cleanup` | sai_geovation | `Websintesi/Fontes/sai_geovation.c:123` | `tupi_delete_data` | code-source |
   129: | `evidence:geovation:sai:writer-open` | sai_geovation | `Websintesi/Fontes/sai_geovation.c:90` | `g2_writer_open` | code-source |
   130: | `evidence:geovation:sai:writer-close` | sai_geovation | `Websintesi/Fontes/sai_geovation.c:116` | `g2_writer_close` | code-source |
   131: | `evidence:geovation:sai:batch-size` | sai_geovation | `Websintesi/Fontes/sai_geovation.c:92` | `nTraces` | code-source |
   132: | `evidence:geovation:sai:batch-alloc` | sai_geovation | `Websintesi/Fontes/sai_geovation.c:93` | `malloc` | code-source |
   133: | `evidence:geovation:sai:batch-cleanup` | sai_geovation | `Websintesi/Fontes/sai_geovation.c:119` | `tupi_delete_trace` | code-source |
   134: | `evidence:geovation:sai:read-batch` | sai_geovation | `Websintesi/Fontes/sai_geovation.c:104` | `tupi_read` | code-source |
   135: | `evidence:geovation:sai:write-batch` | sai_geovation | `Websintesi/Fontes/sai_geovation.c:109` | `g2_writer_write` | code-source |
   136: | `evidence:geovation:sai:data-error` | sai_geovation | `Websintesi/Fontes/sai_geovation.c:75` | `WS_aborta` | code-source |
   137: | `evidence:geovation:sai:read-error` | sai_geovation | `Websintesi/Fontes/sai_geovation.c:105` | `WS_aborta` | code-source |
   138: | `evidence:geovation:sai:mapfile` | sai_geovation | `Websintesi/Fontes/sai_geovation.c:54` | `load_map_words` | code-source |
   139: | `evidence:geovation:sai:end` | sai_geovation | `Websintesi/Fontes/sai_geovation.c:125` | `null` | code-source |
   140: | `evidence:geovation:ent:header` | ent_geovation | `Websintesi/Fontes/ent_geovation.h:1` | `ENT_GEOVATION_H_` | code-header |
   141: | `evidence:geovation:sai:header` | sai_geovation | `Websintesi/Fontes/sai_geovation.h:1` | `null` | code-header |
   142: | `evidence:geovation:ent:project-constants` | ent_geovation | `Comum/tgproj_constantes.c:12` | `tgproj_projeto` | code-source |
   143: | `evidence:geovation:sai:project-constants` | sai_geovation | `Comum/tgproj_constantes.c:12` | `tgproj_projeto` | code-source |
   144: | `evidence:geovation:ent:build-exe` | ent_geovation | `Websintesi/Fontes/Makefile:39` | `PACOTE_PRODUTO` | build |
   145: | `evidence:geovation:sai:build-exe` | sai_geovation | `Websintesi/Fontes/Makefile:39` | `PACOTE_PRODUTO` | build |
   146: | `evidence:geovation:ent:build-comum` | ent_geovation | `Comum/Makefile:36` | `COMUM_PRODUTO` | build |
   147: | `evidence:geovation:sai:build-comum` | sai_geovation | `Comum/Makefile:36` | `COMUM_PRODUTO` | build |
   148: | `evidence:geovation:ent:link-core` | ent_geovation | `Websintesi/Fontes/set_ambiente.sh:44` | `PACOTE_LIBS` | build |
   149: | `evidence:geovation:sai:link-core` | sai_geovation | `Websintesi/Fontes/set_ambiente.sh:40` | `PACOTE_LIBS` | build |
   150: | `evidence:geovation:ent:deploy` | ent_geovation | `.tgproj/tgproj.conf:75` | `deploy.groups` | build |
   151: | `evidence:geovation:sai:deploy` | sai_geovation | `.tgproj/tgproj.conf:75` | `deploy.groups` | build |
   152: | `evidence:geovation:ent:include-grid` | ent_geovation | `Websintesi/Fontes/ent_geovation.c:10` | `null` | code-source |
   153: | `evidence:geovation:ent:include-summary` | ent_geovation | `Websintesi/Fontes/ent_geovation.c:19` | `null` | code-source |
````

## Guia completo — ent_itp

**FONTE INTEGRAL:** `/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/baseline-v1/map/bibliotecas/ent_itp.md`  
**SHA-256:** `29b45c1fc9ddc02ced894a4286238ff87acdc75a4e1d0f8089015b77450cf49f`  
Prefixos `linha:` acrescentados; nenhuma linha da fonte foi omitida.

````markdown
     1: # Mapa arquitetural: ent_itp
     2: 
     3: Canon: [02-canon.json](../../../production-cell-mapeamento/02-canon.json)
     4: 
     5: Mapa JSON correspondente: [ent_itp.map.json](ent_itp.map.json).
     6: 
     7: ## Identity and coverage
     8: 
     9: - [fato observado] Projeto `ent_itp`, checkout `ent_itp`, branch `feature/parallel-index-feed`, HEAD `39d7a20c239ac1f5d8ec7c1092705655b65ee0ad` e root commit `79a490cb8a33cc09c0be7a711467fbce249dc773`.
    10: - [fato observado] `git status --short --branch` não mostrou modificações, staged changes nem untracked; working tree e HEAD coincidem no escopo lido.
    11: - Cobertura: quatro headers Comum, quatro fontes C Comum, três arquivos C/H do frontend, 8 módulos e quatro camadas. Testes e documentos não ampliam a public API.
    12: 
    13: ## Layers and responsibilities
    14: 
    15: - A shared contract expõe grid, time window, trace filter e helpers inline; sua ABI referencia tipos de tupi/grid (`evidence:ent_itp:grid:header`, `evidence:ent_itp:time:type`).
    16: - O frontend obtém parâmetros, abre input, seleciona traces, monta grid/layout e grava output. Há caminhos headers-only, sequencial e indexado (`evidence:ent_itp:flow:headers-only`, `evidence:ent_itp:flow:indexed-read`, `evidence:ent_itp:flow:sequential-read`).
    17: - Parallel index é uma camada interna do frontend, não uma API de `libent_itp`; itera records em rounds e usa uitp_indexer_feed_* (`evidence:ent_itp:feed:begin`, `evidence:ent_itp:feed:round-end`).
    18: 
    19: ## Public API
    20: 
    21: - Contagem mecânica do mapa: **35 entradas** — 22 functions, 6 types, 6 constants, 1 binding entry point, todos C.
    22: - Os 34 itens C compartilhados vêm de `itp_grid.h`, `itp_time_window.h`, `itp_trace_filter.h` e `min_max.h`; `FUNCAO_WS` é listado separadamente como binding do frontend (`evidence:ent_itp:grid:header`, `evidence:ent_itp:time:header`, `evidence:ent_itp:filter:header`, `evidence:ent_itp:minmax:header`, `evidence:ent_itp:entry`).
    23: - A separação considera consumo real pelos frontends/testes e build estático. Globais tgproj sem header e funções sem declaração compartilhada não viram public API (`evidence:ent_itp:metadata:globals`, `evidence:ent_itp:build:sources`).
    24: - `crit_test_parm_grid_manual` e `mod_obt_parm_grid_manual` aparecem no header de grid mas são definidos no adaptador WebSintesi (`evidence:ent_itp:params:grid-defs`, `evidence:ent_itp:params:grid-obt-def`).
    25: - `min`/`max` são declarações inline; o mapa não afirma exportação de uma definição externa pela biblioteca estática (`evidence:ent_itp:minmax:header`).
    26: 
    27: ## Internal modules
    28: 
    29: - `input-parameters` concentra o contrato WS e parâmetros compostos; `input-orchestration` mantém o fluxo e os handles externos (`evidence:ent_itp:params:read`, `evidence:ent_itp:entry`).
    30: - `trace-filter` aplica AND entre words e OR entre ranges; segment usa headers min/max para descarte antes da leitura completa (`evidence:ent_itp:filter:segment`, `evidence:ent_itp:flow:sequential-read`).
    31: - `parallel-index-feed` separa contagem da partition, execução do round e finalização; seus helpers são static ou internos ao frontend (`evidence:ent_itp:feed:helper`).
    32: 
    33: ## Dependencies
    34: 
    35: - **ent_itp → tupi**: includes públicos e chamadas para dados, traces, words e I/O; o link também declara `-ltupi` (`evidence:ent_itp:grid:tupi-include`, `evidence:ent_itp:flow:input`, `evidence:ent_itp:build:web-libs`).
    36: - **ent_itp → uitp_indexer**: `uitp_indexed_iterator_*`, `uitp_indexer_*` e feed symbols, com `-luitp_indexer` no link (`evidence:ent_itp:index:init`, `evidence:ent_itp:feed:begin`, `evidence:ent_itp:build:web-libs`).
    37: - **ent_itp → xtplib_c**: `XTP_Data`, configuração de spill, abertura/leitura do índice e `-lxtplib_c` (`evidence:ent_itp:spill:global`, `evidence:ent_itp:index:layout`, `evidence:ent_itp:build:web-libs`).
    38: - **ent_itp → itp**: `itp_value_t` surge na ABI por tupi_types e o frontend liga `-litp`; não se infere uma include edge independente adicional (`evidence:ent_itp:grid:words`, `evidence:ent_itp:build:web-libs`).
    39: - **ent_itp → grid/mod_GeradorGrid/CONVPROJCOOR/mod_Define_proj_coord**: headers e symbols de grid/projeção, com suas flags de link agrupadas (`evidence:ent_itp:grid:grid-include`, `evidence:ent_itp:grid:generator-include`, `evidence:ent_itp:grid:proj-include`, `evidence:ent_itp:grid:header`, `evidence:ent_itp:build:web-libs`).
    40: - **ent_itp → WebSintesi e demais TG libs**: `FUNCAO_WS`, `WS_*` e a lista de link do frontend. BaseGeof aparece por link; este mapa não lhe atribui symbol edge sem prova (`evidence:ent_itp:entry`, `evidence:ent_itp:params:grid-defs`, `evidence:ent_itp:build:web-libs`).
    41: - **ent_itp → OpenMP/POSIX/shell**: pragmas e runtime OpenMP, `access`, e comandos de cópia/remoção no frontend (`evidence:ent_itp:build:openmp`, `evidence:ent_itp:system:shell-copy`, `evidence:ent_itp:system:shell-remove`).
    42: 
    43: ## Ownership and lifetime
    44: 
    45: - Tipos de grid/time window são valores do caller. `grid_words` guarda descritores e valores por cópia, não handles possuídos (`evidence:ent_itp:grid:words`, `evidence:ent_itp:time:type`).
    46: - O filtro é uma lista possuída pelo caller: extract usa malloc/strdup; clean percorre ranges e strings. O ponteiro externo não é zerado e não deve ser reutilizado sem nova inicialização (`evidence:ent_itp:filter:extract`, `evidence:ent_itp:filter:clean`).
    47: - `uitp_indexer`, dados tupi, iterators e traces pertencem ao fluxo que os inicializa; parallel feed toma esses objetos por referência sem alterar seu par init/finish (`evidence:ent_itp:index:init`, `evidence:ent_itp:index:finish`).
    48: - No parallel feed, cada worker tem `tupi_data` e `tupi_trace_header` próprios, destruídos antes de liberar os arrays do workspace (`evidence:ent_itp:feed:handles`, `evidence:ent_itp:feed:cleanup`).
    49: 
    50: ## State and concurrency
    51: 
    52: - O estado funcional inclui parâmetros, janela calculada, listas de filtro, layout, iterators e configuração de índice (`evidence:ent_itp:params:type`, `evidence:ent_itp:time:setup`, `evidence:ent_itp:index:layout`).
    53: - Cada round usa slots por k e reduction para filtrados; um erro é publicado por atomic write e aborta antes de feed_round_end (`evidence:ent_itp:feed:loop`, `evidence:ent_itp:feed:round-end`).
    54: - Apesar dos handles por worker, `filter_trace` altera `word.index` no filtro compartilhado. Portanto a implementação não sustenta uma declaração geral de thread safety (`evidence:ent_itp:filter:mutation`, `evidence:ent_itp:feed:trace`).
    55: - `perc_maior_que_100` é global mutável e `xtp_set_spill_buffer_bytes` altera estado global do provider. Não há restauração nem disciplina de concorrência local para a configuração (`evidence:ent_itp:progress:global`, `evidence:ent_itp:spill:global`).
    56: - Não há execução paralela por partitions no parallel feed analisado: o caminho abre partition 1. `num_threads(n_threads)` registra um pedido ao runtime, não a equipe efetivamente concedida (`evidence:ent_itp:feed:handles`, `evidence:ent_itp:feed:loop`).
    57: 
    58: ## Coupling and invariants
    59: 
    60: - A posição de indexação é base 1 e o slot pertence ao round, não ao tid; isso preserva a relação entre posição lógica e índice mesmo com scheduling static (`evidence:ent_itp:feed:position`, `evidence:ent_itp:feed:trace`).
    61: - O build precisa habilitar OpenMP no fonte e no link; apenas ligar o runtime não ativa o pragma. Nenhum resultado local mede os workers concedidos (`evidence:ent_itp:build:openmp`, `evidence:ent_itp:feed:loop`).
    62: - A shared ABI expõe tipos não opacos de outros projetos, e duas funções cruzam a fronteira Comum/frontend. Isso acopla consumidores ao layout dos tipos e à composição final do executável (`evidence:ent_itp:grid:types`, `evidence:ent_itp:params:grid-defs`).
    63: - Como consequência da forma de cleanup, `clean_trace_filter` não é um reset reutilizável do ponteiro; o caller permanece responsável por não ler o head liberado (`evidence:ent_itp:filter:clean`).
    64: 
    65: ## Evidence and limitations
    66: 
    67: - **Fato observado**: as alegações estruturais apontam para o catálogo abaixo. **Inferência**: lifetimes de handles externos seguem os pares new/delete e o escopo dos chamadores locais.
    68: - Não houve build, testes nem inspeção de um arquivo estático do HEAD. Exportação é conclusão de headers compartilhados + build, não medição de symbol table.
    69: - Não se validou execução multi-partition do parallel feed, quantidade real de workers nem igualdade do índice. Comentários de sonda permanecem comentários, não medição deste mapa.
    70: - Thread safety fica **not established** para filtros e objetos públicos em geral; o mapa registra a mutação compartilhada encontrada em vez de repetir a garantia do comentário (`evidence:ent_itp:filter:mutation`).
    71: 
    72: ### Catálogo de evidências deste mapa
    73: 
    74: Root commit comum: `79a490cb8a33cc09c0be7a711467fbce249dc773`; checkout: `ent_itp`. Linhas e símbolos conforme o contrato `evidence.schema.json`.
    75: 
    76: | Evidence ID | Citation | Symbol | Source kind |
    77: | --- | --- | --- | --- |
    78: | `evidence:ent_itp:build:archive` | `Comum/Makefile:81` | `PRODUTO` | build |
    79: | `evidence:ent_itp:build:sources` | `Comum/tgmake_usr_gera.sh:24` | `USR_SRC_CC` | build |
    80: | `evidence:ent_itp:build:web` | `Websintesi/Fontes/Makefile:54` | `PRODUTO` | build |
    81: | `evidence:ent_itp:build:web-libs` | `Websintesi/Fontes/tgmake_usr_set_ambiente.sh:18` | `USR_LIBS` | build |
    82: | `evidence:ent_itp:build:openmp` | `Websintesi/Fontes/tgmake_usr_set_ambiente.sh:16` | `TGMAKE_CCFLAGS` | build |
    83: | `evidence:ent_itp:grid:header` | `Comum/itp_grid.h:54` | `mod_ini_grid_manual` | code-header |
    84: | `evidence:ent_itp:grid:grid-include` | `Comum/itp_grid.h:4` | null | code-header |
    85: | `evidence:ent_itp:grid:generator-include` | `Comum/itp_grid.h:6` | null | code-header |
    86: | `evidence:ent_itp:grid:proj-include` | `Comum/itp_grid.h:7` | null | code-header |
    87: | `evidence:ent_itp:grid:tupi-include` | `Comum/itp_grid.h:8` | null | code-header |
    88: | `evidence:ent_itp:grid:types` | `Comum/itp_grid.h:14` | `PARM_DEFGRID` | code-header |
    89: | `evidence:ent_itp:grid:words` | `Comum/itp_grid.h:40` | `grid_words` | code-header |
    90: | `evidence:ent_itp:grid:origin` | `Comum/itp_grid.h:34` | `GRID_ORIGEM` | code-header |
    91: | `evidence:ent_itp:grid:info` | `Comum/itp_grid.c:26` | `grid_words_info` | code-source |
    92: | `evidence:ent_itp:time:header` | `Comum/itp_time_window.h:22` | `setup_time_window` | code-header |
    93: | `evidence:ent_itp:time:type` | `Comum/itp_time_window.h:10` | `TIME_WINDOW` | code-header |
    94: | `evidence:ent_itp:time:setup` | `Comum/itp_time_window.c:10` | `setup_time_window` | code-source |
    95: | `evidence:ent_itp:time:write` | `Comum/itp_time_window.c:85` | `time_window_write` | code-source |
    96: | `evidence:ent_itp:filter:header` | `Comum/itp_trace_filter.h:33` | `is_value_in_filter_range` | code-header |
    97: | `evidence:ent_itp:filter:types` | `Comum/itp_trace_filter.h:10` | `FILTER_RANGE` | code-header |
    98: | `evidence:ent_itp:filter:extract` | `Comum/itp_trace_filter.c:34` | `extract_trace_filter` | code-source |
    99: | `evidence:ent_itp:filter:segment` | `Comum/itp_trace_filter.c:174` | `filter_segment` | code-source |
   100: | `evidence:ent_itp:filter:trace` | `Comum/itp_trace_filter.c:262` | `filter_trace` | code-source |
   101: | `evidence:ent_itp:filter:mutation` | `Comum/itp_trace_filter.c:284` | `filter_trace` | code-source |
   102: | `evidence:ent_itp:filter:clean` | `Comum/itp_trace_filter.c:319` | `clean_trace_filter` | code-source |
   103: | `evidence:ent_itp:minmax:header` | `Comum/min_max.h:15` | `min` | code-header |
   104: | `evidence:ent_itp:params:type` | `Websintesi/Fontes/entrada_itp_params.h:14` | `itp_entrada_params` | code-header |
   105: | `evidence:ent_itp:params:read` | `Websintesi/Fontes/ent.c:427` | `itp_entrada_params` | code-source |
   106: | `evidence:ent_itp:params:grid-defs` | `Websintesi/Fontes/entrada_itp_params.c:8` | `crit_test_parm_grid_manual` | code-source |
   107: | `evidence:ent_itp:params:grid-obt-def` | `Websintesi/Fontes/entrada_itp_params.c:39` | `mod_obt_parm_grid_manual` | code-source |
   108: | `evidence:ent_itp:entry` | `Websintesi/Fontes/ent.c:382` | `FUNCAO_WS` | code-source |
   109: | `evidence:ent_itp:flow:input` | `Websintesi/Fontes/ent.c:469` | `tupi_new_data` | code-source |
   110: | `evidence:ent_itp:flow:process` | `Websintesi/Fontes/ent.c:234` | `process` | code-source |
   111: | `evidence:ent_itp:flow:indexed-read` | `Websintesi/Fontes/ent.c:258` | `uitp_indexed_iterator_init` | code-source |
   112: | `evidence:ent_itp:flow:sequential-read` | `Websintesi/Fontes/ent.c:308` | `tupi_has_next_segment` | code-source |
   113: | `evidence:ent_itp:flow:output` | `Websintesi/Fontes/ent.c:1109` | `tupi_new_data` | code-source |
   114: | `evidence:ent_itp:flow:headers-only` | `Websintesi/Fontes/ent.c:477` | `flag_headers_only` | code-source |
   115: | `evidence:ent_itp:index:init` | `Websintesi/Fontes/ent.c:780` | `uitp_indexer_init` | code-source |
   116: | `evidence:ent_itp:index:finish` | `Websintesi/Fontes/ent.c:860` | `uitp_indexer_finish` | code-source |
   117: | `evidence:ent_itp:index:layout` | `Websintesi/Fontes/ent.c:864` | `xtp_open` | code-source |
   118: | `evidence:ent_itp:feed:helper` | `Websintesi/Fontes/ent.c:122` | `ent_itp_index_parallel` | code-source |
   119: | `evidence:ent_itp:feed:begin` | `Websintesi/Fontes/ent.c:135` | `uitp_indexer_feed_begin` | code-source |
   120: | `evidence:ent_itp:feed:handles` | `Websintesi/Fontes/ent.c:149` | `tupi_new_data` | code-source |
   121: | `evidence:ent_itp:feed:loop` | `Websintesi/Fontes/ent.c:167` | null | code-source |
   122: | `evidence:ent_itp:feed:position` | `Websintesi/Fontes/ent.c:171` | `reg` | code-source |
   123: | `evidence:ent_itp:feed:trace` | `Websintesi/Fontes/ent.c:177` | `uitp_indexer_feed_trace` | code-source |
   124: | `evidence:ent_itp:feed:round-end` | `Websintesi/Fontes/ent.c:194` | `uitp_indexer_feed_round_end` | code-source |
   125: | `evidence:ent_itp:feed:end` | `Websintesi/Fontes/ent.c:201` | `uitp_indexer_feed_end` | code-source |
   126: | `evidence:ent_itp:feed:cleanup` | `Websintesi/Fontes/ent.c:206` | `tupi_delete_trace_header` | code-source |
   127: | `evidence:ent_itp:spill:global` | `Websintesi/Fontes/ent.c:776` | `xtp_set_spill_buffer_bytes` | code-source |
   128: | `evidence:ent_itp:progress:global` | `Websintesi/Fontes/ent.c:38` | `perc_maior_que_100` | code-source |
   129: | `evidence:ent_itp:metadata:globals` | `Comum/tgproj_constantes.c:12` | `tgproj_projeto` | code-source |
   130: | `evidence:ent_itp:system:shell-copy` | `Websintesi/Fontes/ent.c:640` | `system` | code-source |
   131: | `evidence:ent_itp:system:shell-remove` | `Websintesi/Fontes/ent.c:505` | `system` | code-source |
   132: | `evidence:ent_itp:api:type-parm-defgrid` | `Comum/itp_grid.h:14` | `PARM_DEFGRID` | code-header |
   133: | `evidence:ent_itp:api:type-grid-origem` | `Comum/itp_grid.h:34` | `GRID_ORIGEM` | code-header |
   134: | `evidence:ent_itp:api:constant-grid-ausente` | `Comum/itp_grid.h:35` | `GRID_AUSENTE` | code-header |
   135: | `evidence:ent_itp:api:constant-grid-projeto` | `Comum/itp_grid.h:35` | `GRID_PROJETO` | code-header |
   136: | `evidence:ent_itp:api:constant-grid-dado` | `Comum/itp_grid.h:35` | `GRID_DADO` | code-header |
   137: | `evidence:ent_itp:api:constant-grid-arquivo` | `Comum/itp_grid.h:35` | `GRID_ARQUIVO` | code-header |
   138: | `evidence:ent_itp:api:constant-grid-manual` | `Comum/itp_grid.h:35` | `GRID_MANUAL` | code-header |
   139: | `evidence:ent_itp:api:constant-grid-origem-str` | `Comum/itp_grid.h:38` | `GRID_ORIGEM_STR` | code-header |
   140: | `evidence:ent_itp:api:type-grid-words` | `Comum/itp_grid.h:40` | `grid_words` | code-header |
   141: | `evidence:ent_itp:api:function-mod-ini-grid-manual` | `Comum/itp_grid.h:54` | `mod_ini_grid_manual` | code-header |
   142: | `evidence:ent_itp:api:function-test-parm-grid-manual` | `Comum/itp_grid.h:56` | `test_parm_grid_manual` | code-header |
   143: | `evidence:ent_itp:api:function-crit-test-parm-grid-manual` | `Comum/itp_grid.h:58` | `crit_test_parm_grid_manual` | code-header |
   144: | `evidence:ent_itp:api:function-mod-obt-parm-grid-manual` | `Comum/itp_grid.h:60` | `mod_obt_parm_grid_manual` | code-header |
   145: | `evidence:ent_itp:api:function-compute-grid` | `Comum/itp_grid.h:62` | `compute_grid` | code-header |
   146: | `evidence:ent_itp:api:function-compute-grid-init` | `Comum/itp_grid.h:63` | `compute_grid_init` | code-header |
   147: | `evidence:ent_itp:api:function-grid-words-value` | `Comum/itp_grid.h:64` | `grid_words_value` | code-header |
   148: | `evidence:ent_itp:api:function-grid-words-info` | `Comum/itp_grid.h:65` | `grid_words_info` | code-header |
   149: | `evidence:ent_itp:api:function-compute-grid-finish` | `Comum/itp_grid.h:66` | `compute_grid_finish` | code-header |
   150: | `evidence:ent_itp:api:type-time-window` | `Comum/itp_time_window.h:10` | `TIME_WINDOW` | code-header |
   151: | `evidence:ent_itp:api:function-setup-time-window` | `Comum/itp_time_window.h:22` | `setup_time_window` | code-header |
   152: | `evidence:ent_itp:api:function-time-window-write` | `Comum/itp_time_window.h:24` | `time_window_write` | code-header |
   153: | `evidence:ent_itp:api:function-map-indices-to-range` | `Comum/itp_time_window.h:43` | `mapIndicesToRange` | code-header |
   154: | `evidence:ent_itp:api:function-calculate-mapped-value-with-bounds` | `Comum/itp_time_window.h:61` | `calculateMappedValueWithBounds` | code-header |
   155: | `evidence:ent_itp:api:type-filter-range` | `Comum/itp_trace_filter.h:10` | `FILTER_RANGE` | code-header |
   156: | `evidence:ent_itp:api:type-trace-filter` | `Comum/itp_trace_filter.h:22` | `TRACE_FILTER` | code-header |
   157: | `evidence:ent_itp:api:function-is-value-in-filter-range` | `Comum/itp_trace_filter.h:33` | `is_value_in_filter_range` | code-header |
   158: | `evidence:ent_itp:api:function-is-value-in-range` | `Comum/itp_trace_filter.h:34` | `is_value_in_range` | code-header |
   159: | `evidence:ent_itp:api:function-extract-trace-filter` | `Comum/itp_trace_filter.h:35` | `extract_trace_filter` | code-header |
   160: | `evidence:ent_itp:api:function-define-trace-filter` | `Comum/itp_trace_filter.h:36` | `define_trace_filter` | code-header |
   161: | `evidence:ent_itp:api:function-filter-segment` | `Comum/itp_trace_filter.h:37` | `filter_segment` | code-header |
   162: | `evidence:ent_itp:api:function-filter-trace` | `Comum/itp_trace_filter.h:38` | `filter_trace` | code-header |
   163: | `evidence:ent_itp:api:function-clean-trace-filter` | `Comum/itp_trace_filter.h:39` | `clean_trace_filter` | code-header |
   164: | `evidence:ent_itp:api:function-min` | `Comum/min_max.h:15` | `min` | code-header |
   165: | `evidence:ent_itp:api:function-max` | `Comum/min_max.h:20` | `max` | code-header |
   166: | `evidence:ent_itp:api:binding-websintesi-entry` | `Websintesi/Fontes/ent.c:382` | `FUNCAO_WS` | code-source |
````

## Guia completo — itp-external

**FONTE INTEGRAL:** `/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/baseline-v1/map/bibliotecas/itp-external.md`  
**SHA-256:** `7f04b3f6de101f4f20288e223c9a85df3963973dc576e79fdc9580a0b51a312b`  
Prefixos `linha:` acrescentados; nenhuma linha da fonte foi omitida.

````markdown
     1: # Mapa arquitetural: itp-external
     2: 
     3: Canon: [02-canon.json](../../../production-cell-mapeamento/02-canon.json)
     4: 
     5: Mapa JSON correspondente: [itp-external.map.json](itp-external.map.json).
     6: 
     7: Projeções correspondentes: [public-apis.json](../apis/public-apis.json) e
     8: [state-ownership.json](../estado/state-ownership.json).
     9: 
    10: ## Identity and coverage
    11: 
    12: - [fato observado] `library_id=itp-external`, checkout `itp-external`, branch `main`, HEAD
    13:   `5cf7f7267c32192e339e10e6deddb4d6d810e2c0`, status limpo. O root commit contratado é
    14:   `aeb1c3fc79999918e65020782df1532e52a613e7`.
    15: - **external/vendored: reference by default**. Uma única project identity contém quatro snapshots de distribuição; estes
    16:   não viram quatro novas identities e não se fundem com `itp`, `tupi`, `uitp_indexer` e `xtplib_c` internos.
    17: - [fato observado] A distribuição produz quatro archives independentes, com targets em `libitp/Makefile:8`,
    18:   `libtupi/Makefile:8`, `libuitp_indexer/Makefile:8` e `libxtplib_c/Makefile:8`; inclui dois exemplos, 218 arquivos de
    19:   dados sample e um PDF.
    20: - Cobertura: 33 arquivos em `libitp`, 22 em `libtupi`, 6 em `libuitp_indexer`, 23 em `libxtplib_c`, 4 em code samples,
    21:   218 em data samples, 1 PDF e 2 arquivos de raiz; total 309.
    22: 
    23: ## Layers and responsibilities
    24: 
    25: - **snapshot-libitp**: [fato observado] Snapshot external/vendored low-level de data, descriptor, partition, segment e
    26:   physical I/O. Modules: `libitp-configuration, libitp-result, libitp-word, libitp-default-words, libitp-descriptor,
    27:   libitp-data, libitp-partition, libitp-segment, libitp-descriptor-file, libitp-storage`
    28:   (`evidence:itp-external:libitp:build:target`, `evidence:itp-external:libitp:data:open`).
    29: - **snapshot-libtupi**: [fato observado] Snapshot external/vendored high-level que compõe handles e iterators sobre
    30:   libitp. Modules: `libtupi-data, libtupi-iterator, libtupi-word, libtupi-trace, libtupi-metadata, libtupi-error,
    31:   libtupi-legacy-swig` (`evidence:itp-external:libtupi:build:target`,
    32:   `evidence:itp-external:libtupi:contract:umbrella`).
    33: - **snapshot-libuitp-indexer**: [fato observado] Snapshot external/vendored de criação e consumo de índices sobre
    34:   ITP/XTP. Modules: `libuitp-index-writer, libuitp-indexed-iterator` (`evidence:itp-external:libuitp:build:target`,
    35:   `evidence:itp-external:libuitp:indexer:init`, `evidence:itp-external:libuitp:iterator:init`).
    36: - **snapshot-libxtplib-c**: [fato observado] Snapshot external/vendored do formato XTP, readers e writer em RAM.
    37:   Modules: `libxtp-format-types, libxtp-data-reader, libxtp-part-reader, libxtp-part-writer, libxtp-words,
    38:   libxtp-serialization` (`evidence:itp-external:libxtp:build:target`, `evidence:itp-external:libxtp:format:version`).
    39: - **distribution-examples**: [fato observado] Exemplos de uso da distribuição e da ligação final, sem ampliar library
    40:   identities. Modules: `sample-basic, sample-index` (`evidence:itp-external:samples:basic:link`,
    41:   `evidence:itp-external:samples:index:link`).
    42: 
    43: ## Public API
    44: 
    45: - Contagem mecânica total: **505 entradas** — 276 functions, 48 types e 181 constants, todas com binding C.
    46: - `libitp`: **223** — 109 functions, 15 types e 99 constants.
    47: - `libtupi`: **188** — 121 functions, 18 types e 49 constants.
    48: - `libuitp_indexer`: **23** — 11 functions, 6 types e 6 constants.
    49: - `libxtp`: **71** — 35 functions, 9 types e 27 constants.
    50: - Functions contam `prototype` e `function` do ctags; types incluem aliases e tipos públicos nomeados; constants incluem
    51:   macros de domínio, enumerators e objetos `extern const`. Include guards, `restrict` e campos individuais de structs
    52:   não são entradas autônomas. Declarações repetidas são unificadas e preservam todas as evidências.
    53: - Não há install manifest. `export_surface=build-export` registra a superfície distribuída pelo build sem afirmar
    54:   instalação. Headers C oferecem compatibilidade `extern "C"`; isso não duplica entradas como binding C++ autônomo.
    55: - Em `libxtplib_c`, `XTP.h` contém 26 functions. A seleção acrescenta nove em `xtp_word.h`, total 35. A inclusão dos
    56:   cinco headers é explícita e sua ambiguidade de exportação permanece nas limitações.
    57: - `libtupi/tupi_swig.h` foi mantido como modulo interno de binding legado, não como public API gerada ou instalada
    58:   (`evidence:itp-external:libtupi:legacy:swig`).
    59: 
    60: ## Internal modules
    61: 
    62: - `libitp-descriptor-file` e `libitp-storage` separam persistência do contrato low-level; `libtupi-legacy-swig` não
    63:   altera a superfície pública distribuída; `libxtp-serialization`, `libxtp-words` e suporte de árvore/arrays preservam a
    64:   composição do snapshot XTP.
    65: - `sample-basic` mostra leitura sequencial e `sample-index` mostra criação e leitura filtrada/ordenada de índices. Eles
    66:   são consumidores da distribuição, não bibliotecas adicionais (`evidence:itp-external:samples:basic:link`,
    67:   `evidence:itp-external:samples:index:link`).
    68: 
    69: ## Dependencies
    70: 
    71: - Direção consumer → provider: `libtupi → libitp` por include/symbol
    72:   (`evidence:itp-external:libtupi:dependency:itp-include`, `evidence:itp-external:libtupi:data:descriptor-free`).
    73: - Direção consumer → provider: `libuitp_indexer → libtupi` por include/symbol
    74:   (`evidence:itp-external:libuitp:dependency:tupi-include`, `evidence:itp-external:libuitp:dependency:tupi-symbol`).
    75: - Direção consumer → provider: `libuitp_indexer → libitp` por include/symbol
    76:   (`evidence:itp-external:libuitp:dependency:itp-include`, `evidence:itp-external:libuitp:dependency:itp-symbol`).
    77: - Direção consumer → provider: `libuitp_indexer → libxtplib_c` por include/symbol
    78:   (`evidence:itp-external:libuitp:dependency:xtp-include`, `evidence:itp-external:libuitp:dependency:xtp-symbol`).
    79: - Exemplos: `sample → libtupi/libitp` e `sample_index → quatro snapshots` por include e link
    80:   (`evidence:itp-external:samples:basic:includes`, `evidence:itp-external:samples:basic:link`,
    81:   `evidence:itp-external:samples:index:includes`, `evidence:itp-external:samples:index:link`).
    82: - Third-party: `libitp → khash` e `libxtplib_c → SGLIB`. POSIX/libc/math incluem `mkfifo`, file descriptors e `fabs`
    83:   (`evidence:itp-external:libitp:third-party:khash-license`, `evidence:itp-external:libxtp:third-party:sglib-license`,
    84:   `evidence:itp-external:libxtp:dependency:math-symbol`).
    85: - Não se emite aresta link de `libtupi` para `libitp` somente por `CFLAGS`: archive estático e include path não propagam
    86:   link target. Os providers externos preservam `external/vendored` e não são reescritos como os projetos internos
    87:   homônimos.
    88: - Busca local não encontrou referência direta a `itp-external` nos checkouts internos selecionados; não há aresta
    89:   comprovada internal project → itp-external nessa cobertura.
    90: 
    91: ## Ownership and lifetime
    92: 
    93: - `itp_descriptor_t` tem arrays inline e cópia independente; `itp_data_open` copia descriptor/config por valor. Handles
    94:   data, partition e segment têm pares open/close; partition e segment carregam referências emprestadas
    95:   (`evidence:itp-external:libitp:descriptor:fields`, `evidence:itp-external:libitp:data:fields`).
    96: - `tupi_data` permanece com o caller como struct; `tupi_delete_data` libera paths, map e descriptor. Trace é análogo:
    97:   delete libera buffers, não a struct (`evidence:itp-external:libtupi:data:new`,
    98:   `evidence:itp-external:libtupi:data:delete`, `evidence:itp-external:libtupi:trace:delete`).
    99: - `uitp_indexer` embute `XTP_Part` e possui `new_words`; `uitp_indexed_iterator` possui `trace_list` e recursos do
   100:   `tupi_data` interno. Seus finish limpam esses recursos (`evidence:itp-external:libuitp:indexer:finish`,
   101:   `evidence:itp-external:libuitp:iterator:finish`).
   102: - `xtp_destroy` e `xtp_part_destroy` liberam conteúdo, não a struct do caller. Arrays retornados por consultas pertencem
   103:   ao caller (`evidence:itp-external:libxtp:data:destroy`, `evidence:itp-external:libxtp:part:destroy`,
   104:   `evidence:itp-external:libxtp:word:outputs`).
   105: 
   106: ## State and concurrency
   107: 
   108: - `itp_data_t` contém fd e `is_pipe_empty`; `tupi_data` contém posições, modos, map, layout e iterator flags; indexer
   109:   contém o XTP em construção; os tipos XTP contêm listas, buckets e árvores. Todos os registros de thread_safety ficam
   110:   `not-established`.
   111: - O global `struct word_map *map` é escrito durante init e consumido pelo `qsort`; clean_map o libera. Chamadas
   112:   concorrentes não têm isolamento estabelecido e exigiriam sincronização externa
   113:   (`evidence:itp-external:libuitp:iterator:global-map`, `evidence:itp-external:libuitp:iterator:init-map`).
   114: 
   115: ## Coupling and invariants
   116: 
   117: - Colisão nominal com internos: 109 functions `itp_*`, 121 `tupi_*`, 11 `uitp_*` e 35 `xtp_*`. Headers/archives das duas
   118:   origens não devem ser misturados sem controle explícito de ABI. O resultado de static link depende dos objetos
   119:   extraídos e da ordem; não se afirma erro universal.
   120: - Public ABI: `tupi_data` expõe low-level pointers e posição, `uitp_indexer` embute `XTP_Part`, e XTP expõe listas,
   121:   buckets e árvores. Prefixos do grafo usam o snapshot para não confundir as project identities.
   122: - Versões persistidas: ITP 89 e XTP 1 são formatos, não releases. Named pipe usa `mkfifo` e ACK/EOT, sem HTTP/proxy
   123:   (`evidence:itp-external:libitp:format:version`, `evidence:itp-external:libxtp:format:version`,
   124:   `evidence:itp-external:libitp:data:pipe-create`).
   125: - Build: C99, `-O2 -march=native -D_GNU_SOURCE` e `ar q`, sem CMake, install/export manifest ou testes no snapshot.
   126:   `-march=native` acopla otimização ao host de build (`evidence:itp-external:libitp:build:flags`,
   127:   `evidence:itp-external:libtupi:build:flags`, `evidence:itp-external:libuitp:build:flags`,
   128:   `evidence:itp-external:libxtp:build:flags`).
   129: 
   130: ## Evidence and limitations
   131: 
   132: ### Proveniência medida
   133: 
   134: - `libitp`: o sync `f2044521c2ea36cd5dba11917f8ee13dc1cc6121` declara `itp=R1_5_5`. Após remover somente o prelúdio
   135:   literal de copyright, 32/32 C/H coincidem com `itp:R1_5_5`.
   136: - `libtupi`: o mesmo sync declara `tupi=R1_6_3`. Sob a mesma normalização, 21/21 C/H coincidem com `tupi:R1_6_3`. A
   137:   correspondência não prova commit-fonte causal nem funde identities.
   138: - `libuitp_indexer`: 19 de 578 commits pesquisados têm 5/5 C/H idênticos; nenhum tag local teve 5/5. Não há commit-fonte
   139:   único estabelecido.
   140: - `libxtplib_c`: dois de 262 commits têm 22/22 C/H idênticos (`f137ccee0c5a0beb7f05f27f6246d6a1a59e5aec` e
   141:   `5189da033ed4ddb485aafa2485c20dc3b382f0d0`); nenhum tag local teve 22/22.
   142: 
   143: ### Diferenças de escopo
   144: 
   145: - Baseline local: `itp` 595fc12e0fc5e74ff54b46c66f99906e0be857d4, `tupi` fc30525a444f9dd385e93e9f855d6ae06e85eeff,
   146:   `uitp_indexer` 8c4f34777c5207570ee62c6de9c05991d1b5f2fb, `xtplib_c` 8be9a2b1b959f5a1857d015f1e84fed976d425c3.
   147: - `libitp`: 32 versus 42 C/H, 10 somente internos, 70 functions adicionais no interno. `libtupi`: 21 nomes iguais, com
   148:   `tupi_err_msg` adicionado no interno. `libuitp_indexer`: 5 versus 13 C/H e 24 functions adicionais. `libxtplib_c`: 22
   149:   versus 38 C/H, três somente no snapshot, 19 somente no interno e 75 functions adicionais na seleção pública comparada.
   150: - Essas medidas valem para os HEADs locais citados, não para todos os releases nem produção. Arquivos diferentes podem
   151:   divergir em comentários e/ou semântica; a normalização de copyright foi separada da comparação.
   152: 
   153: ### Limitações
   154: 
   155: - Não houve compilação nem execução; sucesso de link e comportamento dinâmico não estão verificados.
   156: - Proveniência medida por VCS: libitp corresponde a itp:R1_5_5 e libtupi a tupi:R1_6_3 após remover apenas o prelúdio
   157:   literal de copyright; isso não funde project identities.
   158: - libuitp_indexer tem 19 commits internos com 5/5 C/H idênticos e nenhum tag completo; libxtplib_c tem dois commits com
   159:   22/22 e nenhum tag completo; commit-fonte único não foi estabelecido.
   160: - A comparação nominal de APIs com os projetos internos usa os HEADs locais detalhados no guia, não todos os releases
   161:   nem produção.
   162: - Sem install manifest: quatro Makefiles independentes, C99 e archives. export_surface=build-export preserva essa
   163:   limitação.
   164: - Em libxtplib_c, XTP.h é a superfície mínima consumida por outros snapshots; xtp_const.h, xtp_ret_codes.h, xtp_types.h
   165:   e xtp_word.h foram incluídos como headers públicos distribuídos e análogos ao export interno atual.
   166: - As 35 functions de libxtplib_c no risco de colisão contam XTP.h e xtp_word.h; os 110 nomes do projeto interno atual
   167:   incluem a expansão Read/Writer.
   168: - A busca local não encontrou referência direta a itp-external nos checkouts internos selecionados; produção remota e
   169:   consumidores externos não foram pesquisados.
   170: - Fan-in, fan-out, ciclos e o dependency graph global ficam para o dependency-analyst; as arestas comprovadas estão
   171:   preservadas como consumer → provider em coupling.
   172: - Todos os registros de thread_safety ficam not-established salvo evidência documental posterior; o shared global map
   173:   permanece acoplamento explícito.
   174: 
   175: ### Catálogo de evidências deste mapa
   176: 
   177: Root commit comum: `aeb1c3fc79999918e65020782df1532e52a613e7`; checkout: `itp-external`. Linhas e símbolos seguem
   178: `evidence.schema.json`. As medidas VCS acima são identificadas por commits; toda evidência de código/build/binding usa
   179: os registros abaixo.
   180: 
   181: | Evidence ID | Citation | Symbol | Source kind |
   182: | --- | --- | --- | --- |
   183: | `evidence:itp-external:libitp:api:libitp-itp-configuration-h:const-access-random` | `libitp/itp/configuration.h:34` | `ACCESS_RANDOM` | code-header |
   184: | `evidence:itp-external:libitp:api:libitp-itp-configuration-h:const-access-sequential` | `libitp/itp/configuration.h:33` | `ACCESS_SEQUENTIAL` | code-header |
   185: | `evidence:itp-external:libitp:api:libitp-itp-configuration-h:const-access-stream` | `libitp/itp/configuration.h:35` | `ACCESS_STREAM` | code-header |
   186: | `evidence:itp-external:libitp:api:libitp-itp-configuration-h:const-access-unknown` | `libitp/itp/configuration.h:32` | `ACCESS_UNKNOWN` | code-header |
   187: | `evidence:itp-external:libitp:api:libitp-itp-configuration-h:const-itp-last-segment-marker-data` | `libitp/itp/configuration.h:58` | `ITP_LAST_SEGMENT_MARKER_DATA` | code-header |
   188: | `evidence:itp-external:libitp:api:libitp-itp-configuration-h:const-itp-last-segment-marker-none` | `libitp/itp/configuration.h:56` | `ITP_LAST_SEGMENT_MARKER_NONE` | code-header |
   189: | `evidence:itp-external:libitp:api:libitp-itp-configuration-h:const-itp-last-segment-marker-part` | `libitp/itp/configuration.h:57` | `ITP_LAST_SEGMENT_MARKER_PART` | code-header |
   190: | `evidence:itp-external:libitp:api:libitp-itp-configuration-h:const-mode-read` | `libitp/itp/configuration.h:27` | `MODE_READ` | code-header |
   191: | `evidence:itp-external:libitp:api:libitp-itp-configuration-h:const-mode-unknown` | `libitp/itp/configuration.h:25` | `MODE_UNKNOWN` | code-header |
   192: | `evidence:itp-external:libitp:api:libitp-itp-configuration-h:const-mode-write` | `libitp/itp/configuration.h:26` | `MODE_WRITE` | code-header |
   193: | `evidence:itp-external:libitp:api:libitp-itp-configuration-h:func-itp-config-build` | `libitp/itp/configuration.h:61` | `itp_config_build` | code-header |
   194: | `evidence:itp-external:libitp:api:libitp-itp-configuration-h:type-itp-config-access-mode-t` | `libitp/itp/configuration.h:36` | `itp_config_access_mode_t` | code-header |
   195: | `evidence:itp-external:libitp:api:libitp-itp-configuration-h:type-itp-config-open-mode-t` | `libitp/itp/configuration.h:28` | `itp_config_open_mode_t` | code-header |
   196: | `evidence:itp-external:libitp:api:libitp-itp-configuration-h:type-itp-config-tolerancy-t` | `libitp/itp/configuration.h:42` | `itp_config_tolerancy_t` | code-header |
   197: | `evidence:itp-external:libitp:api:libitp-itp-configuration-h:type-itp-configuration-t` | `libitp/itp/configuration.h:50` | `itp_configuration_t` | code-header |
   198: | `evidence:itp-external:libitp:api:libitp-itp-configuration-h:type-itp-last-segment-marker` | `libitp/itp/configuration.h:55` | `itp_last_segment_marker` | code-header |
   199: | `evidence:itp-external:libitp:api:libitp-itp-data-h:const-error-existing` | `libitp/itp/data.h:30` | `ERROR_EXISTING` | code-header |
   200: | `evidence:itp-external:libitp:api:libitp-itp-data-h:const-ignore-existing` | `libitp/itp/data.h:32` | `IGNORE_EXISTING` | code-header |
   201: | `evidence:itp-external:libitp:api:libitp-itp-data-h:const-overwrite-existing` | `libitp/itp/data.h:31` | `OVERWRITE_EXISTING` | code-header |
   202: | `evidence:itp-external:libitp:api:libitp-itp-data-h:func-itp-data-close` | `libitp/itp/data.h:74` | `itp_data_close` | code-header |
   203: | `evidence:itp-external:libitp:api:libitp-itp-data-h:func-itp-data-create` | `libitp/itp/data.h:51` | `itp_data_create` | code-header |
   204: | `evidence:itp-external:libitp:api:libitp-itp-data-h:func-itp-data-find-global-word` | `libitp/itp/data.h:194` | `itp_data_find_global_word` | code-header |
   205: | `evidence:itp-external:libitp:api:libitp-itp-data-h:func-itp-data-find-header-word` | `libitp/itp/data.h:175` | `itp_data_find_header_word` | code-header |
   206: | `evidence:itp-external:libitp:api:libitp-itp-data-h:func-itp-data-find-sort-word` | `libitp/itp/data.h:212` | `itp_data_find_sort_word` | code-header |
   207: | `evidence:itp-external:libitp:api:libitp-itp-data-h:func-itp-data-get-configuration` | `libitp/itp/data.h:95` | `itp_data_get_configuration` | code-header |
   208: | `evidence:itp-external:libitp:api:libitp-itp-data-h:func-itp-data-get-descriptor` | `libitp/itp/data.h:87` | `itp_data_get_descriptor` | code-header |
   209: | `evidence:itp-external:libitp:api:libitp-itp-data-h:func-itp-data-get-global-word` | `libitp/itp/data.h:203` | `itp_data_get_global_word` | code-header |
   210: | `evidence:itp-external:libitp:api:libitp-itp-data-h:func-itp-data-get-global-word-value` | `libitp/itp/data.h:241` | `itp_data_get_global_word_value` | code-header |
   211: | `evidence:itp-external:libitp:api:libitp-itp-data-h:func-itp-data-get-header-word` | `libitp/itp/data.h:184` | `itp_data_get_header_word` | code-header |
   212: | `evidence:itp-external:libitp:api:libitp-itp-data-h:func-itp-data-get-max-regs` | `libitp/itp/data.h:298` | `itp_data_get_max_regs` | code-header |
   213: | `evidence:itp-external:libitp:api:libitp-itp-data-h:func-itp-data-get-partition-count` | `libitp/itp/data.h:79` | `itp_data_get_partition_count` | code-header |
   214: | `evidence:itp-external:libitp:api:libitp-itp-data-h:func-itp-data-get-record-size` | `libitp/itp/data.h:266` | `itp_data_get_record_size` | code-header |
   215: | `evidence:itp-external:libitp:api:libitp-itp-data-h:func-itp-data-get-revision` | `libitp/itp/data.h:165` | `itp_data_get_revision` | code-header |
   216: | `evidence:itp-external:libitp:api:libitp-itp-data-h:func-itp-data-get-sort-word` | `libitp/itp/data.h:221` | `itp_data_get_sort_word` | code-header |
   217: | `evidence:itp-external:libitp:api:libitp-itp-data-h:func-itp-data-get-sort-words` | `libitp/itp/data.h:231` | `itp_data_get_sort_words` | code-header |
   218: | `evidence:itp-external:libitp:api:libitp-itp-data-h:func-itp-data-get-version` | `libitp/itp/data.h:157` | `itp_data_get_version` | code-header |
   219: | `evidence:itp-external:libitp:api:libitp-itp-data-h:func-itp-data-has-record-kind` | `libitp/itp/data.h:286` | `itp_data_has_record_kind` | code-header |
   220: | `evidence:itp-external:libitp:api:libitp-itp-data-h:func-itp-data-is-complete` | `libitp/itp/data.h:315` | `itp_data_is_complete` | code-header |
   221: | `evidence:itp-external:libitp:api:libitp-itp-data-h:func-itp-data-is-empty` | `libitp/itp/data.h:116` | `itp_data_is_empty` | code-header |
   222: | `evidence:itp-external:libitp:api:libitp-itp-data-h:func-itp-data-is-pipe` | `libitp/itp/data.h:107` | `itp_data_is_pipe` | code-header |
   223: | `evidence:itp-external:libitp:api:libitp-itp-data-h:func-itp-data-open` | `libitp/itp/data.h:68` | `itp_data_open` | code-header |
   224: | `evidence:itp-external:libitp:api:libitp-itp-data-h:func-itp-data-read-pipe` | `libitp/itp/data.h:131` | `itp_data_read_pipe` | code-header |
   225: | `evidence:itp-external:libitp:api:libitp-itp-data-h:func-itp-data-record-new` | `libitp/itp/data.h:277` | `itp_data_record_new` | code-header |
   226: | `evidence:itp-external:libitp:api:libitp-itp-data-h:func-itp-data-set-global-word-value` | `libitp/itp/data.h:251` | `itp_data_set_global_word_value` | code-header |
   227: | `evidence:itp-external:libitp:api:libitp-itp-data-h:func-itp-data-write-pipe` | `libitp/itp/data.h:143` | `itp_data_write_pipe` | code-header |
   228: | `evidence:itp-external:libitp:api:libitp-itp-data-h:type-itp-data-create-behavior` | `libitp/itp/data.h:29` | `itp_data_create_behavior` | code-header |
   229: | `evidence:itp-external:libitp:api:libitp-itp-data-h:type-itp-data-t` | `libitp/itp/data.h:27` | `itp_data_t` | code-header |
   230: | `evidence:itp-external:libitp:api:libitp-itp-default-words-h:const-itp-dim-2d` | `libitp/itp/default_words.h:29` | `ITP_DIM_2D` | code-header |
   231: | `evidence:itp-external:libitp:api:libitp-itp-default-words-h:const-itp-dim-3d` | `libitp/itp/default_words.h:32` | `ITP_DIM_3D` | code-header |
   232: | `evidence:itp-external:libitp:api:libitp-itp-default-words-h:const-itp-domain-depth` | `libitp/itp/default_words.h:88` | `ITP_DOMAIN_DEPTH` | code-header |
   233: | `evidence:itp-external:libitp:api:libitp-itp-default-words-h:const-itp-domain-fk` | `libitp/itp/default_words.h:76` | `ITP_DOMAIN_FK` | code-header |
   234: | `evidence:itp-external:libitp:api:libitp-itp-default-words-h:const-itp-domain-flexed` | `libitp/itp/default_words.h:94` | `ITP_DOMAIN_FLEXED` | code-header |
   235: | `evidence:itp-external:libitp:api:libitp-itp-default-words-h:const-itp-domain-ft` | `libitp/itp/default_words.h:73` | `ITP_DOMAIN_FT` | code-header |
   236: | `evidence:itp-external:libitp:api:libitp-itp-default-words-h:const-itp-domain-fx` | `libitp/itp/default_words.h:70` | `ITP_DOMAIN_FX` | code-header |
   237: | `evidence:itp-external:libitp:api:libitp-itp-default-words-h:const-itp-domain-mbt` | `libitp/itp/default_words.h:85` | `ITP_DOMAIN_MBT` | code-header |
   238: | `evidence:itp-external:libitp:api:libitp-itp-default-words-h:const-itp-domain-semb` | `libitp/itp/default_words.h:82` | `ITP_DOMAIN_SEMB` | code-header |
   239: | `evidence:itp-external:libitp:api:libitp-itp-default-words-h:const-itp-domain-taup` | `libitp/itp/default_words.h:79` | `ITP_DOMAIN_TAUP` | code-header |
   240: | `evidence:itp-external:libitp:api:libitp-itp-default-words-h:const-itp-domain-tslice` | `libitp/itp/default_words.h:91` | `ITP_DOMAIN_TSLICE` | code-header |
   241: | `evidence:itp-external:libitp:api:libitp-itp-default-words-h:const-itp-domain-tx` | `libitp/itp/default_words.h:67` | `ITP_DOMAIN_TX` | code-header |
   242: | `evidence:itp-external:libitp:api:libitp-itp-default-words-h:const-itp-domain-unknown` | `libitp/itp/default_words.h:64` | `ITP_DOMAIN_UNKNOWN` | code-header |
   243: | `evidence:itp-external:libitp:api:libitp-itp-default-words-h:const-itp-sealand-land` | `libitp/itp/default_words.h:37` | `ITP_SEALAND_LAND` | code-header |
   244: | `evidence:itp-external:libitp:api:libitp-itp-default-words-h:const-itp-sealand-sea` | `libitp/itp/default_words.h:40` | `ITP_SEALAND_SEA` | code-header |
   245: | `evidence:itp-external:libitp:api:libitp-itp-default-words-h:const-itp-stack-pos` | `libitp/itp/default_words.h:48` | `ITP_STACK_POS` | code-header |
   246: | `evidence:itp-external:libitp:api:libitp-itp-default-words-h:const-itp-stack-pre` | `libitp/itp/default_words.h:45` | `ITP_STACK_PRE` | code-header |
   247: | `evidence:itp-external:libitp:api:libitp-itp-default-words-h:const-itp-trc-type-dead` | `libitp/itp/default_words.h:104` | `ITP_TRC_TYPE_DEAD` | code-header |
   248: | `evidence:itp-external:libitp:api:libitp-itp-default-words-h:const-itp-trc-type-dummy` | `libitp/itp/default_words.h:107` | `ITP_TRC_TYPE_DUMMY` | code-header |
   249: | `evidence:itp-external:libitp:api:libitp-itp-default-words-h:const-itp-trc-type-live` | `libitp/itp/default_words.h:101` | `ITP_TRC_TYPE_LIVE` | code-header |
   250: | `evidence:itp-external:libitp:api:libitp-itp-default-words-h:const-itp-trc-type-sweep` | `libitp/itp/default_words.h:116` | `ITP_TRC_TYPE_SWEEP` | code-header |
   251: | `evidence:itp-external:libitp:api:libitp-itp-default-words-h:const-itp-trc-type-tbreak` | `libitp/itp/default_words.h:110` | `ITP_TRC_TYPE_TBREAK` | code-header |
   252: | `evidence:itp-external:libitp:api:libitp-itp-default-words-h:const-itp-trc-type-timing` | `libitp/itp/default_words.h:119` | `ITP_TRC_TYPE_TIMING` | code-header |
   253: | `evidence:itp-external:libitp:api:libitp-itp-default-words-h:const-itp-trc-type-uphole` | `libitp/itp/default_words.h:113` | `ITP_TRC_TYPE_UPHOLE` | code-header |
   254: | `evidence:itp-external:libitp:api:libitp-itp-default-words-h:const-itp-trc-type-wbreak` | `libitp/itp/default_words.h:122` | `ITP_TRC_TYPE_WBREAK` | code-header |
   255: | `evidence:itp-external:libitp:api:libitp-itp-default-words-h:const-itp-unit-ft` | `libitp/itp/default_words.h:53` | `ITP_UNIT_FT` | code-header |
   256: | `evidence:itp-external:libitp:api:libitp-itp-default-words-h:const-itp-unit-met` | `libitp/itp/default_words.h:59` | `ITP_UNIT_MET` | code-header |
   257: | `evidence:itp-external:libitp:api:libitp-itp-default-words-h:const-itp-unit-secarc` | `libitp/itp/default_words.h:56` | `ITP_UNIT_SECARC` | code-header |
   258: | `evidence:itp-external:libitp:api:libitp-itp-descriptor-h:const-itp-max-sort` | `libitp/itp/descriptor.h:34` | `ITP_MAX_SORT` | code-header |
   259: | `evidence:itp-external:libitp:api:libitp-itp-descriptor-h:const-itp-record-header` | `libitp/itp/descriptor.h:41` | `ITP_RECORD_HEADER` | code-header |
   260: | `evidence:itp-external:libitp:api:libitp-itp-descriptor-h:const-itp-record-samples` | `libitp/itp/descriptor.h:40` | `ITP_RECORD_SAMPLES` | code-header |
   261: | `evidence:itp-external:libitp:api:libitp-itp-descriptor-h:const-itp-record-sort` | `libitp/itp/descriptor.h:42` | `ITP_RECORD_SORT` | code-header |
   262: | `evidence:itp-external:libitp:api:libitp-itp-descriptor-h:func-itp-descriptor-add-global-word` | `libitp/itp/descriptor.h:238` | `itp_descriptor_add_global_word` | code-header |
   263: | `evidence:itp-external:libitp:api:libitp-itp-descriptor-h:func-itp-descriptor-add-global-word-std` | `libitp/itp/descriptor.h:294` | `itp_descriptor_add_global_word_std` | code-header |
   264: | `evidence:itp-external:libitp:api:libitp-itp-descriptor-h:func-itp-descriptor-add-header-word` | `libitp/itp/descriptor.h:259` | `itp_descriptor_add_header_word` | code-header |
   265: | `evidence:itp-external:libitp:api:libitp-itp-descriptor-h:func-itp-descriptor-add-header-word-std` | `libitp/itp/descriptor.h:311` | `itp_descriptor_add_header_word_std` | code-header |
   266: | `evidence:itp-external:libitp:api:libitp-itp-descriptor-h:func-itp-descriptor-add-sort-word` | `libitp/itp/descriptor.h:277` | `itp_descriptor_add_sort_word` | code-header |
   267: | `evidence:itp-external:libitp:api:libitp-itp-descriptor-h:func-itp-descriptor-calculate-min-max` | `libitp/itp/descriptor.h:430` | `itp_descriptor_calculate_min_max` | code-header |
   268: | `evidence:itp-external:libitp:api:libitp-itp-descriptor-h:func-itp-descriptor-copy` | `libitp/itp/descriptor.h:81` | `itp_descriptor_copy` | code-header |
   269: | `evidence:itp-external:libitp:api:libitp-itp-descriptor-h:func-itp-descriptor-del-global-word` | `libitp/itp/descriptor.h:369` | `itp_descriptor_del_global_word` | code-header |
   270: | `evidence:itp-external:libitp:api:libitp-itp-descriptor-h:func-itp-descriptor-del-header-word` | `libitp/itp/descriptor.h:382` | `itp_descriptor_del_header_word` | code-header |
   271: | `evidence:itp-external:libitp:api:libitp-itp-descriptor-h:func-itp-descriptor-del-sort-word` | `libitp/itp/descriptor.h:394` | `itp_descriptor_del_sort_word` | code-header |
   272: | `evidence:itp-external:libitp:api:libitp-itp-descriptor-h:func-itp-descriptor-find-global-word` | `libitp/itp/descriptor.h:145` | `itp_descriptor_find_global_word` | code-header |
   273: | `evidence:itp-external:libitp:api:libitp-itp-descriptor-h:func-itp-descriptor-find-header-word` | `libitp/itp/descriptor.h:126` | `itp_descriptor_find_header_word` | code-header |
   274: | `evidence:itp-external:libitp:api:libitp-itp-descriptor-h:func-itp-descriptor-find-sort-word` | `libitp/itp/descriptor.h:163` | `itp_descriptor_find_sort_word` | code-header |
   275: | `evidence:itp-external:libitp:api:libitp-itp-descriptor-h:func-itp-descriptor-free` | `libitp/itp/descriptor.h:100` | `itp_descriptor_free` | code-header |
   276: | `evidence:itp-external:libitp:api:libitp-itp-descriptor-h:func-itp-descriptor-get-global-word` | `libitp/itp/descriptor.h:154` | `itp_descriptor_get_global_word` | code-header |
   277: | `evidence:itp-external:libitp:api:libitp-itp-descriptor-h:func-itp-descriptor-get-global-word-count` | `libitp/itp/descriptor.h:476` | `itp_descriptor_get_global_word_count` | code-header |
   278: | `evidence:itp-external:libitp:api:libitp-itp-descriptor-h:func-itp-descriptor-get-global-word-value` | `libitp/itp/descriptor.h:412` | `itp_descriptor_get_global_word_value` | code-header |
   279: | `evidence:itp-external:libitp:api:libitp-itp-descriptor-h:func-itp-descriptor-get-header-word` | `libitp/itp/descriptor.h:135` | `itp_descriptor_get_header_word` | code-header |
   280: | `evidence:itp-external:libitp:api:libitp-itp-descriptor-h:func-itp-descriptor-get-header-word-count` | `libitp/itp/descriptor.h:483` | `itp_descriptor_get_header_word_count` | code-header |
   281: | `evidence:itp-external:libitp:api:libitp-itp-descriptor-h:func-itp-descriptor-get-max-regs` | `libitp/itp/descriptor.h:453` | `itp_descriptor_get_max_regs` | code-header |
   282: | `evidence:itp-external:libitp:api:libitp-itp-descriptor-h:func-itp-descriptor-get-record-size` | `libitp/itp/descriptor.h:197` | `itp_descriptor_get_record_size` | code-header |
   283: | `evidence:itp-external:libitp:api:libitp-itp-descriptor-h:func-itp-descriptor-get-revision` | `libitp/itp/descriptor.h:116` | `itp_descriptor_get_revision` | code-header |
   284: | `evidence:itp-external:libitp:api:libitp-itp-descriptor-h:func-itp-descriptor-get-sort-word` | `libitp/itp/descriptor.h:172` | `itp_descriptor_get_sort_word` | code-header |
   285: | `evidence:itp-external:libitp:api:libitp-itp-descriptor-h:func-itp-descriptor-get-sort-word-count` | `libitp/itp/descriptor.h:490` | `itp_descriptor_get_sort_word_count` | code-header |
   286: | `evidence:itp-external:libitp:api:libitp-itp-descriptor-h:func-itp-descriptor-get-sort-words` | `libitp/itp/descriptor.h:182` | `itp_descriptor_get_sort_words` | code-header |
   287: | `evidence:itp-external:libitp:api:libitp-itp-descriptor-h:func-itp-descriptor-get-version` | `libitp/itp/descriptor.h:108` | `itp_descriptor_get_version` | code-header |
   288: | `evidence:itp-external:libitp:api:libitp-itp-descriptor-h:func-itp-descriptor-has-record-kind` | `libitp/itp/descriptor.h:217` | `itp_descriptor_has_record_kind` | code-header |
   289: | `evidence:itp-external:libitp:api:libitp-itp-descriptor-h:func-itp-descriptor-is-global-man` | `libitp/itp/descriptor.h:344` | `itp_descriptor_is_global_man` | code-header |
   290: | `evidence:itp-external:libitp:api:libitp-itp-descriptor-h:func-itp-descriptor-is-global-std` | `libitp/itp/descriptor.h:322` | `itp_descriptor_is_global_std` | code-header |
   291: | `evidence:itp-external:libitp:api:libitp-itp-descriptor-h:func-itp-descriptor-is-header-man` | `libitp/itp/descriptor.h:356` | `itp_descriptor_is_header_man` | code-header |
   292: | `evidence:itp-external:libitp:api:libitp-itp-descriptor-h:func-itp-descriptor-is-header-std` | `libitp/itp/descriptor.h:333` | `itp_descriptor_is_header_std` | code-header |
   293: | `evidence:itp-external:libitp:api:libitp-itp-descriptor-h:func-itp-descriptor-is-pipe` | `libitp/itp/descriptor.h:469` | `itp_descriptor_is_pipe` | code-header |
   294: | `evidence:itp-external:libitp:api:libitp-itp-descriptor-h:func-itp-descriptor-iter-global-word` | `libitp/itp/descriptor.h:510` | `itp_descriptor_iter_global_word` | code-header |
   295: | `evidence:itp-external:libitp:api:libitp-itp-descriptor-h:func-itp-descriptor-iter-header-word` | `libitp/itp/descriptor.h:529` | `itp_descriptor_iter_header_word` | code-header |
   296: | `evidence:itp-external:libitp:api:libitp-itp-descriptor-h:func-itp-descriptor-iter-sort-word` | `libitp/itp/descriptor.h:548` | `itp_descriptor_iter_sort_word` | code-header |
   297: | `evidence:itp-external:libitp:api:libitp-itp-descriptor-h:func-itp-descriptor-load` | `libitp/itp/descriptor.h:68` | `itp_descriptor_load` | code-header |
   298: | `evidence:itp-external:libitp:api:libitp-itp-descriptor-h:func-itp-descriptor-new` | `libitp/itp/descriptor.h:58` | `itp_descriptor_new` | code-header |
   299: | `evidence:itp-external:libitp:api:libitp-itp-descriptor-h:func-itp-descriptor-record-new` | `libitp/itp/descriptor.h:208` | `itp_descriptor_record_new` | code-header |
   300: | `evidence:itp-external:libitp:api:libitp-itp-descriptor-h:func-itp-descriptor-save` | `libitp/itp/descriptor.h:90` | `itp_descriptor_save` | code-header |
   301: | `evidence:itp-external:libitp:api:libitp-itp-descriptor-h:func-itp-descriptor-set-global-word-value` | `libitp/itp/descriptor.h:403` | `itp_descriptor_set_global_word_value` | code-header |
   302: | `evidence:itp-external:libitp:api:libitp-itp-descriptor-h:func-itp-descriptor-set-pipe` | `libitp/itp/descriptor.h:461` | `itp_descriptor_set_pipe` | code-header |
   303: | `evidence:itp-external:libitp:api:libitp-itp-descriptor-h:type-itp-descriptor-t` | `libitp/itp/descriptor.h:48` | `itp_descriptor_t` | code-header |
   304: | `evidence:itp-external:libitp:api:libitp-itp-descriptor-h:type-itp-record-kind` | `libitp/itp/descriptor.h:39` | `itp_record_kind` | code-header |
   305: | `evidence:itp-external:libitp:api:libitp-itp-partition-h:func-itp-partition-close` | `libitp/itp/partition.h:48` | `itp_partition_close` | code-header |
   306: | `evidence:itp-external:libitp:api:libitp-itp-partition-h:func-itp-partition-get-min-max-record` | `libitp/itp/partition.h:129` | `itp_partition_get_min_max_record` | code-header |
   307: | `evidence:itp-external:libitp:api:libitp-itp-partition-h:func-itp-partition-get-record-count` | `libitp/itp/partition.h:89` | `itp_partition_get_record_count` | code-header |
   308: | `evidence:itp-external:libitp:api:libitp-itp-partition-h:func-itp-partition-get-record-counts` | `libitp/itp/partition.h:104` | `itp_partition_get_record_counts` | code-header |
   309: | `evidence:itp-external:libitp:api:libitp-itp-partition-h:func-itp-partition-is-complete` | `libitp/itp/partition.h:150` | `itp_partition_is_complete` | code-header |
   310: | `evidence:itp-external:libitp:api:libitp-itp-partition-h:func-itp-partition-is-last` | `libitp/itp/partition.h:76` | `itp_partition_is_last` | code-header |
   311: | `evidence:itp-external:libitp:api:libitp-itp-partition-h:func-itp-partition-open` | `libitp/itp/partition.h:41` | `itp_partition_open` | code-header |
   312: | `evidence:itp-external:libitp:api:libitp-itp-partition-h:func-itp-partition-remove` | `libitp/itp/partition.h:138` | `itp_partition_remove` | code-header |
   313: | `evidence:itp-external:libitp:api:libitp-itp-partition-h:func-itp-partition-segment-count` | `libitp/itp/partition.h:63` | `itp_partition_segment_count` | code-header |
   314: | `evidence:itp-external:libitp:api:libitp-itp-partition-h:type-itp-partition-t` | `libitp/itp/partition.h:32` | `itp_partition_t` | code-header |
   315: | `evidence:itp-external:libitp:api:libitp-itp-result-h:const-itp-result-data-mkdir-error` | `libitp/itp/result.h:64` | `ITP_RESULT_DATA_MKDIR_ERROR` | code-header |
   316: | `evidence:itp-external:libitp:api:libitp-itp-result-h:const-itp-result-data-rmdir-error` | `libitp/itp/result.h:65` | `ITP_RESULT_DATA_RMDIR_ERROR` | code-header |
   317: | `evidence:itp-external:libitp:api:libitp-itp-result-h:const-itp-result-dir-error` | `libitp/itp/result.h:63` | `ITP_RESULT_DIR_ERROR` | code-header |
   318: | `evidence:itp-external:libitp:api:libitp-itp-result-h:const-itp-result-empty-data` | `libitp/itp/result.h:46` | `ITP_RESULT_EMPTY_DATA` | code-header |
   319: | `evidence:itp-external:libitp:api:libitp-itp-result-h:const-itp-result-empty-partition` | `libitp/itp/result.h:45` | `ITP_RESULT_EMPTY_PARTITION` | code-header |
   320: | `evidence:itp-external:libitp:api:libitp-itp-result-h:const-itp-result-empty-segment` | `libitp/itp/result.h:69` | `ITP_RESULT_EMPTY_SEGMENT` | code-header |
   321: | `evidence:itp-external:libitp:api:libitp-itp-result-h:const-itp-result-error` | `libitp/itp/result.h:24` | `ITP_RESULT_ERROR` | code-header |
   322: | `evidence:itp-external:libitp:api:libitp-itp-result-h:const-itp-result-error-crc` | `libitp/itp/result.h:25` | `ITP_RESULT_ERROR_CRC` | code-header |
   323: | `evidence:itp-external:libitp:api:libitp-itp-result-h:const-itp-result-file-open-error` | `libitp/itp/result.h:29` | `ITP_RESULT_FILE_OPEN_ERROR` | code-header |
   324: | `evidence:itp-external:libitp:api:libitp-itp-result-h:const-itp-result-file-read-error` | `libitp/itp/result.h:31` | `ITP_RESULT_FILE_READ_ERROR` | code-header |
   325: | `evidence:itp-external:libitp:api:libitp-itp-result-h:const-itp-result-file-write-error` | `libitp/itp/result.h:30` | `ITP_RESULT_FILE_WRITE_ERROR` | code-header |
   326: | `evidence:itp-external:libitp:api:libitp-itp-result-h:const-itp-result-invalid-operation` | `libitp/itp/result.h:47` | `ITP_RESULT_INVALID_OPERATION` | code-header |
   327: | `evidence:itp-external:libitp:api:libitp-itp-result-h:const-itp-result-invalid-pos` | `libitp/itp/result.h:38` | `ITP_RESULT_INVALID_POS` | code-header |
   328: | `evidence:itp-external:libitp:api:libitp-itp-result-h:const-itp-result-missing-segment-file` | `libitp/itp/result.h:41` | `ITP_RESULT_MISSING_SEGMENT_FILE` | code-header |
   329: | `evidence:itp-external:libitp:api:libitp-itp-result-h:const-itp-result-no-header` | `libitp/itp/result.h:39` | `ITP_RESULT_NO_HEADER` | code-header |
   330: | `evidence:itp-external:libitp:api:libitp-itp-result-h:const-itp-result-no-memory` | `libitp/itp/result.h:28` | `ITP_RESULT_NO_MEMORY` | code-header |
   331: | `evidence:itp-external:libitp:api:libitp-itp-result-h:const-itp-result-no-sort` | `libitp/itp/result.h:40` | `ITP_RESULT_NO_SORT` | code-header |
   332: | `evidence:itp-external:libitp:api:libitp-itp-result-h:const-itp-result-ok` | `libitp/itp/result.h:23` | `ITP_RESULT_OK` | code-header |
   333: | `evidence:itp-external:libitp:api:libitp-itp-result-h:const-itp-result-partition-mkdir-error` | `libitp/itp/result.h:62` | `ITP_RESULT_PARTITION_MKDIR_ERROR` | code-header |
   334: | `evidence:itp-external:libitp:api:libitp-itp-result-h:const-itp-result-path-not-found` | `libitp/itp/result.h:26` | `ITP_RESULT_PATH_NOT_FOUND` | code-header |
   335: | `evidence:itp-external:libitp:api:libitp-itp-result-h:const-itp-result-path-too-long` | `libitp/itp/result.h:48` | `ITP_RESULT_PATH_TOO_LONG` | code-header |
   336: | `evidence:itp-external:libitp:api:libitp-itp-result-h:const-itp-result-pipe-eot` | `libitp/itp/result.h:66` | `ITP_RESULT_PIPE_EOT` | code-header |
   337: | `evidence:itp-external:libitp:api:libitp-itp-result-h:const-itp-result-pipe-unexpected-bytes-read` | `libitp/itp/result.h:67` | `ITP_RESULT_PIPE_UNEXPECTED_BYTES_READ` | code-header |
   338: | `evidence:itp-external:libitp:api:libitp-itp-result-h:const-itp-result-pipe-unexpected-first-signal` | `libitp/itp/result.h:68` | `ITP_RESULT_PIPE_UNEXPECTED_FIRST_SIGNAL` | code-header |
   339: | `evidence:itp-external:libitp:api:libitp-itp-result-h:const-itp-result-premature-eof` | `libitp/itp/result.h:32` | `ITP_RESULT_PREMATURE_EOF` | code-header |
   340: | `evidence:itp-external:libitp:api:libitp-itp-result-h:const-itp-result-section-not-found` | `libitp/itp/result.h:27` | `ITP_RESULT_SECTION_NOT_FOUND` | code-header |
   341: | `evidence:itp-external:libitp:api:libitp-itp-result-h:const-itp-result-word-change-nskeys` | `libitp/itp/result.h:60` | `ITP_RESULT_WORD_CHANGE_NSKEYS` | code-header |
   342: | `evidence:itp-external:libitp:api:libitp-itp-result-h:const-itp-result-word-del-man` | `libitp/itp/result.h:54` | `ITP_RESULT_WORD_DEL_MAN` | code-header |
   343: | `evidence:itp-external:libitp:api:libitp-itp-result-h:const-itp-result-word-del-sort` | `libitp/itp/result.h:61` | `ITP_RESULT_WORD_DEL_SORT` | code-header |
   344: | `evidence:itp-external:libitp:api:libitp-itp-result-h:const-itp-result-word-exists` | `libitp/itp/result.h:51` | `ITP_RESULT_WORD_EXISTS` | code-header |
   345: | `evidence:itp-external:libitp:api:libitp-itp-result-h:const-itp-result-word-incomplete` | `libitp/itp/result.h:55` | `ITP_RESULT_WORD_INCOMPLETE` | code-header |
   346: | `evidence:itp-external:libitp:api:libitp-itp-result-h:const-itp-result-word-invalid-index` | `libitp/itp/result.h:49` | `ITP_RESULT_WORD_INVALID_INDEX` | code-header |
   347: | `evidence:itp-external:libitp:api:libitp-itp-result-h:const-itp-result-word-invalid-type` | `libitp/itp/result.h:50` | `ITP_RESULT_WORD_INVALID_TYPE` | code-header |
   348: | `evidence:itp-external:libitp:api:libitp-itp-result-h:const-itp-result-word-is-std` | `libitp/itp/result.h:52` | `ITP_RESULT_WORD_IS_STD` | code-header |
   349: | `evidence:itp-external:libitp:api:libitp-itp-result-h:const-itp-result-word-isnot-std` | `libitp/itp/result.h:53` | `ITP_RESULT_WORD_ISNOT_STD` | code-header |
   350: | `evidence:itp-external:libitp:api:libitp-itp-result-h:const-itp-result-word-max-words` | `libitp/itp/result.h:57` | `ITP_RESULT_WORD_MAX_WORDS` | code-header |
   351: | `evidence:itp-external:libitp:api:libitp-itp-result-h:const-itp-result-word-no-words` | `libitp/itp/result.h:58` | `ITP_RESULT_WORD_NO_WORDS` | code-header |
   352: | `evidence:itp-external:libitp:api:libitp-itp-result-h:const-itp-result-word-not-found` | `libitp/itp/result.h:59` | `ITP_RESULT_WORD_NOT_FOUND` | code-header |
   353: | `evidence:itp-external:libitp:api:libitp-itp-result-h:const-itp-result-word-wrong-chars` | `libitp/itp/result.h:56` | `ITP_RESULT_WORD_WRONG_CHARS` | code-header |
   354: | `evidence:itp-external:libitp:api:libitp-itp-result-h:const-itp-result-wrong-close` | `libitp/itp/result.h:44` | `ITP_RESULT_WRONG_CLOSE` | code-header |
   355: | `evidence:itp-external:libitp:api:libitp-itp-result-h:const-itp-result-wrong-format` | `libitp/itp/result.h:33` | `ITP_RESULT_WRONG_FORMAT` | code-header |
   356: | `evidence:itp-external:libitp:api:libitp-itp-result-h:const-itp-result-wrong-narqs` | `libitp/itp/result.h:42` | `ITP_RESULT_WRONG_NARQS` | code-header |
   357: | `evidence:itp-external:libitp:api:libitp-itp-result-h:const-itp-result-wrong-partition` | `libitp/itp/result.h:36` | `ITP_RESULT_WRONG_PARTITION` | code-header |
   358: | `evidence:itp-external:libitp:api:libitp-itp-result-h:const-itp-result-wrong-revision` | `libitp/itp/result.h:35` | `ITP_RESULT_WRONG_REVISION` | code-header |
   359: | `evidence:itp-external:libitp:api:libitp-itp-result-h:const-itp-result-wrong-segment` | `libitp/itp/result.h:37` | `ITP_RESULT_WRONG_SEGMENT` | code-header |
   360: | `evidence:itp-external:libitp:api:libitp-itp-result-h:const-itp-result-wrong-tamreg` | `libitp/itp/result.h:43` | `ITP_RESULT_WRONG_TAMREG` | code-header |
   361: | `evidence:itp-external:libitp:api:libitp-itp-result-h:const-itp-result-wrong-version` | `libitp/itp/result.h:34` | `ITP_RESULT_WRONG_VERSION` | code-header |
   362: | `evidence:itp-external:libitp:api:libitp-itp-result-h:func-itp-log-result` | `libitp/itp/result.h:85` | `itp_log_result` | code-header |
   363: | `evidence:itp-external:libitp:api:libitp-itp-result-h:type-itp-result-t` | `libitp/itp/result.h:70` | `itp_result_t` | code-header |
   364: | `evidence:itp-external:libitp:api:libitp-itp-segment-h:func-itp-segment-close-read` | `libitp/itp/segment.h:47` | `itp_segment_close_read` | code-header |
   365: | `evidence:itp-external:libitp:api:libitp-itp-segment-h:func-itp-segment-close-write` | `libitp/itp/segment.h:55` | `itp_segment_close_write` | code-header |
   366: | `evidence:itp-external:libitp:api:libitp-itp-segment-h:func-itp-segment-get-last-marker` | `libitp/itp/segment.h:84` | `itp_segment_get_last_marker` | code-header |
   367: | `evidence:itp-external:libitp:api:libitp-itp-segment-h:func-itp-segment-get-max-record` | `libitp/itp/segment.h:125` | `itp_segment_get_max_record` | code-header |
   368: | `evidence:itp-external:libitp:api:libitp-itp-segment-h:func-itp-segment-get-min-record` | `libitp/itp/segment.h:116` | `itp_segment_get_min_record` | code-header |
   369: | `evidence:itp-external:libitp:api:libitp-itp-segment-h:func-itp-segment-get-record` | `libitp/itp/segment.h:107` | `itp_segment_get_record` | code-header |
   370: | `evidence:itp-external:libitp:api:libitp-itp-segment-h:func-itp-segment-get-record-count` | `libitp/itp/segment.h:94` | `itp_segment_get_record_count` | code-header |
   371: | `evidence:itp-external:libitp:api:libitp-itp-segment-h:func-itp-segment-get-size` | `libitp/itp/segment.h:153` | `itp_segment_get_size` | code-header |
   372: | `evidence:itp-external:libitp:api:libitp-itp-segment-h:func-itp-segment-is-full` | `libitp/itp/segment.h:144` | `itp_segment_is_full` | code-header |
   373: | `evidence:itp-external:libitp:api:libitp-itp-segment-h:func-itp-segment-is-last` | `libitp/itp/segment.h:66` | `itp_segment_is_last` | code-header |
   374: | `evidence:itp-external:libitp:api:libitp-itp-segment-h:func-itp-segment-is-last-partition` | `libitp/itp/segment.h:76` | `itp_segment_is_last_partition` | code-header |
   375: | `evidence:itp-external:libitp:api:libitp-itp-segment-h:func-itp-segment-open` | `libitp/itp/segment.h:40` | `itp_segment_open` | code-header |
   376: | `evidence:itp-external:libitp:api:libitp-itp-segment-h:func-itp-segment-write-trace` | `libitp/itp/segment.h:136` | `itp_segment_write_trace` | code-header |
   377: | `evidence:itp-external:libitp:api:libitp-itp-segment-h:type-itp-segment-t` | `libitp/itp/segment.h:32` | `itp_segment_t` | code-header |
   378: | `evidence:itp-external:libitp:api:libitp-itp-word-h:const-double` | `libitp/itp/word.h:47` | `DOUBLE` | code-header |
   379: | `evidence:itp-external:libitp:api:libitp-itp-word-h:const-float` | `libitp/itp/word.h:45` | `FLOAT` | code-header |
   380: | `evidence:itp-external:libitp:api:libitp-itp-word-h:const-integer` | `libitp/itp/word.h:44` | `INTEGER` | code-header |
   381: | `evidence:itp-external:libitp:api:libitp-itp-word-h:const-itp-max-word-desc-size` | `libitp/itp/word.h:39` | `ITP_MAX_WORD_DESC_SIZE` | code-header |
   382: | `evidence:itp-external:libitp:api:libitp-itp-word-h:const-itp-max-word-key-size` | `libitp/itp/word.h:33` | `ITP_MAX_WORD_KEY_SIZE` | code-header |
   383: | `evidence:itp-external:libitp:api:libitp-itp-word-h:const-long` | `libitp/itp/word.h:46` | `LONG` | code-header |
   384: | `evidence:itp-external:libitp:api:libitp-itp-word-h:const-word-type-unknown` | `libitp/itp/word.h:43` | `WORD_TYPE_UNKNOWN` | code-header |
   385: | `evidence:itp-external:libitp:api:libitp-itp-word-h:func-itp-value-cmp` | `libitp/itp/word.h:145` | `itp_value_cmp` | code-header |
   386: | `evidence:itp-external:libitp:api:libitp-itp-word-h:func-itp-value-from-double` | `libitp/itp/word.h:201` | `itp_value_from_double` | code-header |
   387: | `evidence:itp-external:libitp:api:libitp-itp-word-h:func-itp-value-from-float` | `libitp/itp/word.h:194` | `itp_value_from_float` | code-header |
   388: | `evidence:itp-external:libitp:api:libitp-itp-word-h:func-itp-value-from-int` | `libitp/itp/word.h:180` | `itp_value_from_int` | code-header |
   389: | `evidence:itp-external:libitp:api:libitp-itp-word-h:func-itp-value-from-long` | `libitp/itp/word.h:187` | `itp_value_from_long` | code-header |
   390: | `evidence:itp-external:libitp:api:libitp-itp-word-h:func-itp-value-from-type` | `libitp/itp/word.h:213` | `itp_value_from_type` | code-header |
   391: | `evidence:itp-external:libitp:api:libitp-itp-word-h:func-itp-value-to-double` | `libitp/itp/word.h:173` | `itp_value_to_double` | code-header |
   392: | `evidence:itp-external:libitp:api:libitp-itp-word-h:func-itp-value-to-float` | `libitp/itp/word.h:166` | `itp_value_to_float` | code-header |
   393: | `evidence:itp-external:libitp:api:libitp-itp-word-h:func-itp-value-to-int` | `libitp/itp/word.h:152` | `itp_value_to_int` | code-header |
   394: | `evidence:itp-external:libitp:api:libitp-itp-word-h:func-itp-value-to-long` | `libitp/itp/word.h:159` | `itp_value_to_long` | code-header |
   395: | `evidence:itp-external:libitp:api:libitp-itp-word-h:func-itp-value-to-type` | `libitp/itp/word.h:225` | `itp_value_to_type` | code-header |
   396: | `evidence:itp-external:libitp:api:libitp-itp-word-h:func-itp-word-copy` | `libitp/itp/word.h:105` | `itp_word_copy` | code-header |
   397: | `evidence:itp-external:libitp:api:libitp-itp-word-h:func-itp-word-get-header-word-value` | `libitp/itp/word.h:115` | `itp_word_get_header_word_value` | code-header |
   398: | `evidence:itp-external:libitp:api:libitp-itp-word-h:func-itp-word-is-global-man` | `libitp/itp/word.h:89` | `itp_word_is_global_man` | code-header |
   399: | `evidence:itp-external:libitp:api:libitp-itp-word-h:func-itp-word-is-global-std` | `libitp/itp/word.h:75` | `itp_word_is_global_std` | code-header |
   400: | `evidence:itp-external:libitp:api:libitp-itp-word-h:func-itp-word-is-header-man` | `libitp/itp/word.h:96` | `itp_word_is_header_man` | code-header |
   401: | `evidence:itp-external:libitp:api:libitp-itp-word-h:func-itp-word-is-header-std` | `libitp/itp/word.h:82` | `itp_word_is_header_std` | code-header |
   402: | `evidence:itp-external:libitp:api:libitp-itp-word-h:func-itp-word-set-header-word-value` | `libitp/itp/word.h:126` | `itp_word_set_header_word_value` | code-header |
   403: | `evidence:itp-external:libitp:api:libitp-itp-word-h:type-itp-types` | `libitp/itp/word.h:48` | `itp_types` | code-header |
   404: | `evidence:itp-external:libitp:api:libitp-itp-word-h:type-itp-value-t` | `libitp/itp/word.h:58` | `itp_value_t` | code-header |
   405: | `evidence:itp-external:libitp:api:libitp-itp-word-h:type-itp-word-t` | `libitp/itp/word.h:67` | `itp_word_t` | code-header |
   406: | `evidence:itp-external:libitp:build:flags` | `libitp/Makefile:9` | `null` | build |
   407: | `evidence:itp-external:libitp:build:target` | `libitp/Makefile:8` | `libitp.a` | build |
   408: | `evidence:itp-external:libitp:data:close` | `libitp/data.c:226` | `free` | code-source |
   409: | `evidence:itp-external:libitp:data:fields` | `libitp/private_types.h:24` | `_itp_data_t` | code-header |
   410: | `evidence:itp-external:libitp:data:open` | `libitp/itp/data.h:68` | `itp_data_open` | code-header |
   411: | `evidence:itp-external:libitp:data:pipe-create` | `libitp/data.c:172` | `mkfifo` | code-source |
   412: | `evidence:itp-external:libitp:data:pipe-eot` | `libitp/data.c:221` | `EOT` | code-source |
   413: | `evidence:itp-external:libitp:descriptor:fields` | `libitp/descriptor_priv.h:26` | `_itp_descriptor_t` | code-header |
   414: | `evidence:itp-external:libitp:descriptor:khash` | `libitp/descriptor_file.c:27` | `null` | code-source |
   415: | `evidence:itp-external:libitp:descriptor:new` | `libitp/descriptor.c:56` | `itp_descriptor_new` | code-source |
   416: | `evidence:itp-external:libitp:format:version` | `libitp/config.h:21` | `ITP_VERSION` | code-header |
   417: | `evidence:itp-external:libitp:partition:fields` | `libitp/private_types.h:33` | `_itp_partition_t` | code-header |
   418: | `evidence:itp-external:libitp:partition:open` | `libitp/partition.c:45` | `itp_partition_open` | code-source |
   419: | `evidence:itp-external:libitp:segment:fields` | `libitp/private_types.h:45` | `_itp_segment_t` | code-header |
   420: | `evidence:itp-external:libitp:segment:open` | `libitp/segment.c:59` | `itp_segment_open` | code-source |
   421: | `evidence:itp-external:libitp:storage:preamble` | `libitp/segment_file.c:187` | `_check_preamble` | code-source |
   422: | `evidence:itp-external:libitp:third-party:khash-license` | `libitp/khash.h:6` | `null` | code-header |
   423: | `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-cleanup-h:func-tupi-cleanup-data` | `libtupi/tupi/tupi_cleanup.h:39` | `tupi_cleanup_data` | code-header |
   424: | `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-error-h:const-tupi-err-invalid-argument` | `libtupi/tupi/tupi_error.h:36` | `TUPI_ERR_INVALID_ARGUMENT` | code-header |
   425: | `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-error-h:const-tupi-err-invalid-data-access-mode` | `libtupi/tupi/tupi_error.h:43` | `TUPI_ERR_INVALID_DATA_ACCESS_MODE` | code-header |
   426: | `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-error-h:const-tupi-err-invalid-data-position` | `libtupi/tupi/tupi_error.h:44` | `TUPI_ERR_INVALID_DATA_POSITION` | code-header |
   427: | `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-error-h:const-tupi-err-invalid-data-properties-copy` | `libtupi/tupi/tupi_error.h:42` | `TUPI_ERR_INVALID_DATA_PROPERTIES_COPY` | code-header |
   428: | `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-error-h:const-tupi-err-invalid-data-properties-init` | `libtupi/tupi/tupi_error.h:41` | `TUPI_ERR_INVALID_DATA_PROPERTIES_INIT` | code-header |
   429: | `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-error-h:const-tupi-err-invalid-data-state` | `libtupi/tupi/tupi_error.h:40` | `TUPI_ERR_INVALID_DATA_STATE` | code-header |
   430: | `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-error-h:const-tupi-err-io-error-data-not-ready` | `libtupi/tupi/tupi_error.h:50` | `TUPI_ERR_IO_ERROR_DATA_NOT_READY` | code-header |
   431: | `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-error-h:const-tupi-err-io-error-on-close` | `libtupi/tupi/tupi_error.h:47` | `TUPI_ERR_IO_ERROR_ON_CLOSE` | code-header |
   432: | `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-error-h:const-tupi-err-io-error-on-open` | `libtupi/tupi/tupi_error.h:46` | `TUPI_ERR_IO_ERROR_ON_OPEN` | code-header |
   433: | `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-error-h:const-tupi-err-io-error-on-read` | `libtupi/tupi/tupi_error.h:49` | `TUPI_ERR_IO_ERROR_ON_READ` | code-header |
   434: | `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-error-h:const-tupi-err-io-error-on-write` | `libtupi/tupi/tupi_error.h:48` | `TUPI_ERR_IO_ERROR_ON_WRITE` | code-header |
   435: | `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-error-h:const-tupi-err-iterator` | `libtupi/tupi/tupi_error.h:52` | `TUPI_ERR_ITERATOR` | code-header |
   436: | `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-error-h:const-tupi-err-iterator-is-over` | `libtupi/tupi/tupi_error.h:56` | `TUPI_ERR_ITERATOR_IS_OVER` | code-header |
   437: | `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-error-h:const-tupi-err-iterator-partition` | `libtupi/tupi/tupi_error.h:54` | `TUPI_ERR_ITERATOR_PARTITION` | code-header |
   438: | `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-error-h:const-tupi-err-iterator-segment` | `libtupi/tupi/tupi_error.h:53` | `TUPI_ERR_ITERATOR_SEGMENT` | code-header |
   439: | `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-error-h:const-tupi-err-iterator-trace` | `libtupi/tupi/tupi_error.h:55` | `TUPI_ERR_ITERATOR_TRACE` | code-header |
   440: | `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-error-h:const-tupi-err-layout-read` | `libtupi/tupi/tupi_error.h:70` | `TUPI_ERR_LAYOUT_READ` | code-header |
   441: | `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-error-h:const-tupi-err-layout-write` | `libtupi/tupi/tupi_error.h:69` | `TUPI_ERR_LAYOUT_WRITE` | code-header |
   442: | `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-error-h:const-tupi-err-metadata-copy` | `libtupi/tupi/tupi_error.h:65` | `TUPI_ERR_METADATA_COPY` | code-header |
   443: | `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-error-h:const-tupi-err-metadata-link` | `libtupi/tupi/tupi_error.h:67` | `TUPI_ERR_METADATA_LINK` | code-header |
   444: | `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-error-h:const-tupi-err-unable-to-malloc` | `libtupi/tupi/tupi_error.h:38` | `TUPI_ERR_UNABLE_TO_MALLOC` | code-header |
   445: | `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-error-h:const-tupi-err-unsupported-operation` | `libtupi/tupi/tupi_error.h:37` | `TUPI_ERR_UNSUPPORTED_OPERATION` | code-header |
   446: | `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-error-h:const-tupi-err-word` | `libtupi/tupi/tupi_error.h:58` | `TUPI_ERR_WORD` | code-header |
   447: | `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-error-h:const-tupi-err-word-invalid-type` | `libtupi/tupi/tupi_error.h:62` | `TUPI_ERR_WORD_INVALID_TYPE` | code-header |
   448: | `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-error-h:const-tupi-err-word-read` | `libtupi/tupi/tupi_error.h:60` | `TUPI_ERR_WORD_READ` | code-header |
   449: | `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-error-h:const-tupi-err-word-unavailable-key` | `libtupi/tupi/tupi_error.h:61` | `TUPI_ERR_WORD_UNAVAILABLE_KEY` | code-header |
   450: | `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-error-h:const-tupi-err-word-unavailable-word` | `libtupi/tupi/tupi_error.h:63` | `TUPI_ERR_WORD_UNAVAILABLE_WORD` | code-header |
   451: | `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-error-h:const-tupi-err-word-write` | `libtupi/tupi/tupi_error.h:59` | `TUPI_ERR_WORD_WRITE` | code-header |
   452: | `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-error-h:const-tupi-success` | `libtupi/tupi/tupi_error.h:35` | `TUPI_SUCCESS` | code-header |
   453: | `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-error-h:func-tupi-halt-on-err` | `libtupi/tupi/tupi_error.h:97` | `tupi_halt_on_err` | code-header |
   454: | `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-error-h:func-tupi-hoe` | `libtupi/tupi/tupi_error.h:104` | `tupi_hoe` | code-header |
   455: | `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-error-h:type-tupi-err-number` | `libtupi/tupi/tupi_error.h:90` | `TUPI_ERR_NUMBER` | code-header |
   456: | `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-io-h:func-tupi-close` | `libtupi/tupi/tupi_io.h:193` | `tupi_close` | code-header |
   457: | `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-io-h:func-tupi-close-last-partition` | `libtupi/tupi/tupi_io.h:204` | `tupi_close_last_partition` | code-header |
   458: | `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-io-h:func-tupi-delete-data` | `libtupi/tupi/tupi_io.h:66` | `tupi_delete_data` | code-header |
   459: | `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-io-h:func-tupi-dump-layout` | `libtupi/tupi/tupi_io.h:484` | `tupi_dump_layout` | code-header |
   460: | `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-io-h:func-tupi-get-descriptor` | `libtupi/tupi/tupi_io.h:512` | `tupi_get_descriptor` | code-header |
   461: | `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-io-h:func-tupi-get-num-partition` | `libtupi/tupi/tupi_io.h:323` | `tupi_get_num_partition` | code-header |
   462: | `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-io-h:func-tupi-get-num-record` | `libtupi/tupi/tupi_io.h:305` | `tupi_get_num_record` | code-header |
   463: | `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-io-h:func-tupi-get-num-reg-part` | `libtupi/tupi/tupi_io.h:520` | `tupi_get_num_reg_part` | code-header |
   464: | `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-io-h:func-tupi-get-num-reg-seg` | `libtupi/tupi/tupi_io.h:522` | `tupi_get_num_reg_seg` | code-header |
   465: | `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-io-h:func-tupi-get-num-segment` | `libtupi/tupi/tupi_io.h:314` | `tupi_get_num_segment` | code-header |
   466: | `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-io-h:func-tupi-get-num-traces` | `libtupi/tupi/tupi_io.h:518` | `tupi_get_num_traces` | code-header |
   467: | `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-io-h:func-tupi-get-segment-minmax-headers` | `libtupi/tupi/tupi_io.h:400` | `tupi_get_segment_minmax_headers` | code-header |
   468: | `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-io-h:func-tupi-get-segments-count` | `libtupi/tupi/tupi_io.h:482` | `tupi_get_segments_count` | code-header |
   469: | `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-io-h:func-tupi-get-sorting-ids` | `libtupi/tupi/tupi_io.h:361` | `tupi_get_sorting_ids` | code-header |
   470: | `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-io-h:func-tupi-get-sorting-words` | `libtupi/tupi/tupi_io.h:376` | `tupi_get_sorting_words` | code-header |
   471: | `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-io-h:func-tupi-get-total-partitions` | `libtupi/tupi/tupi_io.h:448` | `tupi_get_total_partitions` | code-header |
   472: | `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-io-h:func-tupi-get-word-layout` | `libtupi/tupi/tupi_io.h:493` | `tupi_get_word_layout` | code-header |
   473: | `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-io-h:func-tupi-is-complete` | `libtupi/tupi/tupi_io.h:524` | `tupi_is_complete` | code-header |
   474: | `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-io-h:func-tupi-is-last-trace` | `libtupi/tupi/tupi_io.h:514` | `tupi_is_last_trace` | code-header |
   475: | `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-io-h:func-tupi-is-online` | `libtupi/tupi/tupi_io.h:464` | `tupi_is_online` | code-header |
   476: | `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-io-h:func-tupi-is-pipe` | `libtupi/tupi/tupi_io.h:428` | `tupi_is_pipe` | code-header |
   477: | `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-io-h:func-tupi-new-data` | `libtupi/tupi/tupi_io.h:37` | `tupi_new_data` | code-header |
   478: | `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-io-h:func-tupi-open-read` | `libtupi/tupi/tupi_io.h:113` | `tupi_open_read` | code-header |
   479: | `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-io-h:func-tupi-open-read-pipe` | `libtupi/tupi/tupi_io.h:126` | `tupi_open_read_pipe` | code-header |
   480: | `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-io-h:func-tupi-open-read-random` | `libtupi/tupi/tupi_io.h:143` | `tupi_open_read_random` | code-header |
   481: | `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-io-h:func-tupi-open-write` | `libtupi/tupi/tupi_io.h:161` | `tupi_open_write` | code-header |
   482: | `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-io-h:func-tupi-open-write-pipe` | `libtupi/tupi/tupi_io.h:179` | `tupi_open_write_pipe` | code-header |
   483: | `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-io-h:func-tupi-partition-read-direct` | `libtupi/tupi/tupi_io.h:228` | `tupi_partition_read_direct` | code-header |
   484: | `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-io-h:func-tupi-partition-read-direct-header` | `libtupi/tupi/tupi_io.h:236` | `tupi_partition_read_direct_header` | code-header |
   485: | `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-io-h:func-tupi-partition-read-direct-samples` | `libtupi/tupi/tupi_io.h:244` | `tupi_partition_read_direct_samples` | code-header |
   486: | `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-io-h:func-tupi-read` | `libtupi/tupi/tupi_io.h:212` | `tupi_read` | code-header |
   487: | `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-io-h:func-tupi-read-current` | `libtupi/tupi/tupi_io.h:220` | `tupi_read_current` | code-header |
   488: | `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-io-h:func-tupi-read-current-header` | `libtupi/tupi/tupi_io.h:289` | `tupi_read_current_header` | code-header |
   489: | `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-io-h:func-tupi-read-direct` | `libtupi/tupi/tupi_io.h:256` | `tupi_read_direct` | code-header |
   490: | `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-io-h:func-tupi-read-direct-header` | `libtupi/tupi/tupi_io.h:268` | `tupi_read_direct_header` | code-header |
   491: | `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-io-h:func-tupi-read-direct-samples` | `libtupi/tupi/tupi_io.h:280` | `tupi_read_direct_samples` | code-header |
   492: | `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-io-h:func-tupi-read-layout` | `libtupi/tupi/tupi_io.h:86` | `tupi_read_layout` | code-header |
   493: | `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-io-h:func-tupi-set-data-max-attempts` | `libtupi/tupi/tupi_io.h:53` | `tupi_set_data_max_attempts` | code-header |
   494: | `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-io-h:func-tupi-set-descriptor` | `libtupi/tupi/tupi_io.h:504` | `tupi_set_descriptor` | code-header |
   495: | `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-io-h:func-tupi-set-pipe` | `libtupi/tupi/tupi_io.h:422` | `tupi_set_pipe` | code-header |
   496: | `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-io-h:func-tupi-set-sorting-ids` | `libtupi/tupi/tupi_io.h:345` | `tupi_set_sorting_ids` | code-header |
   497: | `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-io-h:func-tupi-update-num-reg-map` | `libtupi/tupi/tupi_io.h:456` | `tupi_update_num_reg_map` | code-header |
   498: | `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-io-h:func-tupi-write` | `libtupi/tupi/tupi_io.h:296` | `tupi_write` | code-header |
   499: | `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-io-h:func-tupi-write-layout` | `libtupi/tupi/tupi_io.h:76` | `tupi_write_layout` | code-header |
   500: | `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-iterator-h:func-tupi-has-next-partition` | `libtupi/tupi/tupi_iterator.h:39` | `tupi_has_next_partition` | code-header |
   501: | `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-iterator-h:func-tupi-has-next-segment` | `libtupi/tupi/tupi_iterator.h:46` | `tupi_has_next_segment` | code-header |
   502: | `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-iterator-h:func-tupi-has-next-trace` | `libtupi/tupi/tupi_iterator.h:53` | `tupi_has_next_trace` | code-header |
   503: | `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-iterator-h:func-tupi-itdata-has-next-partition` | `libtupi/tupi/tupi_iterator.h:22` | `tupi_itdata_has_next_partition` | code-header |
   504: | `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-iterator-h:func-tupi-itdata-has-next-segment` | `libtupi/tupi/tupi_iterator.h:24` | `tupi_itdata_has_next_segment` | code-header |
   505: | `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-iterator-h:func-tupi-itdata-has-next-trace` | `libtupi/tupi/tupi_iterator.h:26` | `tupi_itdata_has_next_trace` | code-header |
   506: | `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-iterator-h:func-tupi-itdata-next-partition` | `libtupi/tupi/tupi_iterator.h:55` | `tupi_itdata_next_partition` | code-header |
   507: | `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-iterator-h:func-tupi-itdata-next-segment` | `libtupi/tupi/tupi_iterator.h:57` | `tupi_itdata_next_segment` | code-header |
   508: | `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-iterator-h:func-tupi-itdata-next-trace` | `libtupi/tupi/tupi_iterator.h:59` | `tupi_itdata_next_trace` | code-header |
   509: | `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-iterator-h:func-tupi-itpart-has-next-segment` | `libtupi/tupi/tupi_iterator.h:28` | `tupi_itpart_has_next_segment` | code-header |
   510: | `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-iterator-h:func-tupi-itpart-has-next-trace` | `libtupi/tupi/tupi_iterator.h:30` | `tupi_itpart_has_next_trace` | code-header |
   511: | `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-iterator-h:func-tupi-itpart-next-segment` | `libtupi/tupi/tupi_iterator.h:61` | `tupi_itpart_next_segment` | code-header |
   512: | `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-iterator-h:func-tupi-itpart-next-trace` | `libtupi/tupi/tupi_iterator.h:63` | `tupi_itpart_next_trace` | code-header |
   513: | `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-iterator-h:func-tupi-itseg-has-next-trace` | `libtupi/tupi/tupi_iterator.h:32` | `tupi_itseg_has_next_trace` | code-header |
   514: | `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-iterator-h:func-tupi-itseg-next-trace` | `libtupi/tupi/tupi_iterator.h:65` | `tupi_itseg_next_trace` | code-header |
   515: | `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-iterator-h:func-tupi-next-header` | `libtupi/tupi/tupi_iterator.h:79` | `tupi_next_header` | code-header |
   516: | `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-iterator-h:func-tupi-next-partition` | `libtupi/tupi/tupi_iterator.h:93` | `tupi_next_partition` | code-header |
   517: | `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-iterator-h:func-tupi-next-segment` | `libtupi/tupi/tupi_iterator.h:86` | `tupi_next_segment` | code-header |
   518: | `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-iterator-h:func-tupi-next-trace` | `libtupi/tupi/tupi_iterator.h:72` | `tupi_next_trace` | code-header |
   519: | `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-metadata-h:func-tupi-check-grid` | `libtupi/tupi/tupi_metadata.h:33` | `tupi_check_grid` | code-header |
   520: | `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-metadata-h:func-tupi-check-index` | `libtupi/tupi/tupi_metadata.h:36` | `tupi_check_index` | code-header |
   521: | `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-metadata-h:func-tupi-check-metadata` | `libtupi/tupi/tupi_metadata.h:30` | `tupi_check_metadata` | code-header |
   522: | `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-metadata-h:func-tupi-copy-grid` | `libtupi/tupi/tupi_metadata.h:82` | `tupi_copy_grid` | code-header |
   523: | `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-metadata-h:func-tupi-copy-index` | `libtupi/tupi/tupi_metadata.h:94` | `tupi_copy_index` | code-header |
   524: | `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-metadata-h:func-tupi-copy-metadata` | `libtupi/tupi/tupi_metadata.h:54` | `tupi_copy_metadata` | code-header |
   525: | `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-metadata-h:func-tupi-get-metadata-path` | `libtupi/tupi/tupi_metadata.h:39` | `tupi_get_metadata_path` | code-header |
   526: | `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-metadata-h:func-tupi-has-metadata` | `libtupi/tupi/tupi_metadata.h:27` | `tupi_has_metadata` | code-header |
   527: | `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-metadata-h:func-tupi-link-index` | `libtupi/tupi/tupi_metadata.h:106` | `tupi_link_index` | code-header |
   528: | `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-metadata-h:func-tupi-link-metadata` | `libtupi/tupi/tupi_metadata.h:69` | `tupi_link_metadata` | code-header |
   529: | `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-trace-h:func-tupi-copy-trace` | `libtupi/tupi/tupi_trace.h:112` | `tupi_copy_trace` | code-header |
   530: | `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-trace-h:func-tupi-copy-trace-header` | `libtupi/tupi/tupi_trace.h:96` | `tupi_copy_trace_header` | code-header |
   531: | `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-trace-h:func-tupi-copy-trace-samples` | `libtupi/tupi/tupi_trace.h:80` | `tupi_copy_trace_samples` | code-header |
   532: | `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-trace-h:func-tupi-delete-trace` | `libtupi/tupi/tupi_trace.h:55` | `tupi_delete_trace` | code-header |
   533: | `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-trace-h:func-tupi-delete-trace-header` | `libtupi/tupi/tupi_trace.h:64` | `tupi_delete_trace_header` | code-header |
   534: | `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-trace-h:func-tupi-new-trace` | `libtupi/tupi/tupi_trace.h:30` | `tupi_new_trace` | code-header |
   535: | `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-trace-h:func-tupi-new-trace-header` | `libtupi/tupi/tupi_trace.h:46` | `tupi_new_trace_header` | code-header |
   536: | `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-trace-h:func-tupi-new-trace-samples` | `libtupi/tupi/tupi_trace.h:38` | `tupi_new_trace_samples` | code-header |
   537: | `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-types-h:const-data-closed` | `libtupi/tupi/tupi_types.h:88` | `DATA_CLOSED` | code-header |
   538: | `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-types-h:const-data-error` | `libtupi/tupi/tupi_types.h:84` | `DATA_ERROR` | code-header |
   539: | `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-types-h:const-data-init` | `libtupi/tupi/tupi_types.h:86` | `DATA_INIT` | code-header |
   540: | `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-types-h:const-data-open` | `libtupi/tupi/tupi_types.h:87` | `DATA_OPEN` | code-header |
   541: | `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-types-h:const-data-unknown` | `libtupi/tupi/tupi_types.h:85` | `DATA_UNKNOWN` | code-header |
   542: | `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-types-h:const-tupi-max-path-length` | `libtupi/tupi/tupi_types.h:43` | `TUPI_MAX_PATH_LENGTH` | code-header |
   543: | `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-types-h:const-tupi-max-sorting-keys` | `libtupi/tupi/tupi_types.h:58` | `TUPI_MAX_SORTING_KEYS` | code-header |
   544: | `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-types-h:const-tupi-max-word-desc-size` | `libtupi/tupi/tupi_types.h:53` | `TUPI_MAX_WORD_DESC_SIZE` | code-header |
   545: | `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-types-h:const-tupi-max-word-key-size` | `libtupi/tupi/tupi_types.h:48` | `TUPI_MAX_WORD_KEY_SIZE` | code-header |
   546: | `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-types-h:const-tupi-metadata-descriptor` | `libtupi/tupi/tupi_types.h:235` | `TUPI_METADATA_DESCRIPTOR` | code-header |
   547: | `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-types-h:const-tupi-metadata-descriptor-name` | `libtupi/tupi/tupi_types.h:229` | `TUPI_METADATA_DESCRIPTOR_NAME` | code-header |
   548: | `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-types-h:const-tupi-metadata-grid` | `libtupi/tupi/tupi_types.h:236` | `TUPI_METADATA_GRID` | code-header |
   549: | `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-types-h:const-tupi-metadata-grid-name` | `libtupi/tupi/tupi_types.h:230` | `TUPI_METADATA_GRID_NAME` | code-header |
   550: | `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-types-h:const-tupi-metadata-history` | `libtupi/tupi/tupi_types.h:237` | `TUPI_METADATA_HISTORY` | code-header |
   551: | `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-types-h:const-tupi-metadata-history-name` | `libtupi/tupi/tupi_types.h:231` | `TUPI_METADATA_HISTORY_NAME` | code-header |
   552: | `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-types-h:const-tupi-metadata-index` | `libtupi/tupi/tupi_types.h:238` | `TUPI_METADATA_INDEX` | code-header |
   553: | `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-types-h:const-tupi-metadata-index-name` | `libtupi/tupi/tupi_types.h:232` | `TUPI_METADATA_INDEX_NAME` | code-header |
   554: | `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-types-h:const-tupi-metadata-size` | `libtupi/tupi/tupi_types.h:38` | `TUPI_METADATA_SIZE` | code-header |
   555: | `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-types-h:const-tupi-test-data-max-attempts` | `libtupi/tupi/tupi_types.h:65` | `TUPI_TEST_DATA_MAX_ATTEMPTS` | code-header |
   556: | `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-types-h:const-tupi-test-data-ready-sleep-time` | `libtupi/tupi/tupi_types.h:71` | `TUPI_TEST_DATA_READY_SLEEP_TIME` | code-header |
   557: | `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-types-h:type-tupi-attr-val` | `libtupi/tupi/tupi_types.h:93` | `tupi_attr_val` | code-header |
   558: | `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-types-h:type-tupi-data` | `libtupi/tupi/tupi_types.h:197` | `tupi_data` | code-header |
   559: | `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-types-h:type-tupi-data-access-mode` | `libtupi/tupi/tupi_types.h:78` | `tupi_data_access_mode` | code-header |
   560: | `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-types-h:type-tupi-data-map` | `libtupi/tupi/tupi_types.h:143` | `tupi_data_map` | code-header |
   561: | `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-types-h:type-tupi-data-mode` | `libtupi/tupi/tupi_types.h:76` | `tupi_data_mode` | code-header |
   562: | `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-types-h:type-tupi-data-state` | `libtupi/tupi/tupi_types.h:89` | `tupi_data_state` | code-header |
   563: | `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-types-h:type-tupi-global-word` | `libtupi/tupi/tupi_types.h:100` | `tupi_global_word` | code-header |
   564: | `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-types-h:type-tupi-header-word` | `libtupi/tupi/tupi_types.h:105` | `tupi_header_word` | code-header |
   565: | `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-types-h:type-tupi-layout` | `libtupi/tupi/tupi_types.h:131` | `tupi_layout` | code-header |
   566: | `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-types-h:type-tupi-metadata-type` | `libtupi/tupi/tupi_types.h:239` | `tupi_metadata_type` | code-header |
   567: | `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-types-h:type-tupi-sorting-keys` | `libtupi/tupi/tupi_types.h:118` | `tupi_sorting_keys` | code-header |
   568: | `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-types-h:type-tupi-trace` | `libtupi/tupi/tupi_types.h:225` | `tupi_trace` | code-header |
   569: | `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-types-h:type-tupi-trace-header` | `libtupi/tupi/tupi_types.h:205` | `tupi_trace_header` | code-header |
   570: | `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-types-h:type-tupi-trace-samples` | `libtupi/tupi/tupi_types.h:215` | `tupi_trace_samples` | code-header |
   571: | `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-types-h:type-tupi-word` | `libtupi/tupi/tupi_types.h:95` | `tupi_word` | code-header |
   572: | `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-types-h:type-tupi-word-layout` | `libtupi/tupi/tupi_types.h:125` | `tupi_word_layout` | code-header |
   573: | `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-types-h:type-tupi-word-type` | `libtupi/tupi/tupi_types.h:91` | `tupi_word_type` | code-header |
   574: | `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-word-h:func-tupi-add-global-word` | `libtupi/tupi/tupi_word.h:154` | `tupi_add_global_word` | code-header |
   575: | `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-word-h:func-tupi-add-header-word-new` | `libtupi/tupi/tupi_word.h:249` | `tupi_add_header_word_new` | code-header |
   576: | `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-word-h:func-tupi-add-header-word-std` | `libtupi/tupi/tupi_word.h:241` | `tupi_add_header_word_std` | code-header |
   577: | `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-word-h:func-tupi-compare-word` | `libtupi/tupi/tupi_word.h:351` | `tupi_compare_word` | code-header |
   578: | `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-word-h:func-tupi-copy-word` | `libtupi/tupi/tupi_word.h:126` | `tupi_copy_word` | code-header |
   579: | `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-word-h:func-tupi-del-global-word` | `libtupi/tupi/tupi_word.h:194` | `tupi_del_global_word` | code-header |
   580: | `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-word-h:func-tupi-del-header-word` | `libtupi/tupi/tupi_word.h:309` | `tupi_del_header_word` | code-header |
   581: | `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-word-h:func-tupi-dump-word` | `libtupi/tupi/tupi_word.h:50` | `tupi_dump_word` | code-header |
   582: | `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-word-h:func-tupi-get-global-word` | `libtupi/tupi/tupi_word.h:180` | `tupi_get_global_word` | code-header |
   583: | `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-word-h:func-tupi-get-global-word-count` | `libtupi/tupi/tupi_word.h:30` | `tupi_get_global_word_count` | code-header |
   584: | `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-word-h:func-tupi-get-global-word-index` | `libtupi/tupi/tupi_word.h:204` | `tupi_get_global_word_index` | code-header |
   585: | `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-word-h:func-tupi-get-global-word-info` | `libtupi/tupi/tupi_word.h:172` | `tupi_get_global_word_info` | code-header |
   586: | `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-word-h:func-tupi-get-header-word` | `libtupi/tupi/tupi_word.h:264` | `tupi_get_header_word` | code-header |
   587: | `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-word-h:func-tupi-get-header-word-count` | `libtupi/tupi/tupi_word.h:36` | `tupi_get_header_word_count` | code-header |
   588: | `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-word-h:func-tupi-get-header-word-index` | `libtupi/tupi/tupi_word.h:217` | `tupi_get_header_word_index` | code-header |
   589: | `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-word-h:func-tupi-get-header-word-info` | `libtupi/tupi/tupi_word.h:275` | `tupi_get_header_word_info` | code-header |
   590: | `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-word-h:func-tupi-get-header-word-value` | `libtupi/tupi/tupi_word.h:284` | `tupi_get_header_word_value` | code-header |
   591: | `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-word-h:func-tupi-get-minmax-header-words` | `libtupi/tupi/tupi_word.h:325` | `tupi_get_minmax_header_words` | code-header |
   592: | `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-word-h:func-tupi-get-minmax-samples` | `libtupi/tupi/tupi_word.h:365` | `tupi_get_minmax_samples` | code-header |
   593: | `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-word-h:func-tupi-get-minmax-sort-words` | `libtupi/tupi/tupi_word.h:338` | `tupi_get_minmax_sort_words` | code-header |
   594: | `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-word-h:func-tupi-get-minmax-time` | `libtupi/tupi/tupi_word.h:383` | `tupi_get_minmax_time` | code-header |
   595: | `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-word-h:func-tupi-get-sort-word-count` | `libtupi/tupi/tupi_word.h:42` | `tupi_get_sort_word_count` | code-header |
   596: | `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-word-h:func-tupi-get-word-desc` | `libtupi/tupi/tupi_word.h:107` | `tupi_get_word_desc` | code-header |
   597: | `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-word-h:func-tupi-get-word-index` | `libtupi/tupi/tupi_word.h:97` | `tupi_get_word_index` | code-header |
   598: | `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-word-h:func-tupi-get-word-key` | `libtupi/tupi/tupi_word.h:102` | `tupi_get_word_key` | code-header |
   599: | `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-word-h:func-tupi-get-word-multiplicity` | `libtupi/tupi/tupi_word.h:117` | `tupi_get_word_multiplicity` | code-header |
   600: | `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-word-h:func-tupi-get-word-type` | `libtupi/tupi/tupi_word.h:112` | `tupi_get_word_type` | code-header |
   601: | `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-word-h:func-tupi-is-global-word-std` | `libtupi/tupi/tupi_word.h:144` | `tupi_is_global_word_std` | code-header |
   602: | `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-word-h:func-tupi-is-header-word-std` | `libtupi/tupi/tupi_word.h:233` | `tupi_is_header_word_std` | code-header |
   603: | `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-word-h:func-tupi-new-word` | `libtupi/tupi/tupi_word.h:62` | `tupi_new_word` | code-header |
   604: | `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-word-h:func-tupi-set-global-word` | `libtupi/tupi/tupi_word.h:162` | `tupi_set_global_word` | code-header |
   605: | `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-word-h:func-tupi-set-header-word-value` | `libtupi/tupi/tupi_word.h:294` | `tupi_set_header_word_value` | code-header |
   606: | `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-word-h:func-tupi-set-word-desc` | `libtupi/tupi/tupi_word.h:80` | `tupi_set_word_desc` | code-header |
   607: | `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-word-h:func-tupi-set-word-index` | `libtupi/tupi/tupi_word.h:68` | `tupi_set_word_index` | code-header |
   608: | `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-word-h:func-tupi-set-word-key` | `libtupi/tupi/tupi_word.h:74` | `tupi_set_word_key` | code-header |
   609: | `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-word-h:func-tupi-set-word-multiplicity` | `libtupi/tupi/tupi_word.h:92` | `tupi_set_word_multiplicity` | code-header |
   610: | `evidence:itp-external:libtupi:api:libtupi-tupi-tupi-word-h:func-tupi-set-word-type` | `libtupi/tupi/tupi_word.h:86` | `tupi_set_word_type` | code-header |
   611: | `evidence:itp-external:libtupi:build:flags` | `libtupi/Makefile:9` | `null` | build |
   612: | `evidence:itp-external:libtupi:build:target` | `libtupi/Makefile:8` | `libtupi.a` | build |
   613: | `evidence:itp-external:libtupi:contract:umbrella` | `libtupi/tupi/tupi.h:17` | `null` | code-header |
   614: | `evidence:itp-external:libtupi:data:delete` | `libtupi/tupi_io.c:808` | `tupi_delete_data` | code-source |
   615: | `evidence:itp-external:libtupi:data:descriptor-free` | `libtupi/tupi_io.c:823` | `itp_descriptor_free` | code-source |
   616: | `evidence:itp-external:libtupi:data:fields` | `libtupi/tupi/tupi_types.h:148` | `tupi_data` | code-header |
   617: | `evidence:itp-external:libtupi:data:new` | `libtupi/tupi_io.c:130` | `tupi_new_data` | code-source |
   618: | `evidence:itp-external:libtupi:dependency:itp-include` | `libtupi/tupi_data_map.c:16` | `null` | code-source |
   619: | `evidence:itp-external:libtupi:legacy:swig` | `libtupi/tupi_swig.h:19` | `tupi_data` | binding |
   620: | `evidence:itp-external:libtupi:metadata:module` | `libtupi/tupi_metadata.c:21` | `null` | code-source |
   621: | `evidence:itp-external:libtupi:trace:delete` | `libtupi/tupi_trace.c:145` | `tupi_delete_trace` | code-source |
   622: | `evidence:itp-external:libtupi:trace:new` | `libtupi/tupi_trace.c:21` | `tupi_new_trace` | code-source |
   623: | `evidence:itp-external:libuitp:build:flags` | `libuitp_indexer/Makefile:9` | `null` | build |
   624: | `evidence:itp-external:libuitp:build:target` | `libuitp_indexer/Makefile:8` | `libuitp_indexer.a` | build |
   625: | `evidence:itp-external:libuitp:dependency:itp-include` | `libuitp_indexer/uitp_indexer.c:13` | `null` | code-source |
   626: | `evidence:itp-external:libuitp:dependency:itp-symbol` | `libuitp_indexer/uitp_indexer.c:110` | `itp_value_to_double` | code-source |
   627: | `evidence:itp-external:libuitp:dependency:tupi-include` | `libuitp_indexer/uitp_indexer.c:14` | `null` | code-source |
   628: | `evidence:itp-external:libuitp:dependency:tupi-symbol` | `libuitp_indexer/uitp_indexer.c:105` | `tupi_get_num_reg_part` | code-source |
   629: | `evidence:itp-external:libuitp:dependency:xtp-include` | `libuitp_indexer/uitp_indexer.h:14` | `null` | code-header |
   630: | `evidence:itp-external:libuitp:dependency:xtp-symbol` | `libuitp_indexer/uitp_indexed_iter.c:141` | `xtp_open` | code-source |
   631: | `evidence:itp-external:libuitp:indexer:fields` | `libuitp_indexer/uitp_indexer.h:22` | `uitp_indexer` | code-header |
   632: | `evidence:itp-external:libuitp:indexer:finish` | `libuitp_indexer/uitp_indexer.c:121` | `uitp_indexer_finish` | code-source |
   633: | `evidence:itp-external:libuitp:indexer:init` | `libuitp_indexer/uitp_indexer.c:19` | `uitp_indexer_init` | code-source |
   634: | `evidence:itp-external:libuitp:indexer:init-partition` | `libuitp_indexer/uitp_indexer.c:25` | `uitp_indexer_init_partition` | code-source |
   635: | `evidence:itp-external:libuitp:iterator:fields` | `libuitp_indexer/uitp_indexed_iter.h:22` | `uitp_indexed_iterator` | code-header |
   636: | `evidence:itp-external:libuitp:iterator:finish` | `libuitp_indexer/uitp_indexed_iter.c:197` | `uitp_indexed_iterator_finish` | code-source |
   637: | `evidence:itp-external:libuitp:iterator:global-map` | `libuitp_indexer/uitp_indexed_iter.c:31` | `map` | code-source |
   638: | `evidence:itp-external:libuitp:iterator:init` | `libuitp_indexer/uitp_indexed_iter.c:131` | `uitp_indexed_iterator_init` | code-source |
   639: | `evidence:itp-external:libuitp:iterator:init-map` | `libuitp_indexer/uitp_indexed_iter.c:99` | `init_map` | code-source |
   640: | `evidence:itp-external:libuitp_indexer:api:libuitp-indexer-uitp-indexed-iter-h:func-uitp-indexed-iterator-finish` | `libuitp_indexer/uitp_indexed_iter.h:46` | `uitp_indexed_iterator_finish` | code-header |
   641: | `evidence:itp-external:libuitp_indexer:api:libuitp-indexer-uitp-indexed-iter-h:func-uitp-indexed-iterator-get-trace-index` | `libuitp_indexer/uitp_indexed_iter.h:48` | `uitp_indexed_iterator_get_trace_index` | code-header |
   642: | `evidence:itp-external:libuitp_indexer:api:libuitp-indexer-uitp-indexed-iter-h:func-uitp-indexed-iterator-has-next` | `libuitp_indexer/uitp_indexed_iter.h:40` | `uitp_indexed_iterator_has_next` | code-header |
   643: | `evidence:itp-external:libuitp_indexer:api:libuitp-indexer-uitp-indexed-iter-h:func-uitp-indexed-iterator-init` | `libuitp_indexer/uitp_indexed_iter.h:37` | `uitp_indexed_iterator_init` | code-header |
   644: | `evidence:itp-external:libuitp_indexer:api:libuitp-indexer-uitp-indexed-iter-h:func-uitp-indexed-iterator-next` | `libuitp_indexer/uitp_indexed_iter.h:42` | `uitp_indexed_iterator_next` | code-header |
   645: | `evidence:itp-external:libuitp_indexer:api:libuitp-indexer-uitp-indexed-iter-h:func-uitp-indexed-iterator-next-header` | `libuitp_indexer/uitp_indexed_iter.h:44` | `uitp_indexed_iterator_next_header` | code-header |
   646: | `evidence:itp-external:libuitp_indexer:api:libuitp-indexer-uitp-indexed-iter-h:type-trace-filter` | `libuitp_indexer/uitp_indexed_iter.h:33` | `trace_filter` | code-header |
   647: | `evidence:itp-external:libuitp_indexer:api:libuitp-indexer-uitp-indexed-iter-h:type-uitp-indexed-iterator` | `libuitp_indexer/uitp_indexed_iter.h:27` | `uitp_indexed_iterator` | code-header |
   648: | `evidence:itp-external:libuitp_indexer:api:libuitp-indexer-uitp-indexed-iter-h:type-uitp-indexed-trace` | `libuitp_indexer/uitp_indexed_iter.h:20` | `uitp_indexed_trace` | code-header |
   649: | `evidence:itp-external:libuitp_indexer:api:libuitp-indexer-uitp-indexed-iter-h:type-word-filter` | `libuitp_indexer/uitp_indexed_iter.h:29` | `word_filter` | code-header |
   650: | `evidence:itp-external:libuitp_indexer:api:libuitp-indexer-uitp-indexer-err-h:const-uitp-indexer-err-access` | `libuitp_indexer/uitp_indexer_err.h:21` | `UITP_INDEXER_ERR_ACCESS` | code-header |
   651: | `evidence:itp-external:libuitp_indexer:api:libuitp-indexer-uitp-indexer-err-h:const-uitp-indexer-err-done-iter` | `libuitp_indexer/uitp_indexer_err.h:20` | `UITP_INDEXER_ERR_DONE_ITER` | code-header |
   652: | `evidence:itp-external:libuitp_indexer:api:libuitp-indexer-uitp-indexer-err-h:const-uitp-indexer-err-mem` | `libuitp_indexer/uitp_indexer_err.h:18` | `UITP_INDEXER_ERR_MEM` | code-header |
   653: | `evidence:itp-external:libuitp_indexer:api:libuitp-indexer-uitp-indexer-err-h:const-uitp-indexer-err-uitp` | `libuitp_indexer/uitp_indexer_err.h:19` | `UITP_INDEXER_ERR_UITP` | code-header |
   654: | `evidence:itp-external:libuitp_indexer:api:libuitp-indexer-uitp-indexer-err-h:const-uitp-indexer-err-xtp` | `libuitp_indexer/uitp_indexer_err.h:17` | `UITP_INDEXER_ERR_XTP` | code-header |
   655: | `evidence:itp-external:libuitp_indexer:api:libuitp-indexer-uitp-indexer-err-h:const-uitp-indexer-success` | `libuitp_indexer/uitp_indexer_err.h:16` | `UITP_INDEXER_SUCCESS` | code-header |
   656: | `evidence:itp-external:libuitp_indexer:api:libuitp-indexer-uitp-indexer-err-h:type-uitp-indexer-status` | `libuitp_indexer/uitp_indexer_err.h:22` | `uitp_indexer_status` | code-header |
   657: | `evidence:itp-external:libuitp_indexer:api:libuitp-indexer-uitp-indexer-h:func-uitp-indexer-add` | `libuitp_indexer/uitp_indexer.h:56` | `uitp_indexer_add` | code-header |
   658: | `evidence:itp-external:libuitp_indexer:api:libuitp-indexer-uitp-indexer-h:func-uitp-indexer-finish` | `libuitp_indexer/uitp_indexer.h:60` | `uitp_indexer_finish` | code-header |
   659: | `evidence:itp-external:libuitp_indexer:api:libuitp-indexer-uitp-indexer-h:func-uitp-indexer-init` | `libuitp_indexer/uitp_indexer.h:30` | `uitp_indexer_init` | code-header |
   660: | `evidence:itp-external:libuitp_indexer:api:libuitp-indexer-uitp-indexer-h:func-uitp-indexer-init-partition` | `libuitp_indexer/uitp_indexer.h:32` | `uitp_indexer_init_partition` | code-header |
   661: | `evidence:itp-external:libuitp_indexer:api:libuitp-indexer-uitp-indexer-h:func-uitp-indexer-need-calculate` | `libuitp_indexer/uitp_indexer.h:58` | `uitp_indexer_need_calculate` | code-header |
   662: | `evidence:itp-external:libuitp_indexer:api:libuitp-indexer-uitp-indexer-h:type-uitp-indexer` | `libuitp_indexer/uitp_indexer.h:27` | `uitp_indexer` | code-header |
   663: | `evidence:itp-external:libxtp:api:libxtplib-c-xtp-const-h:const-descriptor-file-name` | `libxtplib_c/xtp_const.h:15` | `DESCRIPTOR_FILE_NAME` | code-header |
   664: | `evidence:itp-external:libxtp:api:libxtplib-c-xtp-const-h:const-descriptor-file-path-format` | `libxtplib_c/xtp_const.h:17` | `DESCRIPTOR_FILE_PATH_FORMAT` | code-header |
   665: | `evidence:itp-external:libxtp:api:libxtplib-c-xtp-const-h:const-index-directory-format` | `libxtplib_c/xtp_const.h:11` | `INDEX_DIRECTORY_FORMAT` | code-header |
   666: | `evidence:itp-external:libxtp:api:libxtplib-c-xtp-const-h:const-index-directory-path-format` | `libxtplib_c/xtp_const.h:12` | `INDEX_DIRECTORY_PATH_FORMAT` | code-header |
   667: | `evidence:itp-external:libxtp:api:libxtplib-c-xtp-const-h:const-index-directory-prefix` | `libxtplib_c/xtp_const.h:7` | `INDEX_DIRECTORY_PREFIX` | code-header |
   668: | `evidence:itp-external:libxtp:api:libxtplib-c-xtp-const-h:const-indexes-file-name` | `libxtplib_c/xtp_const.h:20` | `INDEXES_FILE_NAME` | code-header |
   669: | `evidence:itp-external:libxtp:api:libxtplib-c-xtp-const-h:const-indexes-file-path-format` | `libxtplib_c/xtp_const.h:23` | `INDEXES_FILE_PATH_FORMAT` | code-header |
   670: | `evidence:itp-external:libxtp:api:libxtplib-c-xtp-const-h:const-number-of-traces-prop` | `libxtplib_c/xtp_const.h:32` | `NUMBER_OF_TRACES_PROP` | code-header |
   671: | `evidence:itp-external:libxtp:api:libxtplib-c-xtp-const-h:const-number-of-words-prop` | `libxtplib_c/xtp_const.h:29` | `NUMBER_OF_WORDS_PROP` | code-header |
   672: | `evidence:itp-external:libxtp:api:libxtplib-c-xtp-const-h:const-partition-name-prop` | `libxtplib_c/xtp_const.h:38` | `PARTITION_NAME_PROP` | code-header |
   673: | `evidence:itp-external:libxtp:api:libxtplib-c-xtp-const-h:const-values-file-name` | `libxtplib_c/xtp_const.h:19` | `VALUES_FILE_NAME` | code-header |
   674: | `evidence:itp-external:libxtp:api:libxtplib-c-xtp-const-h:const-values-file-path-format` | `libxtplib_c/xtp_const.h:22` | `VALUES_FILE_PATH_FORMAT` | code-header |
   675: | `evidence:itp-external:libxtp:api:libxtplib-c-xtp-const-h:const-version-prop` | `libxtplib_c/xtp_const.h:26` | `VERSION_PROP` | code-header |
   676: | `evidence:itp-external:libxtp:api:libxtplib-c-xtp-const-h:const-word-name-prop` | `libxtplib_c/xtp_const.h:35` | `WORD_NAME_PROP` | code-header |
   677: | `evidence:itp-external:libxtp:api:libxtplib-c-xtp-const-h:const-xtp-max-path-length` | `libxtplib_c/xtp_const.h:40` | `XTP_MAX_PATH_LENGTH` | code-header |
   678: | `evidence:itp-external:libxtp:api:libxtplib-c-xtp-const-h:const-xtp-max-word-desc-size` | `libxtplib_c/xtp_const.h:42` | `XTP_MAX_WORD_DESC_SIZE` | code-header |
   679: | `evidence:itp-external:libxtp:api:libxtplib-c-xtp-const-h:const-xtp-version` | `libxtplib_c/xtp_const.h:4` | `XTP_VERSION` | code-header |
   680: | `evidence:itp-external:libxtp:api:libxtplib-c-xtp-h:func-xtp-destroy` | `libxtplib_c/XTP.h:63` | `xtp_destroy` | code-header |
   681: | `evidence:itp-external:libxtp:api:libxtplib-c-xtp-h:func-xtp-get-min-max` | `libxtplib_c/XTP.h:152` | `xtp_get_min_max` | code-header |
   682: | `evidence:itp-external:libxtp:api:libxtplib-c-xtp-h:func-xtp-get-num-word-values` | `libxtplib_c/XTP.h:86` | `xtp_get_num_word_values` | code-header |
   683: | `evidence:itp-external:libxtp:api:libxtplib-c-xtp-h:func-xtp-get-trace-indexes` | `libxtplib_c/XTP.h:76` | `xtp_get_trace_indexes` | code-header |
   684: | `evidence:itp-external:libxtp:api:libxtplib-c-xtp-h:func-xtp-get-word-values` | `libxtplib_c/XTP.h:96` | `xtp_get_word_values` | code-header |
   685: | `evidence:itp-external:libxtp:api:libxtplib-c-xtp-h:func-xtp-get-word-values-map` | `libxtplib_c/XTP.h:302` | `xtp_get_word_values_map` | code-header |
   686: | `evidence:itp-external:libxtp:api:libxtplib-c-xtp-h:func-xtp-get-words` | `libxtplib_c/XTP.h:105` | `xtp_get_words` | code-header |
   687: | `evidence:itp-external:libxtp:api:libxtplib-c-xtp-h:func-xtp-has-word` | `libxtplib_c/XTP.h:113` | `xtp_has_word` | code-header |
   688: | `evidence:itp-external:libxtp:api:libxtplib-c-xtp-h:func-xtp-index-cmp` | `libxtplib_c/XTP.h:289` | `xtp_index_cmp` | code-header |
   689: | `evidence:itp-external:libxtp:api:libxtplib-c-xtp-h:func-xtp-open` | `libxtplib_c/XTP.h:54` | `xtp_open` | code-header |
   690: | `evidence:itp-external:libxtp:api:libxtplib-c-xtp-h:func-xtp-part-create` | `libxtplib_c/XTP.h:229` | `xtp_part_create` | code-header |
   691: | `evidence:itp-external:libxtp:api:libxtplib-c-xtp-h:func-xtp-part-destroy` | `libxtplib_c/XTP.h:170` | `xtp_part_destroy` | code-header |
   692: | `evidence:itp-external:libxtp:api:libxtplib-c-xtp-h:func-xtp-part-get-min-max` | `libxtplib_c/XTP.h:220` | `xtp_part_get_min_max` | code-header |
   693: | `evidence:itp-external:libxtp:api:libxtplib-c-xtp-h:func-xtp-part-get-trace-indexes` | `libxtplib_c/XTP.h:183` | `xtp_part_get_trace_indexes` | code-header |
   694: | `evidence:itp-external:libxtp:api:libxtplib-c-xtp-h:func-xtp-part-get-word-values` | `libxtplib_c/XTP.h:193` | `xtp_part_get_word_values` | code-header |
   695: | `evidence:itp-external:libxtp:api:libxtplib-c-xtp-h:func-xtp-part-get-words` | `libxtplib_c/XTP.h:202` | `xtp_part_get_words` | code-header |
   696: | `evidence:itp-external:libxtp:api:libxtplib-c-xtp-h:func-xtp-part-has-word` | `libxtplib_c/XTP.h:210` | `xtp_part_has_word` | code-header |
   697: | `evidence:itp-external:libxtp:api:libxtplib-c-xtp-h:func-xtp-part-open` | `libxtplib_c/XTP.h:161` | `xtp_part_open` | code-header |
   698: | `evidence:itp-external:libxtp:api:libxtplib-c-xtp-h:func-xtp-part-set-index` | `libxtplib_c/XTP.h:252` | `xtp_part_set_index` | code-header |
   699: | `evidence:itp-external:libxtp:api:libxtplib-c-xtp-h:func-xtp-part-set-index-single` | `libxtplib_c/XTP.h:281` | `xtp_part_set_index_single` | code-header |
   700: | `evidence:itp-external:libxtp:api:libxtplib-c-xtp-h:func-xtp-part-set-min-max` | `libxtplib_c/XTP.h:239` | `xtp_part_set_min_max` | code-header |
   701: | `evidence:itp-external:libxtp:api:libxtplib-c-xtp-h:func-xtp-part-set-path` | `libxtplib_c/XTP.h:260` | `xtp_part_set_path` | code-header |
   702: | `evidence:itp-external:libxtp:api:libxtplib-c-xtp-h:func-xtp-part-write` | `libxtplib_c/XTP.h:270` | `xtp_part_write` | code-header |
   703: | `evidence:itp-external:libxtp:api:libxtplib-c-xtp-h:func-xtp-partition-offset` | `libxtplib_c/XTP.h:125` | `xtp_partition_offset` | code-header |
   704: | `evidence:itp-external:libxtp:api:libxtplib-c-xtp-h:func-xtp-traces-len` | `libxtplib_c/XTP.h:133` | `xtp_traces_len` | code-header |
   705: | `evidence:itp-external:libxtp:api:libxtplib-c-xtp-h:func-xtp-traces-len-part` | `libxtplib_c/XTP.h:142` | `xtp_traces_len_part` | code-header |
   706: | `evidence:itp-external:libxtp:api:libxtplib-c-xtp-h:type-xtp-data` | `libxtplib_c/XTP.h:40` | `XTP_Data` | code-header |
   707: | `evidence:itp-external:libxtp:api:libxtplib-c-xtp-h:type-xtp-index` | `libxtplib_c/XTP.h:45` | `XTP_Index` | code-header |
   708: | `evidence:itp-external:libxtp:api:libxtplib-c-xtp-h:type-xtp-part` | `libxtplib_c/XTP.h:30` | `XTP_Part` | code-header |
   709: | `evidence:itp-external:libxtp:api:libxtplib-c-xtp-h:type-xtp-word` | `libxtplib_c/XTP.h:13` | `XTP_Word` | code-header |
   710: | `evidence:itp-external:libxtp:api:libxtplib-c-xtp-h:type-xtp-word-list` | `libxtplib_c/XTP.h:20` | `XTP_Word_List` | code-header |
   711: | `evidence:itp-external:libxtp:api:libxtplib-c-xtp-ret-codes-h:const-xtp-err-cannot-create-dir` | `libxtplib_c/xtp_ret_codes.h:15` | `XTP_ERR_CANNOT_CREATE_DIR` | code-header |
   712: | `evidence:itp-external:libxtp:api:libxtplib-c-xtp-ret-codes-h:const-xtp-err-invalid-descriptor` | `libxtplib_c/xtp_ret_codes.h:19` | `XTP_ERR_INVALID_DESCRIPTOR` | code-header |
   713: | `evidence:itp-external:libxtp:api:libxtplib-c-xtp-ret-codes-h:const-xtp-err-io` | `libxtplib_c/xtp_ret_codes.h:14` | `XTP_ERR_IO` | code-header |
   714: | `evidence:itp-external:libxtp:api:libxtplib-c-xtp-ret-codes-h:const-xtp-err-malloc` | `libxtplib_c/xtp_ret_codes.h:11` | `XTP_ERR_MALLOC` | code-header |
   715: | `evidence:itp-external:libxtp:api:libxtplib-c-xtp-ret-codes-h:const-xtp-err-trace-count` | `libxtplib_c/xtp_ret_codes.h:17` | `XTP_ERR_TRACE_COUNT` | code-header |
   716: | `evidence:itp-external:libxtp:api:libxtplib-c-xtp-ret-codes-h:const-xtp-err-unsup-version` | `libxtplib_c/xtp_ret_codes.h:18` | `XTP_ERR_UNSUP_VERSION` | code-header |
   717: | `evidence:itp-external:libxtp:api:libxtplib-c-xtp-ret-codes-h:const-xtp-err-value-not-found` | `libxtplib_c/xtp_ret_codes.h:12` | `XTP_ERR_VALUE_NOT_FOUND` | code-header |
   718: | `evidence:itp-external:libxtp:api:libxtplib-c-xtp-ret-codes-h:const-xtp-err-word-count` | `libxtplib_c/xtp_ret_codes.h:16` | `XTP_ERR_WORD_COUNT` | code-header |
   719: | `evidence:itp-external:libxtp:api:libxtplib-c-xtp-ret-codes-h:const-xtp-err-word-not-found` | `libxtplib_c/xtp_ret_codes.h:13` | `XTP_ERR_WORD_NOT_FOUND` | code-header |
   720: | `evidence:itp-external:libxtp:api:libxtplib-c-xtp-ret-codes-h:const-xtp-success` | `libxtplib_c/xtp_ret_codes.h:10` | `XTP_SUCCESS` | code-header |
   721: | `evidence:itp-external:libxtp:api:libxtplib-c-xtp-ret-codes-h:type-xtp-ret-code` | `libxtplib_c/xtp_ret_codes.h:21` | `XTP_RET_CODE` | code-header |
   722: | `evidence:itp-external:libxtp:api:libxtplib-c-xtp-types-h:const-xtp-max-word-desc-size` | `libxtplib_c/xtp_types.h:10` | `XTP_MAX_WORD_DESC_SIZE` | code-header |
   723: | `evidence:itp-external:libxtp:api:libxtplib-c-xtp-types-h:type-bucket-node` | `libxtplib_c/xtp_types.h:31` | `Bucket_Node` | code-header |
   724: | `evidence:itp-external:libxtp:api:libxtplib-c-xtp-types-h:type-xtp-bucket` | `libxtplib_c/xtp_types.h:19` | `XTP_Bucket` | code-header |
   725: | `evidence:itp-external:libxtp:api:libxtplib-c-xtp-types-h:type-xtp-raw-data` | `libxtplib_c/xtp_types.h:38` | `XTP_Raw_Data` | code-header |
   726: | `evidence:itp-external:libxtp:api:libxtplib-c-xtp-types-h:type-xtp-word` | `libxtplib_c/xtp_types.h:40` | `XTP_Word` | code-header |
   727: | `evidence:itp-external:libxtp:api:libxtplib-c-xtp-word-h:func-xtp-bucket-new` | `libxtplib_c/xtp_word.h:15` | `xtp_bucket_new` | code-header |
   728: | `evidence:itp-external:libxtp:api:libxtplib-c-xtp-word-h:func-xtp-find-or-add-word-value` | `libxtplib_c/xtp_word.h:16` | `xtp_find_or_add_word_value` | code-header |
   729: | `evidence:itp-external:libxtp:api:libxtplib-c-xtp-word-h:func-xtp-word-get-num-values` | `libxtplib_c/xtp_word.h:18` | `xtp_word_get_num_values` | code-header |
   730: | `evidence:itp-external:libxtp:api:libxtplib-c-xtp-word-h:func-xtp-word-get-trace-indexes` | `libxtplib_c/xtp_word.h:20` | `xtp_word_get_trace_indexes` | code-header |
   731: | `evidence:itp-external:libxtp:api:libxtplib-c-xtp-word-h:func-xtp-word-get-values` | `libxtplib_c/xtp_word.h:19` | `xtp_word_get_values` | code-header |
   732: | `evidence:itp-external:libxtp:api:libxtplib-c-xtp-word-h:func-xtp-word-get-words` | `libxtplib_c/xtp_word.h:17` | `xtp_word_get_words` | code-header |
   733: | `evidence:itp-external:libxtp:api:libxtplib-c-xtp-word-h:func-xtp-word-has-word` | `libxtplib_c/xtp_word.h:21` | `xtp_word_has_word` | code-header |
   734: | `evidence:itp-external:libxtp:api:libxtplib-c-xtp-word-h:func-xtp-word-list-destroy` | `libxtplib_c/xtp_word.h:22` | `xtp_word_list_destroy` | code-header |
   735: | `evidence:itp-external:libxtp:api:libxtplib-c-xtp-word-h:func-xtp-word-new` | `libxtplib_c/xtp_word.h:14` | `xtp_word_new` | code-header |
   736: | `evidence:itp-external:libxtp:build:flags` | `libxtplib_c/Makefile:9` | `null` | build |
   737: | `evidence:itp-external:libxtp:build:target` | `libxtplib_c/Makefile:8` | `libxtplib_c.a` | build |
   738: | `evidence:itp-external:libxtp:data:destroy` | `libxtplib_c/xtp_reader.c:66` | `xtp_destroy` | code-source |
   739: | `evidence:itp-external:libxtp:data:fields` | `libxtplib_c/XTP.h:32` | `XTP_Data` | code-header |
   740: | `evidence:itp-external:libxtp:data:open` | `libxtplib_c/xtp_reader.c:31` | `xtp_open` | code-source |
   741: | `evidence:itp-external:libxtp:dependency:math-symbol` | `libxtplib_c/xtp_find.c:14` | `fabs` | code-source |
   742: | `evidence:itp-external:libxtp:format:version` | `libxtplib_c/xtp_const.h:4` | `XTP_VERSION` | code-header |
   743: | `evidence:itp-external:libxtp:part:create` | `libxtplib_c/xtp_writer.c:37` | `xtp_part_create` | code-source |
   744: | `evidence:itp-external:libxtp:part:destroy` | `libxtplib_c/xtp_part_reader.c:302` | `xtp_part_destroy` | code-source |
   745: | `evidence:itp-external:libxtp:part:fields` | `libxtplib_c/XTP.h:22` | `XTP_Part` | code-header |
   746: | `evidence:itp-external:libxtp:part:open` | `libxtplib_c/xtp_part_reader.c:262` | `xtp_part_open` | code-source |
   747: | `evidence:itp-external:libxtp:part:write` | `libxtplib_c/xtp_writer.c:49` | `xtp_part_write` | code-source |
   748: | `evidence:itp-external:libxtp:third-party:sglib-include` | `libxtplib_c/xtp_reader.c:10` | `null` | code-source |
   749: | `evidence:itp-external:libxtp:third-party:sglib-license` | `libxtplib_c/sglib.h:3` | `null` | code-header |
   750: | `evidence:itp-external:libxtp:word:fields` | `libxtplib_c/xtp_types.h:40` | `XTP_Word` | code-header |
   751: | `evidence:itp-external:libxtp:word:list-destroy` | `libxtplib_c/xtp_word.c:163` | `xtp_word_list_destroy` | code-source |
   752: | `evidence:itp-external:libxtp:word:new` | `libxtplib_c/xtp_word.c:24` | `xtp_word_new` | code-source |
   753: | `evidence:itp-external:libxtp:word:outputs` | `libxtplib_c/XTP.h:76` | `xtp_get_trace_indexes` | code-header |
   754: | `evidence:itp-external:samples:basic:includes` | `code-samples/sample/sample.c:9` | `null` | code-source |
   755: | `evidence:itp-external:samples:basic:link` | `code-samples/sample/Makefile:10` | `LIBS` | build |
   756: | `evidence:itp-external:samples:index:includes` | `code-samples/sample_index/sample_index.c:7` | `null` | code-source |
   757: | `evidence:itp-external:samples:index:link` | `code-samples/sample_index/Makefile:10` | `LIBS` | build |
   758: 
````

## Guia completo — itp

**FONTE INTEGRAL:** `/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/baseline-v1/map/bibliotecas/itp.md`  
**SHA-256:** `aecffa9c75a2cfcd29b07e5f09225ec52a3d63f9849ebe11b99a91a08ec2b1c7`  
Prefixos `linha:` acrescentados; nenhuma linha da fonte foi omitida.

````markdown
     1: # Mapa arquitetural: itp
     2: 
     3: Canon: [02-canon.json](../../../production-cell-mapeamento/02-canon.json)
     4: 
     5: Mapa JSON correspondente: [itp.map.json](itp.map.json).
     6: 
     7: ## Identity and coverage
     8: 
     9: - [fato observado] Projeto `itp`, checkout selecionado `itp`, branch `feat/leitura-posicional` e HEAD `595fc12e0fc5e74ff54b46c66f99906e0be857d4`. O root commit contratado é `2823a4759a1c3893adab361cddce7b6213d3019e`.
    10: - [fato observado] `git diff` e `git diff --cached` ficaram vazios. O dirty status contém somente untracked de compilação/teste, inclusive `build-tupi-deps/` e um objeto de teste; nenhum deles foi usado como fonte primária.
    11: - [fato observado] O build produz `libitp.a`, exporta 13 headers C por FILE_SET e pode gerar/instalar sete módulos Fortran (`evidence:itp:build:target`, `evidence:itp:build:headers`, `evidence:itp:build:fortran-install`).
    12: - Cobertura: 20 fontes C de produção, 13 headers C instalados, sete interfaces SWIG mais um helper de typemaps, 19 módulos arquiteturais e quatro camadas. Testes, worktrees e código gerado em árvores untracked não ampliam a superfície.
    13: 
    14: ## Layers and responsibilities
    15: 
    16: - [fato observado] `public-contract` reúne value types, diagnóstico, descriptor e os objetos data/partition/segment; a fronteira pública segue a lista FILE_SET, não a existência de headers privados (`evidence:itp:build:headers`).
    17: - [fato observado] `public-traversal` compõe iterators por partition, segment e trace. A camada data cria partitions e segments sob demanda e fecha o último como DATA (`evidence:itp:data-trace-iterator:new`, `evidence:itp:data-trace-iterator:writer-free`).
    18: - [fato observado] `physical-io` trata Descritor, preambles, records e CRC sem elevar detalhes internos à API. O segment conhece a semântica min/max; o segment file declara não entender records (`evidence:itp:segment-file:fields`, `evidence:itp:segment:close-write`).
    19: - [fato observado] `language-binding` é seletivo: os arquivos `.i` definem inclusões, exclusões, renames e accessors tipados. Sete módulos aparecem no build condicionado a `LibItp_BuildItpFortran` (`evidence:itp:build:fortran`).
    20: 
    21: ## Public API
    22: 
    23: - Contagem mecânica do mapa: **419 entradas** — 179 functions C, 25 types C, 179 constants C e 36 extensões/módulos binding. Por linguagem: 383 entradas C e 36 Fortran.
    24: - As 383 entradas C cobrem toda function/prototype, type de domínio, enumerator, macro de domínio e extern const dos 13 headers instalados. As 36 entradas Fortran cobrem sete módulos, 16 accessors tipados, quatro interfaces genéricas, cinco constantes legadas e quatro renames públicos adicionais. Declarações C repetidas no binding não foram duplicadas.
    25: - Include guards e `restrict` não contam como API de domínio. Funções globais sem header exportado, como helpers de `word.c`, `segment_file.h` e `tolerant_io.h`, ficam internas apesar de poderem ter linkage externo (`evidence:itp:build:headers`).
    26: - O binding ignora `itp_log_result` e `ITP_RESULT_MSG`, os tipos `itp_value_t` e os acessos C genéricos por valor; substitui partes por accessors tipados e interfaces genéricas Fortran (`evidence:itp:api:binding-module-itp-word`, `evidence:itp:api:binding-module-itp-descriptor`).
    27: - [fato observado] As saídas `Includes/itp/*.f90` são ignoradas por build, não fontes versionadas do HEAD. Por isso, as 36 extensões binding são `generated-binding`: seus sete módulos citam os `%module` e as demais entradas citam `%insert(fdecl)`, `%inline` ou `%rename` nos `.i` geradores; não se presume .f90 no HEAD (`evidence:itp:build:generated-f90-ignore`).
    28: - [fato observado] `swig_add_library(LANGUAGE Fortran)` e o diretório de módulos no build tree explicam a geração reproduzível; a instalação publica somente os `.mod` gerados, sem instalar ou versionar os `.f90` (`evidence:itp:build:fortran`, `evidence:itp:build:fortran-install`).
    29: - Leitura: `itp_segment_get_record` aceita posição 1..N; `itp_segment_pread_record` exige ACCESS_RANDOM. Batch lê até N inclusive, devolve zero registros em N+1 para segment não vazio e nunca expõe min/max (`evidence:itp:segment:read`, `evidence:itp:segment:pread`, `evidence:itp:segment:bulk-read`).
    30: - Escrita: `itp_segment_write_trace` grava samples, header e sort derivado; `write_traces` usa slabs e aceita count zero como no-op após validar posição. close_write acrescenta dois trailers por record kind (`evidence:itp:segment:write-trace`, `evidence:itp:segment:bulk-write`, `evidence:itp:segment:close-write`).
    31: - Batch físico usa até `ITP_BULK_CHUNK_RECORDS` records por chunk, dois iovecs por record e CRC por posição. pwritev é precedido por flush e reposicionamento do stream; NREG só aumenta no sucesso (`evidence:itp:segment-file:bulk-read`, `evidence:itp:segment-file:bulk-write`).
    32: 
    33: ## Internal modules
    34: 
    35: - `descriptor-file` faz parse/format com CRC e escreve por arquivo temporário + rename (`evidence:itp:descriptor:file-read`, `evidence:itp:descriptor:file-write`).
    36: - `tolerant-io` possui stream/fd/buffer e fixa BUFFERED ou POSITIONAL na abertura; fallback bufferizado reabre em retentativas, enquanto o posicional usa offsets e não reabre (`evidence:itp:tolerant-io:open`, `evidence:itp:tolerant-io:read-crc`, `evidence:itp:tolerant-io:preadv`).
    37: - `filesystem` abstrai acesso a diretórios, NFS e rename; `checksum` faz CRC de linha/record. OpenMP é restrito a SIMD no checksum e não estabelece execução por threads (`evidence:itp:filesystem:items`, `evidence:itp:build:openmp`, `evidence:itp:checksum:record`).
    38: 
    39: ## Dependencies
    40: 
    41: - Direção interna: data consulta descriptor/filesystem; partition consulta segment/filesystem; segment consulta descriptor e segment-file; segment-file consulta tolerant-io/checksum; todos usam result/config (`evidence:itp:data:open`, `evidence:itp:partition:open`, `evidence:itp:segment:open`, `evidence:itp:segment-file:open`).
    42: - Composição de iterators: data-trace → partition-trace → segment-trace; em paralelo, partition/segment possuem iterators próprios para lifecycle e detach (`evidence:itp:data-trace-iterator:new`, `evidence:itp:partition-trace-iterator:new`).
    43: - Build/binding: itp declara link PUBLIC para itp_fortran; sete `.i` formam o grafo result → word → configuration/descriptor → data → partition → segment. Isso não cria aresta para outra biblioteca externa (`evidence:itp:build:fortran`).
    44: - Externo comprovado: interfaces POSIX/Linux usadas por filesystem/tolerant-io/segment-file, runtime C e suporte de compilação SWIG/Fortran. `-fopenmp-simd` não implica runtime OpenMP (`evidence:itp:tolerant-io:open`, `evidence:itp:segment-file:bulk-write`, `evidence:itp:build:openmp`).
    45: - [questão aberta] `README.md` menciona `-lBaseGeof`, mas essa prosa não sustenta aresta atual. Não foram encontrados include/link correspondentes nos arquivos de produção/CMake medidos; o dependency-analyst deve decidir apenas com evidência de include, link ou símbolo.
    46: 
    47: ## Ownership and lifetime
    48: 
    49: - `itp_descriptor_new/load/copy` retorna objeto ao caller, liberado por `itp_descriptor_free`. Seus arrays são inline, portanto a cópia rasa cria instância independente. `itp_data_open` copia descriptor/config por valor (`evidence:itp:descriptor:fields`, `evidence:itp:descriptor:new`, `evidence:itp:descriptor:load`, `evidence:itp:descriptor:copy`, `evidence:itp:data:config-copy`).
    50: - `itp_data_open/close`, `itp_partition_open/close` e `itp_segment_open/close_*` estabelecem os pares de alta camada. Partition retém data emprestado; segment retém part/desc/config e possui buffers e arquivos (`evidence:itp:data:fields`, `evidence:itp:partition:fields`, `evidence:itp:segment:fields`).
    51: - `itp_data_get_descriptor` devolve ponteiro const emprestado pela estrutura do dado (`evidence:itp:data:get-descriptor`). Records devolvidos por `*_record_new` são malloc e pertencem ao caller, conforme os próprios contratos C extraídos no mapa.
    52: - Iterators fecham objetos anexados ao avançar/resetar/liberar; `detach` transfere a partition/segment ao caller (`evidence:itp:partition-iterator:detach`, `evidence:itp:segment-iterator:detach`).
    53: - `itp_seg_trace_*_free` libera apenas o cursor. Iterators de partition/data são donos dos iterators internos e propagam o fechamento; writer de data marca o último segment DATA (`evidence:itp:segment-trace-iterator:reader-free`, `evidence:itp:data-trace-iterator:writer-free`).
    54: - `tolerant_close` libera path, fecha stream/fd e só depois libera o buffer fornecido a setvbuf (`evidence:itp:tolerant-io:close`).
    55: 
    56: ## State and concurrency
    57: 
    58: - State principal: config/desc no dado; contagens snapshot offline; cursor totals/current_index; ponteiros current_* mais detached; posição global e limites de rotação; preamble/NREG; buffers min/max/sort; stream/fd/buffer/access/error_count em tolerant_file (`evidence:itp:data:fields`, `evidence:itp:partition-iterator:fields`, `evidence:itp:tolerant-io:fields`).
    59: - Em leitura online as contagens são reavaliadas; em offline são capturadas na abertura. Em escrita, listagem vazia evita espera para permitir o estado inicial de iterators (`evidence:itp:data:counts`, `evidence:itp:partition:open`).
    60: - Todos os iterators estão documentados como not thread-safe. O build ativa somente OpenMP SIMD, sem criar threads (`evidence:itp:partition-iterator:thread`, `evidence:itp:segment-iterator:thread`, `evidence:itp:segment-trace-iterator:thread`, `evidence:itp:partition-trace-iterator:thread`, `evidence:itp:data-trace-iterator:thread`, `evidence:itp:build:openmp`).
    61: - Existem duas globais CRC mais uma de espera do descriptor, deliberadamente fora dos headers, para teste/diagnóstico. Não há premissas de thread safety para mutá-las (`evidence:itp:tolerant-io:globals`, `evidence:itp:descriptor:wait-global`).
    62: - [questão aberta] Segurança de preadv em objetos distintos e de uso concorrente do mesmo objeto não foi provada; não usar este mapa como declaração documented-safe. Esse aspecto permanece not established no código lido.
    63: 
    64: ## Coupling and invariants
    65: 
    66: - Records, partitions, segments, traces e word ids são 1-based; zero é antes-do-primeiro nos iterators. Os três accessors de word lists usam iter 0-based, exceção explícita (`evidence:itp:segment:read`, `evidence:itp:descriptor:word-iter-index`).
    67: - O offset físico usa `SEGMENT_HEADER_SIZE + index_zero_based*(TAMREG+CRC)`. A segment layer diminui dois trailers em leitura; close_write os grava antes do preamble final (`evidence:itp:segment-file:offset`, `evidence:itp:segment:read`, `evidence:itp:segment:close-write`).
    68: - ACCESS_RANDOM exige disciplina posicional e recusa caminhos incompatíveis; batch preadv também funciona com o fd de streams bufferizados. Escrita posicional pwrite unitária não existe na superfície lida (`evidence:itp:segment:pread`, `evidence:itp:segment-file:read`, `evidence:itp:tolerant-io:read-crc`).
    69: - `NULL`/0 nos iterators pode significar fim ou erro; data writer documenta essa ambiguidade. Erros operacionais retornam `itp_result_t`; várias pré-condições são asserts e não garantem falha sob NDEBUG (`evidence:itp:data-trace-iterator:null-error`, `evidence:itp:result:type`, `evidence:itp:segment:read`).
    70: - O estado compartilhado de retry e o formato introduzem acoplamentos de processo e de layout. O público também se acopla ao ABI dos tipos concretos `itp_configuration_t`, `itp_word_t` e `itp_value_t`; data/partition/segment e iterators são opacos (`evidence:itp:configuration:types`, `evidence:itp:word:type`, `evidence:itp:word:value-type`).
    71: 
    72: ## Evidence and limitations
    73: 
    74: ### Classificação
    75: 
    76: - **Fato observado**: alegações acompanhadas dos IDs de evidência catalogados abaixo e resolvíveis neste checkout.
    77: - **Inferência**: a exigência de manter os objetos-pai vivos deriva dos ponteiros emprestados; não há contador de referências ou operação de retain.
    78: - **Questões abertas**: segurança concorrente além dos iterators, segurança de objetos posicionais independentes e eventual vínculo atual com BaseGeof.
    79: - Não houve build/testes novos nem execução de dados. O arquivo estático untracked foi consultado apenas para separar linkage de exportação; toda evidência durável usa fonte/build/binding rastreado.
    80: 
    81: ### Catálogo de evidências deste mapa
    82: 
    83: Root commit comum: `2823a4759a1c3893adab361cddce7b6213d3019e`; checkout: `itp`. Linhas e símbolos conforme o contrato `evidence.schema.json`.
    84: 
    85: | Evidence ID | Citation | Symbol | Source kind |
    86: | --- | --- | --- | --- |
    87: | `evidence:itp:build:target` | `Fontes/CMakeLists.txt:36` | `add_library` | build |
    88: | `evidence:itp:build:headers` | `Fontes/CMakeLists.txt:61` | `HEADERS` | build |
    89: | `evidence:itp:build:openmp` | `Fontes/CMakeLists.txt:49` | `null` | build |
    90: | `evidence:itp:build:fortran` | `Fontes/CMakeLists.txt:102` | `swig_add_library` | build |
    91: | `evidence:itp:build:generated-f90-ignore` | `.gitignore:15` | `null` | build |
    92: | `evidence:itp:build:fortran-install` | `cmake/package-helpers.cmake:112` | `null` | build |
    93: | `evidence:itp:result:type` | `Includes/itp/result.h:17` | `_itp_result_t` | code-header |
    94: | `evidence:itp:configuration:types` | `Includes/itp/configuration.h:39` | `_itp_configuration` | code-header |
    95: | `evidence:itp:configuration:build` | `Includes/itp/configuration.h:56` | `itp_config_build` | code-header |
    96: | `evidence:itp:word:type` | `Includes/itp/word.h:57` | `_itp_word_t` | code-header |
    97: | `evidence:itp:word:value-type` | `Includes/itp/word.h:47` | `itp_value_t` | code-header |
    98: | `evidence:itp:default:words` | `Includes/itp/default_words.h:125` | `DIM_WORD` | code-header |
    99: | `evidence:itp:descriptor:fields` | `Fontes/descriptor_priv.h:27` | `_itp_descriptor_t` | code-header |
   100: | `evidence:itp:descriptor:new` | `Fontes/descriptor.c:51` | `itp_descriptor_new` | code-source |
   101: | `evidence:itp:descriptor:load` | `Fontes/descriptor.c:68` | `itp_descriptor_load` | code-source |
   102: | `evidence:itp:descriptor:copy` | `Fontes/descriptor.c:84` | `itp_descriptor_copy` | code-source |
   103: | `evidence:itp:descriptor:file-write` | `Fontes/descriptor_file.c:360` | `itp_descriptor_file_write` | code-source |
   104: | `evidence:itp:descriptor:file-read` | `Fontes/descriptor_file.c:252` | `itp_descriptor_file_read` | code-source |
   105: | `evidence:itp:descriptor:word-iter-index` | `Includes/itp/descriptor.h:491` | `null` | code-header |
   106: | `evidence:itp:data:open` | `Fontes/data.c:110` | `itp_data_open` | code-source |
   107: | `evidence:itp:data:config-copy` | `Fontes/data.c:118` | `itp_data_open` | code-source |
   108: | `evidence:itp:data:close` | `Fontes/data.c:212` | `itp_data_close` | code-source |
   109: | `evidence:itp:data:fields` | `Fontes/private_types.h:19` | `_itp_data_t` | code-header |
   110: | `evidence:itp:data:get-descriptor` | `Fontes/data.c:245` | `itp_data_get_descriptor` | code-source |
   111: | `evidence:itp:data:pipe-read` | `Fontes/data.c:276` | `itp_data_read_pipe` | code-source |
   112: | `evidence:itp:data:counts` | `Fontes/data.c:227` | `itp_data_get_partition_count` | code-source |
   113: | `evidence:itp:partition:fields` | `Fontes/private_types.h:28` | `_itp_partition_t` | code-header |
   114: | `evidence:itp:partition:open` | `Fontes/partition.c:40` | `itp_partition_open` | code-source |
   115: | `evidence:itp:partition:open-segment` | `Fontes/partition.c:213` | `itp_partition_get_min_max_record` | code-source |
   116: | `evidence:itp:segment:fields` | `Fontes/private_types.h:40` | `_itp_segment_t` | code-header |
   117: | `evidence:itp:segment:open` | `Fontes/segment.c:69` | `itp_segment_open` | code-source |
   118: | `evidence:itp:segment:close-write` | `Fontes/segment.c:110` | `itp_segment_close_write` | code-source |
   119: | `evidence:itp:segment:read` | `Fontes/segment.c:153` | `itp_segment_get_record` | code-source |
   120: | `evidence:itp:segment:pread` | `Fontes/segment.c:194` | `itp_segment_pread_record` | code-source |
   121: | `evidence:itp:segment:bulk-read` | `Fontes/segment.c:228` | `itp_segment_get_records` | code-source |
   122: | `evidence:itp:segment:write-trace` | `Fontes/segment.c:372` | `itp_segment_write_trace` | code-source |
   123: | `evidence:itp:segment:bulk-write` | `Fontes/segment.c:428` | `itp_segment_write_traces` | code-source |
   124: | `evidence:itp:segment-file:fields` | `Fontes/segment_file.h:91` | `itp_segment_file_t` | code-header |
   125: | `evidence:itp:segment-file:open` | `Fontes/segment_file.c:211` | `itp_segment_file_open` | code-source |
   126: | `evidence:itp:segment-file:format` | `Fontes/segment_file.c:55` | `SEGMENT_FILE_PATTERN` | code-source |
   127: | `evidence:itp:segment-file:offset` | `Fontes/segment_file.c:69` | `_get_bytes_offset` | code-source |
   128: | `evidence:itp:segment-file:read` | `Fontes/segment_file.c:391` | `itp_segment_file_read_record` | code-source |
   129: | `evidence:itp:segment-file:bulk-read` | `Fontes/segment_file.c:527` | `itp_segment_file_read_records` | code-source |
   130: | `evidence:itp:segment-file:bulk-write` | `Fontes/segment_file.c:621` | `_write_chunk` | code-source |
   131: | `evidence:itp:tolerant-io:fields` | `Fontes/tolerant_io.c:21` | `_tolerant_file` | code-source |
   132: | `evidence:itp:tolerant-io:open` | `Fontes/tolerant_io.c:189` | `tolerant_open_access` | code-source |
   133: | `evidence:itp:tolerant-io:close` | `Fontes/tolerant_io.c:230` | `tolerant_close` | code-source |
   134: | `evidence:itp:tolerant-io:read-crc` | `Fontes/tolerant_io.c:248` | `tolerant_read_crc` | code-source |
   135: | `evidence:itp:tolerant-io:preadv` | `Fontes/tolerant_io.c:408` | `tolerant_preadv_crc` | code-source |
   136: | `evidence:itp:tolerant-io:globals` | `Fontes/tolerant_io.c:122` | `itp_crc_default_tries` | code-source |
   137: | `evidence:itp:descriptor:wait-global` | `Fontes/descriptor_file.c:43` | `itp_descriptor_tolerant_wait_seconds` | code-source |
   138: | `evidence:itp:filesystem:items` | `Fontes/filesystem.c:108` | `itp_get_num_items` | code-source |
   139: | `evidence:itp:checksum:record` | `Fontes/checksum.c:67` | `get_record_checksum` | code-source |
   140: | `evidence:itp:partition-iterator:new` | `Fontes/partition_iterator.c:41` | `itp_part_reader_iter_new` | code-source |
   141: | `evidence:itp:partition-iterator:fields` | `Fontes/partition_iterator.c:10` | `_itp_part_iter` | code-source |
   142: | `evidence:itp:partition-iterator:detach` | `Fontes/partition_iterator.c:103` | `itp_part_reader_iter_detach` | code-source |
   143: | `evidence:itp:partition-iterator:thread` | `Includes/itp/partition_iterator.h:37` | `null` | code-header |
   144: | `evidence:itp:segment-iterator:new` | `Fontes/segment_iterator.c:40` | `itp_seg_reader_iter_new` | code-source |
   145: | `evidence:itp:segment-iterator:fields` | `Fontes/segment_iterator.c:9` | `_itp_seg_iter` | code-source |
   146: | `evidence:itp:segment-iterator:detach` | `Fontes/segment_iterator.c:103` | `itp_seg_reader_iter_detach` | code-source |
   147: | `evidence:itp:segment-iterator:thread` | `Includes/itp/segment_iterator.h:42` | `null` | code-header |
   148: | `evidence:itp:segment-trace-iterator:new` | `Fontes/segment_trace_iterator.c:29` | `itp_seg_trace_reader_iter_new` | code-source |
   149: | `evidence:itp:segment-trace-iterator:fields` | `Fontes/segment_trace_iterator.c:11` | `_itp_seg_trace_reader_iter` | code-source |
   150: | `evidence:itp:segment-trace-iterator:writer-fields` | `Fontes/segment_trace_iterator.c:16` | `_itp_seg_trace_writer_iter` | code-source |
   151: | `evidence:itp:segment-trace-iterator:reader-free` | `Fontes/segment_trace_iterator.c:41` | `itp_seg_trace_reader_iter_free` | code-source |
   152: | `evidence:itp:segment-trace-iterator:set-trace` | `Fontes/segment_trace_iterator.c:132` | `itp_seg_trace_writer_iter_set_trace` | code-source |
   153: | `evidence:itp:segment-trace-iterator:thread` | `Includes/itp/segment_trace_iterator.h:41` | `null` | code-header |
   154: | `evidence:itp:partition-trace-iterator:new` | `Fontes/partition_trace_iterator.c:44` | `itp_part_trace_reader_iter_new` | code-source |
   155: | `evidence:itp:partition-trace-iterator:reader-fields` | `Fontes/partition_trace_iterator.c:9` | `_itp_part_trace_reader_iter_t` | code-source |
   156: | `evidence:itp:partition-trace-iterator:writer-fields` | `Fontes/partition_trace_iterator.c:16` | `_itp_part_trace_writer_iter_t` | code-source |
   157: | `evidence:itp:partition-trace-iterator:reader-free` | `Fontes/partition_trace_iterator.c:58` | `itp_part_trace_reader_iter_free` | code-source |
   158: | `evidence:itp:partition-trace-iterator:writer-free` | `Fontes/partition_trace_iterator.c:142` | `itp_part_trace_writer_iter_free` | code-source |
   159: | `evidence:itp:partition-trace-iterator:thread` | `Includes/itp/partition_trace_iterator.h:63` | `null` | code-header |
   160: | `evidence:itp:data-trace-iterator:new` | `Fontes/data_trace_iterator.c:55` | `itp_data_trace_reader_iter_new` | code-source |
   161: | `evidence:itp:data-trace-iterator:reader-fields` | `Fontes/data_trace_iterator.c:9` | `_itp_data_trace_reader_iter` | code-source |
   162: | `evidence:itp:data-trace-iterator:writer-fields` | `Fontes/data_trace_iterator.c:16` | `_itp_data_trace_writer_iter` | code-source |
   163: | `evidence:itp:data-trace-iterator:reader-free` | `Fontes/data_trace_iterator.c:73` | `itp_data_trace_reader_iter_free` | code-source |
   164: | `evidence:itp:data-trace-iterator:writer-free` | `Fontes/data_trace_iterator.c:170` | `itp_data_trace_writer_iter_free` | code-source |
   165: | `evidence:itp:data-trace-iterator:next` | `Fontes/data_trace_iterator.c:177` | `itp_data_trace_writer_iter_next` | code-source |
   166: | `evidence:itp:data-trace-iterator:null-error` | `Includes/itp/data_trace_iterator.h:144` | `null` | code-header |
   167: | `evidence:itp:data-trace-iterator:thread` | `Includes/itp/data_trace_iterator.h:14` | `null` | code-header |
   168: | `evidence:itp:errors:macros` | `Fontes/config.h:56` | `ITP_LOG_RESULT` | code-header |
   169: | `evidence:itp:api:constant-aaxfilt-word` | `Includes/itp/default_words.h:143` | `AAXFILT_WORD` | code-header |
   170: | `evidence:itp:api:constant-aaxslop-word` | `Includes/itp/default_words.h:144` | `AAXSLOP_WORD` | code-header |
   171: | `evidence:itp:api:constant-access-random` | `Includes/itp/configuration.h:29` | `ACCESS_RANDOM` | code-header |
   172: | `evidence:itp:api:constant-access-sequential` | `Includes/itp/configuration.h:28` | `ACCESS_SEQUENTIAL` | code-header |
   173: | `evidence:itp:api:constant-access-stream` | `Includes/itp/configuration.h:30` | `ACCESS_STREAM` | code-header |
   174: | `evidence:itp:api:constant-access-unknown` | `Includes/itp/configuration.h:27` | `ACCESS_UNKNOWN` | code-header |
   175: | `evidence:itp:api:constant-amp-norm-word` | `Includes/itp/default_words.h:192` | `AMP_NORM_WORD` | code-header |
   176: | `evidence:itp:api:constant-aoffset-word` | `Includes/itp/default_words.h:170` | `AOFFSET_WORD` | code-header |
   177: | `evidence:itp:api:constant-cdp-elev-word` | `Includes/itp/default_words.h:188` | `CDP_ELEV_WORD` | code-header |
   178: | `evidence:itp:api:constant-cdp-nfld-word` | `Includes/itp/default_words.h:169` | `CDP_NFLD_WORD` | code-header |
   179: | `evidence:itp:api:constant-cdp-sloc-word` | `Includes/itp/default_words.h:191` | `CDP_SLOC_WORD` | code-header |
   180: | `evidence:itp:api:constant-cdp-word` | `Includes/itp/default_words.h:156` | `CDP_WORD` | code-header |
   181: | `evidence:itp:api:constant-cdp-xd-word` | `Includes/itp/default_words.h:186` | `CDP_XD_WORD` | code-header |
   182: | `evidence:itp:api:constant-cdp-yd-word` | `Includes/itp/default_words.h:187` | `CDP_YD_WORD` | code-header |
   183: | `evidence:itp:api:constant-chan-word` | `Includes/itp/default_words.h:166` | `CHAN_WORD` | code-header |
   184: | `evidence:itp:api:constant-datrec-word` | `Includes/itp/default_words.h:139` | `DATREC_WORD` | code-header |
   185: | `evidence:itp:api:constant-depth-word` | `Includes/itp/default_words.h:174` | `DEPTH_WORD` | code-header |
   186: | `evidence:itp:api:constant-dim-word` | `Includes/itp/default_words.h:125` | `DIM_WORD` | code-header |
   187: | `evidence:itp:api:constant-domain-word` | `Includes/itp/default_words.h:133` | `DOMAIN_WORD` | code-header |
   188: | `evidence:itp:api:constant-double` | `Includes/itp/word.h:44` | `DOUBLE` | code-header |
   189: | `evidence:itp:api:constant-earlyg-word` | `Includes/itp/default_words.h:142` | `EARLYG_WORD` | code-header |
   190: | `evidence:itp:api:constant-end-ens-word` | `Includes/itp/default_words.h:193` | `END_ENS_WORD` | code-header |
   191: | `evidence:itp:api:constant-error-existing` | `Includes/itp/data.h:25` | `ERROR_EXISTING` | code-header |
   192: | `evidence:itp:api:constant-fb-pick-word` | `Includes/itp/default_words.h:215` | `FB_PICK_WORD` | code-header |
   193: | `evidence:itp:api:constant-ffid-word` | `Includes/itp/default_words.h:165` | `FFID_WORD` | code-header |
   194: | `evidence:itp:api:constant-float` | `Includes/itp/word.h:42` | `FLOAT` | code-header |
   195: | `evidence:itp:api:constant-fnl-stat-word` | `Includes/itp/default_words.h:199` | `FNL_STAT_WORD` | code-header |
   196: | `evidence:itp:api:constant-freqxh-word` | `Includes/itp/default_words.h:148` | `FREQXH_WORD` | code-header |
   197: | `evidence:itp:api:constant-freqxl-word` | `Includes/itp/default_words.h:147` | `FREQXL_WORD` | code-header |
   198: | `evidence:itp:api:constant-freqxn-word` | `Includes/itp/default_words.h:145` | `FREQXN_WORD` | code-header |
   199: | `evidence:itp:api:constant-fxhslop-word` | `Includes/itp/default_words.h:150` | `FXHSLOP_WORD` | code-header |
   200: | `evidence:itp:api:constant-fxlslop-word` | `Includes/itp/default_words.h:149` | `FXLSLOP_WORD` | code-header |
   201: | `evidence:itp:api:constant-fxnslop-word` | `Includes/itp/default_words.h:146` | `FXNSLOP_WORD` | code-header |
   202: | `evidence:itp:api:constant-gainx-word` | `Includes/itp/default_words.h:140` | `GAINX_WORD` | code-header |
   203: | `evidence:itp:api:constant-ignore-existing` | `Includes/itp/data.h:27` | `IGNORE_EXISTING` | code-header |
   204: | `evidence:itp:api:constant-iline-no-word` | `Includes/itp/default_words.h:189` | `ILINE_NO_WORD` | code-header |
   205: | `evidence:itp:api:constant-integer` | `Includes/itp/word.h:41` | `INTEGER` | code-header |
   206: | `evidence:itp:api:constant-itp-dim-2d` | `Includes/itp/default_words.h:24` | `ITP_DIM_2D` | code-header |
   207: | `evidence:itp:api:constant-itp-dim-3d` | `Includes/itp/default_words.h:27` | `ITP_DIM_3D` | code-header |
   208: | `evidence:itp:api:constant-itp-domain-depth` | `Includes/itp/default_words.h:83` | `ITP_DOMAIN_DEPTH` | code-header |
   209: | `evidence:itp:api:constant-itp-domain-fk` | `Includes/itp/default_words.h:71` | `ITP_DOMAIN_FK` | code-header |
   210: | `evidence:itp:api:constant-itp-domain-flexed` | `Includes/itp/default_words.h:89` | `ITP_DOMAIN_FLEXED` | code-header |
   211: | `evidence:itp:api:constant-itp-domain-ft` | `Includes/itp/default_words.h:68` | `ITP_DOMAIN_FT` | code-header |
   212: | `evidence:itp:api:constant-itp-domain-fx` | `Includes/itp/default_words.h:65` | `ITP_DOMAIN_FX` | code-header |
   213: | `evidence:itp:api:constant-itp-domain-mbt` | `Includes/itp/default_words.h:80` | `ITP_DOMAIN_MBT` | code-header |
   214: | `evidence:itp:api:constant-itp-domain-semb` | `Includes/itp/default_words.h:77` | `ITP_DOMAIN_SEMB` | code-header |
   215: | `evidence:itp:api:constant-itp-domain-taup` | `Includes/itp/default_words.h:74` | `ITP_DOMAIN_TAUP` | code-header |
   216: | `evidence:itp:api:constant-itp-domain-tslice` | `Includes/itp/default_words.h:86` | `ITP_DOMAIN_TSLICE` | code-header |
   217: | `evidence:itp:api:constant-itp-domain-tx` | `Includes/itp/default_words.h:62` | `ITP_DOMAIN_TX` | code-header |
   218: | `evidence:itp:api:constant-itp-domain-unknown` | `Includes/itp/default_words.h:59` | `ITP_DOMAIN_UNKNOWN` | code-header |
   219: | `evidence:itp:api:constant-itp-last-segment-marker-data` | `Includes/itp/configuration.h:53` | `ITP_LAST_SEGMENT_MARKER_DATA` | code-header |
   220: | `evidence:itp:api:constant-itp-last-segment-marker-none` | `Includes/itp/configuration.h:51` | `ITP_LAST_SEGMENT_MARKER_NONE` | code-header |
   221: | `evidence:itp:api:constant-itp-last-segment-marker-part` | `Includes/itp/configuration.h:52` | `ITP_LAST_SEGMENT_MARKER_PART` | code-header |
   222: | `evidence:itp:api:constant-itp-max-sort` | `Includes/itp/descriptor.h:29` | `ITP_MAX_SORT` | code-header |
   223: | `evidence:itp:api:constant-itp-max-word-desc-size` | `Includes/itp/word.h:36` | `ITP_MAX_WORD_DESC_SIZE` | code-header |
   224: | `evidence:itp:api:constant-itp-max-word-key-size` | `Includes/itp/word.h:30` | `ITP_MAX_WORD_KEY_SIZE` | code-header |
   225: | `evidence:itp:api:constant-itp-record-header` | `Includes/itp/descriptor.h:36` | `ITP_RECORD_HEADER` | code-header |
   226: | `evidence:itp:api:constant-itp-record-samples` | `Includes/itp/descriptor.h:35` | `ITP_RECORD_SAMPLES` | code-header |
   227: | `evidence:itp:api:constant-itp-record-sort` | `Includes/itp/descriptor.h:37` | `ITP_RECORD_SORT` | code-header |
   228: | `evidence:itp:api:constant-itp-result-data-mkdir-error` | `Includes/itp/result.h:59` | `ITP_RESULT_DATA_MKDIR_ERROR` | code-header |
   229: | `evidence:itp:api:constant-itp-result-data-rmdir-error` | `Includes/itp/result.h:60` | `ITP_RESULT_DATA_RMDIR_ERROR` | code-header |
   230: | `evidence:itp:api:constant-itp-result-dir-error` | `Includes/itp/result.h:58` | `ITP_RESULT_DIR_ERROR` | code-header |
   231: | `evidence:itp:api:constant-itp-result-empty-data` | `Includes/itp/result.h:41` | `ITP_RESULT_EMPTY_DATA` | code-header |
   232: | `evidence:itp:api:constant-itp-result-empty-partition` | `Includes/itp/result.h:40` | `ITP_RESULT_EMPTY_PARTITION` | code-header |
   233: | `evidence:itp:api:constant-itp-result-empty-segment` | `Includes/itp/result.h:64` | `ITP_RESULT_EMPTY_SEGMENT` | code-header |
   234: | `evidence:itp:api:constant-itp-result-error` | `Includes/itp/result.h:19` | `ITP_RESULT_ERROR` | code-header |
   235: | `evidence:itp:api:constant-itp-result-error-crc` | `Includes/itp/result.h:20` | `ITP_RESULT_ERROR_CRC` | code-header |
   236: | `evidence:itp:api:constant-itp-result-file-open-error` | `Includes/itp/result.h:24` | `ITP_RESULT_FILE_OPEN_ERROR` | code-header |
   237: | `evidence:itp:api:constant-itp-result-file-read-error` | `Includes/itp/result.h:26` | `ITP_RESULT_FILE_READ_ERROR` | code-header |
   238: | `evidence:itp:api:constant-itp-result-file-write-error` | `Includes/itp/result.h:25` | `ITP_RESULT_FILE_WRITE_ERROR` | code-header |
   239: | `evidence:itp:api:constant-itp-result-invalid-operation` | `Includes/itp/result.h:42` | `ITP_RESULT_INVALID_OPERATION` | code-header |
   240: | `evidence:itp:api:constant-itp-result-invalid-pos` | `Includes/itp/result.h:33` | `ITP_RESULT_INVALID_POS` | code-header |
   241: | `evidence:itp:api:constant-itp-result-last-value` | `Includes/itp/result.h:67` | `ITP_RESULT_LAST_VALUE` | code-header |
   242: | `evidence:itp:api:constant-itp-result-missing-segment-file` | `Includes/itp/result.h:36` | `ITP_RESULT_MISSING_SEGMENT_FILE` | code-header |
   243: | `evidence:itp:api:constant-itp-result-msg` | `Includes/itp/result.h:70` | `ITP_RESULT_MSG` | code-header |
   244: | `evidence:itp:api:constant-itp-result-no-header` | `Includes/itp/result.h:34` | `ITP_RESULT_NO_HEADER` | code-header |
   245: | `evidence:itp:api:constant-itp-result-no-memory` | `Includes/itp/result.h:23` | `ITP_RESULT_NO_MEMORY` | code-header |
   246: | `evidence:itp:api:constant-itp-result-no-sort` | `Includes/itp/result.h:35` | `ITP_RESULT_NO_SORT` | code-header |
   247: | `evidence:itp:api:constant-itp-result-ok` | `Includes/itp/result.h:18` | `ITP_RESULT_OK` | code-header |
   248: | `evidence:itp:api:constant-itp-result-partition-mkdir-error` | `Includes/itp/result.h:57` | `ITP_RESULT_PARTITION_MKDIR_ERROR` | code-header |
   249: | `evidence:itp:api:constant-itp-result-path-not-found` | `Includes/itp/result.h:21` | `ITP_RESULT_PATH_NOT_FOUND` | code-header |
   250: | `evidence:itp:api:constant-itp-result-path-too-long` | `Includes/itp/result.h:43` | `ITP_RESULT_PATH_TOO_LONG` | code-header |
   251: | `evidence:itp:api:constant-itp-result-pipe-eot` | `Includes/itp/result.h:61` | `ITP_RESULT_PIPE_EOT` | code-header |
   252: | `evidence:itp:api:constant-itp-result-pipe-unexpected-bytes-read` | `Includes/itp/result.h:62` | `ITP_RESULT_PIPE_UNEXPECTED_BYTES_READ` | code-header |
   253: | `evidence:itp:api:constant-itp-result-pipe-unexpected-first-signal` | `Includes/itp/result.h:63` | `ITP_RESULT_PIPE_UNEXPECTED_FIRST_SIGNAL` | code-header |
   254: | `evidence:itp:api:constant-itp-result-premature-eof` | `Includes/itp/result.h:27` | `ITP_RESULT_PREMATURE_EOF` | code-header |
   255: | `evidence:itp:api:constant-itp-result-section-not-found` | `Includes/itp/result.h:22` | `ITP_RESULT_SECTION_NOT_FOUND` | code-header |
   256: | `evidence:itp:api:constant-itp-result-word-change-nskeys` | `Includes/itp/result.h:55` | `ITP_RESULT_WORD_CHANGE_NSKEYS` | code-header |
   257: | `evidence:itp:api:constant-itp-result-word-del-man` | `Includes/itp/result.h:49` | `ITP_RESULT_WORD_DEL_MAN` | code-header |
   258: | `evidence:itp:api:constant-itp-result-word-del-sort` | `Includes/itp/result.h:56` | `ITP_RESULT_WORD_DEL_SORT` | code-header |
   259: | `evidence:itp:api:constant-itp-result-word-exists` | `Includes/itp/result.h:46` | `ITP_RESULT_WORD_EXISTS` | code-header |
   260: | `evidence:itp:api:constant-itp-result-word-incomplete` | `Includes/itp/result.h:50` | `ITP_RESULT_WORD_INCOMPLETE` | code-header |
   261: | `evidence:itp:api:constant-itp-result-word-invalid-index` | `Includes/itp/result.h:44` | `ITP_RESULT_WORD_INVALID_INDEX` | code-header |
   262: | `evidence:itp:api:constant-itp-result-word-invalid-type` | `Includes/itp/result.h:45` | `ITP_RESULT_WORD_INVALID_TYPE` | code-header |
   263: | `evidence:itp:api:constant-itp-result-word-isnot-std` | `Includes/itp/result.h:48` | `ITP_RESULT_WORD_ISNOT_STD` | code-header |
   264: | `evidence:itp:api:constant-itp-result-word-is-std` | `Includes/itp/result.h:47` | `ITP_RESULT_WORD_IS_STD` | code-header |
   265: | `evidence:itp:api:constant-itp-result-word-max-words` | `Includes/itp/result.h:52` | `ITP_RESULT_WORD_MAX_WORDS` | code-header |
   266: | `evidence:itp:api:constant-itp-result-word-not-found` | `Includes/itp/result.h:54` | `ITP_RESULT_WORD_NOT_FOUND` | code-header |
   267: | `evidence:itp:api:constant-itp-result-word-no-words` | `Includes/itp/result.h:53` | `ITP_RESULT_WORD_NO_WORDS` | code-header |
   268: | `evidence:itp:api:constant-itp-result-word-wrong-chars` | `Includes/itp/result.h:51` | `ITP_RESULT_WORD_WRONG_CHARS` | code-header |
   269: | `evidence:itp:api:constant-itp-result-wrong-close` | `Includes/itp/result.h:39` | `ITP_RESULT_WRONG_CLOSE` | code-header |
   270: | `evidence:itp:api:constant-itp-result-wrong-format` | `Includes/itp/result.h:28` | `ITP_RESULT_WRONG_FORMAT` | code-header |
   271: | `evidence:itp:api:constant-itp-result-wrong-narqs` | `Includes/itp/result.h:37` | `ITP_RESULT_WRONG_NARQS` | code-header |
   272: | `evidence:itp:api:constant-itp-result-wrong-partition` | `Includes/itp/result.h:31` | `ITP_RESULT_WRONG_PARTITION` | code-header |
   273: | `evidence:itp:api:constant-itp-result-wrong-revision` | `Includes/itp/result.h:30` | `ITP_RESULT_WRONG_REVISION` | code-header |
   274: | `evidence:itp:api:constant-itp-result-wrong-segment` | `Includes/itp/result.h:32` | `ITP_RESULT_WRONG_SEGMENT` | code-header |
   275: | `evidence:itp:api:constant-itp-result-wrong-tamreg` | `Includes/itp/result.h:38` | `ITP_RESULT_WRONG_TAMREG` | code-header |
   276: | `evidence:itp:api:constant-itp-result-wrong-version` | `Includes/itp/result.h:29` | `ITP_RESULT_WRONG_VERSION` | code-header |
   277: | `evidence:itp:api:constant-itp-sealand-land` | `Includes/itp/default_words.h:32` | `ITP_SEALAND_LAND` | code-header |
   278: | `evidence:itp:api:constant-itp-sealand-sea` | `Includes/itp/default_words.h:35` | `ITP_SEALAND_SEA` | code-header |
   279: | `evidence:itp:api:constant-itp-stack-pos` | `Includes/itp/default_words.h:43` | `ITP_STACK_POS` | code-header |
   280: | `evidence:itp:api:constant-itp-stack-pre` | `Includes/itp/default_words.h:40` | `ITP_STACK_PRE` | code-header |
   281: | `evidence:itp:api:constant-itp-trc-type-dead` | `Includes/itp/default_words.h:99` | `ITP_TRC_TYPE_DEAD` | code-header |
   282: | `evidence:itp:api:constant-itp-trc-type-dummy` | `Includes/itp/default_words.h:102` | `ITP_TRC_TYPE_DUMMY` | code-header |
   283: | `evidence:itp:api:constant-itp-trc-type-live` | `Includes/itp/default_words.h:96` | `ITP_TRC_TYPE_LIVE` | code-header |
   284: | `evidence:itp:api:constant-itp-trc-type-sweep` | `Includes/itp/default_words.h:111` | `ITP_TRC_TYPE_SWEEP` | code-header |
   285: | `evidence:itp:api:constant-itp-trc-type-tbreak` | `Includes/itp/default_words.h:105` | `ITP_TRC_TYPE_TBREAK` | code-header |
   286: | `evidence:itp:api:constant-itp-trc-type-timing` | `Includes/itp/default_words.h:114` | `ITP_TRC_TYPE_TIMING` | code-header |
   287: | `evidence:itp:api:constant-itp-trc-type-uphole` | `Includes/itp/default_words.h:108` | `ITP_TRC_TYPE_UPHOLE` | code-header |
   288: | `evidence:itp:api:constant-itp-trc-type-wbreak` | `Includes/itp/default_words.h:117` | `ITP_TRC_TYPE_WBREAK` | code-header |
   289: | `evidence:itp:api:constant-itp-unit-ft` | `Includes/itp/default_words.h:48` | `ITP_UNIT_FT` | code-header |
   290: | `evidence:itp:api:constant-itp-unit-met` | `Includes/itp/default_words.h:54` | `ITP_UNIT_MET` | code-header |
   291: | `evidence:itp:api:constant-itp-unit-secarc` | `Includes/itp/default_words.h:51` | `ITP_UNIT_SECARC` | code-header |
   292: | `evidence:itp:api:constant-len-surg-word` | `Includes/itp/default_words.h:194` | `LEN_SURG_WORD` | code-header |
   293: | `evidence:itp:api:constant-line-no-word` | `Includes/itp/default_words.h:195` | `LINE_NO_WORD` | code-header |
   294: | `evidence:itp:api:constant-long` | `Includes/itp/word.h:43` | `LONG` | code-header |
   295: | `evidence:itp:api:constant-maxdtr-word` | `Includes/itp/default_words.h:126` | `MAXDTR_WORD` | code-header |
   296: | `evidence:itp:api:constant-mode-read` | `Includes/itp/configuration.h:22` | `MODE_READ` | code-header |
   297: | `evidence:itp:api:constant-mode-unknown` | `Includes/itp/configuration.h:20` | `MODE_UNKNOWN` | code-header |
   298: | `evidence:itp:api:constant-mode-write` | `Includes/itp/configuration.h:21` | `MODE_WRITE` | code-header |
   299: | `evidence:itp:api:constant-na-stat-word` | `Includes/itp/default_words.h:182` | `NA_STAT_WORD` | code-header |
   300: | `evidence:itp:api:constant-nchans-word` | `Includes/itp/default_words.h:200` | `NCHANS_WORD` | code-header |
   301: | `evidence:itp:api:constant-nmo-stat-word` | `Includes/itp/default_words.h:201` | `NMO_STAT_WORD` | code-header |
   302: | `evidence:itp:api:constant-nskeys-word` | `Includes/itp/default_words.h:127` | `NSKEYS_WORD` | code-header |
   303: | `evidence:itp:api:constant-numsmp-word` | `Includes/itp/default_words.h:128` | `NUMSMP_WORD` | code-header |
   304: | `evidence:itp:api:constant-n-datum-word` | `Includes/itp/default_words.h:183` | `N_DATUM_WORD` | code-header |
   305: | `evidence:itp:api:constant-ofb-cntr-word` | `Includes/itp/default_words.h:202` | `OFB_CNTR_WORD` | code-header |
   306: | `evidence:itp:api:constant-ofb-no-word` | `Includes/itp/default_words.h:203` | `OFB_NO_WORD` | code-header |
   307: | `evidence:itp:api:constant-offset-word` | `Includes/itp/default_words.h:171` | `OFFSET_WORD` | code-header |
   308: | `evidence:itp:api:constant-overwrite-existing` | `Includes/itp/data.h:26` | `OVERWRITE_EXISTING` | code-header |
   309: | `evidence:itp:api:constant-prexamp-word` | `Includes/itp/default_words.h:141` | `PREXAMP_WORD` | code-header |
   310: | `evidence:itp:api:constant-rec-dep-word` | `Includes/itp/default_words.h:204` | `REC_DEP_WORD` | code-header |
   311: | `evidence:itp:api:constant-rec-elev-word` | `Includes/itp/default_words.h:172` | `REC_ELEV_WORD` | code-header |
   312: | `evidence:itp:api:constant-rec-h2od-word` | `Includes/itp/default_words.h:176` | `REC_H2OD_WORD` | code-header |
   313: | `evidence:itp:api:constant-rec-nfld-word` | `Includes/itp/default_words.h:205` | `REC_NFLD_WORD` | code-header |
   314: | `evidence:itp:api:constant-rec-sloc-word` | `Includes/itp/default_words.h:206` | `REC_SLOC_WORD` | code-header |
   315: | `evidence:itp:api:constant-rec-stat-word` | `Includes/itp/default_words.h:179` | `REC_STAT_WORD` | code-header |
   316: | `evidence:itp:api:constant-rec-xd-word` | `Includes/itp/default_words.h:212` | `REC_XD_WORD` | code-header |
   317: | `evidence:itp:api:constant-rec-yd-word` | `Includes/itp/default_words.h:213` | `REC_YD_WORD` | code-header |
   318: | `evidence:itp:api:constant-r-line-word` | `Includes/itp/default_words.h:207` | `R_LINE_WORD` | code-header |
   319: | `evidence:itp:api:constant-samprat-word` | `Includes/itp/default_words.h:129` | `SAMPRAT_WORD` | code-header |
   320: | `evidence:itp:api:constant-sealand-word` | `Includes/itp/default_words.h:130` | `SEALAND_WORD` | code-header |
   321: | `evidence:itp:api:constant-seqno-word` | `Includes/itp/default_words.h:168` | `SEQNO_WORD` | code-header |
   322: | `evidence:itp:api:constant-skewstat-word` | `Includes/itp/default_words.h:196` | `SKEWSTAT_WORD` | code-header |
   323: | `evidence:itp:api:constant-source-word` | `Includes/itp/default_words.h:167` | `SOURCE_WORD` | code-header |
   324: | `evidence:itp:api:constant-sou-elev-word` | `Includes/itp/default_words.h:173` | `SOU_ELEV_WORD` | code-header |
   325: | `evidence:itp:api:constant-sou-h2od-word` | `Includes/itp/default_words.h:175` | `SOU_H2OD_WORD` | code-header |
   326: | `evidence:itp:api:constant-sou-sloc-word` | `Includes/itp/default_words.h:208` | `SOU_SLOC_WORD` | code-header |
   327: | `evidence:itp:api:constant-sou-stat-word` | `Includes/itp/default_words.h:178` | `SOU_STAT_WORD` | code-header |
   328: | `evidence:itp:api:constant-sou-xd-word` | `Includes/itp/default_words.h:210` | `SOU_XD_WORD` | code-header |
   329: | `evidence:itp:api:constant-sou-yd-word` | `Includes/itp/default_words.h:211` | `SOU_YD_WORD` | code-header |
   330: | `evidence:itp:api:constant-srf-sloc-word` | `Includes/itp/default_words.h:209` | `SRF_SLOC_WORD` | code-header |
   331: | `evidence:itp:api:constant-sr-azim-word` | `Includes/itp/default_words.h:214` | `SR_AZIM_WORD` | code-header |
   332: | `evidence:itp:api:constant-stack-word` | `Includes/itp/default_words.h:131` | `STACK_WORD` | code-header |
   333: | `evidence:itp:api:constant-s-line-word` | `Includes/itp/default_words.h:216` | `S_LINE_WORD` | code-header |
   334: | `evidence:itp:api:constant-tape-t0-word` | `Includes/itp/default_words.h:181` | `TAPE_T0_WORD` | code-header |
   335: | `evidence:itp:api:constant-tfull-e-word` | `Includes/itp/default_words.h:197` | `TFULL_E_WORD` | code-header |
   336: | `evidence:itp:api:constant-tfull-s-word` | `Includes/itp/default_words.h:185` | `TFULL_S_WORD` | code-header |
   337: | `evidence:itp:api:constant-tlive-e-word` | `Includes/itp/default_words.h:198` | `TLIVE_E_WORD` | code-header |
   338: | `evidence:itp:api:constant-tlive-s-word` | `Includes/itp/default_words.h:184` | `TLIVE_S_WORD` | code-header |
   339: | `evidence:itp:api:constant-tot-stat-word` | `Includes/itp/default_words.h:180` | `TOT_STAT_WORD` | code-header |
   340: | `evidence:itp:api:constant-traceno-word` | `Includes/itp/default_words.h:164` | `TRACENO_WORD` | code-header |
   341: | `evidence:itp:api:constant-trc-type-word` | `Includes/itp/default_words.h:157` | `TRC_TYPE_WORD` | code-header |
   342: | `evidence:itp:api:constant-tr-fold-word` | `Includes/itp/default_words.h:158` | `TR_FOLD_WORD` | code-header |
   343: | `evidence:itp:api:constant-unit-word` | `Includes/itp/default_words.h:132` | `UNIT_WORD` | code-header |
   344: | `evidence:itp:api:constant-uphole-word` | `Includes/itp/default_words.h:177` | `UPHOLE_WORD` | code-header |
   345: | `evidence:itp:api:constant-wb-time-word` | `Includes/itp/default_words.h:217` | `WB_TIME_WORD` | code-header |
   346: | `evidence:itp:api:constant-word-type-unknown` | `Includes/itp/word.h:40` | `WORD_TYPE_UNKNOWN` | code-header |
   347: | `evidence:itp:api:constant-xline-no-word` | `Includes/itp/default_words.h:190` | `XLINE_NO_WORD` | code-header |
   348: | `evidence:itp:api:type-itp-config-access-mode-t` | `Includes/itp/configuration.h:31` | `itp_config_access_mode_t` | code-header |
   349: | `evidence:itp:api:c-itp-config-build` | `Includes/itp/configuration.h:56` | `itp_config_build` | code-header |
   350: | `evidence:itp:api:type-itp-config-open-mode-t` | `Includes/itp/configuration.h:23` | `itp_config_open_mode_t` | code-header |
   351: | `evidence:itp:api:type-itp-config-tolerancy-t` | `Includes/itp/configuration.h:37` | `itp_config_tolerancy_t` | code-header |
   352: | `evidence:itp:api:type-itp-configuration-t` | `Includes/itp/configuration.h:45` | `itp_configuration_t` | code-header |
   353: | `evidence:itp:api:c-itp-data-close` | `Includes/itp/data.h:69` | `itp_data_close` | code-header |
   354: | `evidence:itp:api:c-itp-data-create` | `Includes/itp/data.h:46` | `itp_data_create` | code-header |
   355: | `evidence:itp:api:type-itp-data-create-behavior` | `Includes/itp/data.h:24` | `itp_data_create_behavior` | code-header |
   356: | `evidence:itp:api:c-itp-data-find-global-word` | `Includes/itp/data.h:189` | `itp_data_find_global_word` | code-header |
   357: | `evidence:itp:api:c-itp-data-find-header-word` | `Includes/itp/data.h:170` | `itp_data_find_header_word` | code-header |
   358: | `evidence:itp:api:c-itp-data-find-sort-word` | `Includes/itp/data.h:207` | `itp_data_find_sort_word` | code-header |
   359: | `evidence:itp:api:c-itp-data-get-configuration` | `Includes/itp/data.h:90` | `itp_data_get_configuration` | code-header |
   360: | `evidence:itp:api:c-itp-data-get-descriptor` | `Includes/itp/data.h:82` | `itp_data_get_descriptor` | code-header |
   361: | `evidence:itp:api:c-itp-data-get-global-word` | `Includes/itp/data.h:198` | `itp_data_get_global_word` | code-header |
   362: | `evidence:itp:api:c-itp-data-get-global-word-value` | `Includes/itp/data.h:236` | `itp_data_get_global_word_value` | code-header |
   363: | `evidence:itp:api:c-itp-data-get-header-word` | `Includes/itp/data.h:179` | `itp_data_get_header_word` | code-header |
   364: | `evidence:itp:api:c-itp-data-get-max-regs` | `Includes/itp/data.h:293` | `itp_data_get_max_regs` | code-header |
   365: | `evidence:itp:api:c-itp-data-get-partition-count` | `Includes/itp/data.h:74` | `itp_data_get_partition_count` | code-header |
   366: | `evidence:itp:api:c-itp-data-get-record-size` | `Includes/itp/data.h:261` | `itp_data_get_record_size` | code-header |
   367: | `evidence:itp:api:c-itp-data-get-revision` | `Includes/itp/data.h:160` | `itp_data_get_revision` | code-header |
   368: | `evidence:itp:api:c-itp-data-get-sort-word` | `Includes/itp/data.h:216` | `itp_data_get_sort_word` | code-header |
   369: | `evidence:itp:api:c-itp-data-get-sort-words` | `Includes/itp/data.h:226` | `itp_data_get_sort_words` | code-header |
   370: | `evidence:itp:api:c-itp-data-get-version` | `Includes/itp/data.h:152` | `itp_data_get_version` | code-header |
   371: | `evidence:itp:api:c-itp-data-has-record-kind` | `Includes/itp/data.h:281` | `itp_data_has_record_kind` | code-header |
   372: | `evidence:itp:api:c-itp-data-is-complete` | `Includes/itp/data.h:310` | `itp_data_is_complete` | code-header |
   373: | `evidence:itp:api:c-itp-data-is-empty` | `Includes/itp/data.h:111` | `itp_data_is_empty` | code-header |
   374: | `evidence:itp:api:c-itp-data-is-pipe` | `Includes/itp/data.h:102` | `itp_data_is_pipe` | code-header |
   375: | `evidence:itp:api:c-itp-data-open` | `Includes/itp/data.h:63` | `itp_data_open` | code-header |
   376: | `evidence:itp:api:c-itp-data-read-pipe` | `Includes/itp/data.h:126` | `itp_data_read_pipe` | code-header |
   377: | `evidence:itp:api:c-itp-data-record-new` | `Includes/itp/data.h:272` | `itp_data_record_new` | code-header |
   378: | `evidence:itp:api:c-itp-data-set-global-word-value` | `Includes/itp/data.h:246` | `itp_data_set_global_word_value` | code-header |
   379: | `evidence:itp:api:type-itp-data-t` | `Includes/itp/data.h:22` | `itp_data_t` | code-header |
   380: | `evidence:itp:api:type-itp-data-trace-reader-iter` | `Includes/itp/data_trace_iterator.h:36` | `itp_data_trace_reader_iter` | code-header |
   381: | `evidence:itp:api:c-itp-data-trace-reader-iter-free` | `Includes/itp/data_trace_iterator.h:60` | `itp_data_trace_reader_iter_free` | code-header |
   382: | `evidence:itp:api:c-itp-data-trace-reader-iter-get` | `Includes/itp/data_trace_iterator.h:107` | `itp_data_trace_reader_iter_get` | code-header |
   383: | `evidence:itp:api:c-itp-data-trace-reader-iter-get-partition` | `Includes/itp/data_trace_iterator.h:93` | `itp_data_trace_reader_iter_get_partition` | code-header |
   384: | `evidence:itp:api:c-itp-data-trace-reader-iter-get-partition-trace` | `Includes/itp/data_trace_iterator.h:100` | `itp_data_trace_reader_iter_get_partition_trace` | code-header |
   385: | `evidence:itp:api:c-itp-data-trace-reader-iter-new` | `Includes/itp/data_trace_iterator.h:53` | `itp_data_trace_reader_iter_new` | code-header |
   386: | `evidence:itp:api:c-itp-data-trace-reader-iter-next` | `Includes/itp/data_trace_iterator.h:79` | `itp_data_trace_reader_iter_next` | code-header |
   387: | `evidence:itp:api:c-itp-data-trace-reader-iter-position` | `Includes/itp/data_trace_iterator.h:84` | `itp_data_trace_reader_iter_position` | code-header |
   388: | `evidence:itp:api:c-itp-data-trace-reader-iter-reset` | `Includes/itp/data_trace_iterator.h:69` | `itp_data_trace_reader_iter_reset` | code-header |
   389: | `evidence:itp:api:type-itp-data-trace-writer-iter` | `Includes/itp/data_trace_iterator.h:37` | `itp_data_trace_writer_iter` | code-header |
   390: | `evidence:itp:api:c-itp-data-trace-writer-iter-free` | `Includes/itp/data_trace_iterator.h:133` | `itp_data_trace_writer_iter_free` | code-header |
   391: | `evidence:itp:api:c-itp-data-trace-writer-iter-get` | `Includes/itp/data_trace_iterator.h:172` | `itp_data_trace_writer_iter_get` | code-header |
   392: | `evidence:itp:api:c-itp-data-trace-writer-iter-get-partition` | `Includes/itp/data_trace_iterator.h:158` | `itp_data_trace_writer_iter_get_partition` | code-header |
   393: | `evidence:itp:api:c-itp-data-trace-writer-iter-get-partition-trace` | `Includes/itp/data_trace_iterator.h:165` | `itp_data_trace_writer_iter_get_partition_trace` | code-header |
   394: | `evidence:itp:api:c-itp-data-trace-writer-iter-new` | `Includes/itp/data_trace_iterator.h:121` | `itp_data_trace_writer_iter_new` | code-header |
   395: | `evidence:itp:api:c-itp-data-trace-writer-iter-next` | `Includes/itp/data_trace_iterator.h:146` | `itp_data_trace_writer_iter_next` | code-header |
   396: | `evidence:itp:api:c-itp-data-trace-writer-iter-position` | `Includes/itp/data_trace_iterator.h:151` | `itp_data_trace_writer_iter_position` | code-header |
   397: | `evidence:itp:api:c-itp-data-write-pipe` | `Includes/itp/data.h:138` | `itp_data_write_pipe` | code-header |
   398: | `evidence:itp:api:c-itp-descriptor-add-global-word` | `Includes/itp/descriptor.h:233` | `itp_descriptor_add_global_word` | code-header |
   399: | `evidence:itp:api:c-itp-descriptor-add-global-word-std` | `Includes/itp/descriptor.h:289` | `itp_descriptor_add_global_word_std` | code-header |
   400: | `evidence:itp:api:c-itp-descriptor-add-header-word` | `Includes/itp/descriptor.h:254` | `itp_descriptor_add_header_word` | code-header |
   401: | `evidence:itp:api:c-itp-descriptor-add-header-word-std` | `Includes/itp/descriptor.h:306` | `itp_descriptor_add_header_word_std` | code-header |
   402: | `evidence:itp:api:c-itp-descriptor-add-sort-word` | `Includes/itp/descriptor.h:272` | `itp_descriptor_add_sort_word` | code-header |
   403: | `evidence:itp:api:c-itp-descriptor-calculate-min-max` | `Includes/itp/descriptor.h:425` | `itp_descriptor_calculate_min_max` | code-header |
   404: | `evidence:itp:api:c-itp-descriptor-copy` | `Includes/itp/descriptor.h:76` | `itp_descriptor_copy` | code-header |
   405: | `evidence:itp:api:c-itp-descriptor-del-global-word` | `Includes/itp/descriptor.h:364` | `itp_descriptor_del_global_word` | code-header |
   406: | `evidence:itp:api:c-itp-descriptor-del-header-word` | `Includes/itp/descriptor.h:377` | `itp_descriptor_del_header_word` | code-header |
   407: | `evidence:itp:api:c-itp-descriptor-del-sort-word` | `Includes/itp/descriptor.h:389` | `itp_descriptor_del_sort_word` | code-header |
   408: | `evidence:itp:api:c-itp-descriptor-find-global-word` | `Includes/itp/descriptor.h:140` | `itp_descriptor_find_global_word` | code-header |
   409: | `evidence:itp:api:c-itp-descriptor-find-header-word` | `Includes/itp/descriptor.h:121` | `itp_descriptor_find_header_word` | code-header |
   410: | `evidence:itp:api:c-itp-descriptor-find-sort-word` | `Includes/itp/descriptor.h:158` | `itp_descriptor_find_sort_word` | code-header |
   411: | `evidence:itp:api:c-itp-descriptor-free` | `Includes/itp/descriptor.h:95` | `itp_descriptor_free` | code-header |
   412: | `evidence:itp:api:c-itp-descriptor-get-global-word` | `Includes/itp/descriptor.h:149` | `itp_descriptor_get_global_word` | code-header |
   413: | `evidence:itp:api:c-itp-descriptor-get-global-word-count` | `Includes/itp/descriptor.h:471` | `itp_descriptor_get_global_word_count` | code-header |
   414: | `evidence:itp:api:c-itp-descriptor-get-global-word-value` | `Includes/itp/descriptor.h:407` | `itp_descriptor_get_global_word_value` | code-header |
   415: | `evidence:itp:api:c-itp-descriptor-get-header-word` | `Includes/itp/descriptor.h:130` | `itp_descriptor_get_header_word` | code-header |
   416: | `evidence:itp:api:c-itp-descriptor-get-header-word-count` | `Includes/itp/descriptor.h:478` | `itp_descriptor_get_header_word_count` | code-header |
   417: | `evidence:itp:api:c-itp-descriptor-get-max-regs` | `Includes/itp/descriptor.h:448` | `itp_descriptor_get_max_regs` | code-header |
   418: | `evidence:itp:api:c-itp-descriptor-get-record-size` | `Includes/itp/descriptor.h:192` | `itp_descriptor_get_record_size` | code-header |
   419: | `evidence:itp:api:c-itp-descriptor-get-revision` | `Includes/itp/descriptor.h:111` | `itp_descriptor_get_revision` | code-header |
   420: | `evidence:itp:api:c-itp-descriptor-get-sort-word` | `Includes/itp/descriptor.h:167` | `itp_descriptor_get_sort_word` | code-header |
   421: | `evidence:itp:api:c-itp-descriptor-get-sort-word-count` | `Includes/itp/descriptor.h:485` | `itp_descriptor_get_sort_word_count` | code-header |
   422: | `evidence:itp:api:c-itp-descriptor-get-sort-words` | `Includes/itp/descriptor.h:177` | `itp_descriptor_get_sort_words` | code-header |
   423: | `evidence:itp:api:c-itp-descriptor-get-version` | `Includes/itp/descriptor.h:103` | `itp_descriptor_get_version` | code-header |
   424: | `evidence:itp:api:c-itp-descriptor-has-record-kind` | `Includes/itp/descriptor.h:212` | `itp_descriptor_has_record_kind` | code-header |
   425: | `evidence:itp:api:c-itp-descriptor-is-global-man` | `Includes/itp/descriptor.h:339` | `itp_descriptor_is_global_man` | code-header |
   426: | `evidence:itp:api:c-itp-descriptor-is-global-std` | `Includes/itp/descriptor.h:317` | `itp_descriptor_is_global_std` | code-header |
   427: | `evidence:itp:api:c-itp-descriptor-is-header-man` | `Includes/itp/descriptor.h:351` | `itp_descriptor_is_header_man` | code-header |
   428: | `evidence:itp:api:c-itp-descriptor-is-header-std` | `Includes/itp/descriptor.h:328` | `itp_descriptor_is_header_std` | code-header |
   429: | `evidence:itp:api:c-itp-descriptor-is-pipe` | `Includes/itp/descriptor.h:464` | `itp_descriptor_is_pipe` | code-header |
   430: | `evidence:itp:api:c-itp-descriptor-iter-global-word` | `Includes/itp/descriptor.h:505` | `itp_descriptor_iter_global_word` | code-header |
   431: | `evidence:itp:api:c-itp-descriptor-iter-header-word` | `Includes/itp/descriptor.h:524` | `itp_descriptor_iter_header_word` | code-header |
   432: | `evidence:itp:api:c-itp-descriptor-iter-sort-word` | `Includes/itp/descriptor.h:543` | `itp_descriptor_iter_sort_word` | code-header |
   433: | `evidence:itp:api:c-itp-descriptor-load` | `Includes/itp/descriptor.h:63` | `itp_descriptor_load` | code-header |
   434: | `evidence:itp:api:c-itp-descriptor-new` | `Includes/itp/descriptor.h:53` | `itp_descriptor_new` | code-header |
   435: | `evidence:itp:api:c-itp-descriptor-record-new` | `Includes/itp/descriptor.h:203` | `itp_descriptor_record_new` | code-header |
   436: | `evidence:itp:api:c-itp-descriptor-save` | `Includes/itp/descriptor.h:85` | `itp_descriptor_save` | code-header |
   437: | `evidence:itp:api:c-itp-descriptor-set-global-word-value` | `Includes/itp/descriptor.h:398` | `itp_descriptor_set_global_word_value` | code-header |
   438: | `evidence:itp:api:c-itp-descriptor-set-pipe` | `Includes/itp/descriptor.h:456` | `itp_descriptor_set_pipe` | code-header |
   439: | `evidence:itp:api:type-itp-descriptor-t` | `Includes/itp/descriptor.h:43` | `itp_descriptor_t` | code-header |
   440: | `evidence:itp:api:type-itp-last-segment-marker` | `Includes/itp/configuration.h:50` | `itp_last_segment_marker` | code-header |
   441: | `evidence:itp:api:c-itp-log-result` | `Includes/itp/result.h:83` | `itp_log_result` | code-header |
   442: | `evidence:itp:api:type-itp-part-reader-iter` | `Includes/itp/partition_iterator.h:83` | `itp_part_reader_iter` | code-header |
   443: | `evidence:itp:api:c-itp-part-reader-iter-detach` | `Includes/itp/partition_iterator.h:160` | `itp_part_reader_iter_detach` | code-header |
   444: | `evidence:itp:api:c-itp-part-reader-iter-free` | `Includes/itp/partition_iterator.h:109` | `itp_part_reader_iter_free` | code-header |
   445: | `evidence:itp:api:c-itp-part-reader-iter-get` | `Includes/itp/partition_iterator.h:149` | `itp_part_reader_iter_get` | code-header |
   446: | `evidence:itp:api:c-itp-part-reader-iter-new` | `Includes/itp/partition_iterator.h:100` | `itp_part_reader_iter_new` | code-header |
   447: | `evidence:itp:api:c-itp-part-reader-iter-next` | `Includes/itp/partition_iterator.h:131` | `itp_part_reader_iter_next` | code-header |
   448: | `evidence:itp:api:c-itp-part-reader-iter-position` | `Includes/itp/partition_iterator.h:139` | `itp_part_reader_iter_position` | code-header |
   449: | `evidence:itp:api:c-itp-part-reader-iter-reset` | `Includes/itp/partition_iterator.h:118` | `itp_part_reader_iter_reset` | code-header |
   450: | `evidence:itp:api:type-itp-part-trace-reader-iter` | `Includes/itp/partition_trace_iterator.h:86` | `itp_part_trace_reader_iter` | code-header |
   451: | `evidence:itp:api:c-itp-part-trace-reader-iter-free` | `Includes/itp/partition_trace_iterator.h:102` | `itp_part_trace_reader_iter_free` | code-header |
   452: | `evidence:itp:api:c-itp-part-trace-reader-iter-get` | `Includes/itp/partition_trace_iterator.h:162` | `itp_part_trace_reader_iter_get` | code-header |
   453: | `evidence:itp:api:c-itp-part-trace-reader-iter-get-segment` | `Includes/itp/partition_trace_iterator.h:142` | `itp_part_trace_reader_iter_get_segment` | code-header |
   454: | `evidence:itp:api:c-itp-part-trace-reader-iter-new` | `Includes/itp/partition_trace_iterator.h:95` | `itp_part_trace_reader_iter_new` | code-header |
   455: | `evidence:itp:api:c-itp-part-trace-reader-iter-next` | `Includes/itp/partition_trace_iterator.h:118` | `itp_part_trace_reader_iter_next` | code-header |
   456: | `evidence:itp:api:c-itp-part-trace-reader-iter-position` | `Includes/itp/partition_trace_iterator.h:123` | `itp_part_trace_reader_iter_position` | code-header |
   457: | `evidence:itp:api:c-itp-part-trace-reader-iter-reset` | `Includes/itp/partition_trace_iterator.h:109` | `itp_part_trace_reader_iter_reset` | code-header |
   458: | `evidence:itp:api:type-itp-part-trace-writer-iter` | `Includes/itp/partition_trace_iterator.h:87` | `itp_part_trace_writer_iter` | code-header |
   459: | `evidence:itp:api:c-itp-part-trace-writer-iter-free` | `Includes/itp/partition_trace_iterator.h:189` | `itp_part_trace_writer_iter_free` | code-header |
   460: | `evidence:itp:api:c-itp-part-trace-writer-iter-get` | `Includes/itp/partition_trace_iterator.h:216` | `itp_part_trace_writer_iter_get` | code-header |
   461: | `evidence:itp:api:c-itp-part-trace-writer-iter-get-segment` | `Includes/itp/partition_trace_iterator.h:211` | `itp_part_trace_writer_iter_get_segment` | code-header |
   462: | `evidence:itp:api:c-itp-part-trace-writer-iter-is-full` | `Includes/itp/partition_trace_iterator.h:221` | `itp_part_trace_writer_iter_is_full` | code-header |
   463: | `evidence:itp:api:c-itp-part-trace-writer-iter-new` | `Includes/itp/partition_trace_iterator.h:179` | `itp_part_trace_writer_iter_new` | code-header |
   464: | `evidence:itp:api:c-itp-part-trace-writer-iter-next` | `Includes/itp/partition_trace_iterator.h:201` | `itp_part_trace_writer_iter_next` | code-header |
   465: | `evidence:itp:api:c-itp-part-trace-writer-iter-position` | `Includes/itp/partition_trace_iterator.h:206` | `itp_part_trace_writer_iter_position` | code-header |
   466: | `evidence:itp:api:type-itp-part-writer-iter` | `Includes/itp/partition_iterator.h:84` | `itp_part_writer_iter` | code-header |
   467: | `evidence:itp:api:c-itp-part-writer-iter-detach` | `Includes/itp/partition_iterator.h:220` | `itp_part_writer_iter_detach` | code-header |
   468: | `evidence:itp:api:c-itp-part-writer-iter-free` | `Includes/itp/partition_iterator.h:185` | `itp_part_writer_iter_free` | code-header |
   469: | `evidence:itp:api:c-itp-part-writer-iter-get` | `Includes/itp/partition_iterator.h:210` | `itp_part_writer_iter_get` | code-header |
   470: | `evidence:itp:api:c-itp-part-writer-iter-new` | `Includes/itp/partition_iterator.h:176` | `itp_part_writer_iter_new` | code-header |
   471: | `evidence:itp:api:c-itp-part-writer-iter-next` | `Includes/itp/partition_iterator.h:195` | `itp_part_writer_iter_next` | code-header |
   472: | `evidence:itp:api:c-itp-part-writer-iter-position` | `Includes/itp/partition_iterator.h:202` | `itp_part_writer_iter_position` | code-header |
   473: | `evidence:itp:api:c-itp-partition-close` | `Includes/itp/partition.h:43` | `itp_partition_close` | code-header |
   474: | `evidence:itp:api:c-itp-partition-get-min-max-record` | `Includes/itp/partition.h:124` | `itp_partition_get_min_max_record` | code-header |
   475: | `evidence:itp:api:c-itp-partition-get-record-count` | `Includes/itp/partition.h:84` | `itp_partition_get_record_count` | code-header |
   476: | `evidence:itp:api:c-itp-partition-get-record-counts` | `Includes/itp/partition.h:99` | `itp_partition_get_record_counts` | code-header |
   477: | `evidence:itp:api:c-itp-partition-is-complete` | `Includes/itp/partition.h:145` | `itp_partition_is_complete` | code-header |
   478: | `evidence:itp:api:c-itp-partition-is-last` | `Includes/itp/partition.h:71` | `itp_partition_is_last` | code-header |
   479: | `evidence:itp:api:c-itp-partition-open` | `Includes/itp/partition.h:36` | `itp_partition_open` | code-header |
   480: | `evidence:itp:api:c-itp-partition-remove` | `Includes/itp/partition.h:133` | `itp_partition_remove` | code-header |
   481: | `evidence:itp:api:c-itp-partition-segment-count` | `Includes/itp/partition.h:58` | `itp_partition_segment_count` | code-header |
   482: | `evidence:itp:api:type-itp-partition-t` | `Includes/itp/partition.h:27` | `itp_partition_t` | code-header |
   483: | `evidence:itp:api:type-itp-record-kind` | `Includes/itp/descriptor.h:34` | `itp_record_kind` | code-header |
   484: | `evidence:itp:api:type-itp-result-t` | `Includes/itp/result.h:68` | `itp_result_t` | code-header |
   485: | `evidence:itp:api:type-itp-seg-reader-iter` | `Includes/itp/segment_iterator.h:87` | `itp_seg_reader_iter` | code-header |
   486: | `evidence:itp:api:c-itp-seg-reader-iter-detach` | `Includes/itp/segment_iterator.h:169` | `itp_seg_reader_iter_detach` | code-header |
   487: | `evidence:itp:api:c-itp-seg-reader-iter-free` | `Includes/itp/segment_iterator.h:115` | `itp_seg_reader_iter_free` | code-header |
   488: | `evidence:itp:api:c-itp-seg-reader-iter-get` | `Includes/itp/segment_iterator.h:158` | `itp_seg_reader_iter_get` | code-header |
   489: | `evidence:itp:api:c-itp-seg-reader-iter-new` | `Includes/itp/segment_iterator.h:104` | `itp_seg_reader_iter_new` | code-header |
   490: | `evidence:itp:api:c-itp-seg-reader-iter-next` | `Includes/itp/segment_iterator.h:139` | `itp_seg_reader_iter_next` | code-header |
   491: | `evidence:itp:api:c-itp-seg-reader-iter-position` | `Includes/itp/segment_iterator.h:147` | `itp_seg_reader_iter_position` | code-header |
   492: | `evidence:itp:api:c-itp-seg-reader-iter-reset` | `Includes/itp/segment_iterator.h:124` | `itp_seg_reader_iter_reset` | code-header |
   493: | `evidence:itp:api:type-itp-seg-trace-reader-iter` | `Includes/itp/segment_trace_iterator.h:84` | `itp_seg_trace_reader_iter` | code-header |
   494: | `evidence:itp:api:c-itp-seg-trace-reader-iter-free` | `Includes/itp/segment_trace_iterator.h:109` | `itp_seg_trace_reader_iter_free` | code-header |
   495: | `evidence:itp:api:c-itp-seg-trace-reader-iter-get` | `Includes/itp/segment_trace_iterator.h:136` | `itp_seg_trace_reader_iter_get` | code-header |
   496: | `evidence:itp:api:c-itp-seg-trace-reader-iter-get-trace` | `Includes/itp/segment_trace_iterator.h:157` | `itp_seg_trace_reader_iter_get_trace` | code-header |
   497: | `evidence:itp:api:c-itp-seg-trace-reader-iter-new` | `Includes/itp/segment_trace_iterator.h:100` | `itp_seg_trace_reader_iter_new` | code-header |
   498: | `evidence:itp:api:c-itp-seg-trace-reader-iter-next` | `Includes/itp/segment_trace_iterator.h:128` | `itp_seg_trace_reader_iter_next` | code-header |
   499: | `evidence:itp:api:c-itp-seg-trace-reader-iter-reset` | `Includes/itp/segment_trace_iterator.h:118` | `itp_seg_trace_reader_iter_reset` | code-header |
   500: | `evidence:itp:api:type-itp-seg-trace-writer-iter` | `Includes/itp/segment_trace_iterator.h:85` | `itp_seg_trace_writer_iter` | code-header |
   501: | `evidence:itp:api:c-itp-seg-trace-writer-iter-free` | `Includes/itp/segment_trace_iterator.h:189` | `itp_seg_trace_writer_iter_free` | code-header |
   502: | `evidence:itp:api:c-itp-seg-trace-writer-iter-get` | `Includes/itp/segment_trace_iterator.h:209` | `itp_seg_trace_writer_iter_get` | code-header |
   503: | `evidence:itp:api:c-itp-seg-trace-writer-iter-is-full` | `Includes/itp/segment_trace_iterator.h:242` | `itp_seg_trace_writer_iter_is_full` | code-header |
   504: | `evidence:itp:api:c-itp-seg-trace-writer-iter-new` | `Includes/itp/segment_trace_iterator.h:178` | `itp_seg_trace_writer_iter_new` | code-header |
   505: | `evidence:itp:api:c-itp-seg-trace-writer-iter-next` | `Includes/itp/segment_trace_iterator.h:201` | `itp_seg_trace_writer_iter_next` | code-header |
   506: | `evidence:itp:api:c-itp-seg-trace-writer-iter-set-trace` | `Includes/itp/segment_trace_iterator.h:231` | `itp_seg_trace_writer_iter_set_trace` | code-header |
   507: | `evidence:itp:api:type-itp-seg-writer-iter` | `Includes/itp/segment_iterator.h:88` | `itp_seg_writer_iter` | code-header |
   508: | `evidence:itp:api:c-itp-seg-writer-iter-detach` | `Includes/itp/segment_iterator.h:243` | `itp_seg_writer_iter_detach` | code-header |
   509: | `evidence:itp:api:c-itp-seg-writer-iter-free` | `Includes/itp/segment_iterator.h:198` | `itp_seg_writer_iter_free` | code-header |
   510: | `evidence:itp:api:c-itp-seg-writer-iter-get` | `Includes/itp/segment_iterator.h:232` | `itp_seg_writer_iter_get` | code-header |
   511: | `evidence:itp:api:c-itp-seg-writer-iter-new` | `Includes/itp/segment_iterator.h:185` | `itp_seg_writer_iter_new` | code-header |
   512: | `evidence:itp:api:c-itp-seg-writer-iter-next` | `Includes/itp/segment_iterator.h:214` | `itp_seg_writer_iter_next` | code-header |
   513: | `evidence:itp:api:c-itp-seg-writer-iter-position` | `Includes/itp/segment_iterator.h:222` | `itp_seg_writer_iter_position` | code-header |
   514: | `evidence:itp:api:c-itp-segment-close-read` | `Includes/itp/segment.h:42` | `itp_segment_close_read` | code-header |
   515: | `evidence:itp:api:c-itp-segment-close-write` | `Includes/itp/segment.h:50` | `itp_segment_close_write` | code-header |
   516: | `evidence:itp:api:c-itp-segment-get-last-marker` | `Includes/itp/segment.h:79` | `itp_segment_get_last_marker` | code-header |
   517: | `evidence:itp:api:c-itp-segment-get-max-record` | `Includes/itp/segment.h:178` | `itp_segment_get_max_record` | code-header |
   518: | `evidence:itp:api:c-itp-segment-get-min-record` | `Includes/itp/segment.h:169` | `itp_segment_get_min_record` | code-header |
   519: | `evidence:itp:api:c-itp-segment-get-record` | `Includes/itp/segment.h:102` | `itp_segment_get_record` | code-header |
   520: | `evidence:itp:api:c-itp-segment-get-record-count` | `Includes/itp/segment.h:89` | `itp_segment_get_record_count` | code-header |
   521: | `evidence:itp:api:c-itp-segment-get-records` | `Includes/itp/segment.h:159` | `itp_segment_get_records` | code-header |
   522: | `evidence:itp:api:c-itp-segment-get-size` | `Includes/itp/segment.h:235` | `itp_segment_get_size` | code-header |
   523: | `evidence:itp:api:c-itp-segment-is-full` | `Includes/itp/segment.h:226` | `itp_segment_is_full` | code-header |
   524: | `evidence:itp:api:c-itp-segment-is-last` | `Includes/itp/segment.h:61` | `itp_segment_is_last` | code-header |
   525: | `evidence:itp:api:c-itp-segment-is-last-partition` | `Includes/itp/segment.h:71` | `itp_segment_is_last_partition` | code-header |
   526: | `evidence:itp:api:c-itp-segment-open` | `Includes/itp/segment.h:35` | `itp_segment_open` | code-header |
   527: | `evidence:itp:api:c-itp-segment-pread-record` | `Includes/itp/segment.h:127` | `itp_segment_pread_record` | code-header |
   528: | `evidence:itp:api:type-itp-segment-t` | `Includes/itp/segment.h:27` | `itp_segment_t` | code-header |
   529: | `evidence:itp:api:c-itp-segment-write-trace` | `Includes/itp/segment.h:189` | `itp_segment_write_trace` | code-header |
   530: | `evidence:itp:api:c-itp-segment-write-traces` | `Includes/itp/segment.h:217` | `itp_segment_write_traces` | code-header |
   531: | `evidence:itp:api:type-itp-types` | `Includes/itp/word.h:45` | `itp_types` | code-header |
   532: | `evidence:itp:api:c-itp-value-cmp` | `Includes/itp/word.h:152` | `itp_value_cmp` | code-header |
   533: | `evidence:itp:api:c-itp-value-from-double` | `Includes/itp/word.h:258` | `itp_value_from_double` | code-header |
   534: | `evidence:itp:api:c-itp-value-from-float` | `Includes/itp/word.h:246` | `itp_value_from_float` | code-header |
   535: | `evidence:itp:api:c-itp-value-from-int` | `Includes/itp/word.h:222` | `itp_value_from_int` | code-header |
   536: | `evidence:itp:api:c-itp-value-from-long` | `Includes/itp/word.h:234` | `itp_value_from_long` | code-header |
   537: | `evidence:itp:api:c-itp-value-from-type` | `Includes/itp/word.h:287` | `itp_value_from_type` | code-header |
   538: | `evidence:itp:api:type-itp-value-t` | `Includes/itp/word.h:55` | `itp_value_t` | code-header |
   539: | `evidence:itp:api:c-itp-value-to-double` | `Includes/itp/word.h:204` | `itp_value_to_double` | code-header |
   540: | `evidence:itp:api:c-itp-value-to-float` | `Includes/itp/word.h:189` | `itp_value_to_float` | code-header |
   541: | `evidence:itp:api:c-itp-value-to-int` | `Includes/itp/word.h:159` | `itp_value_to_int` | code-header |
   542: | `evidence:itp:api:c-itp-value-to-long` | `Includes/itp/word.h:174` | `itp_value_to_long` | code-header |
   543: | `evidence:itp:api:c-itp-value-to-type` | `Includes/itp/word.h:317` | `itp_value_to_type` | code-header |
   544: | `evidence:itp:api:c-itp-word-copy` | `Includes/itp/word.h:102` | `itp_word_copy` | code-header |
   545: | `evidence:itp:api:c-itp-word-get-header-word-value` | `Includes/itp/word.h:117` | `itp_word_get_header_word_value` | code-header |
   546: | `evidence:itp:api:c-itp-word-is-global-man` | `Includes/itp/word.h:86` | `itp_word_is_global_man` | code-header |
   547: | `evidence:itp:api:c-itp-word-is-global-std` | `Includes/itp/word.h:72` | `itp_word_is_global_std` | code-header |
   548: | `evidence:itp:api:c-itp-word-is-header-man` | `Includes/itp/word.h:93` | `itp_word_is_header_man` | code-header |
   549: | `evidence:itp:api:c-itp-word-is-header-std` | `Includes/itp/word.h:79` | `itp_word_is_header_std` | code-header |
   550: | `evidence:itp:api:c-itp-word-set-header-word-value` | `Includes/itp/word.h:133` | `itp_word_set_header_word_value` | code-header |
   551: | `evidence:itp:api:type-itp-word-t` | `Includes/itp/word.h:64` | `itp_word_t` | code-header |
   552: | `evidence:itp:api:binding-module-itp-result` | `Fontes/itp_result.i:1` | `itp_result` | binding |
   553: | `evidence:itp:api:binding-module-itp-word` | `Fontes/itp_word.i:1` | `itp_word` | binding |
   554: | `evidence:itp:api:binding-module-itp-configuration` | `Fontes/itp_configuration.i:1` | `itp_configuration` | binding |
   555: | `evidence:itp:api:binding-module-itp-descriptor` | `Fontes/itp_descriptor.i:1` | `itp_descriptor` | binding |
   556: | `evidence:itp:api:binding-module-itp-data` | `Fontes/itp_data.i:1` | `itp_data` | binding |
   557: | `evidence:itp:api:binding-module-itp-partition` | `Fontes/itp_partition.i:1` | `itp_partition` | binding |
   558: | `evidence:itp:api:binding-module-itp-segment` | `Fontes/itp_segment.i:1` | `itp_segment` | binding |
   559: | `evidence:itp:api:binding-itp-word-get-header-value-int` | `Fontes/itp_word.i:90` | `itp_word_get_header_value_int` | binding |
   560: | `evidence:itp:api:binding-itp-word-get-header-value-long` | `Fontes/itp_word.i:90` | `itp_word_get_header_value_long` | binding |
   561: | `evidence:itp:api:binding-itp-word-get-header-value-float` | `Fontes/itp_word.i:91` | `itp_word_get_header_value_float` | binding |
   562: | `evidence:itp:api:binding-itp-word-get-header-value-double` | `Fontes/itp_word.i:91` | `itp_word_get_header_value_double` | binding |
   563: | `evidence:itp:api:binding-itp-word-set-header-value-int` | `Fontes/itp_word.i:95` | `itp_word_set_header_value_int` | binding |
   564: | `evidence:itp:api:binding-itp-word-set-header-value-long` | `Fontes/itp_word.i:95` | `itp_word_set_header_value_long` | binding |
   565: | `evidence:itp:api:binding-itp-word-set-header-value-float` | `Fontes/itp_word.i:96` | `itp_word_set_header_value_float` | binding |
   566: | `evidence:itp:api:binding-itp-word-set-header-value-double` | `Fontes/itp_word.i:96` | `itp_word_set_header_value_double` | binding |
   567: | `evidence:itp:api:binding-itp-descriptor-get-global-word-value-int` | `Fontes/itp_descriptor.i:76` | `itp_descriptor_get_global_word_value_int` | binding |
   568: | `evidence:itp:api:binding-itp-descriptor-get-global-word-value-long` | `Fontes/itp_descriptor.i:76` | `itp_descriptor_get_global_word_value_long` | binding |
   569: | `evidence:itp:api:binding-itp-descriptor-get-global-word-value-float` | `Fontes/itp_descriptor.i:77` | `itp_descriptor_get_global_word_value_float` | binding |
   570: | `evidence:itp:api:binding-itp-descriptor-get-global-word-value-double` | `Fontes/itp_descriptor.i:77` | `itp_descriptor_get_global_word_value_double` | binding |
   571: | `evidence:itp:api:binding-itp-descriptor-set-global-word-value-int` | `Fontes/itp_descriptor.i:81` | `itp_descriptor_set_global_word_value_int` | binding |
   572: | `evidence:itp:api:binding-itp-descriptor-set-global-word-value-long` | `Fontes/itp_descriptor.i:81` | `itp_descriptor_set_global_word_value_long` | binding |
   573: | `evidence:itp:api:binding-itp-descriptor-set-global-word-value-float` | `Fontes/itp_descriptor.i:82` | `itp_descriptor_set_global_word_value_float` | binding |
   574: | `evidence:itp:api:binding-itp-descriptor-set-global-word-value-double` | `Fontes/itp_descriptor.i:82` | `itp_descriptor_set_global_word_value_double` | binding |
   575: | `evidence:itp:api:binding-itp-word-get-header-value` | `Fontes/itp_word.i:87` | `itp_word_get_header_value` | binding |
   576: | `evidence:itp:api:binding-itp-word-set-header-value` | `Fontes/itp_word.i:87` | `itp_word_set_header_value` | binding |
   577: | `evidence:itp:api:binding-itp-descriptor-get-global-word-value` | `Fontes/itp_descriptor.i:73` | `itp_descriptor_get_global_word_value` | binding |
   578: | `evidence:itp:api:binding-itp-descriptor-set-global-word-value` | `Fontes/itp_descriptor.i:73` | `itp_descriptor_set_global_word_value` | binding |
   579: | `evidence:itp:api:binding-itp-unknown` | `Fontes/itp_word.i:22` | `ITP_UNKNOWN` | binding |
   580: | `evidence:itp:api:binding-itp-int32` | `Fontes/itp_word.i:23` | `ITP_INT32` | binding |
   581: | `evidence:itp:api:binding-itp-fp32` | `Fontes/itp_word.i:24` | `ITP_FP32` | binding |
   582: | `evidence:itp:api:binding-itp-int64` | `Fontes/itp_word.i:25` | `ITP_INT64` | binding |
   583: | `evidence:itp:api:binding-itp-fp64` | `Fontes/itp_word.i:26` | `ITP_FP64` | binding |
   584: | `evidence:itp:api:binding-word-type-integer` | `Fontes/itp_word.i:35` | `INTEGER` | binding |
   585: | `evidence:itp:api:binding-word-type-float` | `Fontes/itp_word.i:36` | `FLOAT` | binding |
   586: | `evidence:itp:api:binding-word-type-long` | `Fontes/itp_word.i:37` | `LONG` | binding |
   587: | `evidence:itp:api:binding-word-type-double` | `Fontes/itp_word.i:38` | `DOUBLE` | binding |
   588: 
   589: ### Limitations do mapa JSON
   590: 
   591: - [fato observado] O mapa usa o checkout feat/leitura-posicional em HEAD 595fc12e; não houve diff tracked, havendo untracked de build, e worktrees/PRs alternativos não foram misturados.
   592: - [fato observado] Os .f90 em Includes/itp são saídas geradas ignoradas e ausentes do HEAD; as evidências das APIs Fortran citam os .i geradores e as regras de build, não a presença dessas saídas no HEAD.
   593: - [fato observado] Símbolos globais no arquivo sem declaração nos headers instalados não foram promovidos a public API; include guards e a macro de compatibilidade restrict também ficaram fora das constantes de domínio.
   594: - [fato observado] Iterators podem sinalizar tanto término quanto erro por NULL ou posição 0; o writer de data documenta explicitamente que NULL não distingue os dois casos.
   595: - [inferência] A hierarquia emprestada exige que data e os objetos-pai permaneçam vivos enquanto partitions, segments e iterators aninhados são usados; decorre dos ponteiros internos, não de contagem de referências.
   596: - [questão aberta] Não foi estabelecido contrato de segurança para uso concorrente do mesmo data/segment/tolerant_file, nem para alterar as globais de retry; somente a exclusão por iterator está documentada.
   597: - [questão aberta] Não foi confirmado se leituras posicionais independentes em objetos distintos são seguras em todos os caminhos, especialmente por error_count e configurações compartilhadas no processo.
   598: - [questão aberta] A menção a BaseGeof em README não foi promovida a dependency edge: o código/CMake atuais lidos não apresentaram include ou link correspondente; cabe ao dependency-analyst procurar outros artefatos de build válidos.
   599: - [questão aberta] Não se executou build nem testes neste mapeamento; exportações foram deduzidas de FILE_SET, install e fontes de binding, sem afirmar resultado de runtime.
````

## Guia completo — pyitp

**FONTE INTEGRAL:** `/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/baseline-v1/map/bibliotecas/pyitp.md`  
**SHA-256:** `ee756ba5d38a29343a080192a49eaf81767b5e8fea1eabb24ac7d80b9360242e`  
Prefixos `linha:` acrescentados; nenhuma linha da fonte foi omitida.

````markdown
     1: # Mapa arquitetural: pyitp
     2: 
     3: Canon: [02-canon.json](../../../production-cell-mapeamento/02-canon.json)
     4: 
     5: Mapa JSON correspondente: [pyitp.map.json](pyitp.map.json).
     6: 
     7: ## Identity and coverage
     8: 
     9: - [fato observado] Projeto `pyitp`, checkout `pyitp`, branch `main`, HEAD `306c1e7bed9851f319a0b9cf348a6791d6e54cc6` e root commit `d69dc55f3a55eb38c02ea7c54b1d0b349744ce01`.
    10: - [fato observado] `git status --short --branch` mostra somente `docs/resumo_técnico/` untracked e nenhum arquivo rastreado modificado. O conteúdo lido coincide com o HEAD; untracked ficou fora do escopo.
    11: - Cobertura: wrapper/manual `pyitp.py`, build/publish/container e script de integração. O mapa contém 70 entradas de public API source-visible (66 functions e 4 types), 8 módulos conceituais e 3 camadas.
    12: 
    13: ## Layers and responsibilities
    14: 
    15: - A facade Python modela dataset/trace/partition, enquanto a camada nativa externa realiza as operações ITP por nanobind (`evidence:pyitp:bindings:nanobind`, `evidence:pyitp:bindings:itp-handle`).
    16: - Leitura separa generators sequenciais/pipe/partition/gathers de consultas de metadata. Escrita separa writer global lazy de PartitionWriter explícito (`evidence:pyitp:state:work-buffer`, `evidence:pyitp:state:partition-close`).
    17: - O build é empacotamento, não compilação de pyitp: a implementação de alto nível é manual em Python; apenas `__init__.py` e `setup.py` de staging são gerados por publish.sh (`evidence:pyitp:build:pure-wheel`, `evidence:pyitp:build:exports`).
    18: 
    19: ## Public API
    20: 
    21: - Contagem mecânica: **70 entradas Python** — 66 functions e 4 types. O wheel reexporta classes e métodos equivalentes a 69 entradas; `read_all_traces` fica apenas no módulo-fonte (`evidence:pyitp:build:exports`).
    22: - As classes exportadas pelo wheel são `ItpError`, `ItpData`, `PartitionWriter` e `Trace`; as funções top-level exportadas são `merge_traces`, `stack_gather` e `summary`. Métodos/properties/protocolos `with` foram contados individualmente (`evidence:pyitp:build:exports`).
    23: - Não há SWIG nem implementação nanobind local: `_itp` é provider externo e seus símbolos não foram promovidos a exports de pyitp (`evidence:pyitp:bindings:nanobind`, `evidence:pyitp:build:bindings-loader`).
    24: - A superfície real do HEAD não inclui `traces_batched`; `stack_gather` recebe `List[Trace]` e `gathers` produz famílias, não pares `(key, family)` (`evidence:pyitp:api:function-stack-gather`, `evidence:pyitp:api:method-itp-data-gathers`).
    25: 
    26: ## Internal modules
    27: 
    28: - Todos os módulos funcionais compartilham `pyitp.py`; os ids do mapa são responsabilidades conceituais, não pacotes físicos separados (`evidence:pyitp:api:type-itp-data`).
    29: - _TracePushbackCursor é internal: sustenta lookahead de um trace e descarte de famílias abandonadas, sem entrar na public API (`evidence:pyitp:state:cursor`, `evidence:pyitp:state:gather-skip`).
    30: - Build/testes são auxiliares. O script de testes é imperativo e orientado a dado real; não altera a superfície nem prova execução deste mapa (`evidence:pyitp:scaffold:tests`).
    31: 
    32: ## Dependencies
    33: 
    34: - **pyitp → itp-bindings / itp**: a wheel gerada importa `itp_bindings`, que registra o módulo nanobind `itp`. Data/descriptor/partition/segment/iterators e helpers nativos sustentam toda I/O (`evidence:pyitp:build:bindings-loader`, `evidence:pyitp:bindings:native-read`, `evidence:pyitp:bindings:native-write`).
    35: - **pyitp → itp (libitp, por provider externo)**: os nomes nativos consumidos correspondem à C API ITP; este checkout não contém nem compila essa biblioteca, então a aresta local comprovada é Python import/symbol (`evidence:pyitp:bindings:itp-handle`, `evidence:pyitp:bindings:descriptor`).
    36: - **pyitp → NumPy**: `frombuffer`, cópias, views, stack, mean e estatísticas implementam o modelo de samples (`evidence:pyitp:state:trace-copy`, `evidence:pyitp:state:stack-buffer`).
    37: - **pyitp → Python stdlib**: generators/itertools, typing e estruturas de dados. O pacote publicado gera `install_requires` com NumPy e wheel nativo; a imagem Alpine instala libstdc++/libgcc (`evidence:pyitp:build:dependency`, `evidence:pyitp:build:container`).
    38: 
    39: ## Ownership and lifetime
    40: 
    41: - ItpData possui o handle C e fecha writer/data; descriptor é emprestado desse handle. Trace não possui descriptor e exige origem aberta para get/set_header, invariante também explicitado pela fixture de testes (`evidence:pyitp:state:data-close`, `evidence:pyitp:limits:descriptor-comment`).
    42: - PartitionWriter possui iterator/partition nativos, não o ItpData recebido. Readers liberam iterators em finally e fecham partition no caminho específico (`evidence:pyitp:state:partition-close`, `evidence:pyitp:state:partition-reader-finally`).
    43: - Samples são NumPy buffers Python; copy=False evita somente a segunda cópia NumPy, não a alocação de bytes no binding (`evidence:pyitp:state:trace-copy`, `evidence:pyitp:api:method-itp-data-traces`).
    44: - read_all_traces transfere ao caller uma lista e um dataset aberto, que deve permanecer aberto para manter os descriptors válidos e depois ser fechado pelo caller (`evidence:pyitp:state:all-traces`).
    45: 
    46: ## State and concurrency
    47: 
    48: - O estado do dataset inclui modo, pipe, partition de escopo, tamanhos e writer lazy; o close zera handles e marca `_closed` (`evidence:pyitp:state:data-fields`, `evidence:pyitp:state:data-close`).
    49: - Não há criação de threads ou locks no wrapper. O mapa não atribui thread safety a handles, descriptors, writers ou runtime externo (`evidence:pyitp:limits:no-threading`, `evidence:pyitp:bindings:nanobind`).
    50: - A forma de streaming é por generator; famílias lazy exigem consumo serial. materialize, headers, stack e read_all mudam a memória para família/segment/dataset (`evidence:pyitp:state:gather-skip`, `evidence:pyitp:io:batch-headers-memory`, `evidence:pyitp:state:stack-buffer`).
    51: - Não existe batch API de traces no HEAD. O batch físico de headers ocorre por segment através do helper, enquanto sample_stats acumula escalares (`evidence:pyitp:io:headers`, `evidence:pyitp:io:stats`).
    52: 
    53: ## Coupling and invariants
    54: 
    55: - Partitions e segments são base 1; `ACCESS_RANDOM` não é preservado no retry de pipe e a escrita é sempre sequencial (`evidence:pyitp:io:partition-index`, `evidence:pyitp:io:pipe-retry`, `evidence:pyitp:bindings:native-write`).
    56: - Gathers depende de valores contíguos: sem ordenação, uma mesma chave reaparece como famílias diferentes. Família abandonada é drenada antes do próximo grupo (`evidence:pyitp:state:gather`, `evidence:pyitp:state:gather-skip`).
    57: - A fronteira Python/C é o acoplamento central: handles e descriptors ficam inválidos ao fechar dados, e mudanças na ABI nanobind reverberam em toda a facade (`evidence:pyitp:bindings:nanobind`, `evidence:pyitp:state:data-close`).
    58: 
    59: ## Evidence and limitations
    60: 
    61: - Não houve build, import, execução de testes nem inspeção binária. O código-fonte da extensão nanobind e a wheel publicada não estão neste checkout; exports nativos, GIL e ownership interno C permanecem fora da evidência.
    62: - A working tree tem somente docs/resumo_técnico/ untracked; não há modificações rastreadas. O mapa usa os arquivos do HEAD 306c1e7bed9851f319a0b9cf348a6791d6e54cc6 e não usa os documentos untracked.
    63: - O README não descreve fielmente todo o HEAD: traces_batched está ausente; gathers devolve somente a família, não tupla (chave, família); stack_gather exige objeto com len e monta np.stack, não média incremental de iterator. As entradas do mapa seguem pyitp.py, não essas promessas.
    64: - A wheel gerada reexporta sete nomes; read_all_traces é pública no módulo-fonte mas não no __init__ gerado. A contagem de public API separa essa diferença, sem afirmar compatibilidade com versões anteriores.
    65: - Ownership dos descriptors temporários desc_copy/desc em falhas parciais de create_from/create_new não é determinável somente pelo wrapper; não foi inferido um destructor inexistente no fonte.
    66: - Não se mediu consumo de memória, desempenho, comportamento de pipe nem thread safety. Comentários sobre buffer/cópia são registrados como contrato do código, não como benchmark.
    67: 
    68: ### Catálogo de evidências deste mapa
    69: 
    70: Root commit comum: `d69dc55f3a55eb38c02ea7c54b1d0b349744ce01`; checkout: `pyitp`. Linhas e símbolos conforme o contrato `evidence.schema.json`.
    71: 
    72: | Evidence ID | Citation | Symbol | Source kind |
    73: | --- | --- | --- | --- |
    74: | `evidence:pyitp:api:function-merge-traces` | `pyitp.py:1365` | `merge_traces` | code-source |
    75: | `evidence:pyitp:api:function-read-all-traces` | `pyitp.py:1352` | `read_all_traces` | code-source |
    76: | `evidence:pyitp:api:function-stack-gather` | `pyitp.py:1400` | `stack_gather` | code-source |
    77: | `evidence:pyitp:api:function-summary` | `pyitp.py:1450` | `summary` | code-source |
    78: | `evidence:pyitp:api:method-itp-data-all-partition-trace-counts` | `pyitp.py:1207` | `all_partition_trace_counts` | code-source |
    79: | `evidence:pyitp:api:method-itp-data-close` | `pyitp.py:1318` | `close` | code-source |
    80: | `evidence:pyitp:api:method-itp-data-create-from` | `pyitp.py:361` | `create_from` | code-source |
    81: | `evidence:pyitp:api:method-itp-data-create-new` | `pyitp.py:432` | `create_new` | code-source |
    82: | `evidence:pyitp:api:method-itp-data-del` | `pyitp.py:1342` | `__del__` | code-source |
    83: | `evidence:pyitp:api:method-itp-data-descriptor` | `pyitp.py:565` | `descriptor` | code-source |
    84: | `evidence:pyitp:api:method-itp-data-dimension` | `pyitp.py:589` | `dimension` | code-source |
    85: | `evidence:pyitp:api:method-itp-data-enter` | `pyitp.py:556` | `__enter__` | code-source |
    86: | `evidence:pyitp:api:method-itp-data-exit` | `pyitp.py:559` | `__exit__` | code-source |
    87: | `evidence:pyitp:api:method-itp-data-find-global-word` | `pyitp.py:681` | `find_global_word` | code-source |
    88: | `evidence:pyitp:api:method-itp-data-find-header-word` | `pyitp.py:677` | `find_header_word` | code-source |
    89: | `evidence:pyitp:api:method-itp-data-gathers` | `pyitp.py:828` | `gathers` | code-source |
    90: | `evidence:pyitp:api:method-itp-data-get-global` | `pyitp.py:633` | `get_global` | code-source |
    91: | `evidence:pyitp:api:method-itp-data-global-word-count` | `pyitp.py:644` | `global_word_count` | code-source |
    92: | `evidence:pyitp:api:method-itp-data-global-words` | `pyitp.py:655` | `global_words` | code-source |
    93: | `evidence:pyitp:api:method-itp-data-header-min-max` | `pyitp.py:1146` | `header_min_max` | code-source |
    94: | `evidence:pyitp:api:method-itp-data-header-size` | `pyitp.py:606` | `header_size` | code-source |
    95: | `evidence:pyitp:api:method-itp-data-header-word-count` | `pyitp.py:648` | `header_word_count` | code-source |
    96: | `evidence:pyitp:api:method-itp-data-header-words` | `pyitp.py:664` | `header_words` | code-source |
    97: | `evidence:pyitp:api:method-itp-data-headers` | `pyitp.py:907` | `headers` | code-source |
    98: | `evidence:pyitp:api:method-itp-data-init` | `pyitp.py:234` | `__init__` | code-source |
    99: | `evidence:pyitp:api:method-itp-data-is-complete` | `pyitp.py:620` | `is_complete` | code-source |
   100: | `evidence:pyitp:api:method-itp-data-is-empty` | `pyitp.py:616` | `is_empty` | code-source |
   101: | `evidence:pyitp:api:method-itp-data-is-pipe` | `pyitp.py:594` | `is_pipe` | code-source |
   102: | `evidence:pyitp:api:method-itp-data-mode` | `pyitp.py:574` | `mode` | code-source |
   103: | `evidence:pyitp:api:method-itp-data-new-trace` | `pyitp.py:1271` | `new_trace` | code-source |
   104: | `evidence:pyitp:api:method-itp-data-num-partitions` | `pyitp.py:599` | `num_partitions` | code-source |
   105: | `evidence:pyitp:api:method-itp-data-num-samples` | `pyitp.py:579` | `num_samples` | code-source |
   106: | `evidence:pyitp:api:method-itp-data-open-read` | `pyitp.py:252` | `open_read` | code-source |
   107: | `evidence:pyitp:api:method-itp-data-open-read-partition` | `pyitp.py:332` | `open_read_partition` | code-source |
   108: | `evidence:pyitp:api:method-itp-data-partition-trace-count` | `pyitp.py:1062` | `partition_trace_count` | code-source |
   109: | `evidence:pyitp:api:method-itp-data-partition-traces` | `pyitp.py:789` | `partition_traces` | code-source |
   110: | `evidence:pyitp:api:method-itp-data-partition-writer` | `pyitp.py:1284` | `partition_writer` | code-source |
   111: | `evidence:pyitp:api:method-itp-data-path` | `pyitp.py:570` | `path` | code-source |
   112: | `evidence:pyitp:api:method-itp-data-pipe-traces` | `pyitp.py:754` | `pipe_traces` | code-source |
   113: | `evidence:pyitp:api:method-itp-data-read-trace-count` | `pyitp.py:1051` | `read_trace_count` | code-source |
   114: | `evidence:pyitp:api:method-itp-data-repr` | `pyitp.py:1338` | `__repr__` | code-source |
   115: | `evidence:pyitp:api:method-itp-data-revision` | `pyitp.py:628` | `revision` | code-source |
   116: | `evidence:pyitp:api:method-itp-data-sample-min-max` | `pyitp.py:1081` | `sample_min_max` | code-source |
   117: | `evidence:pyitp:api:method-itp-data-sample-rate` | `pyitp.py:584` | `sample_rate` | code-source |
   118: | `evidence:pyitp:api:method-itp-data-sample-stats` | `pyitp.py:982` | `sample_stats` | code-source |
   119: | `evidence:pyitp:api:method-itp-data-samples-size` | `pyitp.py:611` | `samples_size` | code-source |
   120: | `evidence:pyitp:api:method-itp-data-set-global` | `pyitp.py:637` | `set_global` | code-source |
   121: | `evidence:pyitp:api:method-itp-data-sort-word-count` | `pyitp.py:652` | `sort_word_count` | code-source |
   122: | `evidence:pyitp:api:method-itp-data-sort-words` | `pyitp.py:673` | `sort_words` | code-source |
   123: | `evidence:pyitp:api:method-itp-data-traces` | `pyitp.py:698` | `traces` | code-source |
   124: | `evidence:pyitp:api:method-itp-data-version` | `pyitp.py:624` | `version` | code-source |
   125: | `evidence:pyitp:api:method-itp-data-write-trace` | `pyitp.py:1251` | `write_trace` | code-source |
   126: | `evidence:pyitp:api:method-partition-writer-close` | `pyitp.py:149` | `close` | code-source |
   127: | `evidence:pyitp:api:method-partition-writer-enter` | `pyitp.py:173` | `__enter__` | code-source |
   128: | `evidence:pyitp:api:method-partition-writer-exit` | `pyitp.py:176` | `__exit__` | code-source |
   129: | `evidence:pyitp:api:method-partition-writer-init` | `pyitp.py:118` | `__init__` | code-source |
   130: | `evidence:pyitp:api:method-partition-writer-is-full` | `pyitp.py:145` | `is_full` | code-source |
   131: | `evidence:pyitp:api:method-partition-writer-repr` | `pyitp.py:179` | `__repr__` | code-source |
   132: | `evidence:pyitp:api:method-partition-writer-write-trace` | `pyitp.py:135` | `write_trace` | code-source |
   133: | `evidence:pyitp:api:method-trace-get-header` | `pyitp.py:61` | `get_header` | code-source |
   134: | `evidence:pyitp:api:method-trace-header-bytes` | `pyitp.py:77` | `header_bytes` | code-source |
   135: | `evidence:pyitp:api:method-trace-init` | `pyitp.py:53` | `__init__` | code-source |
   136: | `evidence:pyitp:api:method-trace-num-samples` | `pyitp.py:87` | `num_samples` | code-source |
   137: | `evidence:pyitp:api:method-trace-repr` | `pyitp.py:90` | `__repr__` | code-source |
   138: | `evidence:pyitp:api:method-trace-samples-bytes` | `pyitp.py:82` | `samples_bytes` | code-source |
   139: | `evidence:pyitp:api:method-trace-set-header` | `pyitp.py:68` | `set_header` | code-source |
   140: | `evidence:pyitp:api:type-itp-data` | `pyitp.py:224` | `ItpData` | code-source |
   141: | `evidence:pyitp:api:type-itp-error` | `pyitp.py:36` | `ItpError` | code-source |
   142: | `evidence:pyitp:api:type-partition-writer` | `pyitp.py:97` | `PartitionWriter` | code-source |
   143: | `evidence:pyitp:api:type-trace` | `pyitp.py:44` | `Trace` | code-source |
   144: | `evidence:pyitp:bindings:descriptor` | `pyitp.py:322` | `itp_data_get_descriptor` | binding |
   145: | `evidence:pyitp:bindings:itp-handle` | `pyitp.py:304` | `itp_data_open` | binding |
   146: | `evidence:pyitp:bindings:nanobind` | `pyitp.py:30` | `itp` | binding |
   147: | `evidence:pyitp:bindings:native-read` | `pyitp.py:743` | `helper_data_read_trace` | binding |
   148: | `evidence:pyitp:bindings:native-write` | `pyitp.py:1268` | `helper_data_write_trace` | binding |
   149: | `evidence:pyitp:build:bindings-loader` | `publish.sh:104` | `itp_bindings` | build |
   150: | `evidence:pyitp:build:container` | `pyitp.def:1` | null | build |
   151: | `evidence:pyitp:build:dependency` | `publish.sh:127` | `python_requires` | build |
   152: | `evidence:pyitp:build:development-python` | `build.sh:55` | `PYVER` | build |
   153: | `evidence:pyitp:build:exports` | `publish.sh:107` | `from pyitp._pyitp import` | build |
   154: | `evidence:pyitp:build:pure-wheel` | `publish.sh:120` | `setup` | build |
   155: | `evidence:pyitp:errors:access` | `pyitp.py:289` | `ValueError` | code-source |
   156: | `evidence:pyitp:errors:close-finally` | `pyitp.py:1332` | `finally` | code-source |
   157: | `evidence:pyitp:errors:type` | `pyitp.py:36` | `ItpError` | code-source |
   158: | `evidence:pyitp:io:batch-headers-memory` | `pyitp.py:970` | `flat` | code-source |
   159: | `evidence:pyitp:io:headers` | `pyitp.py:968` | `helper_segment_read_all_headers` | code-source |
   160: | `evidence:pyitp:io:minmax` | `pyitp.py:1125` | `helper_partition_sample_min_max` | code-source |
   161: | `evidence:pyitp:io:partition-index` | `pyitp.py:789` | `partition` | code-source |
   162: | `evidence:pyitp:io:pipe-read` | `pyitp.py:780` | `helper_pipe_read_trace` | code-source |
   163: | `evidence:pyitp:io:pipe-retry` | `pyitp.py:311` | `retry_access` | code-source |
   164: | `evidence:pyitp:io:pipe-write` | `pyitp.py:1264` | `helper_pipe_write_trace` | code-source |
   165: | `evidence:pyitp:io:read-access` | `pyitp.py:287` | `ACCESS_SEQUENTIAL` | code-source |
   166: | `evidence:pyitp:io:stats` | `pyitp.py:1027` | `trace` | code-source |
   167: | `evidence:pyitp:limits:descriptor-comment` | `teste_pyitp.py:408` | `inp_ref` | code-source |
   168: | `evidence:pyitp:limits:no-threading` | `pyitp.py:22` | null | code-source |
   169: | `evidence:pyitp:scaffold:tests` | `teste_pyitp.py:16` | `sys.argv` | code-source |
   170: | `evidence:pyitp:state:all-traces` | `pyitp.py:1352` | `read_all_traces` | code-source |
   171: | `evidence:pyitp:state:cursor` | `pyitp.py:184` | `_TracePushbackCursor` | code-source |
   172: | `evidence:pyitp:state:data-close` | `pyitp.py:1318` | `close` | code-source |
   173: | `evidence:pyitp:state:data-fields` | `pyitp.py:234` | `__init__` | code-source |
   174: | `evidence:pyitp:state:gather` | `pyitp.py:871` | `cursor` | code-source |
   175: | `evidence:pyitp:state:gather-skip` | `pyitp.py:890` | `skip_value` | code-source |
   176: | `evidence:pyitp:state:partition-close` | `pyitp.py:149` | `close` | code-source |
   177: | `evidence:pyitp:state:partition-reader-finally` | `pyitp.py:824` | `finally` | code-source |
   178: | `evidence:pyitp:state:partition-writer` | `pyitp.py:118` | `__init__` | code-source |
   179: | `evidence:pyitp:state:reader-finally` | `pyitp.py:738` | `itp_data_trace_reader_iter_new` | code-source |
   180: | `evidence:pyitp:state:stack-buffer` | `pyitp.py:1441` | `np.stack` | code-source |
   181: | `evidence:pyitp:state:trace-copy` | `pyitp.py:747` | `np.frombuffer` | code-source |
   182: | `evidence:pyitp:state:trace-descriptor` | `pyitp.py:750` | `Trace` | code-source |
   183: | `evidence:pyitp:state:trace-fields` | `pyitp.py:51` | `__slots__` | code-source |
   184: | `evidence:pyitp:state:work-buffer` | `pyitp.py:1233` | `_ensure_writer` | code-source |
````

## Guia completo — sai_itp

**FONTE INTEGRAL:** `/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/baseline-v1/map/bibliotecas/sai_itp.md`  
**SHA-256:** `bf484beab7f14541157528fe7514c7f73a958b1425d8f4c9f46cb86417fe207c`  
Prefixos `linha:` acrescentados; nenhuma linha da fonte foi omitida.

````markdown
     1: # Mapa arquitetural: sai_itp
     2: 
     3: Canon: [02-canon.json](../../../production-cell-mapeamento/02-canon.json)
     4: 
     5: Mapa JSON correspondente: [sai_itp.map.json](sai_itp.map.json).
     6: 
     7: ## Identity and coverage
     8: 
     9: - [fato observado] Projeto `sai_itp`, checkout `sai_itp`, branch `feature/reorder-engine`, HEAD `a7c24873ec5182cb400f757c68168ea1a5daaac6` e root commit `c68847ade5270e586db7718a68e78d6cb5ef7492`.
    10: - [fato observado] A working tree contém quatro arquivos rastreados modificados e `Obj/` untracked. O mapa usa somente `git archive` do HEAD; não usa a working tree nem o diretório de objetos.
    11: - Escopo excluído explicitamente: `Comum/sai_itp.c`, `Comum/sai_itp.h`, `Websintesi/Fontes/sai_itp.c` e `Testes/val_reorder_engine.c` na versão da working tree. O diff total observado é de 419 inserções e 13 remoções.
    12: - Cobertura do HEAD: um public header, quatro fontes C de produção entre Comum/frontends/metadados, 7 módulos e quatro camadas. O motor estagiado citado aqui já existe no HEAD.
    13: 
    14: ## Layers and responsibilities
    15: 
    16: - A biblioteca Comum valida/remove saída, grava e indexa traces, gerencia parallel feed e produz layout (`evidence:sai_itp:filesystem:check`, `evidence:sai_itp:write`, `evidence:sai_itp:layout`).
    17: - WebSintesi oferece escrita simples ou ordenada e coordena o motor estagiado por leitura sequencial + escrita posicional (`evidence:sai_itp:web:write-loop`, `evidence:sai_itp:web:reorder`).
    18: - Promax converte traces e headers, escreve por partition e pode gerar grid do database ou dos traces (`evidence:sai_itp:promax:conversion`, `evidence:sai_itp:promax:grid`).
    19: 
    20: ## Public API
    21: 
    22: - Contagem mecânica do mapa: **11 entradas** — 7 functions, 1 type, 1 constant, 2 binding entry points, todos C.
    23: - Os 9 itens C compartilhados vêm exclusivamente de `Comum/sai_itp.h`; `FUNCAO_WS` e `socket_tool_c` são bindings separados dos dois frontends (`evidence:sai_itp:public:header`, `evidence:sai_itp:web:entry`, `evidence:sai_itp:promax:entry`).
    24: - Funções globais sem esse header — por exemplo helpers exclusivos dos frontends — e globais tgproj não contam como public API (`evidence:sai_itp:metadata:globals`, `evidence:sai_itp:promax:entry`).
    25: - O ctx é o único tipo opaco da shared API. `sai_itp_feed` já está no HEAD e desacopla indexação da escrita; seu record é explicitamente base 1 (`evidence:sai_itp:public:ctx`, `evidence:sai_itp:feed`).
    26: 
    27: ## Internal modules
    28: 
    29: - `indexing-feed` contém o estado principal: serial `uitp_indexer_add` ou batch pendente alimentado por `uitp_indexer_feed_trace` (`evidence:sai_itp:feed`, `evidence:sai_itp:ctx:flush`).
    30: - `reorder-output` pertence ao frontend e não à biblioteca estática: usa index iterator, mapa fwd e tupi_reorder_writer (`evidence:sai_itp:web:iterator`, `evidence:sai_itp:web:writer-open`).
    31: - Os demais helpers globais dos frontends permanecem internal modules porque não há declaração pública compartilhada correspondente (`evidence:sai_itp:web:global`, `evidence:sai_itp:promax:grid`).
    32: 
    33: ## Dependencies
    34: 
    35: - **sai_itp → tupi**: tipos públicos e symbols de escrita, headers, layout e reorder; WebSintesi e Promax ligam `-ltupi` (`evidence:sai_itp:public:tupi-include`, `evidence:sai_itp:write`, `evidence:sai_itp:layout`, `evidence:sai_itp:build:web-libs`, `evidence:sai_itp:build:promax-libs`).
    36: - **sai_itp → uitp_indexer**: criação/add/feed/finish e index iterators, com link declarado nos dois frontends (`evidence:sai_itp:ctx:create`, `evidence:sai_itp:ctx:flush`, `evidence:sai_itp:web:iterator`).
    37: - **sai_itp → xtplib_c**: tipos e open/destroy em layout, spill configuration e links `-lxtplib_c` (`evidence:sai_itp:layout`, `evidence:sai_itp:spill:set`, `evidence:sai_itp:build:web-libs`).
    38: - **sai_itp → itp**: o link é explícito e o frontend usa default_words; Promax também usa itp/descriptor. Não se inventa include edge para Comum além das dependências reais (`evidence:sai_itp:web:itp-include`, `evidence:sai_itp:promax:itp-include`, `evidence:sai_itp:build:web-libs`, `evidence:sai_itp:build:promax-libs`).
    39: - **sai_itp → adaptador_itp**: Comum chama aip_print/aip_fatal_error e os links WebSintesi/Promax declaram `-ladaptador_itp` (`evidence:sai_itp:filesystem:check`, `evidence:sai_itp:build:web-libs`, `evidence:sai_itp:build:promax-libs`).
    40: - **sai_itp → runtime WebSintesi/Promax/grid/BaseGeof**: entry points e symbols dos frontends mais flags de build. Arestas de include/link/symbol devem ser mantidas separadas pelo dependency-analyst (`evidence:sai_itp:web:entry`, `evidence:sai_itp:promax:conversion`, `evidence:sai_itp:promax:grid`).
    41: - **sai_itp → OpenMP/POSIX**: pragma no batch e filesystem por access/stat/nftw/remove/unlink (`evidence:sai_itp:build:openmp`, `evidence:sai_itp:filesystem:remove`).
    42: 
    43: ## Ownership and lifetime
    44: 
    45: - `sai_itp_indexer` cria o contexto e toma ownership do indexer e dos arrays que aloca; `sai_itp_indexer_finish` é o único destructor composto e aceita NULL (`evidence:sai_itp:ctx:create`, `evidence:sai_itp:ctx:destroy`).
    46: - O batch copia `trace->header.values` e a posição para slots próprios antes do trace do caller ser reciclado. Cada header de slot tem new/delete correspondente (`evidence:sai_itp:ctx:alloc`, `evidence:sai_itp:feed`, `evidence:sai_itp:ctx:destroy`).
    47: - `pending_itp_data_out` é referência emprestada; o caller precisa manter o handle vivo até o flush/finish. O ctx não chama close/delete nesse handle (`evidence:sai_itp:ctx:fields`, `evidence:sai_itp:ctx:destroy`).
    48: - O reorder writer tem par open/close próprio. `XTP_Data` em layout tem open/destroy local; nenhum desses objetos é transferido ao ctx (`evidence:sai_itp:web:writer-close`, `evidence:sai_itp:layout`).
    49: 
    50: ## State and concurrency
    51: 
    52: - O ctx guarda partition atual, feeding, capacidade do round, arrays e contagem pendente. Quando enche ou finaliza, flush alimenta o provider e zera pending_count (`evidence:sai_itp:ctx:fields`, `evidence:sai_itp:ctx:flush`).
    53: - O batch não contém o laço de leitura: os frontends alimentam traces serialmente; a região OpenMP processa os headers já copiados. `num_threads` é pedido ao runtime (`evidence:sai_itp:feed`, `evidence:sai_itp:ctx:flush`).
    54: - O flush compartilha `pending_itp_data_out` entre chamadas feed_trace e não declara disciplina de thread safety para uso simultâneo do mesmo ctx. A composição depende do contrato do provider e fica not established localmente (`evidence:sai_itp:ctx:flush`).
    55: - Mudança de partition fecha feed e passa definitivamente ao caminho serial. Paralelismo por partitions ocorre fora do ctx, por invocações WebSintesi/Promax distintas (`evidence:sai_itp:feed:partition`, `evidence:sai_itp:web:partition`, `evidence:sai_itp:promax:rank`).
    56: - `SAI_ITP_INDEX_THREADS` e o override de spill alteram estratégia/estado global; `number_chaves_max` é global const interno do frontend (`evidence:sai_itp:threads`, `evidence:sai_itp:spill:set`, `evidence:sai_itp:web:global`).
    57: 
    58: ## Coupling and invariants
    59: 
    60: - `sai_itp_write` preserva write-then-index e posição atual; `sai_itp_feed` permite que o reorder engine informe a posição lógica fwd[p]+1 sem uma segunda escrita (`evidence:sai_itp:write`, `evidence:sai_itp:web:feed-position`).
    61: - O motor estagiado só fecha com sucesso quando o writer fecha a saída completa; o índice é finalizado depois do writer (`evidence:sai_itp:web:writer-close`).
    62: - A escalabilidade por partitions e o parallel feed são mecanismos diferentes: o primeiro usa invocações independentes; o segundo usa OpenMP dentro de um ctx. Não se combina uma garantia de segurança entre eles (`evidence:sai_itp:web:no-sort`, `evidence:sai_itp:ctx:flush`).
    63: - A validação de diretório não remove nada por si só; os fluxos chamam remove_dir apenas fora do modo paralelo para reutilizar a saída por partitions (`evidence:sai_itp:filesystem:check`, `evidence:sai_itp:web:remove-output`).
    64: 
    65: ## Evidence and limitations
    66: 
    67: - **Fato observado**: o conteúdo arquitetural vem somente do HEAD arquivado. **Inferência**: a exigência de manter handles vivos deriva dos ponteiros emprestados e dos pares de cleanup.
    68: - Não houve build, testes nem nm. A conclusão de exportação usa o header consumido e os links, não uma symbol table.
    69: - O reorder engine descrito pertence ao HEAD; as 419 inserções e 13 remoções posteriores na working tree permanecem fora do escopo e não foram classificadas arquiteturalmente.
    70: - Não se mediu número real de workers, equivalência de índices, ordenação do output ou desempenho. Comentários e números existentes no código não são evidência de execução deste trabalho.
    71: - Thread safety fica **not established** para o mesmo ctx/handle e para configuração global; paralelismo multi-partition via feed não acontece após a primeira troca de partition (`evidence:sai_itp:feed:partition`).
    72: 
    73: ### Catálogo de evidências deste mapa
    74: 
    75: Root commit comum: `c68847ade5270e586db7718a68e78d6cb5ef7492`; checkout: `sai_itp`. Linhas e símbolos conforme o contrato `evidence.schema.json`.
    76: 
    77: | Evidence ID | Citation | Symbol | Source kind |
    78: | --- | --- | --- | --- |
    79: | `evidence:sai_itp:build:archive` | `Comum/Makefile:77` | `PRODUTO` | build |
    80: | `evidence:sai_itp:build:sources` | `Comum/tgmake_usr_gera.sh:25` | `USR_SRC_CC` | build |
    81: | `evidence:sai_itp:build:openmp` | `Comum/tgmake_usr_fs_set_ambiente.sh:29` | `TGMAKE_CCFLAGS` | build |
    82: | `evidence:sai_itp:build:web-libs` | `Websintesi/Fontes/tgmake_usr_set_ambiente.sh:18` | `USR_LIBS` | build |
    83: | `evidence:sai_itp:build:promax-libs` | `Promax/Makefile:33` | `lista_libs` | build |
    84: | `evidence:sai_itp:public:header` | `Comum/sai_itp.h:20` | `check_itp_directory` | code-header |
    85: | `evidence:sai_itp:public:tupi-include` | `Comum/sai_itp.h:11` | null | code-header |
    86: | `evidence:sai_itp:public:uitp-include` | `Comum/sai_itp.h:12` | null | code-header |
    87: | `evidence:sai_itp:public:ctx` | `Comum/sai_itp.h:27` | `sai_itp_indexer_ctx` | code-header |
    88: | `evidence:sai_itp:ctx:fields` | `Comum/sai_itp.c:106` | `sai_itp_indexer_ctx` | code-source |
    89: | `evidence:sai_itp:ctx:create` | `Comum/sai_itp.c:258` | `sai_itp_indexer` | code-source |
    90: | `evidence:sai_itp:ctx:destroy` | `Comum/sai_itp.c:228` | `sai_itp_indexer_finish` | code-source |
    91: | `evidence:sai_itp:ctx:alloc` | `Comum/sai_itp.c:172` | `sai_itp_alloc_pending` | code-source |
    92: | `evidence:sai_itp:ctx:flush` | `Comum/sai_itp.c:197` | `sai_itp_flush_pending` | code-source |
    93: | `evidence:sai_itp:write` | `Comum/sai_itp.c:412` | `sai_itp_write` | code-source |
    94: | `evidence:sai_itp:feed` | `Comum/sai_itp.c:430` | `sai_itp_feed` | code-source |
    95: | `evidence:sai_itp:feed:partition` | `Comum/sai_itp.c:441` | `sai_itp_feed` | code-source |
    96: | `evidence:sai_itp:threads` | `Comum/sai_itp.c:125` | `sai_itp_index_thread_count` | code-source |
    97: | `evidence:sai_itp:spill:env` | `Comum/sai_itp.c:156` | `sai_itp_spill_buffer_bytes_override` | code-source |
    98: | `evidence:sai_itp:spill:set` | `Comum/sai_itp.c:324` | `xtp_set_spill_buffer_bytes` | code-source |
    99: | `evidence:sai_itp:filesystem:check` | `Comum/sai_itp.c:37` | `check_itp_directory` | code-source |
   100: | `evidence:sai_itp:filesystem:remove` | `Comum/sai_itp.c:87` | `remove_dir` | code-source |
   101: | `evidence:sai_itp:layout` | `Comum/sai_itp.c:364` | `tupi_fill_layout` | code-source |
   102: | `evidence:sai_itp:web:entry` | `Websintesi/Fontes/sai_itp.c:51` | `FUNCAO_WS` | code-source |
   103: | `evidence:sai_itp:web:params` | `Websintesi/Fontes/sai_itp.c:173` | `FLAG_EXEC_PARALLEL` | code-source |
   104: | `evidence:sai_itp:web:partition` | `Websintesi/Fontes/sai_itp.c:177` | `flag_exec_parallel` | code-source |
   105: | `evidence:sai_itp:web:no-sort` | `Websintesi/Fontes/sai_itp.c:228` | `flag_exec_parallel` | code-source |
   106: | `evidence:sai_itp:web:remove-output` | `Websintesi/Fontes/sai_itp.c:364` | `flag_exec_parallel` | code-source |
   107: | `evidence:sai_itp:web:write-loop` | `Websintesi/Fontes/sai_itp.c:560` | `tupi_has_next_trace` | code-source |
   108: | `evidence:sai_itp:web:reorder` | `Websintesi/Fontes/sai_itp.c:632` | `flag_sort_engine` | code-source |
   109: | `evidence:sai_itp:web:iterator` | `Websintesi/Fontes/sai_itp.c:645` | `uitp_indexed_iterator_init` | code-source |
   110: | `evidence:sai_itp:web:writer-open` | `Websintesi/Fontes/sai_itp.c:670` | `tupi_reorder_writer_open_sorted` | code-source |
   111: | `evidence:sai_itp:web:writer-write` | `Websintesi/Fontes/sai_itp.c:704` | `tupi_reorder_writer_write` | code-source |
   112: | `evidence:sai_itp:web:feed-position` | `Websintesi/Fontes/sai_itp.c:709` | `sai_itp_feed` | code-source |
   113: | `evidence:sai_itp:web:writer-close` | `Websintesi/Fontes/sai_itp.c:715` | `tupi_reorder_writer_close` | code-source |
   114: | `evidence:sai_itp:promax:entry` | `Promax/sai.c:133` | `socket_tool_c` | code-source |
   115: | `evidence:sai_itp:promax:conversion` | `Promax/sai.c:210` | `itp_conv_cria_ctx` | code-source |
   116: | `evidence:sai_itp:promax:partition` | `Promax/sai.c:185` | `flag_paralelismo` | code-source |
   117: | `evidence:sai_itp:promax:rank` | `Promax/sai.c:194` | `PMI_RANK` | code-source |
   118: | `evidence:sai_itp:promax:grid` | `Promax/sai.c:35` | `gera_grid_database` | code-source |
   119: | `evidence:sai_itp:promax:write` | `Promax/sai.c:280` | `stGetTrace` | code-source |
   120: | `evidence:sai_itp:metadata:globals` | `Comum/tgproj_constantes.c:21` | `tgproj_projeto` | code-source |
   121: | `evidence:sai_itp:web:global` | `Websintesi/Fontes/sai_itp.c:30` | `number_chaves_max` | code-source |
   122: | `evidence:sai_itp:web:itp-include` | `Websintesi/Fontes/sai_itp.c:24` | null | code-source |
   123: | `evidence:sai_itp:promax:itp-include` | `Promax/sai.c:20` | null | code-source |
   124: | `evidence:sai_itp:api:constant-max-str-len` | `Comum/sai_itp.h:14` | `MAX_STR_LEN` | code-header |
   125: | `evidence:sai_itp:api:function-check-itp-directory` | `Comum/sai_itp.h:20` | `check_itp_directory` | code-header |
   126: | `evidence:sai_itp:api:function-remove-dir` | `Comum/sai_itp.h:22` | `remove_dir` | code-header |
   127: | `evidence:sai_itp:api:type-indexer-ctx` | `Comum/sai_itp.h:27` | `sai_itp_indexer_ctx` | code-header |
   128: | `evidence:sai_itp:api:function-indexer` | `Comum/sai_itp.h:29` | `sai_itp_indexer` | code-header |
   129: | `evidence:sai_itp:api:function-write` | `Comum/sai_itp.h:31` | `sai_itp_write` | code-header |
   130: | `evidence:sai_itp:api:function-feed` | `Comum/sai_itp.h:38` | `sai_itp_feed` | code-header |
   131: | `evidence:sai_itp:api:function-indexer-finish` | `Comum/sai_itp.h:44` | `sai_itp_indexer_finish` | code-header |
   132: | `evidence:sai_itp:api:function-fill-layout` | `Comum/sai_itp.h:46` | `tupi_fill_layout` | code-header |
   133: | `evidence:sai_itp:api:binding-websintesi-entry` | `Websintesi/Fontes/sai_itp.c:51` | `FUNCAO_WS` | code-source |
   134: | `evidence:sai_itp:api:binding-promax-entry` | `Promax/sai.c:133` | `socket_tool_c` | code-source |
````

## Guia completo — templates

**FONTE INTEGRAL:** `/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/baseline-v1/map/bibliotecas/templates.md`  
**SHA-256:** `bde8ce173d131e10915c7fbde4f335e3e2957e99002565fb5d5425532fe06260`  
Prefixos `linha:` acrescentados; nenhuma linha da fonte foi omitida.

````markdown
     1: # Mapa arquitetural: templates
     2: 
     3: Canon: [02-canon.json](../../../production-cell-mapeamento/02-canon.json)
     4: 
     5: Mapa JSON correspondente: [templates.map.json](templates.map.json).
     6: 
     7: ## Identity and coverage
     8: 
     9: - [fato observado] Projeto `templates`, checkout `templates`, branch `master`, HEAD `888a07903ba3a369ef0928036ebb19a4114fd0d2` e root commit `afe59b9320a94eeb9f6c72ab2594d5da451a83e8`; o branch está 47 commits atrás de origin/master.
    10: - [fato observado] Há somente `docs/resumo_técnico/` e `obs_u4w7.md` untracked e nenhuma alteração rastreada. Esses arquivos não foram usados; a leitura é do HEAD local.
    11: - Cobertura: 21 headers autorais + CLI11 vendored, 13 implementações C++, tgmake/pkg-config, newproj e exemplos. São 14 módulos, 5 camadas e 211 entradas C++ (175 functions, 24 types e 12 constants).
    12: 
    13: ## Layers and responsibilities
    14: 
    15: - A biblioteca implementa extension contracts para Function/Parameters/I/O/Environment, estratégias Tupi de I/O e execução local/remota; não é apenas um conjunto de templates textuais (`evidence:templates:api:type-base-function`, `evidence:templates:io:read-process-write`, `evidence:templates:dep:libengine-create`).
    16: - LocalEnvironment executa o laço serial. BaseParallelEnvironment distribui works por LibEngine (alias default) ou Work Queue, podendo sobrepor leitura/escrita com std::thread (`evidence:templates:bindings:default-environment`, `evidence:templates:thread:write-overlap`).
    17: - Exemplos e newproj são camada de consumo/scaffolding: os 13 .cpp de src formam a biblioteca, enquanto newproj copia modelos e placeholders (`evidence:templates:build:sources`, `evidence:templates:scaffold:newproj-copy`).
    18: 
    19: ## Public API
    20: 
    21: - Contagem mecânica: **211 entradas C++** — 175 functions, 24 types e 12 constants, extraídas dos 21 headers autorais; CLI11 não é contada como API autoral (`evidence:templates:headers:public-root`, `evidence:templates:dep:cli11`).
    22: - A superfície é C++: classes públicas, constructors/destructors/methods públicos, macros/enums e dez funções tupiUtils. Campos públicos estão no modelo de state; métodos protected não foram promovidos a public API (`evidence:templates:bindings:cpp-abi`).
    23: - Não há superfície C/Fortran/SWIG autoral. A regra build suporta Fortran genericamente, mas o manifesto de src não encontra arquivos dessas linguagens (`evidence:templates:build:no-fortran`, `evidence:templates:build:sources`).
    24: - ParallelEnvironment é alias de ParallelEnvironmentLibEngine por macro; ParallelEnvironmentWorkQueue é alternativa pública, com work_queue tipado C incluído via extern "C" (`evidence:templates:api:type-parallel-environment-alias`, `evidence:templates:bindings:workqueue-c`).
    25: 
    26: ## Internal modules
    27: 
    28: - BaseReaderWriterTupi centraliza handles/traces e transfer; BaseReaderWriterIndexedTupi adiciona words/indexer e as três strategies refinam trace, gather e random gather (`evidence:templates:state:rw-fields`, `evidence:templates:state:indexer-fields`).
    29: - IOSeismicFunction possui os vectors de readers/writers, enquanto environments mantêm refs de IO/Function e controlam works/tempdir/progresso (`evidence:templates:state:io-close`, `evidence:templates:state:env-fields`).
    30: - CLI11.hpp é vendored, newproj copia modelos e exemplos contêm algoritmos manuais do consumidor. Nenhum desses arquivos entra no archive por estar fora de src (`evidence:templates:dep:cli11`, `evidence:templates:scaffold:example-manual`, `evidence:templates:build:sources`).
    31: 
    32: ## Dependencies
    33: 
    34: - **templates → tupi / itp**: includes públicos e implementações usam data/traces/layout/open/read/write/pipe/config/descriptor; são dependências efetivas por include e symbol, não inferidas do nome do diretório (`evidence:templates:dep:tupi-include`, `evidence:templates:dep:tupi-symbol`, `evidence:templates:dep:itp-symbol`).
    35: - **templates → uitp_indexer / xtplib_c**: words/indexer/iterators e init/add/finish aparecem na I/O indexada; xtp_open/get_word_values alimenta logical works. Requires declara somente uitp_indexer entre os dois (`evidence:templates:dep:indexer-symbol`, `evidence:templates:dep:xtp-symbol`, `evidence:templates:build:pc-requires`).
    36: - **templates → LibEngine / CCTools Work Queue**: elr.h cria/destrói paralelismo e manager/worker no backend default; cctools/work_queue.h cria tasks/workers no alternativo (`evidence:templates:dep:libengine-create`, `evidence:templates:dep:workqueue-create`).
    37: - **templates → grid / BaseGeof / adaptador_itp**: grid types/leitura, bsg logging/errors e AIP_PLATFORM/PLAT_* cruzam a public API e o fluxo (`evidence:templates:dep:grid-symbol`, `evidence:templates:dep:bsg`, `evidence:templates:dep:adaptador`).
    38: - **templates → Boost.Filesystem / vendored CLI11 / POSIX+threads+OpenMP**: filesystem, parser de parâmetros, unistd/popen/filesystem, std::thread e critical sustentam implementação e ABI (`evidence:templates:dep:boost`, `evidence:templates:dep:cli11`, `evidence:templates:thread:omp-critical`).
    39: 
    40: ## Ownership and lifetime
    41: 
    42: - ReaderWriter possui `tupi_data` e todos os `tupi_trace*` de traces, destruídos em close/clean_traces. IOSeismicFunction possui os readers/writers dos vetores; ref_reader é alias de um input sem delete próprio (`evidence:templates:state:rw-cleanup`, `evidence:templates:state:io-close`, `evidence:templates:state:ref-alias`).
    43: - Indexer/iterators são membros e têm finish explícito; gather aux_trace muda de owner ao entrar em traces e herdou o mesmo cleanup (`evidence:templates:state:indexer-close`, `evidence:templates:state:gather-aux`).
    44: - BaseParallelEnvironment tem `delete(tp)` comentado no close comum, destructor base não chama close e WorkQueue usa detached launch thread. Esses lifetimes permanecem acoplamento explícito, não RAII generalizado (`evidence:templates:state:env-close`, `evidence:templates:thread:wq-detach`).
    45: 
    46: ## State and concurrency
    47: 
    48: - O estado inclui posição física/lógica, words/indexer, traces, remote work/resources, CLI params, progress files e runtime provider. Exposição pública desses campos faz parte da ABI C++ (`evidence:templates:state:rw-fields`, `evidence:templates:state:env-fields`).
    49: - BaseParallelEnvironment sobrepõe escrita da task anterior à leitura/processamento seguinte, mas junta a thread antes do próximo do_task e no fim. Remote output tem thread joined; WorkQueue launch é detached (`evidence:templates:thread:write-overlap`, `evidence:templates:thread:write-join`, `evidence:templates:thread:wq-detach`).
    50: - RandomGather protege somente iterator_init com omp critical. Não se conclui thread safety de state mutável ou providers; múltiplos processos remotos e arquivos são também mecanismos de paralelismo (`evidence:templates:thread:omp-critical`, `evidence:templates:dep:libengine-create`).
    51: 
    52: ## Coupling and invariants
    53: 
    54: - part=0 significa todo o dado no contrato base e abre partition física 1; logical parts podem ser fatias de uniques/XTP values, não necessariamente diretórios físicos (`evidence:templates:io:physical-partition`, `evidence:templates:io:unique-flat-range`).
    55: - Indexação de saída é write-then-index por trace e não ocorre em pipe. Gather agrupa por valores contíguos/iterator, e logical works usam produto cartesiano de unique values (`evidence:templates:io:index-write`, `evidence:templates:io:gather-read`, `evidence:templates:io:unique-flat-range`).
    56: - A lista Requires não descreve sozinha a ABI: tupi/itp/xtp/WorkQueue/Boost são comprovados por código e precisam permanecer arestas separadas no grafo (`evidence:templates:build:pc-requires`, `evidence:templates:dep:xtp-symbol`, `evidence:templates:dep:workqueue-header`).
    57: 
    58: ## Evidence and limitations
    59: 
    60: - Não houve build, testes, nm nem inspeção de libtemplates.a: não existe diretório lib/ neste checkout. Exportação ABI decorre de lib.inc/includes, -ltemplates e definições/declarações C++; não se mediu symbol table nem compatibilidade binária.
    61: - A working tree tem docs/resumo_técnico/ e obs_u4w7.md untracked, e master está 47 commits atrás de origin/master. Não há modificações rastreadas. O mapa descreve somente o HEAD 888a07903ba3a369ef0928036ebb19a4114fd0d2, sem consultar a rede nem as revisões posteriores.
    62: - As 13 fontes C++ de src foram lidas por responsabilidade e por todos os pontos usados nas alegações; não se executou call graph dinâmico. Os 228 arquivos fonte/script de examples/newproj foram classificados como consumer code/scaffolding por manifesto e amostras ancoradas, não mapeados como implementação da biblioteca.
    63: - Protected virtual methods não foram contados como public API; eles permanecem extension surface para subclasses, mas esta contagem cobre tipos e métodos públicos, mais macros/enums e funções de namespace. Campos públicos são cobertos por state/coupling.
    64: - Cleanup de XTP_Data em get_part_count, outer filter.words e alguns early returns não está demonstrado pelos pares vistos; o mapa registra essas lacunas sem declarar que os providers não liberam recursos indiretamente.
    65: - Thread safety não foi estabelecida para um mesmo environment/reader/writer nem para providers. std::thread, detached thread e omp critical foram descritos pelo que protegem no código, sem benchmark nem execução concorrente.
    66: - pkg-config não resolve @VERSION@ no template-fonte e nenhum pack_lib foi executado. Dependências transitivas no ambiente final não foram resolvidas; somente include/link/symbol observados são afirmados.
    67: 
    68: ### Catálogo de evidências deste mapa
    69: 
    70: Root commit comum: `afe59b9320a94eeb9f6c72ab2594d5da451a83e8`; checkout: `templates`. Linhas e símbolos conforme o contrato `evidence.schema.json`.
    71: 
    72: | Evidence ID | Citation | Symbol | Source kind |
    73: | --- | --- | --- | --- |
    74: | `evidence:templates:api:constant-cpu` | `includes/environment/BaseParallelEnvironment.h:26` | `CPU` | code-header |
    75: | `evidence:templates:api:constant-fname-log-file` | `includes/environment/BaseParallelEnvironment.h:18` | `fname_log_file` | code-header |
    76: | `evidence:templates:api:constant-fname-machine-specs` | `includes/environment/BaseParallelEnvironment.h:21` | `fname_tg_machine_specs` | code-header |
    77: | `evidence:templates:api:constant-fname-parameters` | `includes/parameter/CmdLineParameterSeismicFunction.h:16` | `fname_parameters` | code-header |
    78: | `evidence:templates:api:constant-fname-remote-input` | `includes/environment/BaseParallelEnvironment.h:16` | `fname_remote_input` | code-header |
    79: | `evidence:templates:api:constant-fname-remote-output` | `includes/environment/BaseParallelEnvironment.h:17` | `fname_remote_output` | code-header |
    80: | `evidence:templates:api:constant-gpu` | `includes/environment/BaseParallelEnvironment.h:27` | `GPU` | code-header |
    81: | `evidence:templates:api:constant-open-read-max-tries` | `includes/io/BaseReaderWriterTupi.h:19` | `BaseReaderWriterTupi_OPEN_READ_MAX_TRIES` | code-header |
    82: | `evidence:templates:api:constant-remote-prog-file` | `includes/tempUtils/tempUtils.hpp:11` | `remote_prog_file` | code-header |
    83: | `evidence:templates:api:constant-teste-define` | `includes/parameter/CmdLineParameterSeismicFunction.h:18` | `teste_define` | code-header |
    84: | `evidence:templates:api:constant-use-libengine` | `includes/environment/ParallelEnvironment.h:11` | `USE_LIBENGINE_PARALLEL_ENVIRONMENT` | code-header |
    85: | `evidence:templates:api:constant-ws-prog-file` | `includes/tempUtils/tempUtils.hpp:10` | `ws_prog_file` | code-header |
    86: | `evidence:templates:api:function-tupiutils-get-header-value` | `includes/tempUtils/tupiUtils.hpp:22` | `get_header_value` | code-header |
    87: | `evidence:templates:api:function-tupiutils-get-numsmp` | `includes/tempUtils/tupiUtils.hpp:73` | `get_numsmp` | code-header |
    88: | `evidence:templates:api:function-tupiutils-get-samprat` | `includes/tempUtils/tupiUtils.hpp:57` | `get_samprat` | code-header |
    89: | `evidence:templates:api:function-tupiutils-input-filename-is-pipe` | `includes/tempUtils/tupiUtils.hpp:88` | `input_filename_is_pipe` | code-header |
    90: | `evidence:templates:api:function-tupiutils-new-header-word` | `includes/tempUtils/tupiUtils.hpp:42` | `new_header_word` | code-header |
    91: | `evidence:templates:api:function-tupiutils-new-std-header-word` | `includes/tempUtils/tupiUtils.hpp:49` | `new_std_header_word` | code-header |
    92: | `evidence:templates:api:function-tupiutils-set-header-keys` | `includes/tempUtils/tupiUtils.hpp:96` | `set_header_keys` | code-header |
    93: | `evidence:templates:api:function-tupiutils-set-header-value` | `includes/tempUtils/tupiUtils.hpp:32` | `set_header_value` | code-header |
    94: | `evidence:templates:api:function-tupiutils-set-numsmp` | `includes/tempUtils/tupiUtils.hpp:81` | `set_numsmp` | code-header |
    95: | `evidence:templates:api:function-tupiutils-set-samprat` | `includes/tempUtils/tupiUtils.hpp:65` | `set_samprat` | code-header |
    96: | `evidence:templates:api:method-base-function-base-function` | `includes/function/BaseFunction.h:33` | `~BaseFunction` | code-header |
    97: | `evidence:templates:api:method-base-function-close` | `includes/function/BaseFunction.h:30` | `close` | code-header |
    98: | `evidence:templates:api:method-base-function-get-ntasks` | `includes/function/BaseFunction.h:21` | `get_ntasks` | code-header |
    99: | `evidence:templates:api:method-base-function-prepare` | `includes/function/BaseFunction.h:15` | `prepare` | code-header |
   100: | `evidence:templates:api:method-base-function-processing-function` | `includes/function/BaseFunction.h:26` | `processing_function` | code-header |
   101: | `evidence:templates:api:method-base-io-base-io` | `includes/io/BaseIO.h:27` | `~BaseIO` | code-header |
   102: | `evidence:templates:api:method-base-parallel-environment-base-parallel-environment` | `includes/environment/BaseParallelEnvironment.h:54` | `BaseParallelEnvironment` | code-header |
   103: | `evidence:templates:api:method-base-parallel-environment-base-parallel-environment-2` | `includes/environment/BaseParallelEnvironment.h:67` | `BaseParallelEnvironment` | code-header |
   104: | `evidence:templates:api:method-base-parallel-environment-base-parallel-environment-3` | `includes/environment/BaseParallelEnvironment.h:78` | `~BaseParallelEnvironment` | code-header |
   105: | `evidence:templates:api:method-base-parallel-environment-close` | `includes/environment/BaseParallelEnvironment.h:115` | `close` | code-header |
   106: | `evidence:templates:api:method-base-parallel-environment-configure` | `includes/environment/BaseParallelEnvironment.h:96` | `configure` | code-header |
   107: | `evidence:templates:api:method-base-parallel-environment-prepare` | `includes/environment/BaseParallelEnvironment.h:103` | `prepare` | code-header |
   108: | `evidence:templates:api:method-base-parallel-environment-process` | `includes/environment/BaseParallelEnvironment.h:109` | `process` | code-header |
   109: | `evidence:templates:api:method-base-parameter-base-parameter` | `includes/parameter/BaseParameter.h:14` | `BaseParameter` | code-header |
   110: | `evidence:templates:api:method-base-parameter-base-parameter-2` | `includes/parameter/BaseParameter.h:17` | `~BaseParameter` | code-header |
   111: | `evidence:templates:api:method-base-parameter-read` | `includes/parameter/BaseParameter.h:21` | `read` | code-header |
   112: | `evidence:templates:api:method-base-parameter-write-file` | `includes/parameter/BaseParameter.h:26` | `write_file` | code-header |
   113: | `evidence:templates:api:method-base-reader-writer-base-reader-writer` | `includes/io/BaseReaderWriter.h:152` | `~BaseReaderWriter` | code-header |
   114: | `evidence:templates:api:method-base-reader-writer-change-part-read` | `includes/io/BaseReaderWriter.h:55` | `change_part_read` | code-header |
   115: | `evidence:templates:api:method-base-reader-writer-change-part-write` | `includes/io/BaseReaderWriter.h:61` | `change_part_write` | code-header |
   116: | `evidence:templates:api:method-base-reader-writer-close` | `includes/io/BaseReaderWriter.h:149` | `close` | code-header |
   117: | `evidence:templates:api:method-base-reader-writer-close-read` | `includes/io/BaseReaderWriter.h:66` | `close_read` | code-header |
   118: | `evidence:templates:api:method-base-reader-writer-close-read-ref` | `includes/io/BaseReaderWriter.h:49` | `close_read_ref` | code-header |
   119: | `evidence:templates:api:method-base-reader-writer-close-write` | `includes/io/BaseReaderWriter.h:71` | `close_write` | code-header |
   120: | `evidence:templates:api:method-base-reader-writer-data-read-transfer-to-remote` | `includes/io/BaseReaderWriter.h:119` | `data_read_transfer_to_remote` | code-header |
   121: | `evidence:templates:api:method-base-reader-writer-data-write-transfer-from-remote` | `includes/io/BaseReaderWriter.h:124` | `data_write_transfer_from_remote` | code-header |
   122: | `evidence:templates:api:method-base-reader-writer-exist-read` | `includes/io/BaseReaderWriter.h:129` | `exist_read` | code-header |
   123: | `evidence:templates:api:method-base-reader-writer-exist-write` | `includes/io/BaseReaderWriter.h:133` | `exist_write` | code-header |
   124: | `evidence:templates:api:method-base-reader-writer-get-num-uniques` | `includes/io/BaseReaderWriter.h:81` | `get_num_uniques` | code-header |
   125: | `evidence:templates:api:method-base-reader-writer-get-part-count-read` | `includes/io/BaseReaderWriter.h:110` | `get_part_count_read` | code-header |
   126: | `evidence:templates:api:method-base-reader-writer-get-part-count-write` | `includes/io/BaseReaderWriter.h:113` | `get_part_count_write` | code-header |
   127: | `evidence:templates:api:method-base-reader-writer-has-data` | `includes/io/BaseReaderWriter.h:76` | `has_data` | code-header |
   128: | `evidence:templates:api:method-base-reader-writer-indexed-tupi-base-reader-writer-indexed-tupi` | `includes/io/BaseReaderWriterIndexedTupi.h:25` | `BaseReaderWriterIndexedTupi` | code-header |
   129: | `evidence:templates:api:method-base-reader-writer-indexed-tupi-base-reader-writer-indexed-tupi-2` | `includes/io/BaseReaderWriterIndexedTupi.h:30` | `~BaseReaderWriterIndexedTupi` | code-header |
   130: | `evidence:templates:api:method-base-reader-writer-indexed-tupi-close` | `includes/io/BaseReaderWriterIndexedTupi.h:63` | `close` | code-header |
   131: | `evidence:templates:api:method-base-reader-writer-indexed-tupi-close-write` | `includes/io/BaseReaderWriterIndexedTupi.h:60` | `close_write` | code-header |
   132: | `evidence:templates:api:method-base-reader-writer-indexed-tupi-configure` | `includes/io/BaseReaderWriterIndexedTupi.h:39` | `configure` | code-header |
   133: | `evidence:templates:api:method-base-reader-writer-indexed-tupi-copy-dir` | `includes/io/BaseReaderWriterIndexedTupi.h:79` | `copyDir` | code-header |
   134: | `evidence:templates:api:method-base-reader-writer-indexed-tupi-data-read-transfer-to-remote` | `includes/io/BaseReaderWriterIndexedTupi.h:84` | `data_read_transfer_to_remote` | code-header |
   135: | `evidence:templates:api:method-base-reader-writer-indexed-tupi-has-data` | `includes/io/BaseReaderWriterIndexedTupi.h:68` | `has_data` | code-header |
   136: | `evidence:templates:api:method-base-reader-writer-indexed-tupi-is-complete-read` | `includes/io/BaseReaderWriterIndexedTupi.h:73` | `is_complete_read` | code-header |
   137: | `evidence:templates:api:method-base-reader-writer-indexed-tupi-open-read` | `includes/io/BaseReaderWriterIndexedTupi.h:44` | `open_read` | code-header |
   138: | `evidence:templates:api:method-base-reader-writer-indexed-tupi-open-write` | `includes/io/BaseReaderWriterIndexedTupi.h:51` | `open_write` | code-header |
   139: | `evidence:templates:api:method-base-reader-writer-indexed-tupi-read` | `includes/io/BaseReaderWriterIndexedTupi.h:54` | `read` | code-header |
   140: | `evidence:templates:api:method-base-reader-writer-indexed-tupi-write` | `includes/io/BaseReaderWriterIndexedTupi.h:57` | `write` | code-header |
   141: | `evidence:templates:api:method-base-reader-writer-is-complete-read` | `includes/io/BaseReaderWriter.h:101` | `is_complete_read` | code-header |
   142: | `evidence:templates:api:method-base-reader-writer-is-complete-write` | `includes/io/BaseReaderWriter.h:106` | `is_complete_write` | code-header |
   143: | `evidence:templates:api:method-base-reader-writer-is-open-read` | `includes/io/BaseReaderWriter.h:91` | `is_open_read` | code-header |
   144: | `evidence:templates:api:method-base-reader-writer-is-open-write` | `includes/io/BaseReaderWriter.h:95` | `is_open_write` | code-header |
   145: | `evidence:templates:api:method-base-reader-writer-is-pipe-read` | `includes/io/BaseReaderWriter.h:86` | `is_pipe_read` | code-header |
   146: | `evidence:templates:api:method-base-reader-writer-open-read` | `includes/io/BaseReaderWriter.h:33` | `open_read` | code-header |
   147: | `evidence:templates:api:method-base-reader-writer-open-read-ref` | `includes/io/BaseReaderWriter.h:45` | `open_read_ref` | code-header |
   148: | `evidence:templates:api:method-base-reader-writer-open-write` | `includes/io/BaseReaderWriter.h:40` | `open_write` | code-header |
   149: | `evidence:templates:api:method-base-reader-writer-prepare-read` | `includes/io/BaseReaderWriter.h:21` | `prepare_read` | code-header |
   150: | `evidence:templates:api:method-base-reader-writer-prepare-write` | `includes/io/BaseReaderWriter.h:27` | `prepare_write` | code-header |
   151: | `evidence:templates:api:method-base-reader-writer-read` | `includes/io/BaseReaderWriter.h:143` | `read` | code-header |
   152: | `evidence:templates:api:method-base-reader-writer-remove-file-read` | `includes/io/BaseReaderWriter.h:138` | `remove_file_read` | code-header |
   153: | `evidence:templates:api:method-base-reader-writer-remove-file-write` | `includes/io/BaseReaderWriter.h:139` | `remove_file_write` | code-header |
   154: | `evidence:templates:api:method-base-reader-writer-tupi-base-reader-writer-tupi` | `includes/io/BaseReaderWriterTupi.h:26` | `BaseReaderWriterTupi` | code-header |
   155: | `evidence:templates:api:method-base-reader-writer-tupi-base-reader-writer-tupi-2` | `includes/io/BaseReaderWriterTupi.h:33` | `~BaseReaderWriterTupi` | code-header |
   156: | `evidence:templates:api:method-base-reader-writer-tupi-change-part-read` | `includes/io/BaseReaderWriterTupi.h:95` | `change_part_read` | code-header |
   157: | `evidence:templates:api:method-base-reader-writer-tupi-change-part-write` | `includes/io/BaseReaderWriterTupi.h:101` | `change_part_write` | code-header |
   158: | `evidence:templates:api:method-base-reader-writer-tupi-clean-traces` | `includes/io/BaseReaderWriterTupi.h:119` | `clean_traces` | code-header |
   159: | `evidence:templates:api:method-base-reader-writer-tupi-close` | `includes/io/BaseReaderWriterTupi.h:115` | `close` | code-header |
   160: | `evidence:templates:api:method-base-reader-writer-tupi-close-read` | `includes/io/BaseReaderWriterTupi.h:105` | `close_read` | code-header |
   161: | `evidence:templates:api:method-base-reader-writer-tupi-close-read-ref` | `includes/io/BaseReaderWriterTupi.h:90` | `close_read_ref` | code-header |
   162: | `evidence:templates:api:method-base-reader-writer-tupi-close-write` | `includes/io/BaseReaderWriterTupi.h:110` | `close_write` | code-header |
   163: | `evidence:templates:api:method-base-reader-writer-tupi-data-read-transfer-to-remote` | `includes/io/BaseReaderWriterTupi.h:149` | `data_read_transfer_to_remote` | code-header |
   164: | `evidence:templates:api:method-base-reader-writer-tupi-data-write-transfer-from-remote` | `includes/io/BaseReaderWriterTupi.h:154` | `data_write_transfer_from_remote` | code-header |
   165: | `evidence:templates:api:method-base-reader-writer-tupi-exist-read` | `includes/io/BaseReaderWriterTupi.h:185` | `exist_read` | code-header |
   166: | `evidence:templates:api:method-base-reader-writer-tupi-exist-write` | `includes/io/BaseReaderWriterTupi.h:189` | `exist_write` | code-header |
   167: | `evidence:templates:api:method-base-reader-writer-tupi-get-part-count-read` | `includes/io/BaseReaderWriterTupi.h:140` | `get_part_count_read` | code-header |
   168: | `evidence:templates:api:method-base-reader-writer-tupi-get-part-count-write` | `includes/io/BaseReaderWriterTupi.h:143` | `get_part_count_write` | code-header |
   169: | `evidence:templates:api:method-base-reader-writer-tupi-has-data` | `includes/io/BaseReaderWriterTupi.h:159` | `has_data` | code-header |
   170: | `evidence:templates:api:method-base-reader-writer-tupi-is-complete-read` | `includes/io/BaseReaderWriterTupi.h:134` | `is_complete_read` | code-header |
   171: | `evidence:templates:api:method-base-reader-writer-tupi-is-complete-write` | `includes/io/BaseReaderWriterTupi.h:137` | `is_complete_write` | code-header |
   172: | `evidence:templates:api:method-base-reader-writer-tupi-is-open-read` | `includes/io/BaseReaderWriterTupi.h:127` | `is_open_read` | code-header |
   173: | `evidence:templates:api:method-base-reader-writer-tupi-is-open-write` | `includes/io/BaseReaderWriterTupi.h:131` | `is_open_write` | code-header |
   174: | `evidence:templates:api:method-base-reader-writer-tupi-is-pipe-read` | `includes/io/BaseReaderWriterTupi.h:123` | `is_pipe_read` | code-header |
   175: | `evidence:templates:api:method-base-reader-writer-tupi-open-read` | `includes/io/BaseReaderWriterTupi.h:74` | `open_read` | code-header |
   176: | `evidence:templates:api:method-base-reader-writer-tupi-open-read-ref` | `includes/io/BaseReaderWriterTupi.h:86` | `open_read_ref` | code-header |
   177: | `evidence:templates:api:method-base-reader-writer-tupi-open-write` | `includes/io/BaseReaderWriterTupi.h:81` | `open_write` | code-header |
   178: | `evidence:templates:api:method-base-reader-writer-tupi-prepare-read` | `includes/io/BaseReaderWriterTupi.h:63` | `prepare_read` | code-header |
   179: | `evidence:templates:api:method-base-reader-writer-tupi-prepare-traces-read` | `includes/io/BaseReaderWriterTupi.h:168` | `prepare_traces_read` | code-header |
   180: | `evidence:templates:api:method-base-reader-writer-tupi-prepare-traces-write` | `includes/io/BaseReaderWriterTupi.h:172` | `prepare_traces_write` | code-header |
   181: | `evidence:templates:api:method-base-reader-writer-tupi-prepare-write` | `includes/io/BaseReaderWriterTupi.h:69` | `prepare_write` | code-header |
   182: | `evidence:templates:api:method-base-reader-writer-tupi-remove-file-read` | `includes/io/BaseReaderWriterTupi.h:194` | `remove_file_read` | code-header |
   183: | `evidence:templates:api:method-base-reader-writer-tupi-remove-file-write` | `includes/io/BaseReaderWriterTupi.h:198` | `remove_file_write` | code-header |
   184: | `evidence:templates:api:method-base-reader-writer-write` | `includes/io/BaseReaderWriter.h:146` | `write` | code-header |
   185: | `evidence:templates:api:method-cmd-line-parameter-seismic-function-change-option-values` | `includes/parameter/CmdLineParameterSeismicFunction.h:60` | `change_option_values` | code-header |
   186: | `evidence:templates:api:method-cmd-line-parameter-seismic-function-close` | `includes/parameter/CmdLineParameterSeismicFunction.h:36` | `close` | code-header |
   187: | `evidence:templates:api:method-cmd-line-parameter-seismic-function-cmd-line-parameter-seismic-function` | `includes/parameter/CmdLineParameterSeismicFunction.h:26` | `CmdLineParameterSeismicFunction` | code-header |
   188: | `evidence:templates:api:method-cmd-line-parameter-seismic-function-cmd-line-parameter-seismic-function-2` | `includes/parameter/CmdLineParameterSeismicFunction.h:29` | `~CmdLineParameterSeismicFunction` | code-header |
   189: | `evidence:templates:api:method-cmd-line-parameter-seismic-function-get-option-value` | `includes/parameter/CmdLineParameterSeismicFunction.h:67` | `get_option_value` | code-header |
   190: | `evidence:templates:api:method-cmd-line-parameter-seismic-function-parse` | `includes/parameter/CmdLineParameterSeismicFunction.h:49` | `parse` | code-header |
   191: | `evidence:templates:api:method-cmd-line-parameter-seismic-function-read` | `includes/parameter/CmdLineParameterSeismicFunction.h:54` | `read` | code-header |
   192: | `evidence:templates:api:method-cmd-line-parameter-seismic-function-show-help` | `includes/parameter/CmdLineParameterSeismicFunction.h:79` | `showHelp` | code-header |
   193: | `evidence:templates:api:method-cmd-line-parameter-seismic-function-show-parameters` | `includes/parameter/CmdLineParameterSeismicFunction.h:40` | `showParameters` | code-header |
   194: | `evidence:templates:api:method-cmd-line-parameter-seismic-function-show-parameters-2` | `includes/parameter/CmdLineParameterSeismicFunction.h:43` | `showParameters` | code-header |
   195: | `evidence:templates:api:method-cmd-line-parameter-seismic-function-write-file` | `includes/parameter/CmdLineParameterSeismicFunction.h:75` | `write_file` | code-header |
   196: | `evidence:templates:api:method-ioseismic-function-change-header` | `includes/io/IOSeismicFunction.h:123` | `change_header` | code-header |
   197: | `evidence:templates:api:method-ioseismic-function-change-inputs-uniques-per-partition` | `includes/io/IOSeismicFunction.h:80` | `change_inputs_uniques_per_partition` | code-header |
   198: | `evidence:templates:api:method-ioseismic-function-close` | `includes/io/IOSeismicFunction.h:93` | `close` | code-header |
   199: | `evidence:templates:api:method-ioseismic-function-configure` | `includes/io/IOSeismicFunction.h:99` | `configure` | code-header |
   200: | `evidence:templates:api:method-ioseismic-function-ioseismic-function` | `includes/io/IOSeismicFunction.h:59` | `IOSeismicFunction` | code-header |
   201: | `evidence:templates:api:method-ioseismic-function-load-grid` | `includes/io/IOSeismicFunction.h:132` | `load_grid` | code-header |
   202: | `evidence:templates:api:method-ioseismic-function-prepare` | `includes/io/IOSeismicFunction.h:67` | `prepare` | code-header |
   203: | `evidence:templates:api:method-ioseismic-function-read-inputs` | `includes/io/IOSeismicFunction.h:73` | `read_inputs` | code-header |
   204: | `evidence:templates:api:method-ioseismic-function-trace-consistency-check` | `includes/io/IOSeismicFunction.h:106` | `trace_consistency_check` | code-header |
   205: | `evidence:templates:api:method-ioseismic-function-write-outputs` | `includes/io/IOSeismicFunction.h:86` | `write_outputs` | code-header |
   206: | `evidence:templates:api:method-local-environment-close` | `includes/environment/LocalEnvironment.h:56` | `close` | code-header |
   207: | `evidence:templates:api:method-local-environment-configure` | `includes/environment/LocalEnvironment.h:47` | `configure` | code-header |
   208: | `evidence:templates:api:method-local-environment-local-environment` | `includes/environment/LocalEnvironment.h:19` | `LocalEnvironment` | code-header |
   209: | `evidence:templates:api:method-local-environment-local-environment-2` | `includes/environment/LocalEnvironment.h:26` | `LocalEnvironment` | code-header |
   210: | `evidence:templates:api:method-local-environment-local-environment-3` | `includes/environment/LocalEnvironment.h:36` | `~LocalEnvironment` | code-header |
   211: | `evidence:templates:api:method-local-environment-prepare` | `includes/environment/LocalEnvironment.h:50` | `prepare` | code-header |
   212: | `evidence:templates:api:method-local-environment-process` | `includes/environment/LocalEnvironment.h:53` | `process` | code-header |
   213: | `evidence:templates:api:method-parallel-environment-lib-engine-configure` | `includes/environment/ParallelEnvironmentLibEngine.h:68` | `configure` | code-header |
   214: | `evidence:templates:api:method-parallel-environment-lib-engine-parallel-environment-lib-engine` | `includes/environment/ParallelEnvironmentLibEngine.h:26` | `ParallelEnvironmentLibEngine` | code-header |
   215: | `evidence:templates:api:method-parallel-environment-lib-engine-parallel-environment-lib-engine-2` | `includes/environment/ParallelEnvironmentLibEngine.h:39` | `ParallelEnvironmentLibEngine` | code-header |
   216: | `evidence:templates:api:method-parallel-environment-lib-engine-parallel-environment-lib-engine-3` | `includes/environment/ParallelEnvironmentLibEngine.h:50` | `~ParallelEnvironmentLibEngine` | code-header |
   217: | `evidence:templates:api:method-parallel-environment-work-queue-configure` | `includes/environment/ParallelEnvironmentWorkQueue.h:74` | `configure` | code-header |
   218: | `evidence:templates:api:method-parallel-environment-work-queue-parallel-environment-work-queue` | `includes/environment/ParallelEnvironmentWorkQueue.h:29` | `ParallelEnvironmentWorkQueue` | code-header |
   219: | `evidence:templates:api:method-parallel-environment-work-queue-parallel-environment-work-queue-2` | `includes/environment/ParallelEnvironmentWorkQueue.h:45` | `ParallelEnvironmentWorkQueue` | code-header |
   220: | `evidence:templates:api:method-parallel-environment-work-queue-parallel-environment-work-queue-3` | `includes/environment/ParallelEnvironmentWorkQueue.h:56` | `~ParallelEnvironmentWorkQueue` | code-header |
   221: | `evidence:templates:api:method-reader-writer-tupi-indexed-gather-iterator-close-read` | `includes/io/ReaderWriterTupiIndexedGatherIterator.h:43` | `close_read` | code-header |
   222: | `evidence:templates:api:method-reader-writer-tupi-indexed-gather-iterator-configure` | `includes/io/ReaderWriterTupiIndexedGatherIterator.h:28` | `configure` | code-header |
   223: | `evidence:templates:api:method-reader-writer-tupi-indexed-gather-iterator-get-num-uniques` | `includes/io/ReaderWriterTupiIndexedGatherIterator.h:50` | `get_num_uniques` | code-header |
   224: | `evidence:templates:api:method-reader-writer-tupi-indexed-gather-iterator-get-part-count-read` | `includes/io/ReaderWriterTupiIndexedGatherIterator.h:54` | `get_part_count_read` | code-header |
   225: | `evidence:templates:api:method-reader-writer-tupi-indexed-gather-iterator-has-data` | `includes/io/ReaderWriterTupiIndexedGatherIterator.h:48` | `has_data` | code-header |
   226: | `evidence:templates:api:method-reader-writer-tupi-indexed-gather-iterator-open-read` | `includes/io/ReaderWriterTupiIndexedGatherIterator.h:33` | `open_read` | code-header |
   227: | `evidence:templates:api:method-reader-writer-tupi-indexed-gather-iterator-open-read-ref` | `includes/io/ReaderWriterTupiIndexedGatherIterator.h:37` | `open_read_ref` | code-header |
   228: | `evidence:templates:api:method-reader-writer-tupi-indexed-gather-iterator-read` | `includes/io/ReaderWriterTupiIndexedGatherIterator.h:40` | `read` | code-header |
   229: | `evidence:templates:api:method-reader-writer-tupi-indexed-random-gather-close-read` | `includes/io/ReaderWriterTupiIndexedRandomGather.h:43` | `close_read` | code-header |
   230: | `evidence:templates:api:method-reader-writer-tupi-indexed-random-gather-configure` | `includes/io/ReaderWriterTupiIndexedRandomGather.h:25` | `configure` | code-header |
   231: | `evidence:templates:api:method-reader-writer-tupi-indexed-random-gather-get-num-uniques` | `includes/io/ReaderWriterTupiIndexedRandomGather.h:55` | `get_num_uniques` | code-header |
   232: | `evidence:templates:api:method-reader-writer-tupi-indexed-random-gather-has-data` | `includes/io/ReaderWriterTupiIndexedRandomGather.h:48` | `has_data` | code-header |
   233: | `evidence:templates:api:method-reader-writer-tupi-indexed-random-gather-open-read` | `includes/io/ReaderWriterTupiIndexedRandomGather.h:29` | `open_read` | code-header |
   234: | `evidence:templates:api:method-reader-writer-tupi-indexed-random-gather-open-read-ref` | `includes/io/ReaderWriterTupiIndexedRandomGather.h:52` | `open_read_ref` | code-header |
   235: | `evidence:templates:api:method-reader-writer-tupi-indexed-random-gather-read` | `includes/io/ReaderWriterTupiIndexedRandomGather.h:33` | `read` | code-header |
   236: | `evidence:templates:api:method-reader-writer-tupi-indexed-random-gather-read-2` | `includes/io/ReaderWriterTupiIndexedRandomGather.h:39` | `read` | code-header |
   237: | `evidence:templates:api:method-reader-writer-tupi-seq-trace-configure` | `includes/io/ReaderWriterTupiSeqTrace.h:15` | `configure` | code-header |
   238: | `evidence:templates:api:method-reader-writer-tupi-seq-trace-get-num-uniques` | `includes/io/ReaderWriterTupiSeqTrace.h:42` | `get_num_uniques` | code-header |
   239: | `evidence:templates:api:method-reader-writer-tupi-seq-trace-get-part-count-read` | `includes/io/ReaderWriterTupiSeqTrace.h:46` | `get_part_count_read` | code-header |
   240: | `evidence:templates:api:method-reader-writer-tupi-seq-trace-has-data` | `includes/io/ReaderWriterTupiSeqTrace.h:37` | `has_data` | code-header |
   241: | `evidence:templates:api:method-reader-writer-tupi-seq-trace-is-complete-read` | `includes/io/ReaderWriterTupiSeqTrace.h:51` | `is_complete_read` | code-header |
   242: | `evidence:templates:api:method-reader-writer-tupi-seq-trace-open-read` | `includes/io/ReaderWriterTupiSeqTrace.h:28` | `open_read` | code-header |
   243: | `evidence:templates:api:method-reader-writer-tupi-seq-trace-open-read-ref` | `includes/io/ReaderWriterTupiSeqTrace.h:32` | `open_read_ref` | code-header |
   244: | `evidence:templates:api:method-reader-writer-tupi-seq-trace-prepare-traces-read` | `includes/io/ReaderWriterTupiSeqTrace.h:19` | `prepare_traces_read` | code-header |
   245: | `evidence:templates:api:method-reader-writer-tupi-seq-trace-prepare-traces-write` | `includes/io/ReaderWriterTupiSeqTrace.h:23` | `prepare_traces_write` | code-header |
   246: | `evidence:templates:api:method-reader-writer-tupi-seq-trace-read` | `includes/io/ReaderWriterTupiSeqTrace.h:55` | `read` | code-header |
   247: | `evidence:templates:api:method-reader-writer-tupi-seq-trace-write` | `includes/io/ReaderWriterTupiSeqTrace.h:59` | `write` | code-header |
   248: | `evidence:templates:api:method-seismic-function-close` | `includes/function/SeismicFunction.h:66` | `close` | code-header |
   249: | `evidence:templates:api:method-seismic-function-configure` | `includes/function/SeismicFunction.h:26` | `configure` | code-header |
   250: | `evidence:templates:api:method-seismic-function-get-ntasks` | `includes/function/SeismicFunction.h:41` | `get_ntasks` | code-header |
   251: | `evidence:templates:api:method-seismic-function-prepare` | `includes/function/SeismicFunction.h:35` | `prepare` | code-header |
   252: | `evidence:templates:api:method-seismic-function-processing-function` | `includes/function/SeismicFunction.h:71` | `processing_function` | code-header |
   253: | `evidence:templates:api:method-seismic-function-processing-function-2` | `includes/function/SeismicFunction.h:75` | `processing_function` | code-header |
   254: | `evidence:templates:api:method-seismic-function-seismic-function` | `includes/function/SeismicFunction.h:16` | `SeismicFunction` | code-header |
   255: | `evidence:templates:api:method-seismic-function-seismic-function-2` | `includes/function/SeismicFunction.h:19` | `SeismicFunction` | code-header |
   256: | `evidence:templates:api:method-temp-utils-temp-progress-define-remotedir` | `includes/tempUtils/tempUtils.hpp:37` | `define_remotedir` | code-header |
   257: | `evidence:templates:api:method-temp-utils-temp-progress-print-perc` | `includes/tempUtils/tempUtils.hpp:33` | `printPerc` | code-header |
   258: | `evidence:templates:api:method-temp-utils-temp-progress-setelem-name` | `includes/tempUtils/tempUtils.hpp:41` | `setelemName` | code-header |
   259: | `evidence:templates:api:method-temp-utils-temp-progress-temp-progress` | `includes/tempUtils/tempUtils.hpp:24` | `tempProgress` | code-header |
   260: | `evidence:templates:api:method-temp-utils-temp-progress-temp-progress-2` | `includes/tempUtils/tempUtils.hpp:27` | `~tempProgress` | code-header |
   261: | `evidence:templates:api:type-base-environment` | `includes/environment/BaseEnvironment.h:7` | `BaseEnvironment` | code-header |
   262: | `evidence:templates:api:type-base-function` | `includes/function/BaseFunction.h:9` | `BaseFunction` | code-header |
   263: | `evidence:templates:api:type-base-io` | `includes/io/BaseIO.h:10` | `BaseIO` | code-header |
   264: | `evidence:templates:api:type-base-parallel-environment` | `includes/environment/BaseParallelEnvironment.h:44` | `BaseParallelEnvironment` | code-header |
   265: | `evidence:templates:api:type-base-parameter` | `includes/parameter/BaseParameter.h:10` | `BaseParameter` | code-header |
   266: | `evidence:templates:api:type-base-reader-writer` | `includes/io/BaseReaderWriter.h:10` | `BaseReaderWriter` | code-header |
   267: | `evidence:templates:api:type-base-reader-writer-indexed-tupi` | `includes/io/BaseReaderWriterIndexedTupi.h:21` | `BaseReaderWriterIndexedTupi` | code-header |
   268: | `evidence:templates:api:type-base-reader-writer-tupi` | `includes/io/BaseReaderWriterTupi.h:22` | `BaseReaderWriterTupi` | code-header |
   269: | `evidence:templates:api:type-cmd-line-parameter-seismic-function` | `includes/parameter/CmdLineParameterSeismicFunction.h:22` | `CmdLineParameterSeismicFunction` | code-header |
   270: | `evidence:templates:api:type-input` | `includes/io/IOSeismicFunction.h:25` | `input_t` | code-header |
   271: | `evidence:templates:api:type-ioseismic-function` | `includes/io/IOSeismicFunction.h:53` | `IOSeismicFunction` | code-header |
   272: | `evidence:templates:api:type-local-environment` | `includes/environment/LocalEnvironment.h:15` | `LocalEnvironment` | code-header |
   273: | `evidence:templates:api:type-output` | `includes/io/IOSeismicFunction.h:39` | `output_t` | code-header |
   274: | `evidence:templates:api:type-parallel-environment-alias` | `includes/environment/ParallelEnvironment.h:15` | `ParallelEnvironment` | code-header |
   275: | `evidence:templates:api:type-parallel-environment-lib-engine` | `includes/environment/ParallelEnvironmentLibEngine.h:16` | `ParallelEnvironmentLibEngine` | code-header |
   276: | `evidence:templates:api:type-parallel-environment-work-queue` | `includes/environment/ParallelEnvironmentWorkQueue.h:19` | `ParallelEnvironmentWorkQueue` | code-header |
   277: | `evidence:templates:api:type-parallel-parameter` | `includes/parameter/ParallelParameter.h:11` | `parallelParameter` | code-header |
   278: | `evidence:templates:api:type-reader-writer-tupi-indexed-gather-iterator` | `includes/io/ReaderWriterTupiIndexedGatherIterator.h:17` | `ReaderWriterTupiIndexedGatherIterator` | code-header |
   279: | `evidence:templates:api:type-reader-writer-tupi-indexed-random-gather` | `includes/io/ReaderWriterTupiIndexedRandomGather.h:18` | `ReaderWriterTupiIndexedRandomGather` | code-header |
   280: | `evidence:templates:api:type-reader-writer-tupi-seq-trace` | `includes/io/ReaderWriterTupiSeqTrace.h:7` | `ReaderWriterTupiSeqTrace` | code-header |
   281: | `evidence:templates:api:type-remote-machine-specs` | `includes/environment/BaseParallelEnvironment.h:42` | `remote_machine_specs_t` | code-header |
   282: | `evidence:templates:api:type-resource-type` | `includes/environment/BaseParallelEnvironment.h:28` | `resource_type_t` | code-header |
   283: | `evidence:templates:api:type-seismic-function` | `includes/function/SeismicFunction.h:12` | `SeismicFunction` | code-header |
   284: | `evidence:templates:api:type-temp-utils-temp-progress` | `includes/tempUtils/tempUtils.hpp:17` | `tempProgress` | code-header |
   285: | `evidence:templates:bindings:cpp-abi` | `includes/io/BaseReaderWriterTupi.h:22` | `BaseReaderWriterTupi` | code-header |
   286: | `evidence:templates:bindings:default-environment` | `includes/environment/ParallelEnvironment.h:11` | `USE_LIBENGINE_PARALLEL_ENVIRONMENT` | code-header |
   287: | `evidence:templates:bindings:workqueue-c` | `includes/environment/ParallelEnvironmentWorkQueue.h:14` | `extern "C"` | code-header |
   288: | `evidence:templates:build:archive` | `.tgproj/set_ambiente.sh:91` | `LIB_PRODUTO` | build |
   289: | `evidence:templates:build:archive-rule` | `src/Makefile:37` | `LIB_PRODUTO` | build |
   290: | `evidence:templates:build:cxx` | `src/set_ambiente.sh:24` | `CXXFLAGS` | build |
   291: | `evidence:templates:build:no-fortran` | `src/tgmake_gera.sh:13` | `LIB_SRC_F90` | build |
   292: | `evidence:templates:build:openmp` | `.tgproj/set_ambiente.sh:110` | `OPENMPFLAG` | build |
   293: | `evidence:templates:build:pc-includes` | `.tgproj/templates.pc:23` | `Cflags` | build |
   294: | `evidence:templates:build:pc-link` | `.tgproj/templates.pc:22` | `-ltemplates` | build |
   295: | `evidence:templates:build:pc-requires` | `.tgproj/templates.pc:21` | `Requires` | build |
   296: | `evidence:templates:build:sources` | `src/set_ambiente.sh:12` | `LIB_SRC_CC` | build |
   297: | `evidence:templates:build:type` | `.tgproj/tgproj.conf:25` | `project.type` | build |
   298: | `evidence:templates:dep:adaptador` | `src/environment/BaseParallelEnvironment.cpp:40` | `AIP_PLATFORM` | code-source |
   299: | `evidence:templates:dep:boost` | `src/io/BaseReaderWriterTupi.cpp:66` | `boost::filesystem::exists` | code-source |
   300: | `evidence:templates:dep:bsg` | `src/io/IOSeismicFunction.cpp:36` | `bsg_msg_OcorreErro` | code-source |
   301: | `evidence:templates:dep:cli11` | `includes/parameter/CmdLineParameterSeismicFunction.h:12` | `CLI11.hpp` | code-header |
   302: | `evidence:templates:dep:grid-include` | `includes/io/IOSeismicFunction.h:12` | `grid_prototipos.h` | code-header |
   303: | `evidence:templates:dep:grid-symbol` | `src/io/IOSeismicFunction.cpp:145` | `grid_LeGrid` | code-source |
   304: | `evidence:templates:dep:indexer-include` | `includes/io/BaseReaderWriterIndexedTupi.h:15` | `uitp_indexer.h` | code-header |
   305: | `evidence:templates:dep:indexer-symbol` | `src/io/BaseReaderWriterIndexedTupi.cpp:157` | `uitp_indexer_init_partition` | code-source |
   306: | `evidence:templates:dep:itp-include` | `src/io/BaseReaderWriterTupi.cpp:8` | `itp/descriptor.h` | code-source |
   307: | `evidence:templates:dep:itp-symbol` | `src/io/BaseReaderWriterTupi.cpp:142` | `itp_config_build` | code-source |
   308: | `evidence:templates:dep:libengine-create` | `src/environment/ParallelEnvironmentLibEngine.cpp:110` | `elr_prl_cria_paralelismo_c` | code-source |
   309: | `evidence:templates:dep:libengine-destroy` | `src/environment/ParallelEnvironmentLibEngine.cpp:315` | `elr_manwrk_destroi_c` | code-source |
   310: | `evidence:templates:dep:libengine-include` | `src/environment/ParallelEnvironmentLibEngine.cpp:7` | `elr.h` | code-source |
   311: | `evidence:templates:dep:shell` | `src/environment/ParallelEnvironmentWorkQueue.cpp:125` | `worker_batch_submit_command` | code-source |
   312: | `evidence:templates:dep:tupi-include` | `includes/io/BaseReaderWriterTupi.h:8` | `tupi/tupi.h` | code-header |
   313: | `evidence:templates:dep:tupi-symbol` | `src/io/BaseReaderWriterTupi.cpp:280` | `tupi_open_write` | code-source |
   314: | `evidence:templates:dep:workqueue-create` | `src/environment/ParallelEnvironmentWorkQueue.cpp:176` | `work_queue_create` | code-source |
   315: | `evidence:templates:dep:workqueue-header` | `includes/environment/ParallelEnvironmentWorkQueue.h:16` | `cctools/work_queue.h` | code-header |
   316: | `evidence:templates:dep:xtp-symbol` | `src/io/ReaderWriterTupiIndexedGatherIterator.cpp:282` | `XTP_Data` | code-source |
   317: | `evidence:templates:errors:bsg-return` | `src/environment/LocalEnvironment.cpp:49` | `bsg_msg_OcorreErro` | code-source |
   318: | `evidence:templates:errors:cli` | `src/parameter/CmdLineParameterSeismicFunction.cpp:40` | `parse` | code-source |
   319: | `evidence:templates:errors:constructor` | `includes/environment/LocalEnvironment.h:31` | `runtime_error` | code-header |
   320: | `evidence:templates:headers:public-root` | `.tgproj/templates.pc:16` | `includedir` | build |
   321: | `evidence:templates:io:gather-read` | `src/io/ReaderWriterTupiIndexedGatherIterator.cpp:121` | `read` | code-source |
   322: | `evidence:templates:io:index-create` | `src/io/BaseReaderWriterIndexedTupi.cpp:346` | `check_create_index` | code-source |
   323: | `evidence:templates:io:index-write` | `src/io/BaseReaderWriterIndexedTupi.cpp:85` | `write` | code-source |
   324: | `evidence:templates:io:logical-parts` | `src/io/ReaderWriterTupiIndexedGatherIterator.cpp:271` | `get_part_count_read` | code-source |
   325: | `evidence:templates:io:parallel-read-process-write` | `src/environment/BaseParallelEnvironment.cpp:732` | `read_data` | code-source |
   326: | `evidence:templates:io:physical-partition` | `src/io/BaseReaderWriterTupi.cpp:57` | `itp_part` | code-source |
   327: | `evidence:templates:io:pipe-reference` | `src/io/BaseReaderWriterTupi.cpp:135` | `open_read_ref` | code-source |
   328: | `evidence:templates:io:random-read` | `src/io/ReaderWriterTupiIndexedRandomGather.cpp:79` | `read` | code-source |
   329: | `evidence:templates:io:read-open` | `src/io/BaseReaderWriterTupi.cpp:48` | `open_read` | code-source |
   330: | `evidence:templates:io:read-process-write` | `src/environment/LocalEnvironment.cpp:72` | `read_data` | code-source |
   331: | `evidence:templates:io:seq-read` | `src/io/ReaderWriterTupiSeqTrace.cpp:209` | `read` | code-source |
   332: | `evidence:templates:io:unique-flat-range` | `src/io/ReaderWriterTupiIndexedGatherIterator.cpp:451` | `start_unique_total` | code-source |
   333: | `evidence:templates:io:write-open` | `src/io/BaseReaderWriterTupi.cpp:260` | `open_write` | code-source |
   334: | `evidence:templates:scaffold:example-manual` | `examples/ex_loc_tt/src/common/process.cpp:7` | `processing_function` | code-source |
   335: | `evidence:templates:scaffold:example-wq` | `examples/ex_locrem_tt_wq/src/remote/remote.cpp:20` | `ParallelEnvironmentWorkQueue` | code-source |
   336: | `evidence:templates:scaffold:model-consumer` | `tools/newproj/models/funcs/tt/src/common/io.cpp:5` | `configure` | code-source |
   337: | `evidence:templates:scaffold:model-function` | `tools/newproj/models/funcs/tt/src/common/function.cpp:7` | `processing_function` | code-source |
   338: | `evidence:templates:scaffold:newproj-copy` | `tools/newproj/newproj.sh:98` | `cp -r` | code-source |
   339: | `evidence:templates:scaffold:newproj-substitute` | `tools/newproj/newproj.sh:134` | `function_name_placeholder` | code-source |
   340: | `evidence:templates:state:env-close` | `src/environment/BaseParallelEnvironment.cpp:629` | `close` | code-source |
   341: | `evidence:templates:state:env-fields` | `includes/environment/BaseParallelEnvironment.h:221` | `curr_work` | code-header |
   342: | `evidence:templates:state:env-prepare` | `src/environment/BaseParallelEnvironment.cpp:53` | `prepare` | code-source |
   343: | `evidence:templates:state:filter-memory` | `src/io/ReaderWriterTupiIndexedRandomGather.cpp:104` | `trace_filter` | code-source |
   344: | `evidence:templates:state:gather-aux` | `src/io/ReaderWriterTupiIndexedGatherIterator.cpp:179` | `aux_trace` | code-source |
   345: | `evidence:templates:state:gather-iterator-close` | `src/io/ReaderWriterTupiIndexedGatherIterator.cpp:255` | `close_read` | code-source |
   346: | `evidence:templates:state:indexer-close` | `src/io/BaseReaderWriterIndexedTupi.cpp:173` | `close_write` | code-source |
   347: | `evidence:templates:state:indexer-fields` | `includes/io/BaseReaderWriterIndexedTupi.h:88` | `words_index` | code-header |
   348: | `evidence:templates:state:io-close` | `src/io/IOSeismicFunction.cpp:76` | `close` | code-source |
   349: | `evidence:templates:state:io-fields` | `includes/io/IOSeismicFunction.h:167` | `inputs` | code-header |
   350: | `evidence:templates:state:parameter` | `src/parameter/CmdLineParameterSeismicFunction.cpp:10` | `CmdLineParameterSeismicFunction` | code-source |
   351: | `evidence:templates:state:progress` | `src/utils/tempUtils.cpp:43` | `~tempProgress` | code-source |
   352: | `evidence:templates:state:ref-alias` | `tools/newproj/models/funcs/tt/src/common/io.cpp:18` | `ref_reader` | code-source |
   353: | `evidence:templates:state:rw-cleanup` | `src/io/BaseReaderWriterTupi.cpp:434` | `close` | code-source |
   354: | `evidence:templates:state:rw-fields` | `includes/io/BaseReaderWriterTupi.h:39` | `data_read` | code-header |
   355: | `evidence:templates:state:trace-cleanup` | `src/io/BaseReaderWriterTupi.cpp:531` | `clean_traces` | code-source |
   356: | `evidence:templates:state:wq-cleanup` | `src/environment/ParallelEnvironmentWorkQueue.cpp:418` | `work_queue_task_delete` | code-source |
   357: | `evidence:templates:state:wq-fields` | `includes/environment/ParallelEnvironmentWorkQueue.h:121` | `queue` | code-header |
   358: | `evidence:templates:state:xtp-buffers` | `src/io/ReaderWriterTupiIndexedGatherIterator.cpp:534` | `free` | code-source |
   359: | `evidence:templates:thread:local-serial` | `src/environment/LocalEnvironment.cpp:39` | `process` | code-source |
   360: | `evidence:templates:thread:omp-critical` | `src/io/ReaderWriterTupiIndexedRandomGather.cpp:123` | `uitp_indexed_iterator_init` | code-source |
   361: | `evidence:templates:thread:poll-index` | `src/io/BaseReaderWriterIndexedTupi.cpp:356` | `index_exists` | code-source |
   362: | `evidence:templates:thread:remote-read` | `src/environment/BaseParallelEnvironment.cpp:605` | `read_thread` | code-source |
   363: | `evidence:templates:thread:wq-detach` | `src/environment/ParallelEnvironmentWorkQueue.cpp:234` | `launch_thread` | code-source |
   364: | `evidence:templates:thread:write-join` | `src/environment/BaseParallelEnvironment.cpp:751` | `joinable` | code-source |
   365: | `evidence:templates:thread:write-overlap` | `src/environment/BaseParallelEnvironment.cpp:725` | `write_threads` | code-source |
````

## Guia completo — tupi

**FONTE INTEGRAL:** `/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/baseline-v1/map/bibliotecas/tupi.md`  
**SHA-256:** `49a7291221b68f124f713a185ad0c3938d77ecd3e12cbd3efd307d008bf7a5c9`  
Prefixos `linha:` acrescentados; nenhuma linha da fonte foi omitida.

````markdown
     1: # Mapa arquitetural: tupi
     2: 
     3: Canon: [02-canon.json](../../../production-cell-mapeamento/02-canon.json)
     4: 
     5: Mapa JSON correspondente: [tupi.map.json](tupi.map.json).
     6: 
     7: ## Identity and coverage
     8: 
     9: - [fato observado] `tupi` tem project root `0647f4acf044c922930405d6af5f5a3162eb5ec5`. O checkout selecionado estava na branch `tutorial_fixes`, HEAD `fc30525a444f9dd385e93e9f855d6ae06e85eeff`, com working tree dirty. As consultas git locais mostraram 7 tracked modifications, 14 documentos untracked e 4 arquivos untracked em um dataset de teste; esse estado anterior foi preservado.
    10: - [fato observado] O baseline C/C++/Fortran é o HEAD declarado, porque esses arquivos nativos não estavam modificados. As evidências congeladas são lidas nesse HEAD; a working tree não é tratada silenciosamente como se fosse o commit.
    11: - **Working-tree-only, separado do baseline:** `Fontes/python/tupi.i` implementa `get_minmax_header_words` e `Fontes/python/itp/itp.py` acrescenta `ItpReader.header_minmax`. Somente essas duas entradas das 260 APIs usam ids `python-working*`; as demais modificações locais não acrescentaram APIs ao mapa (`evidence:tupi:api-python-get_minmax_header_words`, `evidence:tupi:working-itpheader-minmax`).
    12: - Cobertura de produção: 9 public headers C instalados, fontes C nativos, bindings Fortran/Python, regras CMake/tgmake e teste específico de parallel write. Não foram lidos outros checkouts, worktrees ou PRs e não houve acesso de rede.
    13: - O mapa contém **4 camadas, 13 módulos, 260 public APIs, 10 objetos de state, 19 couplings e 328 referências de evidência**.
    14: - Não foram executados build, testes, SWIG ou benchmarks. O `nm` de um binário local já existente foi apenas verificação suplementar de linkage e não substituiu headers/build como evidência primária.
    15: 
    16: ## Layers and responsibilities
    17: 
    18: - [fato observado] `c-public-api`: oferece a superfície C/C++ instalada para lifecycle do dado, I/O sequencial/random, iteradores, metadata, words, traces e errors. Tipos concretos conectam essa camada diretamente à ITP (`evidence:tupi:build-file-set`, `evidence:tupi:types-data`, `evidence:tupi:io-open-impl`, `evidence:tupi:word-direct-forward`).
    19: - [fato observado] `binding-api`: expõe a C API e adaptadores Fortran/Python. Além de conversões, os bindings têm regras próprias de ownership; pyitp acrescenta reader/writer e views de metadata (`evidence:tupi:build-fortran-target`, `evidence:tupi:build-python-setup`, `evidence:tupi:build-python-package`, `evidence:tupi:fortran-data-lifetime`).
    20: - [fato observado] `positioning-internal`: mantém em cada `tupi_data` o mapa de contagens de records por partition/segment para random access e consultas de posição. Essa estrutura não retém payloads de segment e não constitui `segment cache` (`evidence:tupi:map-public-layout`, `evidence:tupi:map-calc`, `evidence:tupi:io-random-kind`).
    21: - [fato observado] `support-internal`: reúne logging com efeito lateral em `errno` e especificações SWIG legadas fora das rotas principais de build (`evidence:tupi:logging-errno`, `evidence:tupi:legacy-old-binding`, `evidence:tupi:tgmake-python-generation`).
    22: - Forwarders triviais, como contagens de words delegadas ao descriptor ITP, são distinguidos das composições tupi: lifecycle, posicionamento, iteradores, agregações minmax e operações online/pipe (`evidence:tupi:word-direct-forward`, `evidence:tupi:word-global-minmax`, `evidence:tupi:io-open-impl`).
    23: 
    24: ## Public API
    25: 
    26: A contagem reproduzida do JSON é de **260 entradas**. O `FILE_SET` instala os headers C, enquanto as superfícies Fortran e Python são comprovadas pelos próprios bindings e regras de package (`evidence:tupi:build-file-set`, `evidence:tupi:build-fortran-target`, `evidence:tupi:build-python-setup`, `evidence:tupi:build-python-package`).
    27: 
    28: | Superfície | Entradas | Conteúdo |
    29: | --- | ---: | --- |
    30: | C | 198 | 122 functions, 18 types e 58 constants |
    31: | C++ | 1 | header agregador com linkage `extern "C"` |
    32: | Fortran | 34 | módulo SWIG agregado e 33 adaptadores específicos |
    33: | Python | 27 | 6 types e 21 bindings, incluindo os dois locais `python-working*` |
    34: | **Total** | **260** | **122 functions, 24 types, 58 constants e 56 bindings** |
    35: 
    36: - **C/C++:** `tupi/tupi.h` agrega types, errors, I/O, iterators, metadata, words e traces; `tupi_cleanup.h` também aparece no `FILE_SET`. A public ABI usa aliases ITP e structs concretas, não uma interface opaque (`evidence:tupi:public-aggregate`, `evidence:tupi:public-extern-cpp`, `evidence:tupi:itp-public-includes`, `evidence:tupi:types-data`, `evidence:tupi:build-file-set`).
    37: - **Fortran:** os adaptadores convertem unions/values, arrays e traces, substituem lifecycle C por `tupi_new_data_f`/`tupi_delete_data_f`, criam typed accessors e oferecem cópia/bind de buffers (`evidence:tupi:api-fortran-tupi_new_data_f`, `evidence:tupi:api-fortran-tupi_delete_data_f`, `evidence:tupi:api-fortran-tupi_trace_bind_header`, `evidence:tupi:api-fortran-tupi_get_minmax_header_words_f`).
    38: - **Python:** `%module tupi` inclui a C API e `itp/word.h`; pyitp publica `ItpReader`, `ItpWriter`, `Descriptor`, `Trace` e dictionaries/views de words. A iteração de reader reutiliza um único `tupi_trace` (`evidence:tupi:binding-python-swig`, `evidence:tupi:api-python-itp.itpreader`, `evidence:tupi:api-python-itp.itpwriter`, `evidence:tupi:api-python-itp.itp_core.trace`, `evidence:tupi:python-reader-traces`).
    39: - **Divergência local explícita:** no HEAD, `tupi_get_minmax_header_words` era um stub Python; na working tree, `get_minmax_header_words` monta os arrays e chama a função C, e `header_minmax` passa a expor esse resultado. Essa diferença não foi retroaplicada ao baseline nem apagada do estado local (`evidence:tupi:api-python-get_minmax_header_words`, `evidence:tupi:working-itpheader-minmax`).
    40: - **Intenção versus exportação:** `tupi_cleanup.h` diz privativo e três helpers de metadata dizem internal, mas os headers são instalados. O mapa segue a exportação C efetiva; os três helpers de metadata são explicitamente ignorados no binding Fortran (`evidence:tupi:cleanup-private-comment`, `evidence:tupi:metadata-internal-comment`, `evidence:tupi:metadata-fortran-ignore`, `evidence:tupi:build-file-set`).
    41: - Linkage global sem declaração pública não foi promovido a API. Foram separados 16 helpers internos, incluindo os de `data-map`, `tupi_exec_metadata`, `tupi_validate_err_code` e os `*_read_direct_kind` sem header (`evidence:tupi:map-init`, `evidence:tupi:metadata-exec`, `evidence:tupi:error-msg-impl`, `evidence:tupi:io-random-kind`).
    42: 
    43: ## Internal modules
    44: 
    45: - `types` (public) — Aliases de tipos ITP, structs públicas de dataset/trace/layout, estados e constantes de layout e metadata. (`evidence:tupi:types-data`, `evidence:tupi:error-global-table`).
    46: - `io` (public) — Cria/abre/fecha/destrói estruturas tupi_data, coordena partitions e segments, realiza leitura/escrita sequencial, random, online e pipe, layout e sorting ids. (`evidence:tupi:io-new-data`, `evidence:tupi:io-open-impl`, `evidence:tupi:io-random-kind`, `evidence:tupi:io-read-pipe`).
    47: - `iterator` (public) — Itera dataset/partition/segment/trace por flags compartilhadas no próprio tupi_data e troca os handles correntes nas transições. (`evidence:tupi:iterator-comments`, `evidence:tupi:iterator-next-part`, `evidence:tupi:iterator-next-segment`).
    48: - `word` (public) — Encaminha consultas triviais ao descriptor ITP e compõe edição/leitura de words com agregações globais de min/max por partitions. (`evidence:tupi:word-direct-forward`, `evidence:tupi:word-global-minmax`).
    49: - `trace` (public) — Aloca, copia e libera buffers de header/samples conforme os tamanhos do descriptor aberto; o chamador mantém o struct externo. (`evidence:tupi:trace-new`, `evidence:tupi:trace-delete`).
    50: - `metadata` (public) — Localiza, aguarda, copia e cria links de Grid/Indice e metadata arbitrário por filesystem e comandos POSIX shell. (`evidence:tupi:metadata-exec`, `evidence:tupi:metadata-check`, `evidence:tupi:metadata-internal-comment`).
    51: - `error` (public) — Define códigos e mensagens de erro, logging e finalização opcional do processo com cleanup. (`evidence:tupi:error-enum`, `evidence:tupi:error-global-table`, `evidence:tupi:error-halt`).
    52: - `cleanup` (public) — Libera tupi_data após erro sem abortar diretamente; seu comentário de intenção privada diverge da instalação pública do header. (`evidence:tupi:cleanup-impl`, `evidence:tupi:cleanup-private-comment`, `evidence:tupi:build-file-set`).
    53: - `data-map` (internal) — Aloca e atualiza um array por partition com contagens do primeiro/último segment e número de segments, com reuse offline e recálculo online. (`evidence:tupi:map-init`, `evidence:tupi:map-calc`, `evidence:tupi:map-clear`).
    54: - `fortran-binding` (public) — Gera módulos Fortran e adapta unions C, arrays, genéricos, traces e ownership de tupi_data alocado pelo wrapper. (`evidence:tupi:build-fortran-target`, `evidence:tupi:fortran-data-lifetime`, `evidence:tupi:fortran-data-free`).
    55: - `python-binding` (public) — Empacota o módulo SWIG tupi e o pacote itp, com leitura sequencial por generator, escrita simples, dictionaries de words e NumPy views sobre buffers do trace. (`evidence:tupi:build-python-setup`, `evidence:tupi:build-python-package`, `evidence:tupi:python-reader-traces`, `evidence:tupi:python-trace-buffer`).
    56: - `legacy-swig` (internal) — Conserva tupi.i/tupi_swig.h e swigpy/pytupi.i fora da rota CMake principal e da geração Python tgmake atual. (`evidence:tupi:legacy-old-binding`, `evidence:tupi:tgmake-python-generation`).
    57: - `logging` (internal) — Emite logs em stderr e zera errno no macro log_err; não estabelece sincronização entre chamadas. (`evidence:tupi:logging-errno`).
    58: 
    59: - `data-map` é o único estado cache-like encontrado: guarda primeiro/último record e contagem de segments por partition, com reuse offline e recálculo online. Não é `segment cache`. Nenhuma batch API de traces foi encontrada nas declarações ou implementações cobertas; loops de minmax não foram renomeados como batch (`evidence:tupi:map-public-layout`, `evidence:tupi:map-init`, `evidence:tupi:map-calc`, `evidence:tupi:map-clear`, `evidence:tupi:word-global-minmax`).
    60: 
    61: ## Dependencies
    62: 
    63: A direção é sempre **consumer → provider**. Arestas abaixo requerem include, link ou uso de símbolo, não proximidade de diretórios.
    64: 
    65: | Consumer | Provider | Kind/scope | Evidência |
    66: | --- | --- | --- | --- |
    67: | `tupi` | `itp` | include/internal | Headers públicos ITP (`evidence:tupi:itp-public-includes`) |
    68: | `tupi`, `tupi_fortran` | `itp::itp` | link/internal | `find_package` e `target_link_libraries` (`evidence:tupi:itp-find-package`, `evidence:tupi:itp-link-target`) |
    69: | `tupi` | `itp` | symbol/internal | `itp_data_open`, escritas por segment e forwarders de descriptor (`evidence:tupi:io-open-impl`, `evidence:tupi:io-write-impl`, `evidence:tupi:word-direct-forward`) |
    70: | `tupi`/Python binding | `itp` | include-symbol/binding internal | `%include` de `itp/word.h` e wrappers de descriptor (`evidence:tupi:binding-python-swig`, `evidence:tupi:api-python-tupi_iter_global_word`) |
    71: | `pyitp` | `numpy` | build+symbol/external | Dependency declarada e views NumPy sobre buffers (`evidence:tupi:python-numpy-dependency`, `evidence:tupi:python-trace-buffer`) |
    72: | `tupi` | C/POSIX e shell | include+symbol/external | `system`, `popen`, `sleep`, `cp`, `find`, `ls` e `grep` em metadata/Grid (`evidence:tupi:metadata-exec`, `evidence:tupi:metadata-check`, `evidence:tupi:io-grid-system`) |
    73: | build `tupi` | SWIG | build/external | Targets Fortran e geração Python tgmake (`evidence:tupi:build-fortran-target`, `evidence:tupi:tgmake-python-generation`) |
    74: | `tupi I/O`, iterators | `data-map` interno | include+symbol/internal | Inicialização/atualização/consulta do mapa no posicionamento (`evidence:tupi:map-init`, `evidence:tupi:map-calc`, `evidence:tupi:io-random-kind`, `evidence:tupi:iterator-next-segment`) |
    75: 
    76: - Não foram inferidas dependências de `BaseGeof`, MPI ou de outro checkout apenas por convenção de nome. CMake/tgmake são rotas distintas: C11 + targets CMake versus C99 + geração Python tgmake (`evidence:tupi:build-static-library`, `evidence:tupi:build-fortran-target`, `evidence:tupi:cmake-c11`, `evidence:tupi:tgmake-c99`, `evidence:tupi:tgmake-python-generation`).
    77: - `tupi_swig.h` é identificado como old Python binding; a rota atual usa `Fontes/python/tupi.i`. As especificações legadas não foram somadas à public API sem build que as provesse (`evidence:tupi:legacy-old-binding`, `evidence:tupi:tgmake-python-generation`, `evidence:tupi:build-python-setup`).
    78: 
    79: ## Ownership and lifetime
    80: 
    81: - **tupi_data** — owner: Caller owns the outer struct in C; tupi owns descriptor, ITP handles, paths and embedded map resources until close/delete transitions. The Fortran wrapper additionally owns the outer allocation. Create/open: tupi_new_data; tupi_new_data_f in Fortran. Destroy/close: tupi_delete_data; tupi_delete_data_f in Fortran. Lifetime: DATA_INIT após new; DATA_OPEN após open; DATA_CLOSED após close; DATA_ERROR em várias falhas. Reabrir pode ocorrer de INIT/CLOSED. partition/segment correntes são fechados ou substituídos nas transições e delete libera os recursos retidos. (`evidence:tupi:types-data`, `evidence:tupi:io-new-data`, `evidence:tupi:io-open-impl`, `evidence:tupi:io-close-impl`, `evidence:tupi:io-delete-impl`, `evidence:tupi:fortran-data-lifetime`, `evidence:tupi:fortran-data-free`).
    82: - **tupi_trace, tupi_trace_header e tupi_trace_samples** — owner: Caller owns the outer structs and must release library-allocated value buffers with the delete operations; copy operations may allocate destination buffers. Create/open: tupi_new_trace, tupi_new_trace_header, tupi_new_trace_samples, tupi_copy_trace*. Destroy/close: tupi_delete_trace e tupi_delete_trace_header para os buffers, não para o struct externo. Lifetime: Buffers válidos após criação com tupi_data aberto até delete; os buffers permanecem independentes do cursor do dataset, salvo views emprestadas criadas pelos bindings. (`evidence:tupi:trace-new`, `evidence:tupi:trace-delete`, `evidence:tupi:trace-copy`).
    83: - **tupi_data_map embutido em tupi_data** — owner: Owned by its containing tupi_data; storage is reallocated as partitions become known and released by clear/delete/open-error. Create/open: tupi_init_data_map sob demanda; tap enrichment por tupi_update_data_map e tupi_calculate_data_map. Destroy/close: tupi_clear_data_map. Lifetime: Lazy desde a primeira open/init até delete ou falha de open; offline reutiliza entradas preenchidas, online recalcula o último segment. Armazena contagens, não conteúdo de segments. (`evidence:tupi:map-public-layout`, `evidence:tupi:map-init`, `evidence:tupi:map-calc`, `evidence:tupi:map-clear`, `evidence:tupi:io-delete-impl`).
    84: - **itp_descriptor_t retido por tupi_data** — owner: tupi_data owns a newly created or deep-copied descriptor; tupi_get_descriptor returns a borrowed const reference. Create/open: tupi_new_data; tupi_set_descriptor ou carga durante tupi_open. Destroy/close: itp_descriptor_free em tupi_set_descriptor, read open e tupi_delete_data. Lifetime: Entre new/load e delete; a referência de tupi_get_descriptor não deve sobreviver ao owner nem a substituições do descriptor. (`evidence:tupi:io-new-data`, `evidence:tupi:io-descriptor-get`, `evidence:tupi:io-descriptor-set`, `evidence:tupi:io-delete-impl`).
    85: - **tupi_word e aliases tupi_global_word/tupi_header_word** — owner: Caller owns the struct value; strings returned by tupi_get_word_key/tupi_get_word_desc are fresh allocations owned by the caller. Create/open: tupi_new_word; tupi_copy_word; consultas preenchem o struct. Destroy/close: free para as strings retornadas por get_word_key/get_word_desc; nenhum destroy para o struct. Lifetime: Valor independente, copiável; as strings alocadas precisam ser liberadas pelo consumidor após uso. (`evidence:tupi:word-new`, `evidence:tupi:word-key-allocation`, `evidence:tupi:word-desc-allocation`).
    86: - **word_ids retornado por tupi_get_sorting_ids** — owner: Caller receives a malloc-allocated C array; no matching tupi deallocator exists in the inspected public surface. Create/open: tupi_get_sorting_ids. Destroy/close: free pelo caller C; lifetime/deallocation do pointer Fortran permanece OPEN. Lifetime: O array independe de tupi_data após a cópia; o wrapper Fortran c_f_pointer usa a mesma alocação sem rotina específica de liberação no adaptador lido. (`evidence:tupi:io-sorting-ids`, `evidence:tupi:fortran-sorting-ids`).
    87: - **TUPI_ERROR_MESSAGES e TUPI_METADATA_NAME** — owner: Process-wide static storage exported by tupi; pointees are string literals but pointer arrays are not declared const. Create/open: None. Destroy/close: None. Lifetime: Duração do processo; compartilhado por todas as instâncias tupi_data e consumidores que ligam a biblioteca. (`evidence:tupi:error-global-table`, `evidence:tupi:metadata-global-table`).
    88: - **errno usado pelo logging** — owner: C runtime/thread-local state as supplied by the platform; tupi logging resets it to zero and does not wrap the mutation in a library lock. Create/open: None. Destroy/close: None. Lifetime: Estado do ambiente de execução alterado incidentalmente por log_err, fora do ownership de tupi_data. (`evidence:tupi:logging-errno`).
    89: - **itp.ItpReader e itp.ItpWriter** — owner: Python object owns its SWIG tupi_data and delegates close/delete; reader traces uses one reusable tupi_trace buffer. Create/open: __init__. Destroy/close: close e __del__. Lifetime: Aberto no construtor até close; reader reutiliza um trace ao produzir wrappers Trace, portanto as views devem ser entendidas como emprestadas e não como cópias independentes. (`evidence:tupi:python-reader-traces`, `evidence:tupi:python-reader-close`, `evidence:tupi:python-trace-buffer`).
    90: - **itp.itp_core.Trace e NumPy samples view** — owner: Trace borrows a SWIG tupi_trace; samples is a NumPy view created from its address, not an owning copy. Create/open: Trace(data, tupi_trace). Destroy/close: None. Lifetime: Válida apenas enquanto o buffer do tupi_trace subjacente permanecer válido e não for reutilizado; ItpReader reutiliza esse buffer durante a iteração. (`evidence:tupi:python-trace-buffer`, `evidence:tupi:python-reader-traces`).
    91: 
    92: - [questão aberta] `word_ids` é alocado para o caller C e reutilizado pelo pointer Fortran, mas nenhum deallocator Fortran específico aparece no adaptador lido. Não foi presumido free indireto (`evidence:tupi:io-sorting-ids`, `evidence:tupi:fortran-sorting-ids`).
    93: - [questão aberta] `tupi_err_msg` declara `const char*`, porém a implementação lida imprime e não tem `return`; não se atribuiu uma string nem um lifetime válido a esse retorno (`evidence:tupi:error-msg-impl`).
    94: 
    95: ## State and concurrency
    96: 
    97: - `tupi_data` concentra `DATA_INIT/OPEN/CLOSED/ERROR`, modes, posições 1-based, handles atuais, paths, sorting ids, layout, retry/online config e flags dos três níveis de iterator. Reabrir é aceito de INIT/CLOSED; muitas falhas marcam DATA_ERROR (`evidence:tupi:types-data`, `evidence:tupi:io-open-impl`, `evidence:tupi:io-close-impl`, `evidence:tupi:io-num-record-sentinel`).
    98: - Iterators de dataset/partition/segment compartilham `it_part_start`, `it_seg_start` e `it_rec_start` no próprio objeto, sem contextos independentes. `next` fecha/reabre handles e reinicia flags inferiores (`evidence:tupi:types-data`, `evidence:tupi:iterator-comments`, `evidence:tupi:iterator-next-part`, `evidence:tupi:iterator-next-segment`).
    99: - Random access exige `ACCESS_RANDOM`, atualiza o mapa e pode fechar/reabrir `tupi_data` ao mudar de partition. O cálculo record→segment pressupõe que todos os segments, exceto o último, têm o mesmo número de records (`evidence:tupi:io-random-open`, `evidence:tupi:io-random-kind`, `evidence:tupi:io-partition-kind`, `evidence:tupi:map-calc`).
   100: - Online configura `max_attempts=-1` e delega espera à ITP; metadata faz polling próprio com `sleep`. Pipe é um stream sem handles normais de partition/segment e rejeita avanços desses níveis (`evidence:tupi:io-online-open`, `evidence:tupi:io-open-impl`, `evidence:tupi:metadata-check`, `evidence:tupi:io-read-pipe`, `evidence:tupi:iterator-next-part`).
   101: - `TUPI_ERROR_MESSAGES` e `TUPI_METADATA_NAME` possuem storage compartilhado de processo e slots de ponteiro mutáveis. `log_err` escreve `stderr` e zera `errno`, fora do isolamento por objeto (`evidence:tupi:error-global-table`, `evidence:tupi:metadata-global-table-coupling`, `evidence:tupi:logging-errno`).
   102: - O desenho de paralelismo visível é producer/partition com objetos/processos distintos; o teste usa `fork` e write sinaliza a última partition. O teste lido define `num_parts=1`, portanto não mede escalabilidade nem atomicidade multiwriter (`evidence:tupi:test-parallel-fork`, `evidence:tupi:test-parallel-count`, `evidence:tupi:io-write-impl`, `evidence:tupi:map-init`).
   103: - [questão aberta] Thread-safety e reentrância não foram estabelecidos para um mesmo `tupi_data`, globals, bindings ou providers. Não houve execução concorrente nem sync primitive adicional atribuída à biblioteca.
   104: 
   105: ## Coupling and invariants
   106: 
   107: - **itp-link-include** (build) — tupi depends on internal provider itp by public includes, find_package(itp REQUIRED) and public link of both tupi and tupi_fortran to itp::itp. (`evidence:tupi:itp-public-includes`, `evidence:tupi:itp-find-package`, `evidence:tupi:itp-link-target`).
   108: - **itp-symbol-usage** (other) — A camada não apenas reexporta tipos: open/read/write chamam itp_data_*, itp_partition_* e itp_segment_* diretamente, enquanto word chama operações do descriptor ITP. (`evidence:tupi:io-open-impl`, `evidence:tupi:io-write-impl`, `evidence:tupi:word-direct-forward`).
   109: - **public-itp-abi** (public-type) — A public ABI expõe aliases para tipos ITP e structs tupi_data concretas com itp_descriptor_t, itp_data_t, itp_partition_t e itp_segment_t; consumer fica acoplado aos headers e invariantes de 1-based positions. (`evidence:tupi:itp-public-includes`, `evidence:tupi:types-data`, `evidence:tupi:types-1based`).
   110: - **trivial-word-forwarders** (other) — Casos triviais incluem aliases de tipos e forwarders diretos de contagens e acesso a words para ITP; agregações minmax e coordenação de estado/I/O são composições tupi, não simples renomeações. (`evidence:tupi:word-direct-forward`, `evidence:tupi:word-global-minmax`, `evidence:tupi:itp-public-includes`, `evidence:tupi:io-open-impl`).
   111: - **random-map-invariant** (io) — Random access por dataset/partition exige ACCESS_RANDOM e mantém mapa por tupi_data; o cálculo record→segment assume que todos os segments, exceto o último, têm a mesma quantidade de records. (`evidence:tupi:io-random-open`, `evidence:tupi:io-random-kind`, `evidence:tupi:io-partition-kind`, `evidence:tupi:map-calc`).
   112: - **map-reuse-not-cache** (shared-state) — A cache-like state presente é somente o mapa de contagens: offline entradas completas são reutilizadas, online último segment é recalculado; nenhum buffer de segment é retido nessa estrutura. (`evidence:tupi:map-public-layout`, `evidence:tupi:map-calc`, `evidence:tupi:map-clear`).
   113: - **shared-iterator-context** (shared-state) — Iteradores de dataset, partition e segment compartilham it_part_start, it_seg_start e it_rec_start em tupi_data, sem contextos independentes; has/next também altera handles e posição corrente. (`evidence:tupi:types-data`, `evidence:tupi:iterator-comments`, `evidence:tupi:iterator-next-part`, `evidence:tupi:iterator-next-segment`).
   114: - **partition-segment-transition** (io) — Troca sequencial de partition/segment fecha e reabre handles ITP; random access também pode fechar/reabrir tupi_data ao mudar de partition e substituir o current_segment ao mudar de segment. (`evidence:tupi:iterator-next-part`, `evidence:tupi:iterator-next-segment`, `evidence:tupi:io-partition-kind`, `evidence:tupi:io-random-kind`).
   115: - **pipe-flat-stream** (io) — Pipe usa itp_data_read_pipe/write_pipe como stream sem current_partition/current_segment e rejeita has/next de partition/segment; EOT ajusta record_count ao cursor atual. (`evidence:tupi:io-read-pipe`, `evidence:tupi:io-open-impl`, `evidence:tupi:iterator-next-part`, `evidence:tupi:io-write-impl`).
   116: - **online-polling** (io) — is_online=true configura max_attempts=-1 e passa configuração à ITP para espera por dados; metadata implementa polling próprio com sleep(wait_sec), mostrando duas esperas em camadas diferentes. (`evidence:tupi:io-online-open`, `evidence:tupi:io-open-impl`, `evidence:tupi:metadata-check`).
   117: - **parallel-partitions** (threading) — O modelo de paralelismo evidenciado é producer por partition com objetos/processos distintos e write marcando last partition; o teste usa fork, não threads internas, e está configurado com num_parts=1, portanto thread-safety não é estabelecida. (`evidence:tupi:test-parallel-fork`, `evidence:tupi:test-parallel-count`, `evidence:tupi:io-write-impl`, `evidence:tupi:map-init`).
   118: - **shared-globals** (shared-state) — TUPI_ERROR_MESSAGES e TUPI_METADATA_NAME têm storage global compartilhado e slots de ponteiro mutáveis, enquanto log_err escreve stderr e zera errno; esses efeitos ficam fora do isolamento por tupi_data. (`evidence:tupi:error-global-table`, `evidence:tupi:metadata-global-table-coupling`, `evidence:tupi:logging-errno`).
   119: - **errors-coarse-stateful** (other) — A maioria das operações retorna TUPI_ERR_NUMBER, traduz resultados ITP em grupos de erro e frequentemente marca DATA_ERROR; há ainda sentinels 0/-1/bool e tupi_halt_on_err que faz cleanup seguido de exit. (`evidence:tupi:error-enum`, `evidence:tupi:error-msg-impl`, `evidence:tupi:io-random-kind`, `evidence:tupi:error-halt`, `evidence:tupi:io-num-record-sentinel`).
   120: - **metadata-posix-shell** (io) — Metadata e Grid dependem de POSIX access/open/close e de system/popen com cp/find/ls/grep, adicionando comportamento de processo e filesystem fora da ITP. (`evidence:tupi:metadata-exec`, `evidence:tupi:metadata-check`, `evidence:tupi:io-grid-system`).
   121: - **binding-ownership** (public-type) — Fortran new/delete aloca e libera também o struct tupi_data, diferente do caller-provided struct C; Python Trace expõe NumPy views sobre buffers reutilizados pelo reader, exigindo lifetime emprestado. (`evidence:tupi:fortran-data-lifetime`, `evidence:tupi:fortran-data-free`, `evidence:tupi:python-reader-traces`, `evidence:tupi:python-trace-buffer`).
   122: - **build-dual-config** (build) — CMake produz tupi STATIC e tupi_fortran com c_std_11; tgmake usa C99 e outras opções e gera Python por SWIG separadamente, então superfície/exportação deve ser lida por rota de build e não por um único artefato presumido. (`evidence:tupi:build-static-library`, `evidence:tupi:build-fortran-target`, `evidence:tupi:cmake-c11`, `evidence:tupi:tgmake-c99`, `evidence:tupi:tgmake-python-generation`).
   123: - **public-private-ambiguity** (public-type) — tupi_cleanup.h diz privativo e três declarações de metadata dizem internal, mas os headers estão no FILE_SET público; o mapa segue a exportação efetiva C e marca a intenção conflitante como questão aberta. (`evidence:tupi:cleanup-private-comment`, `evidence:tupi:metadata-internal-comment`, `evidence:tupi:metadata-fortran-ignore`, `evidence:tupi:build-file-set`).
   124: - **legacy-binding-routes** (build) — tupi_swig.h é indicado como old Python binding no CMake, enquanto tgmake gera a partir de Fontes/python/tupi.i; não se deve somar legacy-swig à superfície principal sem build que o prove. (`evidence:tupi:legacy-old-binding`, `evidence:tupi:tgmake-python-generation`, `evidence:tupi:build-python-setup`).
   125: - **python-numpy** (build) — pyitp declara dependência numpy>=1.19.5 e usa ctypes para criar arrays sem cópia; o provider é externo ao workspace mapeado. (`evidence:tupi:python-numpy-dependency`, `evidence:tupi:python-ctypes-import`, `evidence:tupi:python-trace-buffer`).
   126: 
   127: ## Evidence and limitations
   128: 
   129: ### Classificação e método
   130: 
   131: - **Fato observado**: alegações ancoradas nas referências listadas abaixo. **Questão aberta**: limite ou contradição que não foi completada por inferência. As consultas git e contagens do artefato são identificadas separadamente das citações de código.
   132: - Evidências nativas do baseline são resolvidas no HEAD `fc30525a444f9dd385e93e9f855d6ae06e85eeff`; somente a divergência Python declarada é working-tree state. O root `0647f4acf044c922930405d6af5f5a3162eb5ec5` identifica a project identity e não substitui o HEAD revisional.
   133: - Não houve build, teste, SWIG ou benchmark. O arquivo estático existente associado ao HEAD ajudou apenas a identificar 16 helpers link-visible sem declaração pública; ele não foi reconstruído.
   134: - A pesquisa lexical por `segment.?cache`, `batch` e `lote` em `Fontes/**` e `Includes/**`, no HEAD e na working tree, retornou zero ocorrências. Isso sustenta somente a ausência no checkout medido, não uma afirmação sobre PRs, branches remotas ou outros checkouts.
   135: - Permanecem abertos: intenção private/internal versus exportação, deallocation Fortran de `word_ids`, ausência de `return` em `tupi_err_msg` e thread-safety. A suposição de uniformidade de records por segment em random access é um invariante explícito, não uma regra generalizada a formatos fora do código lido (`evidence:tupi:cleanup-private-comment`, `evidence:tupi:metadata-internal-comment`, `evidence:tupi:io-sorting-ids`, `evidence:tupi:fortran-sorting-ids`, `evidence:tupi:error-msg-impl`, `evidence:tupi:io-partition-kind`).
   136: - O mapa usa 122 C functions públicas declaradas e separa APIs da working tree por id; não transforma loops internos de minmax em batch nem o record map em `segment cache` (`evidence:tupi:word-global-minmax`, `evidence:tupi:map-public-layout`, `evidence:tupi:map-calc`).
   137: 
   138: ### Limitações registradas no mapa
   139: 
   140: 1. Checkout medido sem rede nem PR: branch tutorial_fixes, HEAD fc30525a444f9dd385e93e9f855d6ae06e85eeff e project root 0647f4acf044c922930405d6af5f5a3162eb5ec5. Working tree estava dirty com 7 arquivos tracked modificados (Fontes/python/README-dev.md, build.sh, install.sh, itp/itp.py, itp/itp_core.py, tupi.i e Fontes/tgmake_gera.sh), 14 documentos untracked em Docs/resumo_técnico e 4 arquivos untracked em um dataset de Testes/Dados/Out.
   141: 2. O baseline estrutural C/C++/Fortran é o HEAD identificado; os arquivos nativos usados não estavam modificados. Working-tree state separado: Fontes/python/tupi.i substitui o stub tupi_get_minmax_header_words do HEAD pela função get_minmax_header_words e itp.py acrescenta ItpReader.header_minmax; somente essas duas entradas Python do mapa são exclusivas da working tree e estão prefixadas python-working ou identificadas aqui. As demais modificações não introduziram APIs mapeadas.
   142: 3. Não houve evidência de segment cache no HEAD nem na working tree pesquisada. Em particular, nenhum conteúdo de PR foi presumido: tupi_data_map armazena apenas contagens para posicionamento e não dados de segment. A pesquisa lexical por segment.?cache, batch e lote em Fontes e Includes retornou zero ocorrências; esse check é uma limitação de cobertura lexical, não prova sobre branches ou PRs.
   143: 4. Nenhuma batch API para traces está declarada nas public APIs mapeadas nem implementada nos módulos de I/O lidos. Loops de agregação minmax e mapas de posição não foram reclassificados como batch.
   144: 5. OPEN — intenção versus exportação: tupi_cleanup.h declara-se privado e tupi_has_metadata/tupi_check_metadata/tupi_get_metadata_path são comentados internal, mas o build instala os headers e C exporta os símbolos. Foram incluídos na superfície pública efetiva; os três metadata helpers são omitidos pelo binding Fortran.
   145: 6. O arquivo estático existente associado ao HEAD contém símbolos globais sem declaração em public headers: tupi_{init,calculate,update,clear}_data_map, tupi_data_map_{start_of,end,first,last}, tupi_exec_metadata, tupi_validate_err_code, tupi_partition_read_direct_kind, tupi_read_direct_kind, tupi_segment_read_direct, tupi_segment_read_direct_header, tupi_segment_read_direct_samples e tupi_segment_read_direct_kind; foram tratados como internal/link-visible, não como public API declarada. Esse binário não foi reconstruído nesta tarefa.
   146: 7. OPEN — word_ids de tupi_get_sorting_ids é malloc-owned pelo caller C e o wrapper Fortran expõe o mesmo ponteiro via c_f_pointer; nenhuma operação pública específica de liberação foi encontrada no adaptador lido.
   147: 8. OPEN — tupi_err_msg declara const char* na public API, mas a implementação lida imprime e não tem return; não se atribui válida referência/lifetime de string a esse símbolo.
   148: 9. Paralelismo foi mapeado apenas quanto ao desenho producer/partition visível no código e no teste com fork. O teste lido define num_parts=1; nenhuma conclusão de escalabilidade, atomicidade multiwriter ou thread-safety foi medida.
   149: 10. Não foram executados build, testes, SWIG ou benchmarks e não se inspecionou PR/rede. A enumeração binária usou somente artefato local já existente e tags curtas do HEAD; build scripts, fontes e headers são as evidências primárias do mapa.
   150: 11. A cobertura arquitetural limita-se a fontes mantidos, headers, bindings, build e teste específico de parallel write; exemplos, documentação, datasets, binários gerados e caches de ferramentas não foram promovidos a evidência de comportamento adicional.
   151: 
   152: ### Catálogo de evidências deste mapa
   153: 
   154: Project root: `0647f4acf044c922930405d6af5f5a3162eb5ec5`. Cada citação é relativa ao checkout `tupi`; `null` indica evidência estrutural, macro gerada ou de build sem símbolo textual único na linha.
   155: 
   156: | Evidence ID | Checkout | Citation | Symbol | Source kind |
   157: | --- | --- | --- | --- | --- |
   158: | `evidence:tupi:api-c-data_closed` | tupi | `Includes/tupi/tupi_types.h:83` | `DATA_CLOSED` | code-header |
   159: | `evidence:tupi:api-c-data_error` | tupi | `Includes/tupi/tupi_types.h:79` | `DATA_ERROR` | code-header |
   160: | `evidence:tupi:api-c-data_init` | tupi | `Includes/tupi/tupi_types.h:81` | `DATA_INIT` | code-header |
   161: | `evidence:tupi:api-c-data_open` | tupi | `Includes/tupi/tupi_types.h:82` | `DATA_OPEN` | code-header |
   162: | `evidence:tupi:api-c-data_unknown` | tupi | `Includes/tupi/tupi_types.h:80` | `DATA_UNKNOWN` | code-header |
   163: | `evidence:tupi:api-c-new_trace` | tupi | `Includes/tupi/tupi_types.h:222` | `NEW_TRACE` | code-header |
   164: | `evidence:tupi:api-c-new_trace_header` | tupi | `Includes/tupi/tupi_types.h:205` | `NEW_TRACE_HEADER` | code-header |
   165: | `evidence:tupi:api-c-new_trace_samples` | tupi | `Includes/tupi/tupi_types.h:215` | `NEW_TRACE_SAMPLES` | code-header |
   166: | `evidence:tupi:api-c-new_word` | tupi | `Includes/tupi/tupi_types.h:105` | `NEW_WORD` | code-header |
   167: | `evidence:tupi:api-c-tupi_add_global_word` | tupi | `Includes/tupi/tupi_word.h:149` | `tupi_add_global_word` | code-header |
   168: | `evidence:tupi:api-c-tupi_add_header_word_new` | tupi | `Includes/tupi/tupi_word.h:244` | `tupi_add_header_word_new` | code-header |
   169: | `evidence:tupi:api-c-tupi_add_header_word_std` | tupi | `Includes/tupi/tupi_word.h:236` | `tupi_add_header_word_std` | code-header |
   170: | `evidence:tupi:api-c-tupi_attr_val` | tupi | `Includes/tupi/tupi_types.h:88` | `tupi_attr_val` | code-header |
   171: | `evidence:tupi:api-c-tupi_check_grid` | tupi | `Includes/tupi/tupi_metadata.h:28` | `tupi_check_grid` | code-header |
   172: | `evidence:tupi:api-c-tupi_check_index` | tupi | `Includes/tupi/tupi_metadata.h:31` | `tupi_check_index` | code-header |
   173: | `evidence:tupi:api-c-tupi_check_metadata` | tupi | `Includes/tupi/tupi_metadata.h:25` | `tupi_check_metadata` | code-header |
   174: | `evidence:tupi:api-c-tupi_cleanup_data` | tupi | `Includes/tupi/tupi_cleanup.h:34` | `tupi_cleanup_data` | code-header |
   175: | `evidence:tupi:api-c-tupi_close` | tupi | `Includes/tupi/tupi_io.h:188` | `tupi_close` | code-header |
   176: | `evidence:tupi:api-c-tupi_close_last_partition` | tupi | `Includes/tupi/tupi_io.h:199` | `tupi_close_last_partition` | code-header |
   177: | `evidence:tupi:api-c-tupi_compare_word` | tupi | `Includes/tupi/tupi_word.h:346` | `tupi_compare_word` | code-header |
   178: | `evidence:tupi:api-c-tupi_copy_grid` | tupi | `Includes/tupi/tupi_metadata.h:77` | `tupi_copy_grid` | code-header |
   179: | `evidence:tupi:api-c-tupi_copy_index` | tupi | `Includes/tupi/tupi_metadata.h:89` | `tupi_copy_index` | code-header |
   180: | `evidence:tupi:api-c-tupi_copy_metadata` | tupi | `Includes/tupi/tupi_metadata.h:49` | `tupi_copy_metadata` | code-header |
   181: | `evidence:tupi:api-c-tupi_copy_trace` | tupi | `Includes/tupi/tupi_trace.h:107` | `tupi_copy_trace` | code-header |
   182: | `evidence:tupi:api-c-tupi_copy_trace_header` | tupi | `Includes/tupi/tupi_trace.h:91` | `tupi_copy_trace_header` | code-header |
   183: | `evidence:tupi:api-c-tupi_copy_trace_samples` | tupi | `Includes/tupi/tupi_trace.h:75` | `tupi_copy_trace_samples` | code-header |
   184: | `evidence:tupi:api-c-tupi_copy_word` | tupi | `Includes/tupi/tupi_word.h:121` | `tupi_copy_word` | code-header |
   185: | `evidence:tupi:api-c-tupi_data` | tupi | `Includes/tupi/tupi_types.h:192` | `tupi_data` | code-header |
   186: | `evidence:tupi:api-c-tupi_data_access_mode` | tupi | `Includes/tupi/tupi_types.h:73` | `tupi_data_access_mode` | code-header |
   187: | `evidence:tupi:api-c-tupi_data_map` | tupi | `Includes/tupi/tupi_types.h:138` | `tupi_data_map` | code-header |
   188: | `evidence:tupi:api-c-tupi_data_mode` | tupi | `Includes/tupi/tupi_types.h:71` | `tupi_data_mode` | code-header |
   189: | `evidence:tupi:api-c-tupi_data_state` | tupi | `Includes/tupi/tupi_types.h:84` | `tupi_data_state` | code-header |
   190: | `evidence:tupi:api-c-tupi_del_global_word` | tupi | `Includes/tupi/tupi_word.h:189` | `tupi_del_global_word` | code-header |
   191: | `evidence:tupi:api-c-tupi_del_header_word` | tupi | `Includes/tupi/tupi_word.h:304` | `tupi_del_header_word` | code-header |
   192: | `evidence:tupi:api-c-tupi_delete_data` | tupi | `Includes/tupi/tupi_io.h:61` | `tupi_delete_data` | code-header |
   193: | `evidence:tupi:api-c-tupi_delete_trace` | tupi | `Includes/tupi/tupi_trace.h:50` | `tupi_delete_trace` | code-header |
   194: | `evidence:tupi:api-c-tupi_delete_trace_header` | tupi | `Includes/tupi/tupi_trace.h:59` | `tupi_delete_trace_header` | code-header |
   195: | `evidence:tupi:api-c-tupi_dump_layout` | tupi | `Includes/tupi/tupi_io.h:481` | `tupi_dump_layout` | code-header |
   196: | `evidence:tupi:api-c-tupi_dump_word` | tupi | `Includes/tupi/tupi_word.h:45` | `tupi_dump_word` | code-header |
   197: | `evidence:tupi:api-c-tupi_err_invalid_argument` | tupi | `Includes/tupi/tupi_error.h:38` | `TUPI_ERR_INVALID_ARGUMENT` | code-header |
   198: | `evidence:tupi:api-c-tupi_err_invalid_data_access_mode` | tupi | `Includes/tupi/tupi_error.h:45` | `TUPI_ERR_INVALID_DATA_ACCESS_MODE` | code-header |
   199: | `evidence:tupi:api-c-tupi_err_invalid_data_position` | tupi | `Includes/tupi/tupi_error.h:46` | `TUPI_ERR_INVALID_DATA_POSITION` | code-header |
   200: | `evidence:tupi:api-c-tupi_err_invalid_data_properties_copy` | tupi | `Includes/tupi/tupi_error.h:44` | `TUPI_ERR_INVALID_DATA_PROPERTIES_COPY` | code-header |
   201: | `evidence:tupi:api-c-tupi_err_invalid_data_properties_init` | tupi | `Includes/tupi/tupi_error.h:43` | `TUPI_ERR_INVALID_DATA_PROPERTIES_INIT` | code-header |
   202: | `evidence:tupi:api-c-tupi_err_invalid_data_state` | tupi | `Includes/tupi/tupi_error.h:42` | `TUPI_ERR_INVALID_DATA_STATE` | code-header |
   203: | `evidence:tupi:api-c-tupi_err_io_error_data_not_ready` | tupi | `Includes/tupi/tupi_error.h:52` | `TUPI_ERR_IO_ERROR_DATA_NOT_READY` | code-header |
   204: | `evidence:tupi:api-c-tupi_err_io_error_invalid_numsmp` | tupi | `Includes/tupi/tupi_error.h:53` | `TUPI_ERR_IO_ERROR_INVALID_NUMSMP` | code-header |
   205: | `evidence:tupi:api-c-tupi_err_io_error_on_close` | tupi | `Includes/tupi/tupi_error.h:49` | `TUPI_ERR_IO_ERROR_ON_CLOSE` | code-header |
   206: | `evidence:tupi:api-c-tupi_err_io_error_on_open` | tupi | `Includes/tupi/tupi_error.h:48` | `TUPI_ERR_IO_ERROR_ON_OPEN` | code-header |
   207: | `evidence:tupi:api-c-tupi_err_io_error_on_read` | tupi | `Includes/tupi/tupi_error.h:51` | `TUPI_ERR_IO_ERROR_ON_READ` | code-header |
   208: | `evidence:tupi:api-c-tupi_err_io_error_on_write` | tupi | `Includes/tupi/tupi_error.h:50` | `TUPI_ERR_IO_ERROR_ON_WRITE` | code-header |
   209: | `evidence:tupi:api-c-tupi_err_iterator` | tupi | `Includes/tupi/tupi_error.h:55` | `TUPI_ERR_ITERATOR` | code-header |
   210: | `evidence:tupi:api-c-tupi_err_iterator_is_over` | tupi | `Includes/tupi/tupi_error.h:59` | `TUPI_ERR_ITERATOR_IS_OVER` | code-header |
   211: | `evidence:tupi:api-c-tupi_err_iterator_partition` | tupi | `Includes/tupi/tupi_error.h:57` | `TUPI_ERR_ITERATOR_PARTITION` | code-header |
   212: | `evidence:tupi:api-c-tupi_err_iterator_segment` | tupi | `Includes/tupi/tupi_error.h:56` | `TUPI_ERR_ITERATOR_SEGMENT` | code-header |
   213: | `evidence:tupi:api-c-tupi_err_iterator_trace` | tupi | `Includes/tupi/tupi_error.h:58` | `TUPI_ERR_ITERATOR_TRACE` | code-header |
   214: | `evidence:tupi:api-c-tupi_err_layout_read` | tupi | `Includes/tupi/tupi_error.h:74` | `TUPI_ERR_LAYOUT_READ` | code-header |
   215: | `evidence:tupi:api-c-tupi_err_layout_write` | tupi | `Includes/tupi/tupi_error.h:73` | `TUPI_ERR_LAYOUT_WRITE` | code-header |
   216: | `evidence:tupi:api-c-tupi_err_metadata_copy` | tupi | `Includes/tupi/tupi_error.h:69` | `TUPI_ERR_METADATA_COPY` | code-header |
   217: | `evidence:tupi:api-c-tupi_err_metadata_link` | tupi | `Includes/tupi/tupi_error.h:71` | `TUPI_ERR_METADATA_LINK` | code-header |
   218: | `evidence:tupi:api-c-tupi_err_msg` | tupi | `Includes/tupi/tupi_error.h:84` | `tupi_err_msg` | code-header |
   219: | `evidence:tupi:api-c-tupi_err_number` | tupi | `Includes/tupi/tupi_error.h:76` | `TUPI_ERR_NUMBER` | code-header |
   220: | `evidence:tupi:api-c-tupi_err_unable_to_malloc` | tupi | `Includes/tupi/tupi_error.h:40` | `TUPI_ERR_UNABLE_TO_MALLOC` | code-header |
   221: | `evidence:tupi:api-c-tupi_err_unsupported_operation` | tupi | `Includes/tupi/tupi_error.h:39` | `TUPI_ERR_UNSUPPORTED_OPERATION` | code-header |
   222: | `evidence:tupi:api-c-tupi_err_word` | tupi | `Includes/tupi/tupi_error.h:61` | `TUPI_ERR_WORD` | code-header |
   223: | `evidence:tupi:api-c-tupi_err_word_invalid_type` | tupi | `Includes/tupi/tupi_error.h:65` | `TUPI_ERR_WORD_INVALID_TYPE` | code-header |
   224: | `evidence:tupi:api-c-tupi_err_word_read` | tupi | `Includes/tupi/tupi_error.h:63` | `TUPI_ERR_WORD_READ` | code-header |
   225: | `evidence:tupi:api-c-tupi_err_word_unavailable_key` | tupi | `Includes/tupi/tupi_error.h:64` | `TUPI_ERR_WORD_UNAVAILABLE_KEY` | code-header |
   226: | `evidence:tupi:api-c-tupi_err_word_unavailable_word` | tupi | `Includes/tupi/tupi_error.h:66` | `TUPI_ERR_WORD_UNAVAILABLE_WORD` | code-header |
   227: | `evidence:tupi:api-c-tupi_err_word_write` | tupi | `Includes/tupi/tupi_error.h:62` | `TUPI_ERR_WORD_WRITE` | code-header |
   228: | `evidence:tupi:api-c-tupi_err_word_write_invalid_character` | tupi | `Includes/tupi/tupi_error.h:67` | `TUPI_ERR_WORD_WRITE_INVALID_CHARACTER` | code-header |
   229: | `evidence:tupi:api-c-tupi_error_messages` | tupi | `Includes/tupi/tupi_error.h:20` | `TUPI_ERROR_MESSAGES` | code-header |
   230: | `evidence:tupi:api-c-tupi_error_messages_count` | tupi | `Includes/tupi/tupi_error.h:23` | `TUPI_ERROR_MESSAGES_COUNT` | code-header |
   231: | `evidence:tupi:api-c-tupi_get_descriptor` | tupi | `Includes/tupi/tupi_io.h:509` | `tupi_get_descriptor` | code-header |
   232: | `evidence:tupi:api-c-tupi_get_global_word` | tupi | `Includes/tupi/tupi_word.h:175` | `tupi_get_global_word` | code-header |
   233: | `evidence:tupi:api-c-tupi_get_global_word_count` | tupi | `Includes/tupi/tupi_word.h:25` | `tupi_get_global_word_count` | code-header |
   234: | `evidence:tupi:api-c-tupi_get_global_word_index` | tupi | `Includes/tupi/tupi_word.h:199` | `tupi_get_global_word_index` | code-header |
   235: | `evidence:tupi:api-c-tupi_get_global_word_info` | tupi | `Includes/tupi/tupi_word.h:167` | `tupi_get_global_word_info` | code-header |
   236: | `evidence:tupi:api-c-tupi_get_header_word` | tupi | `Includes/tupi/tupi_word.h:259` | `tupi_get_header_word` | code-header |
   237: | `evidence:tupi:api-c-tupi_get_header_word_count` | tupi | `Includes/tupi/tupi_word.h:31` | `tupi_get_header_word_count` | code-header |
   238: | `evidence:tupi:api-c-tupi_get_header_word_index` | tupi | `Includes/tupi/tupi_word.h:212` | `tupi_get_header_word_index` | code-header |
   239: | `evidence:tupi:api-c-tupi_get_header_word_info` | tupi | `Includes/tupi/tupi_word.h:270` | `tupi_get_header_word_info` | code-header |
   240: | `evidence:tupi:api-c-tupi_get_header_word_value` | tupi | `Includes/tupi/tupi_word.h:279` | `tupi_get_header_word_value` | code-header |
   241: | `evidence:tupi:api-c-tupi_get_metadata_path` | tupi | `Includes/tupi/tupi_metadata.h:34` | `tupi_get_metadata_path` | code-header |
   242: | `evidence:tupi:api-c-tupi_get_minmax_header_words` | tupi | `Includes/tupi/tupi_word.h:320` | `tupi_get_minmax_header_words` | code-header |
   243: | `evidence:tupi:api-c-tupi_get_minmax_samples` | tupi | `Includes/tupi/tupi_word.h:360` | `tupi_get_minmax_samples` | code-header |
   244: | `evidence:tupi:api-c-tupi_get_minmax_sort_words` | tupi | `Includes/tupi/tupi_word.h:333` | `tupi_get_minmax_sort_words` | code-header |
   245: | `evidence:tupi:api-c-tupi_get_minmax_time` | tupi | `Includes/tupi/tupi_word.h:378` | `tupi_get_minmax_time` | code-header |
   246: | `evidence:tupi:api-c-tupi_get_num_partition` | tupi | `Includes/tupi/tupi_io.h:318` | `tupi_get_num_partition` | code-header |
   247: | `evidence:tupi:api-c-tupi_get_num_record` | tupi | `Includes/tupi/tupi_io.h:300` | `tupi_get_num_record` | code-header |
   248: | `evidence:tupi:api-c-tupi_get_num_reg_part` | tupi | `Includes/tupi/tupi_io.h:517` | `tupi_get_num_reg_part` | code-header |
   249: | `evidence:tupi:api-c-tupi_get_num_reg_seg` | tupi | `Includes/tupi/tupi_io.h:519` | `tupi_get_num_reg_seg` | code-header |
   250: | `evidence:tupi:api-c-tupi_get_num_segment` | tupi | `Includes/tupi/tupi_io.h:309` | `tupi_get_num_segment` | code-header |
   251: | `evidence:tupi:api-c-tupi_get_num_traces` | tupi | `Includes/tupi/tupi_io.h:515` | `tupi_get_num_traces` | code-header |
   252: | `evidence:tupi:api-c-tupi_get_segment_minmax_headers` | tupi | `Includes/tupi/tupi_io.h:395` | `tupi_get_segment_minmax_headers` | code-header |
   253: | `evidence:tupi:api-c-tupi_get_segments_count` | tupi | `Includes/tupi/tupi_io.h:479` | `tupi_get_segments_count` | code-header |
   254: | `evidence:tupi:api-c-tupi_get_sort_word_count` | tupi | `Includes/tupi/tupi_word.h:37` | `tupi_get_sort_word_count` | code-header |
   255: | `evidence:tupi:api-c-tupi_get_sorting_ids` | tupi | `Includes/tupi/tupi_io.h:356` | `tupi_get_sorting_ids` | code-header |
   256: | `evidence:tupi:api-c-tupi_get_sorting_words` | tupi | `Includes/tupi/tupi_io.h:371` | `tupi_get_sorting_words` | code-header |
   257: | `evidence:tupi:api-c-tupi_get_total_partitions` | tupi | `Includes/tupi/tupi_io.h:443` | `tupi_get_total_partitions` | code-header |
   258: | `evidence:tupi:api-c-tupi_get_word_desc` | tupi | `Includes/tupi/tupi_word.h:102` | `tupi_get_word_desc` | code-header |
   259: | `evidence:tupi:api-c-tupi_get_word_index` | tupi | `Includes/tupi/tupi_word.h:92` | `tupi_get_word_index` | code-header |
   260: | `evidence:tupi:api-c-tupi_get_word_key` | tupi | `Includes/tupi/tupi_word.h:97` | `tupi_get_word_key` | code-header |
   261: | `evidence:tupi:api-c-tupi_get_word_layout` | tupi | `Includes/tupi/tupi_io.h:490` | `tupi_get_word_layout` | code-header |
   262: | `evidence:tupi:api-c-tupi_get_word_multiplicity` | tupi | `Includes/tupi/tupi_word.h:112` | `tupi_get_word_multiplicity` | code-header |
   263: | `evidence:tupi:api-c-tupi_get_word_type` | tupi | `Includes/tupi/tupi_word.h:107` | `tupi_get_word_type` | code-header |
   264: | `evidence:tupi:api-c-tupi_global_word` | tupi | `Includes/tupi/tupi_types.h:95` | `tupi_global_word` | code-header |
   265: | `evidence:tupi:api-c-tupi_halt_on_err` | tupi | `Includes/tupi/tupi_error.h:83` | `tupi_halt_on_err` | code-header |
   266: | `evidence:tupi:api-c-tupi_has_metadata` | tupi | `Includes/tupi/tupi_metadata.h:22` | `tupi_has_metadata` | code-header |
   267: | `evidence:tupi:api-c-tupi_has_next_partition` | tupi | `Includes/tupi/tupi_iterator.h:34` | `tupi_has_next_partition` | code-header |
   268: | `evidence:tupi:api-c-tupi_has_next_segment` | tupi | `Includes/tupi/tupi_iterator.h:41` | `tupi_has_next_segment` | code-header |
   269: | `evidence:tupi:api-c-tupi_has_next_trace` | tupi | `Includes/tupi/tupi_iterator.h:48` | `tupi_has_next_trace` | code-header |
   270: | `evidence:tupi:api-c-tupi_header_word` | tupi | `Includes/tupi/tupi_types.h:100` | `tupi_header_word` | code-header |
   271: | `evidence:tupi:api-c-tupi_hoe` | tupi | `Includes/tupi/tupi_error.h:92` | `tupi_hoe` | code-header |
   272: | `evidence:tupi:api-c-tupi_is_complete` | tupi | `Includes/tupi/tupi_io.h:521` | `tupi_is_complete` | code-header |
   273: | `evidence:tupi:api-c-tupi_is_global_word_std` | tupi | `Includes/tupi/tupi_word.h:139` | `tupi_is_global_word_std` | code-header |
   274: | `evidence:tupi:api-c-tupi_is_header_word_std` | tupi | `Includes/tupi/tupi_word.h:228` | `tupi_is_header_word_std` | code-header |
   275: | `evidence:tupi:api-c-tupi_is_last_trace` | tupi | `Includes/tupi/tupi_io.h:511` | `tupi_is_last_trace` | code-header |
   276: | `evidence:tupi:api-c-tupi_is_online` | tupi | `Includes/tupi/tupi_io.h:461` | `tupi_is_online` | code-header |
   277: | `evidence:tupi:api-c-tupi_is_pipe` | tupi | `Includes/tupi/tupi_io.h:423` | `tupi_is_pipe` | code-header |
   278: | `evidence:tupi:api-c-tupi_itdata_has_next_partition` | tupi | `Includes/tupi/tupi_iterator.h:17` | `tupi_itdata_has_next_partition` | code-header |
   279: | `evidence:tupi:api-c-tupi_itdata_has_next_segment` | tupi | `Includes/tupi/tupi_iterator.h:19` | `tupi_itdata_has_next_segment` | code-header |
   280: | `evidence:tupi:api-c-tupi_itdata_has_next_trace` | tupi | `Includes/tupi/tupi_iterator.h:21` | `tupi_itdata_has_next_trace` | code-header |
   281: | `evidence:tupi:api-c-tupi_itdata_next_partition` | tupi | `Includes/tupi/tupi_iterator.h:50` | `tupi_itdata_next_partition` | code-header |
   282: | `evidence:tupi:api-c-tupi_itdata_next_segment` | tupi | `Includes/tupi/tupi_iterator.h:52` | `tupi_itdata_next_segment` | code-header |
   283: | `evidence:tupi:api-c-tupi_itdata_next_trace` | tupi | `Includes/tupi/tupi_iterator.h:54` | `tupi_itdata_next_trace` | code-header |
   284: | `evidence:tupi:api-c-tupi_itpart_has_next_segment` | tupi | `Includes/tupi/tupi_iterator.h:23` | `tupi_itpart_has_next_segment` | code-header |
   285: | `evidence:tupi:api-c-tupi_itpart_has_next_trace` | tupi | `Includes/tupi/tupi_iterator.h:25` | `tupi_itpart_has_next_trace` | code-header |
   286: | `evidence:tupi:api-c-tupi_itpart_next_segment` | tupi | `Includes/tupi/tupi_iterator.h:56` | `tupi_itpart_next_segment` | code-header |
   287: | `evidence:tupi:api-c-tupi_itpart_next_trace` | tupi | `Includes/tupi/tupi_iterator.h:58` | `tupi_itpart_next_trace` | code-header |
   288: | `evidence:tupi:api-c-tupi_itseg_has_next_trace` | tupi | `Includes/tupi/tupi_iterator.h:27` | `tupi_itseg_has_next_trace` | code-header |
   289: | `evidence:tupi:api-c-tupi_itseg_next_trace` | tupi | `Includes/tupi/tupi_iterator.h:60` | `tupi_itseg_next_trace` | code-header |
   290: | `evidence:tupi:api-c-tupi_layout` | tupi | `Includes/tupi/tupi_types.h:126` | `tupi_layout` | code-header |
   291: | `evidence:tupi:api-c-tupi_link_index` | tupi | `Includes/tupi/tupi_metadata.h:101` | `tupi_link_index` | code-header |
   292: | `evidence:tupi:api-c-tupi_link_metadata` | tupi | `Includes/tupi/tupi_metadata.h:64` | `tupi_link_metadata` | code-header |
   293: | `evidence:tupi:api-c-tupi_max_path_length` | tupi | `Includes/tupi/tupi_types.h:38` | `TUPI_MAX_PATH_LENGTH` | code-header |
   294: | `evidence:tupi:api-c-tupi_max_sorting_keys` | tupi | `Includes/tupi/tupi_types.h:53` | `TUPI_MAX_SORTING_KEYS` | code-header |
   295: | `evidence:tupi:api-c-tupi_max_word_desc_size` | tupi | `Includes/tupi/tupi_types.h:48` | `TUPI_MAX_WORD_DESC_SIZE` | code-header |
   296: | `evidence:tupi:api-c-tupi_max_word_key_size` | tupi | `Includes/tupi/tupi_types.h:43` | `TUPI_MAX_WORD_KEY_SIZE` | code-header |
   297: | `evidence:tupi:api-c-tupi_metadata_descriptor` | tupi | `Includes/tupi/tupi_types.h:230` | `TUPI_METADATA_DESCRIPTOR` | code-header |
   298: | `evidence:tupi:api-c-tupi_metadata_descriptor_name` | tupi | `Includes/tupi/tupi_types.h:224` | `TUPI_METADATA_DESCRIPTOR_NAME` | code-header |
   299: | `evidence:tupi:api-c-tupi_metadata_grid` | tupi | `Includes/tupi/tupi_types.h:231` | `TUPI_METADATA_GRID` | code-header |
   300: | `evidence:tupi:api-c-tupi_metadata_grid_name` | tupi | `Includes/tupi/tupi_types.h:225` | `TUPI_METADATA_GRID_NAME` | code-header |
   301: | `evidence:tupi:api-c-tupi_metadata_history` | tupi | `Includes/tupi/tupi_types.h:232` | `TUPI_METADATA_HISTORY` | code-header |
   302: | `evidence:tupi:api-c-tupi_metadata_history_name` | tupi | `Includes/tupi/tupi_types.h:226` | `TUPI_METADATA_HISTORY_NAME` | code-header |
   303: | `evidence:tupi:api-c-tupi_metadata_index` | tupi | `Includes/tupi/tupi_types.h:233` | `TUPI_METADATA_INDEX` | code-header |
   304: | `evidence:tupi:api-c-tupi_metadata_index_name` | tupi | `Includes/tupi/tupi_types.h:227` | `TUPI_METADATA_INDEX_NAME` | code-header |
   305: | `evidence:tupi:api-c-tupi_metadata_name` | tupi | `Includes/tupi/tupi_types.h:236` | `TUPI_METADATA_NAME` | code-header |
   306: | `evidence:tupi:api-c-tupi_metadata_size` | tupi | `Includes/tupi/tupi_types.h:33` | `TUPI_METADATA_SIZE` | code-header |
   307: | `evidence:tupi:api-c-tupi_metadata_type` | tupi | `Includes/tupi/tupi_types.h:234` | `tupi_metadata_type` | code-header |
   308: | `evidence:tupi:api-c-tupi_new_data` | tupi | `Includes/tupi/tupi_io.h:32` | `tupi_new_data` | code-header |
   309: | `evidence:tupi:api-c-tupi_new_trace` | tupi | `Includes/tupi/tupi_trace.h:25` | `tupi_new_trace` | code-header |
   310: | `evidence:tupi:api-c-tupi_new_trace_header` | tupi | `Includes/tupi/tupi_trace.h:41` | `tupi_new_trace_header` | code-header |
   311: | `evidence:tupi:api-c-tupi_new_trace_samples` | tupi | `Includes/tupi/tupi_trace.h:33` | `tupi_new_trace_samples` | code-header |
   312: | `evidence:tupi:api-c-tupi_new_word` | tupi | `Includes/tupi/tupi_word.h:57` | `tupi_new_word` | code-header |
   313: | `evidence:tupi:api-c-tupi_next_header` | tupi | `Includes/tupi/tupi_iterator.h:74` | `tupi_next_header` | code-header |
   314: | `evidence:tupi:api-c-tupi_next_partition` | tupi | `Includes/tupi/tupi_iterator.h:88` | `tupi_next_partition` | code-header |
   315: | `evidence:tupi:api-c-tupi_next_segment` | tupi | `Includes/tupi/tupi_iterator.h:81` | `tupi_next_segment` | code-header |
   316: | `evidence:tupi:api-c-tupi_next_trace` | tupi | `Includes/tupi/tupi_iterator.h:67` | `tupi_next_trace` | code-header |
   317: | `evidence:tupi:api-c-tupi_open_read` | tupi | `Includes/tupi/tupi_io.h:108` | `tupi_open_read` | code-header |
   318: | `evidence:tupi:api-c-tupi_open_read_pipe` | tupi | `Includes/tupi/tupi_io.h:121` | `tupi_open_read_pipe` | code-header |
   319: | `evidence:tupi:api-c-tupi_open_read_random` | tupi | `Includes/tupi/tupi_io.h:138` | `tupi_open_read_random` | code-header |
   320: | `evidence:tupi:api-c-tupi_open_write` | tupi | `Includes/tupi/tupi_io.h:156` | `tupi_open_write` | code-header |
   321: | `evidence:tupi:api-c-tupi_open_write_pipe` | tupi | `Includes/tupi/tupi_io.h:174` | `tupi_open_write_pipe` | code-header |
   322: | `evidence:tupi:api-c-tupi_partition_read_direct` | tupi | `Includes/tupi/tupi_io.h:223` | `tupi_partition_read_direct` | code-header |
   323: | `evidence:tupi:api-c-tupi_partition_read_direct_header` | tupi | `Includes/tupi/tupi_io.h:231` | `tupi_partition_read_direct_header` | code-header |
   324: | `evidence:tupi:api-c-tupi_partition_read_direct_samples` | tupi | `Includes/tupi/tupi_io.h:239` | `tupi_partition_read_direct_samples` | code-header |
   325: | `evidence:tupi:api-c-tupi_read` | tupi | `Includes/tupi/tupi_io.h:207` | `tupi_read` | code-header |
   326: | `evidence:tupi:api-c-tupi_read_current` | tupi | `Includes/tupi/tupi_io.h:215` | `tupi_read_current` | code-header |
   327: | `evidence:tupi:api-c-tupi_read_current_header` | tupi | `Includes/tupi/tupi_io.h:284` | `tupi_read_current_header` | code-header |
   328: | `evidence:tupi:api-c-tupi_read_direct` | tupi | `Includes/tupi/tupi_io.h:251` | `tupi_read_direct` | code-header |
   329: | `evidence:tupi:api-c-tupi_read_direct_header` | tupi | `Includes/tupi/tupi_io.h:263` | `tupi_read_direct_header` | code-header |
   330: | `evidence:tupi:api-c-tupi_read_direct_samples` | tupi | `Includes/tupi/tupi_io.h:275` | `tupi_read_direct_samples` | code-header |
   331: | `evidence:tupi:api-c-tupi_read_layout` | tupi | `Includes/tupi/tupi_io.h:81` | `tupi_read_layout` | code-header |
   332: | `evidence:tupi:api-c-tupi_set_data_max_attempts` | tupi | `Includes/tupi/tupi_io.h:48` | `tupi_set_data_max_attempts` | code-header |
   333: | `evidence:tupi:api-c-tupi_set_descriptor` | tupi | `Includes/tupi/tupi_io.h:501` | `tupi_set_descriptor` | code-header |
   334: | `evidence:tupi:api-c-tupi_set_global_word` | tupi | `Includes/tupi/tupi_word.h:157` | `tupi_set_global_word` | code-header |
   335: | `evidence:tupi:api-c-tupi_set_header_word_value` | tupi | `Includes/tupi/tupi_word.h:289` | `tupi_set_header_word_value` | code-header |
   336: | `evidence:tupi:api-c-tupi_set_pipe` | tupi | `Includes/tupi/tupi_io.h:417` | `tupi_set_pipe` | code-header |
   337: | `evidence:tupi:api-c-tupi_set_sorting_ids` | tupi | `Includes/tupi/tupi_io.h:340` | `tupi_set_sorting_ids` | code-header |
   338: | `evidence:tupi:api-c-tupi_set_word_desc` | tupi | `Includes/tupi/tupi_word.h:75` | `tupi_set_word_desc` | code-header |
   339: | `evidence:tupi:api-c-tupi_set_word_index` | tupi | `Includes/tupi/tupi_word.h:63` | `tupi_set_word_index` | code-header |
   340: | `evidence:tupi:api-c-tupi_set_word_key` | tupi | `Includes/tupi/tupi_word.h:69` | `tupi_set_word_key` | code-header |
   341: | `evidence:tupi:api-c-tupi_set_word_multiplicity` | tupi | `Includes/tupi/tupi_word.h:87` | `tupi_set_word_multiplicity` | code-header |
   342: | `evidence:tupi:api-c-tupi_set_word_type` | tupi | `Includes/tupi/tupi_word.h:81` | `tupi_set_word_type` | code-header |
   343: | `evidence:tupi:api-c-tupi_sorting_keys` | tupi | `Includes/tupi/tupi_types.h:113` | `tupi_sorting_keys` | code-header |
   344: | `evidence:tupi:api-c-tupi_success` | tupi | `Includes/tupi/tupi_error.h:37` | `TUPI_SUCCESS` | code-header |
   345: | `evidence:tupi:api-c-tupi_test_data_max_attempts` | tupi | `Includes/tupi/tupi_types.h:60` | `TUPI_TEST_DATA_MAX_ATTEMPTS` | code-header |
   346: | `evidence:tupi:api-c-tupi_test_data_ready_sleep_time` | tupi | `Includes/tupi/tupi_types.h:66` | `TUPI_TEST_DATA_READY_SLEEP_TIME` | code-header |
   347: | `evidence:tupi:api-c-tupi_trace` | tupi | `Includes/tupi/tupi_types.h:220` | `tupi_trace` | code-header |
   348: | `evidence:tupi:api-c-tupi_trace_header` | tupi | `Includes/tupi/tupi_types.h:200` | `tupi_trace_header` | code-header |
   349: | `evidence:tupi:api-c-tupi_trace_samples` | tupi | `Includes/tupi/tupi_types.h:210` | `tupi_trace_samples` | code-header |
   350: | `evidence:tupi:api-c-tupi_update_num_reg_map` | tupi | `Includes/tupi/tupi_io.h:452` | `tupi_update_num_reg_map` | code-header |
   351: | `evidence:tupi:api-c-tupi_word` | tupi | `Includes/tupi/tupi_types.h:90` | `tupi_word` | code-header |
   352: | `evidence:tupi:api-c-tupi_word_layout` | tupi | `Includes/tupi/tupi_types.h:120` | `tupi_word_layout` | code-header |
   353: | `evidence:tupi:api-c-tupi_word_type` | tupi | `Includes/tupi/tupi_types.h:86` | `tupi_word_type` | code-header |
   354: | `evidence:tupi:api-c-tupi_write` | tupi | `Includes/tupi/tupi_io.h:291` | `tupi_write` | code-header |
   355: | `evidence:tupi:api-c-tupi_write_layout` | tupi | `Includes/tupi/tupi_io.h:71` | `tupi_write_layout` | code-header |
   356: | `evidence:tupi:api-fortran-tupi_add_global_word_double` | tupi | `Fontes/tupi_word.i:54` | `null` | binding |
   357: | `evidence:tupi:api-fortran-tupi_add_global_word_float` | tupi | `Fontes/tupi_word.i:54` | `null` | binding |
   358: | `evidence:tupi:api-fortran-tupi_add_global_word_int` | tupi | `Fontes/tupi_word.i:54` | `null` | binding |
   359: | `evidence:tupi:api-fortran-tupi_add_global_word_long` | tupi | `Fontes/tupi_word.i:54` | `null` | binding |
   360: | `evidence:tupi:api-fortran-tupi_delete_data_f` | tupi | `Fontes/tupi_io.i:64` | `tupi_delete_data_f` | binding |
   361: | `evidence:tupi:api-fortran-tupi_get_global_word_double` | tupi | `Fontes/tupi_word.i:63` | `null` | binding |
   362: | `evidence:tupi:api-fortran-tupi_get_global_word_float` | tupi | `Fontes/tupi_word.i:63` | `null` | binding |
   363: | `evidence:tupi:api-fortran-tupi_get_global_word_int` | tupi | `Fontes/tupi_word.i:63` | `null` | binding |
   364: | `evidence:tupi:api-fortran-tupi_get_global_word_long` | tupi | `Fontes/tupi_word.i:63` | `null` | binding |
   365: | `evidence:tupi:api-fortran-tupi_get_header_word_value_double` | tupi | `Fontes/tupi_word.i:82` | `null` | binding |
   366: | `evidence:tupi:api-fortran-tupi_get_header_word_value_float` | tupi | `Fontes/tupi_word.i:82` | `null` | binding |
   367: | `evidence:tupi:api-fortran-tupi_get_header_word_value_int` | tupi | `Fontes/tupi_word.i:82` | `null` | binding |
   368: | `evidence:tupi:api-fortran-tupi_get_header_word_value_long` | tupi | `Fontes/tupi_word.i:82` | `null` | binding |
   369: | `evidence:tupi:api-fortran-tupi_get_minmax_header_words_f` | tupi | `Fontes/tupi_word.i:108` | `tupi_get_minmax_header_words_f` | binding |
   370: | `evidence:tupi:api-fortran-tupi_get_minmax_sort_words_f` | tupi | `Fontes/tupi_word.i:121` | `tupi_get_minmax_sort_words_f` | binding |
   371: | `evidence:tupi:api-fortran-tupi_get_sorting_ids` | tupi | `Fontes/tupi_io.i:97` | `tupi_get_sorting_ids` | binding |
   372: | `evidence:tupi:api-fortran-tupi_get_sorting_words_f` | tupi | `Fontes/tupi_io.i:72` | `tupi_get_sorting_words_f` | binding |
   373: | `evidence:tupi:api-fortran-tupi_is_last_trace_f` | tupi | `Fontes/tupi_io.i:84` | `tupi_is_last_trace_f` | binding |
   374: | `evidence:tupi:api-fortran-tupi_new_data_f` | tupi | `Fontes/tupi_io.i:57` | `tupi_new_data_f` | binding |
   375: | `evidence:tupi:api-fortran-tupi_set_global_word_double` | tupi | `Fontes/tupi_word.i:58` | `null` | binding |
   376: | `evidence:tupi:api-fortran-tupi_set_global_word_float` | tupi | `Fontes/tupi_word.i:58` | `null` | binding |
   377: | `evidence:tupi:api-fortran-tupi_set_global_word_int` | tupi | `Fontes/tupi_word.i:58` | `null` | binding |
   378: | `evidence:tupi:api-fortran-tupi_set_global_word_long` | tupi | `Fontes/tupi_word.i:58` | `null` | binding |
   379: | `evidence:tupi:api-fortran-tupi_set_header_word_value_double` | tupi | `Fontes/tupi_word.i:75` | `null` | binding |
   380: | `evidence:tupi:api-fortran-tupi_set_header_word_value_float` | tupi | `Fontes/tupi_word.i:75` | `null` | binding |
   381: | `evidence:tupi:api-fortran-tupi_set_header_word_value_int` | tupi | `Fontes/tupi_word.i:75` | `null` | binding |
   382: | `evidence:tupi:api-fortran-tupi_set_header_word_value_long` | tupi | `Fontes/tupi_word.i:75` | `null` | binding |
   383: | `evidence:tupi:api-fortran-tupi_trace_bind_header` | tupi | `Fontes/tupi_traco.i:78` | `tupi_trace_bind_header` | binding |
   384: | `evidence:tupi:api-fortran-tupi_trace_bind_samples` | tupi | `Fontes/tupi_traco.i:87` | `tupi_trace_bind_samples` | binding |
   385: | `evidence:tupi:api-fortran-tupi_trace_get_header` | tupi | `Fontes/tupi_traco.i:37` | `tupi_trace_get_header` | binding |
   386: | `evidence:tupi:api-fortran-tupi_trace_get_samples` | tupi | `Fontes/tupi_traco.i:57` | `tupi_trace_get_samples` | binding |
   387: | `evidence:tupi:api-fortran-tupi_trace_set_header` | tupi | `Fontes/tupi_traco.i:47` | `tupi_trace_set_header` | binding |
   388: | `evidence:tupi:api-fortran-tupi_trace_set_samples` | tupi | `Fontes/tupi_traco.i:67` | `tupi_trace_set_samples` | binding |
   389: | `evidence:tupi:api-python-as_python_type` | tupi | `Fontes/python/tupi.i:103` | `as_python_type` | binding |
   390: | `evidence:tupi:api-python-asdict` | tupi | `Fontes/python/tupi.i:83` | `asdict` | binding |
   391: | `evidence:tupi:api-python-from_dict` | tupi | `Fontes/python/tupi.i:89` | `from_dict` | binding |
   392: | `evidence:tupi:api-python-get_minmax_header_words` | tupi | `Fontes/python/tupi.i:117` | `get_minmax_header_words` | binding |
   393: | `evidence:tupi:api-python-itp.itp_core.descriptor` | tupi | `Fontes/python/itp/itp_core.py:143` | `Descriptor` | binding |
   394: | `evidence:tupi:api-python-itp.itp_core.itpwordsinfodict` | tupi | `Fontes/python/itp/itp_core.py:18` | `ItpWordsInfoDict` | binding |
   395: | `evidence:tupi:api-python-itp.itp_core.itpwordsvalueddict` | tupi | `Fontes/python/itp/itp_core.py:65` | `ItpWordsValuedDict` | binding |
   396: | `evidence:tupi:api-python-itp.itp_core.trace` | tupi | `Fontes/python/itp/itp_core.py:263` | `Trace` | binding |
   397: | `evidence:tupi:api-python-itp.itpreader` | tupi | `Fontes/python/itp/__init__.py:3` | `ItpReader` | binding |
   398: | `evidence:tupi:api-python-itp.itpwriter` | tupi | `Fontes/python/itp/__init__.py:4` | `ItpWriter` | binding |
   399: | `evidence:tupi:api-python-itp_value_t_pyvalue_get` | tupi | `Fontes/python/tupi.i:111` | `itp_value_t_pyvalue_get` | binding |
   400: | `evidence:tupi:api-python-tupi_add_header_word` | tupi | `Fontes/python/tupi.i:52` | `tupi_add_header_word` | binding |
   401: | `evidence:tupi:api-python-tupi_add_sort_word` | tupi | `Fontes/python/tupi.i:55` | `tupi_add_sort_word` | binding |
   402: | `evidence:tupi:api-python-tupi_descriptor_del_global_word` | tupi | `Fontes/python/tupi.i:67` | `null` | binding |
   403: | `evidence:tupi:api-python-tupi_descriptor_del_header_word` | tupi | `Fontes/python/tupi.i:68` | `null` | binding |
   404: | `evidence:tupi:api-python-tupi_descriptor_del_sort_word` | tupi | `Fontes/python/tupi.i:69` | `null` | binding |
   405: | `evidence:tupi:api-python-tupi_dump_word_stderr` | tupi | `Fontes/python/tupi.i:72` | `tupi_dump_word_stderr` | binding |
   406: | `evidence:tupi:api-python-tupi_get_sort_word` | tupi | `Fontes/python/tupi.i:32` | `tupi_get_sort_word` | binding |
   407: | `evidence:tupi:api-python-tupi_get_sort_word_info` | tupi | `Fontes/python/tupi.i:29` | `tupi_get_sort_word_info` | binding |
   408: | `evidence:tupi:api-python-tupi_iter_global_word` | tupi | `Fontes/python/tupi.i:47` | `null` | binding |
   409: | `evidence:tupi:api-python-tupi_iter_header_word` | tupi | `Fontes/python/tupi.i:48` | `null` | binding |
   410: | `evidence:tupi:api-python-tupi_iter_sort_word` | tupi | `Fontes/python/tupi.i:49` | `null` | binding |
   411: | `evidence:tupi:api-python-tupi_set_sort_word_value` | tupi | `Fontes/python/tupi.i:35` | `tupi_set_sort_word_value` | binding |
   412: | `evidence:tupi:api-python-value_from` | tupi | `Fontes/python/tupi.i:108` | `value_from` | binding |
   413: | `evidence:tupi:api-python-value_to` | tupi | `Fontes/python/tupi.i:106` | `value_to` | binding |
   414: | `evidence:tupi:binding-fortran-modules` | tupi | `Fontes/CMakeLists.txt:86` | `swig_headers` | build |
   415: | `evidence:tupi:binding-python-swig` | tupi | `Fontes/python/tupi.i:17` | `%include` | binding |
   416: | `evidence:tupi:build-file-set` | tupi | `Fontes/CMakeLists.txt:40` | `PUBLIC` | build |
   417: | `evidence:tupi:build-fortran-target` | tupi | `Fontes/CMakeLists.txt:96` | `tupi_fortran` | build |
   418: | `evidence:tupi:build-python-package` | tupi | `Fontes/python/pyproject.toml:19` | `packages` | build |
   419: | `evidence:tupi:build-python-setup` | tupi | `Fontes/python/setup.py:7` | `setup` | build |
   420: | `evidence:tupi:build-static-library` | tupi | `Fontes/CMakeLists.txt:23` | `add_library` | build |
   421: | `evidence:tupi:cleanup-impl` | tupi | `Fontes/tupi_cleanup.c:11` | `tupi_cleanup_data` | code-source |
   422: | `evidence:tupi:cleanup-private-comment` | tupi | `Includes/tupi/tupi_cleanup.h:2` | `privativo` | code-header |
   423: | `evidence:tupi:cmake-c11` | tupi | `Fontes/CMakeLists.txt:27` | `c_std_11` | build |
   424: | `evidence:tupi:error-enum` | tupi | `Includes/tupi/tupi_error.h:36` | `TUPI_ERR_NUMBER` | code-header |
   425: | `evidence:tupi:error-global-table` | tupi | `Fontes/tupi_error.c:15` | `TUPI_ERROR_MESSAGES` | code-source |
   426: | `evidence:tupi:error-halt` | tupi | `Fontes/tupi_error.c:73` | `tupi_halt_on_err` | code-source |
   427: | `evidence:tupi:error-msg-impl` | tupi | `Fontes/tupi_error.c:57` | `tupi_err_msg` | code-source |
   428: | `evidence:tupi:fortran-data-free` | tupi | `Fontes/tupi_io.i:64` | `tupi_delete_data_f` | binding |
   429: | `evidence:tupi:fortran-data-lifetime` | tupi | `Fontes/tupi_io.i:57` | `tupi_new_data_f` | binding |
   430: | `evidence:tupi:fortran-sorting-ids` | tupi | `Fontes/tupi_io.i:97` | `tupi_get_sorting_ids` | binding |
   431: | `evidence:tupi:io-close-impl` | tupi | `Fontes/tupi_io.c:190` | `tupi_close` | code-source |
   432: | `evidence:tupi:io-delete-impl` | tupi | `Fontes/tupi_io.c:802` | `tupi_delete_data` | code-source |
   433: | `evidence:tupi:io-descriptor-get` | tupi | `Fontes/tupi_io.c:240` | `tupi_get_descriptor` | code-source |
   434: | `evidence:tupi:io-descriptor-set` | tupi | `Fontes/tupi_io.c:244` | `tupi_set_descriptor` | code-source |
   435: | `evidence:tupi:io-grid-system` | tupi | `Fontes/tupi_io.c:313` | `grid_path` | code-source |
   436: | `evidence:tupi:io-new-data` | tupi | `Fontes/tupi_io.c:125` | `tupi_new_data` | code-source |
   437: | `evidence:tupi:io-num-record-sentinel` | tupi | `Fontes/tupi_io.c:860` | `tupi_get_num_record` | code-source |
   438: | `evidence:tupi:io-online-open` | tupi | `Fontes/tupi_io.c:437` | `tupi_open_read` | code-source |
   439: | `evidence:tupi:io-open-impl` | tupi | `Fontes/tupi_io.c:272` | `tupi_open` | code-source |
   440: | `evidence:tupi:io-partition-kind` | tupi | `Fontes/tupi_io.c:587` | `tupi_partition_read_direct_kind` | code-source |
   441: | `evidence:tupi:io-random-kind` | tupi | `Fontes/tupi_io.c:683` | `tupi_read_direct_kind` | code-source |
   442: | `evidence:tupi:io-random-open` | tupi | `Fontes/tupi_io.c:443` | `tupi_open_read_random` | code-source |
   443: | `evidence:tupi:io-read-pipe` | tupi | `Fontes/tupi_io.c:514` | `tupi_read_pipe` | code-source |
   444: | `evidence:tupi:io-sorting-ids` | tupi | `Fontes/tupi_io.c:881` | `tupi_get_sorting_ids` | code-source |
   445: | `evidence:tupi:io-write-impl` | tupi | `Fontes/tupi_io.c:761` | `tupi_write` | code-source |
   446: | `evidence:tupi:iterator-comments` | tupi | `Fontes/tupi_iterator.c:21` | `TODO` | code-source |
   447: | `evidence:tupi:iterator-next-part` | tupi | `Fontes/tupi_iterator.c:96` | `tupi_itdata_next_partition` | code-source |
   448: | `evidence:tupi:iterator-next-segment` | tupi | `Fontes/tupi_iterator.c:196` | `tupi_itpart_next_segment` | code-source |
   449: | `evidence:tupi:itp-find-package` | tupi | `cmake/tupiDeps.cmake:1` | `find_package` | build |
   450: | `evidence:tupi:itp-link-target` | tupi | `Fontes/CMakeLists.txt:95` | `itp::itp` | build |
   451: | `evidence:tupi:itp-public-includes` | tupi | `Includes/tupi/tupi_types.h:12` | `itp/word.h` | code-header |
   452: | `evidence:tupi:legacy-old-binding` | tupi | `Fontes/CMakeLists.txt:13` | `tupi_swig.h` | build |
   453: | `evidence:tupi:logging-errno` | tupi | `Fontes/dbg.h:20` | `log_err` | code-source |
   454: | `evidence:tupi:map-calc` | tupi | `Fontes/tupi_data_map.c:64` | `tupi_calculate_data_map` | code-source |
   455: | `evidence:tupi:map-clear` | tupi | `Fontes/tupi_data_map.c:159` | `tupi_clear_data_map` | code-source |
   456: | `evidence:tupi:map-init` | tupi | `Fontes/tupi_data_map.c:16` | `tupi_init_data_map` | code-source |
   457: | `evidence:tupi:map-public-layout` | tupi | `Includes/tupi/tupi_types.h:128` | `tupi_data_map` | code-header |
   458: | `evidence:tupi:metadata-check` | tupi | `Fontes/tupi_metadata.c:49` | `tupi_check_metadata` | code-source |
   459: | `evidence:tupi:metadata-exec` | tupi | `Fontes/tupi_metadata.c:110` | `tupi_exec_metadata` | code-source |
   460: | `evidence:tupi:metadata-fortran-ignore` | tupi | `Fontes/tupi_metadata.i:8` | `%ignore` | binding |
   461: | `evidence:tupi:metadata-global-table` | tupi | `Fontes/tupi_types.c:48` | `TUPI_METADATA_NAME` | code-source |
   462: | `evidence:tupi:metadata-global-table-coupling` | tupi | `Fontes/tupi_types.c:48` | `TUPI_METADATA_NAME` | code-source |
   463: | `evidence:tupi:metadata-internal-comment` | tupi | `Includes/tupi/tupi_metadata.h:21` | `internal` | code-header |
   464: | `evidence:tupi:public-aggregate` | tupi | `Includes/tupi/tupi.h:12` | `tupi_types.h` | code-header |
   465: | `evidence:tupi:public-extern-cpp` | tupi | `Includes/tupi/tupi_types.h:19` | `__cplusplus` | code-header |
   466: | `evidence:tupi:python-ctypes-import` | tupi | `Fontes/python/itp/itp_core.py:11` | `ctypes` | binding |
   467: | `evidence:tupi:python-numpy-dependency` | tupi | `Fontes/python/pyproject.toml:15` | `dependencies` | build |
   468: | `evidence:tupi:python-reader-close` | tupi | `Fontes/python/itp/itp.py:102` | `close` | binding |
   469: | `evidence:tupi:python-reader-traces` | tupi | `Fontes/python/itp/itp.py:94` | `traces` | binding |
   470: | `evidence:tupi:python-trace-buffer` | tupi | `Fontes/python/itp/itp_core.py:268` | `from_address` | binding |
   471: | `evidence:tupi:test-parallel-count` | tupi | `Testes/tupi_parallel_write.cpp:147` | `num_parts` | code-source |
   472: | `evidence:tupi:test-parallel-fork` | tupi | `Testes/tupi_parallel_write.cpp:167` | `fork` | code-source |
   473: | `evidence:tupi:tgmake-c99` | tupi | `Fontes/set_ambiente.sh:50` | `std=c99` | build |
   474: | `evidence:tupi:tgmake-python-generation` | tupi | `Fontes/tgmake_gera.sh:65` | `SWIG` | build |
   475: | `evidence:tupi:trace-copy` | tupi | `Fontes/tupi_trace.c:67` | `tupi_copy_trace_samples` | code-source |
   476: | `evidence:tupi:trace-delete` | tupi | `Fontes/tupi_trace.c:140` | `tupi_delete_trace` | code-source |
   477: | `evidence:tupi:trace-new` | tupi | `Fontes/tupi_trace.c:16` | `tupi_new_trace` | code-source |
   478: | `evidence:tupi:types-1based` | tupi | `Includes/tupi/tupi_types.h:155` | `num_partition` | code-header |
   479: | `evidence:tupi:types-data` | tupi | `Includes/tupi/tupi_types.h:143` | `tupi_data` | code-header |
   480: | `evidence:tupi:word-desc-allocation` | tupi | `Fontes/tupi_word.c:100` | `tupi_get_word_desc` | code-source |
   481: | `evidence:tupi:word-direct-forward` | tupi | `Fontes/tupi_word.c:17` | `tupi_get_global_word_count` | code-source |
   482: | `evidence:tupi:word-global-minmax` | tupi | `Fontes/tupi_word.c:434` | `tupi_get_minmax` | code-source |
   483: | `evidence:tupi:word-key-allocation` | tupi | `Fontes/tupi_word.c:93` | `tupi_get_word_key` | code-source |
   484: | `evidence:tupi:word-new` | tupi | `Fontes/tupi_word.c:57` | `tupi_new_word` | code-source |
   485: | `evidence:tupi:working-itpheader-minmax` | tupi | `Fontes/python/itp/itp.py:52` | `header_minmax` | binding |
````

## Guia completo — uitp_indexer

**FONTE INTEGRAL:** `/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/baseline-v1/map/bibliotecas/uitp_indexer.md`  
**SHA-256:** `bf3e1326a0d73dccec086d821afea44963c047d536666da7e6d6e92948aff185`  
Prefixos `linha:` acrescentados; nenhuma linha da fonte foi omitida.

````markdown
     1: # Mapa arquitetural: uitp_indexer
     2: 
     3: Canon: [02-canon.json](../../../production-cell-mapeamento/02-canon.json)
     4: 
     5: Mapa JSON correspondente: [uitp_indexer.map.json](uitp_indexer.map.json).
     6: 
     7: ## Identity and coverage
     8: 
     9: - [fato observado] Projeto `uitp_indexer`, checkout `uitp_indexer`, branch `master` e HEAD
    10:   `8c4f34777c5207570ee62c6de9c05991d1b5f2fb`. O project root commit contratado é
    11:   `cd7c4b517a8d04e3663bd41b4101f3a97648b18c`.
    12: - [fato observado] `git status --short --untracked-files=all` ficou vazio antes e depois da escrita do mapa;
    13:   branch, HEAD e dirty status foram preservados nesta correção do guia.
    14: - O build produz uma biblioteca estática, instala cinco headers C e módulos Fortran, exporta o alias
    15:   `uitp_indexer::uitp_indexer` e instala duas ferramentas no caminho CMake
    16:   (`evidence:uitp_indexer:build-lib-target`, `evidence:uitp_indexer:build-alias`,
    17:   `evidence:uitp_indexer:build-export-headers`, `evidence:uitp_indexer:build-installer`,
    18:   `evidence:uitp_indexer:test-cli-install`).
    19: - Cobertura: seis fontes C, dois bindings Fortran, cinco headers instalados, dois headers internos,
    20:   13 módulos arquiteturais, cinco camadas, oito objetos de state/ownership e 23 acoplamentos.
    21:   As 112 ocorrências `TEST_CASE` catalogadas nas fontes são evidência de verificação, não ampliação da API.
    22: 
    23: ## Layers and responsibilities
    24: 
    25: - `index-building` reúne o indexador serial em RAM, o feed com external sort, a resolução compartilhada de
    26:   palavras e o adaptador OpenMP. O serial estende palavras faltantes; o feed grava somente índice novo e usa
    27:   rounds, slots, runs e fusão (`evidence:uitp_indexer:serial-resolve`,
    28:   `evidence:uitp_indexer:feed-create-impl`, `evidence:uitp_indexer:feed-trace-impl`).
    29: - `ordered-reading` abre apenas as palavras pedidas no XTP, materializa a permutação filtrada, ordena os
    30:   traces e executa leituras posicionais de trace ou header (`evidence:uitp_indexer:iterator-open-words`,
    31:   `evidence:uitp_indexer:iterator-next-impl`, `evidence:uitp_indexer:iterator-get-index-impl`).
    32: - `provenance` mede bytes+mtime de cada partition e mantém `Processamentos` append-only no diretório do
    33:   índice; o parser JSON interno preserva int64 e limita profundidade (`evidence:uitp_indexer:proc-measure-impl`,
    34:   `evidence:uitp_indexer:proc-journal-path`, `evidence:uitp_indexer:proc-json-depth`).
    35: - `language-contracts` contém os status C e os módulos Fortran de indexação serial e leitura;
    36:   `delivery-and-verification` cobre build, ferramentas instaladas e verificações de equivalência
    37:   (`evidence:uitp_indexer:indexer-status-type`, `evidence:uitp_indexer:fortran-indexer-module`,
    38:   `evidence:uitp_indexer:fortran-iterator-module`, `evidence:uitp_indexer:test-spill-equivalence`).
    39: 
    40: ## Public API
    41: 
    42: - Contagem mecânica do mapa: **79 entradas** — 35 functions, 11 types, 19 constants e 14 bindings.
    43:   Por linguagem: **65 entradas C** e **14 interfaces Fortran**.
    44: - As 65 entradas C cobrem todas as declarations públicas dos cinco headers instalados: oito functions do
    45:   indexador serial, 15 do feed/words, sete do iterador, cinco de provenance, além dos types, enums e macros de
    46:   domínio. Include guards não contam como API (`evidence:uitp_indexer:build-export-headers`,
    47:   `evidence:uitp_indexer:indexer-status-type`, `evidence:uitp_indexer:proc-result-type`).
    48: - O serial aceita criar ou estender índices, enquanto o feed recusa extensão. Ao criar um dataset, a posição
    49:   serial vem de `tupi_get_num_reg_part`; portanto `tupi_write` precede `uitp_indexer_add`
    50:   (`evidence:uitp_indexer:serial-write-order`, `evidence:uitp_indexer:serial-record-position`,
    51:   `evidence:uitp_indexer:feed-create-impl`).
    52: - No iterador, `iterator_index` é 0-based, mas o trace devolvido e o `trace_index` do feed são 1-based;
    53:   partitions também são 1-based. Filtros usam limites inclusivos e seguem a ordem de `sort_words`
    54:   (`evidence:uitp_indexer:iterator-get-trace-index`, `evidence:uitp_indexer:feed-trace`,
    55:   `evidence:uitp_indexer:word-filter-type`, `evidence:uitp_indexer:trace-filter-type`).
    56: - As 14 interfaces Fortran ficam em `uitp_indexer` e `uitp_indexed_iter`. Os helpers `new/free`, ausentes dos
    57:   headers C instalados, entram somente como bindings. Não há wrappers para feed, provenance, variants custom,
    58:   `uitp_indexed_iterator_get_trace_index` ou `uitp_indexer_finish_status`
    59:   (`evidence:uitp_indexer:fortran-indexer-new`, `evidence:uitp_indexer:fortran-indexer-finish`,
    60:   `evidence:uitp_indexer:fortran-iterator-init`, `evidence:uitp_indexer:fortran-iterator-finish`).
    61: 
    62: ## Internal modules
    63: 
    64: - `shared-word-resolution` valida o descriptor e separa palavras presentes das faltantes sem instalar seu
    65:   header. O plano do feed guarda offset/type por palavra e converte o índice 1-based para offset 0-based;
    66:   qualquer palavra fora da validação devolve o fluxo ao caminho tupi/itp
    67:   (`evidence:uitp_indexer:serial-resolve`, `evidence:uitp_indexer:feed-word-plan`,
    68:   `evidence:uitp_indexer:feed-word-plan-build`).
    69: - O iterador tem fast paths distintos: single-word sem filtro usa ordem XTP; multi-word sem filtro usa
    70:   counting sort estável da última à primeira palavra; single-word com um filtro consulta range; os demais
    71:   filtros ativos usam mapa esparso e qsort (`evidence:uitp_indexer:iterator-multiword`,
    72:   `evidence:uitp_indexer:iterator-single-filter`, `evidence:uitp_indexer:iterator-sparse-map`).
    73: - `proc-json` é interno, depende apenas da libc e cobre o subconjunto JSON do journal, inclusive escapes,
    74:   int64 e recusa de números fracionários. `feed-openmp` fica em unidade separada para isolar a referência ao
    75:   hook da xtplib_c (`evidence:uitp_indexer:proc-json-parse`, `evidence:uitp_indexer:proc-json-depth`,
    76:   `evidence:uitp_indexer:feed-openmp-impl`).
    77: - As ferramentas C++ ficam fonte em `Testes/`, mas são unidades instaladas distintas da biblioteca; a suíte
    78:   compara serial/feed, leitura por trace/batch, buffers e threads sem transformar esses casos em especificação
    79:   adicional (`evidence:uitp_indexer:test-cli-install`, `evidence:uitp_indexer:test-feed-byte-identity`,
    80:   `evidence:uitp_indexer:test-feed-batch`, `evidence:uitp_indexer:test-spill-equivalence`).
    81: 
    82: ## Dependencies
    83: 
    84: - **uitp_indexer → tupi**: os headers usam `tupi_data`, `tupi_header_word` e traces; a implementação abre
    85:   dados, lê records posicionais e consulta palavras. O link CMake é PUBLIC (`evidence:uitp_indexer:indexer-type`,
    86:   `evidence:uitp_indexer:iterator-next-impl`, `evidence:uitp_indexer:build-links`).
    87: - **uitp_indexer → itp**: descriptor, word layout e conversão para double aparecem por include e símbolo; o
    88:   plano otimizado reproduz esses offsets e mantém fallback pela biblioteca (`evidence:uitp_indexer:serial-resolve`,
    89:   `evidence:uitp_indexer:feed-word-plan-build`, `evidence:uitp_indexer:build-links`).
    90: - **uitp_indexer → xtplib_c**: `XTP_Part`, `XTP_Part_Writer` e `XTP_Read_Data` possuem a serialização e as
    91:   consultas XTP. O único formato persistente adicional implementado aqui é `Processamentos`
    92:   (`evidence:uitp_indexer:feed-object`, `evidence:uitp_indexer:iterator-open-words`,
    93:   `evidence:uitp_indexer:proc-journal-path`, `evidence:uitp_indexer:build-links`).
    94: - **BaseGeof em teste, não aresta de produção**: o vínculo localizado é `-lBaseGeof` na lista tgmake dos
    95:   testes. Sem include ou chamada correspondente no código de produção, isso não foi promovido a symbol edge
    96:   (`evidence:uitp_indexer:test-legacy-basegeof`, `evidence:uitp_indexer:build-lib-sources`).
    97: - **OpenMP/CLI11/Catch2**: OpenMP é exigido por testes e ferramentas, CLI11 é obtido para as duas CLIs e
    98:   Catch2 é vendorizado. O requisito pkg-config da biblioteca contém somente `xtplib_c tupi itp`
    99:   (`evidence:uitp_indexer:test-openmp`, `evidence:uitp_indexer:test-cli11`,
   100:   `evidence:uitp_indexer:test-catch2`, `evidence:uitp_indexer:build-pkg-deps`).
   101: - POSIX/Linux sustenta stat, diretórios, descriptors e `F_OFD_SETLKW` de `Processamentos`. CMake declara C11;
   102:   tgmake declara C99 e suprime Fortran em Geovation/Tecgraf; a CI segue tgmake
   103:   (`evidence:uitp_indexer:proc-append-impl`, `evidence:uitp_indexer:build-c-standard`,
   104:   `evidence:uitp_indexer:legacy-c-standard`, `evidence:uitp_indexer:legacy-fortran-selection`,
   105:   `evidence:uitp_indexer:legacy-ci`).
   106: 
   107: ## Ownership and lifetime
   108: 
   109: - `uitp_indexer` pertence ao caller como struct, mas possui `new_words` e recursos XTP até
   110:   `uitp_indexer_finish` ou `uitp_indexer_finish_status`; ambos liberam e zeram a struct inclusive em falha
   111:   (`evidence:uitp_indexer:indexer-type`, `evidence:uitp_indexer:serial-finish-impl`).
   112: - `uitp_indexer_feed` é opaco e possui writer, palavras, ids, plano e caminhos copiados. `finish` grava sem
   113:   liberar e marca `written`; `destroy` continua obrigatório em qualquer caminho e zera o ponteiro
   114:   (`evidence:uitp_indexer:feed-object`, `evidence:uitp_indexer:feed-plan-copy`,
   115:   `evidence:uitp_indexer:feed-destroy-impl`, `evidence:uitp_indexer:feed-finish-impl`).
   116: - `uitp_indexer_words` possui cópias profundas, torna-se imutável após open e precisa viver apenas até cada
   117:   create retornar. Pode ser fechado com feeds vivos porque nenhum ponteiro interno é retido pelo feed
   118:   (`evidence:uitp_indexer:feed-shared-words`, `evidence:uitp_indexer:feed-plan-copy`,
   119:   `evidence:uitp_indexer:words-close`).
   120: - O iterador possui `trace_list` e seu handle `partition`; `finish` libera ambos e zera a struct. No uso
   121:   Fortran, `free` sem `finish` não libera os membros (`evidence:uitp_indexer:iterator-type`,
   122:   `evidence:uitp_indexer:iterator-finish-impl`, `evidence:uitp_indexer:iterator-new-impl`).
   123: - `uitp_proc_measurement` é um valor sem recursos dinâmicos. Cada `Processamentos` pertence ao diretório da
   124:   partition e persiste após os handles; a árvore `uitp_pjson_value` tem par parse/free
   125:   (`evidence:uitp_indexer:proc-measurement-type`, `evidence:uitp_indexer:proc-journal-path`,
   126:   `evidence:uitp_indexer:proc-json-parse`, `evidence:uitp_indexer:proc-json-free`).
   127: 
   128: ## State and concurrency
   129: 
   130: - O feed contém writer, palavras, ids, plano, measurement e flag `written`. As threads de alimentação são do
   131:   caller e usam `thread_id` e handles tupi próprios; os campos lidos por `feed_trace` permanecem constantes
   132:   na round, enquanto o writer mantém o estado mutável dos runs (`evidence:uitp_indexer:feed-object`,
   133:   `evidence:uitp_indexer:feed-trace-impl`, `evidence:uitp_indexer:feed-trace`).
   134: - `uitp_indexer_words` não sofre escrita após open por disciplina de implementação e admite creates
   135:   concorrentes. Sua chave lexical separa caminho absoluto de relativo, mas não detecta mutação in-place do
   136:   dataset (`evidence:uitp_indexer:feed-shared-words`, `evidence:uitp_indexer:feed-create-impl`).
   137: - O iterador guarda posição corrente e toda a permutação. O ponteiro global `map`, usado pelo comparator e por
   138:   filtros esparsos durante init, é compartilhado por invocações: init concorrente não é thread-safe nesses
   139:   caminhos (`evidence:uitp_indexer:iterator-global-map`, `evidence:uitp_indexer:iterator-qsort`,
   140:   `evidence:uitp_indexer:iterator-sparse-map`).
   141: - `Processamentos` separa o ponto de append por partition e serializa cada arquivo inteiro com OFD lock;
   142:   single write, fsync e verificação preservam as linhas. Os testes cobrem threads e processos concorrentes,
   143:   sem criar garantia para escrita concorrente na mesma partition XTP (`evidence:uitp_indexer:proc-append-impl`,
   144:   `evidence:uitp_indexer:proc-journal-path`, `evidence:uitp_indexer:test-proc-contention`).
   145: - OpenMP entra por callback opcional, e a thread assíncrona de runs é configurável. O objeto OpenMP separado
   146:   evita impor o runtime a quem não referencia esse símbolo (`evidence:uitp_indexer:feed-set-parallel-for`,
   147:   `evidence:uitp_indexer:feed-set-async-runs`, `evidence:uitp_indexer:feed-openmp-impl`).
   148: 
   149: ## Coupling and invariants
   150: 
   151: - A ABI pública expõe layouts concretos de `uitp_indexer` e `uitp_indexed_iterator`, incluindo handles de
   152:   tupi/xtplib_c; feed e words são opacos (`evidence:uitp_indexer:indexer-type`,
   153:   `evidence:uitp_indexer:iterator-type`, `evidence:uitp_indexer:feed-type`).
   154: - A indexação incremental é assimétrica: serial estende; feed recusa. O índice físico permanece na xtplib_c,
   155:   enquanto provenance deriva `Indice.NNNNNN` pelo provider e reproduz o layout `Particao.%06d` do itp
   156:   (`evidence:uitp_indexer:serial-resolve`, `evidence:uitp_indexer:feed-create-impl`,
   157:   `evidence:uitp_indexer:proc-journal-path`, `evidence:uitp_indexer:proc-partition-format`).
   158: - A medição lê somente o nível plano da partition, ignora dotfiles e entradas não regulares e rejeita zero
   159:   bytes mensuráveis. `check_index` converte essa ausência em UNKNOWN, não em match zero
   160:   (`evidence:uitp_indexer:proc-measure-file`, `evidence:uitp_indexer:proc-measure-impl`,
   161:   `evidence:uitp_indexer:proc-check-impl`).
   162: - A identidade do journal é partition+conjunto de palavras, insensível a ordem e duplicatas. A última entrada
   163:   casada decide: medição ilegível ou divergente resulta DIVERGED; ausência resulta UNKNOWN. A âncora do feed é
   164:   medida antes da leitura e escrita após o XTP; falha de provenance não desfaz um XTP já gravado
   165:   (`evidence:uitp_indexer:proc-verdict`, `evidence:uitp_indexer:proc-read-impl`,
   166:   `evidence:uitp_indexer:feed-anchor-impl`, `evidence:uitp_indexer:feed-finish-impl`).
   167: - O append monta a linha antes de abrir, limita 64 KiB e exige lock, write única e verificação. O leitor usa
   168:   chunks de 16 KiB e ignora cauda incompleta (`evidence:uitp_indexer:proc-max-line`,
   169:   `evidence:uitp_indexer:proc-append-impl`, `evidence:uitp_indexer:proc-read-impl`).
   170: - `uitp_indexer_finish` preserva ABI void e registra erro no stderr; `finish_status` devolve ERR_XTP. Várias
   171:   precondições do serial/iterador são apenas assert, inclusive tamanho dos filtros e limites de índice
   172:   (`evidence:uitp_indexer:serial-finish-void`, `evidence:uitp_indexer:indexer-finish-status`,
   173:   `evidence:uitp_indexer:iterator-init`, `evidence:uitp_indexer:iterator-get-trace-index`).
   174: - Os testes corroboram equivalência byte a byte, ordem/posição e concorrência de journal. Eles não provam
   175:   configurações não exercitadas, desempate total, thread safety geral nem execução atual do HEAD
   176:   (`evidence:uitp_indexer:test-feed-byte-identity`, `evidence:uitp_indexer:test-iterator-order`,
   177:   `evidence:uitp_indexer:test-iterator-position`, `evidence:uitp_indexer:test-proc-contention`).
   178: 
   179: ## Evidence and limitations
   180: 
   181: ### Classificação e validação
   182: 
   183: - **Fato observado**: alegações estruturais acompanhadas pelas referências prefixadas por `uitp_indexer` abaixo,
   184:   resolvidas no HEAD declarado. **Questões abertas**: desempate total, thread safety fora dos contratos e
   185:   cobertura de execução das configurações não medidas.
   186: - A produção/correção não reconstruiu binários e não executou testes. O `build_xtp3` encontrado é anterior às
   187:   fontes e não foi usado como evidência; a validação é estática, inclusive schema, mapa↔guia e resolução das
   188:   151 citations no HEAD.
   189: - Nenhum catálogo global ou check compartilhado foi alterado nesta correção. A tabela abaixo incorpora ao
   190:   guia as mesmas 151 evidências do mapa e do relatório auxiliar, que deixa de ser necessário ao checker.
   191: 
   192: ### Limitações preservadas
   193: 
   194: - A superfície Fortran é mais estreita que a C: não declara feed, provenance, variants custom,
   195:   `uitp_indexed_iterator_get_trace_index` nem `uitp_indexer_finish_status`
   196:   (`evidence:uitp_indexer:fortran-indexer-module`, `evidence:uitp_indexer:fortran-iterator-module`).
   197: - `Processamentos` compara soma de bytes e mtime, não conteúdo. Datasets com medidas coincidentes não são
   198:   distinguidos, e reanchor depende de equivalência e quiescência garantidas pelo chamador
   199:   (`evidence:uitp_indexer:proc-measure-impl`, `evidence:uitp_indexer:proc-reanchor-impl`).
   200: - Não foi encontrado contrato público uniforme para traces com todas as palavras iguais: qsort e counting
   201:   sort têm propriedades diferentes, e ordem incidental não foi elevada a especificação
   202:   (`evidence:uitp_indexer:iterator-qsort`, `evidence:uitp_indexer:iterator-multiword`).
   203: - Thread safety não foi generalizada: o serial compartilha structs mutáveis, a tupi exige handles por thread
   204:   e inserções concorrentes na mesma partition XTP não foram estabelecidas por este checkout
   205:   (`evidence:uitp_indexer:indexer-type`, `evidence:uitp_indexer:feed-trace`,
   206:   `evidence:uitp_indexer:iterator-global-map`).
   207: 
   208: ### Catálogo de evidências deste mapa
   209: 
   210: Root commit comum: `cd7c4b517a8d04e3663bd41b4101f3a97648b18c`; checkout: `uitp_indexer`.
   211: Linhas e símbolos seguem `evidence.schema.json`; as 151 linhas abaixo cobrem integralmente o mapa.
   212: 
   213: | Evidence ID | Citation | Symbol | Source kind |
   214: | --- | --- | --- | --- |
   215: | `evidence:uitp_indexer:indexer-status-type` | `Includes/uitp_indexer_err.h:15` | `uitp_indexer_status` | `code-header` |
   216: | `evidence:uitp_indexer:status-success` | `Includes/uitp_indexer_err.h:16` | `UITP_INDEXER_SUCCESS` | `code-header` |
   217: | `evidence:uitp_indexer:status-err-xtp` | `Includes/uitp_indexer_err.h:17` | `UITP_INDEXER_ERR_XTP` | `code-header` |
   218: | `evidence:uitp_indexer:status-err-mem` | `Includes/uitp_indexer_err.h:18` | `UITP_INDEXER_ERR_MEM` | `code-header` |
   219: | `evidence:uitp_indexer:status-err-uitp` | `Includes/uitp_indexer_err.h:19` | `UITP_INDEXER_ERR_UITP` | `code-header` |
   220: | `evidence:uitp_indexer:status-err-done-iter` | `Includes/uitp_indexer_err.h:20` | `UITP_INDEXER_ERR_DONE_ITER` | `code-header` |
   221: | `evidence:uitp_indexer:status-err-access` | `Includes/uitp_indexer_err.h:21` | `UITP_INDEXER_ERR_ACCESS` | `code-header` |
   222: | `evidence:uitp_indexer:indexer-type` | `Includes/uitp_indexer.h:22` | `uitp_indexer` | `code-header` |
   223: | `evidence:uitp_indexer:indexer-init-custom` | `Includes/uitp_indexer.h:29` | `uitp_indexer_init_custom` | `code-header` |
   224: | `evidence:uitp_indexer:indexer-init` | `Includes/uitp_indexer.h:31` | `uitp_indexer_init` | `code-header` |
   225: | `evidence:uitp_indexer:indexer-init-partition-custom` | `Includes/uitp_indexer.h:33` | `uitp_indexer_init_partition_custom` | `code-header` |
   226: | `evidence:uitp_indexer:indexer-init-partition` | `Includes/uitp_indexer.h:35` | `uitp_indexer_init_partition` | `code-header` |
   227: | `evidence:uitp_indexer:indexer-add` | `Includes/uitp_indexer.h:58` | `uitp_indexer_add` | `code-header` |
   228: | `evidence:uitp_indexer:indexer-need-calculate` | `Includes/uitp_indexer.h:60` | `uitp_indexer_need_calculate` | `code-header` |
   229: | `evidence:uitp_indexer:indexer-finish` | `Includes/uitp_indexer.h:77` | `uitp_indexer_finish` | `code-header` |
   230: | `evidence:uitp_indexer:indexer-finish-status` | `Includes/uitp_indexer.h:91` | `uitp_indexer_finish_status` | `code-header` |
   231: | `evidence:uitp_indexer:feed-type` | `Includes/uitp_indexer_feed.h:72` | `uitp_indexer_feed` | `code-header` |
   232: | `evidence:uitp_indexer:words-type` | `Includes/uitp_indexer_feed.h:101` | `uitp_indexer_words` | `code-header` |
   233: | `evidence:uitp_indexer:words-open` | `Includes/uitp_indexer_feed.h:123` | `uitp_indexer_words_open` | `code-header` |
   234: | `evidence:uitp_indexer:words-close` | `Includes/uitp_indexer_feed.h:131` | `uitp_indexer_words_close` | `code-header` |
   235: | `evidence:uitp_indexer:feed-create` | `Includes/uitp_indexer_feed.h:156` | `uitp_indexer_feed_create` | `code-header` |
   236: | `evidence:uitp_indexer:feed-create-with-words` | `Includes/uitp_indexer_feed.h:180` | `uitp_indexer_feed_create_with_words` | `code-header` |
   237: | `evidence:uitp_indexer:feed-destroy` | `Includes/uitp_indexer_feed.h:188` | `uitp_indexer_feed_destroy` | `code-header` |
   238: | `evidence:uitp_indexer:feed-set-parallel-for` | `Includes/uitp_indexer_feed.h:209` | `uitp_indexer_feed_set_parallel_for` | `code-header` |
   239: | `evidence:uitp_indexer:feed-use-openmp` | `Includes/uitp_indexer_feed.h:223` | `uitp_indexer_feed_use_openmp` | `code-header` |
   240: | `evidence:uitp_indexer:feed-set-async-runs` | `Includes/uitp_indexer_feed.h:241` | `uitp_indexer_feed_set_async_runs` | `code-header` |
   241: | `evidence:uitp_indexer:feed-need-calculate` | `Includes/uitp_indexer_feed.h:245` | `uitp_indexer_feed_need_calculate` | `code-header` |
   242: | `evidence:uitp_indexer:feed-words-per-trace` | `Includes/uitp_indexer_feed.h:248` | `uitp_indexer_feed_words_per_trace` | `code-header` |
   243: | `evidence:uitp_indexer:feed-begin` | `Includes/uitp_indexer_feed.h:258` | `uitp_indexer_feed_begin` | `code-header` |
   244: | `evidence:uitp_indexer:feed-trace` | `Includes/uitp_indexer_feed.h:265` | `uitp_indexer_feed_trace` | `code-header` |
   245: | `evidence:uitp_indexer:feed-round-end` | `Includes/uitp_indexer_feed.h:269` | `uitp_indexer_feed_round_end` | `code-header` |
   246: | `evidence:uitp_indexer:feed-end` | `Includes/uitp_indexer_feed.h:270` | `uitp_indexer_feed_end` | `code-header` |
   247: | `evidence:uitp_indexer:feed-finish` | `Includes/uitp_indexer_feed.h:279` | `uitp_indexer_feed_finish` | `code-header` |
   248: | `evidence:uitp_indexer:indexed-trace-type` | `Includes/uitp_indexed_iter.h:20` | `uitp_indexed_trace` | `code-header` |
   249: | `evidence:uitp_indexer:iterator-type` | `Includes/uitp_indexed_iter.h:22` | `uitp_indexed_iterator` | `code-header` |
   250: | `evidence:uitp_indexer:word-filter-type` | `Includes/uitp_indexed_iter.h:42` | `word_filter` | `code-header` |
   251: | `evidence:uitp_indexer:trace-filter-type` | `Includes/uitp_indexed_iter.h:46` | `trace_filter` | `code-header` |
   252: | `evidence:uitp_indexer:iterator-init-custom` | `Includes/uitp_indexed_iter.h:56` | `uitp_indexed_iterator_init_custom` | `code-header` |
   253: | `evidence:uitp_indexer:iterator-init` | `Includes/uitp_indexed_iter.h:60` | `uitp_indexed_iterator_init` | `code-header` |
   254: | `evidence:uitp_indexer:iterator-has-next` | `Includes/uitp_indexed_iter.h:63` | `uitp_indexed_iterator_has_next` | `code-header` |
   255: | `evidence:uitp_indexer:iterator-next` | `Includes/uitp_indexed_iter.h:65` | `uitp_indexed_iterator_next` | `code-header` |
   256: | `evidence:uitp_indexer:iterator-next-header` | `Includes/uitp_indexed_iter.h:67` | `uitp_indexed_iterator_next_header` | `code-header` |
   257: | `evidence:uitp_indexer:iterator-finish` | `Includes/uitp_indexed_iter.h:76` | `uitp_indexed_iterator_finish` | `code-header` |
   258: | `evidence:uitp_indexer:iterator-get-trace-index` | `Includes/uitp_indexed_iter.h:84` | `uitp_indexed_iterator_get_trace_index` | `code-header` |
   259: | `evidence:uitp_indexer:proc-file-name` | `Includes/uitp_proc.h:67` | `UITP_PROC_FILE_NAME` | `code-header` |
   260: | `evidence:uitp_indexer:proc-max-line` | `Includes/uitp_proc.h:71` | `UITP_PROC_MAX_LINE` | `code-header` |
   261: | `evidence:uitp_indexer:proc-max-path` | `Includes/uitp_proc.h:73` | `UITP_PROC_MAX_PATH` | `code-header` |
   262: | `evidence:uitp_indexer:proc-path-buf` | `Includes/uitp_proc.h:74` | `UITP_PROC_PATH_BUF` | `code-header` |
   263: | `evidence:uitp_indexer:proc-status-type` | `Includes/uitp_proc.h:81` | `uitp_proc_status` | `code-header` |
   264: | `evidence:uitp_indexer:proc-matches` | `Includes/uitp_proc.h:78` | `UITP_PROC_MATCHES` | `code-header` |
   265: | `evidence:uitp_indexer:proc-diverged` | `Includes/uitp_proc.h:79` | `UITP_PROC_DIVERGED` | `code-header` |
   266: | `evidence:uitp_indexer:proc-unknown` | `Includes/uitp_proc.h:80` | `UITP_PROC_UNKNOWN` | `code-header` |
   267: | `evidence:uitp_indexer:proc-measurement-type` | `Includes/uitp_proc.h:87` | `uitp_proc_measurement` | `code-header` |
   268: | `evidence:uitp_indexer:proc-result-type` | `Includes/uitp_proc.h:96` | `uitp_proc_result` | `code-header` |
   269: | `evidence:uitp_indexer:proc-ok` | `Includes/uitp_proc.h:90` | `UITP_PROC_OK` | `code-header` |
   270: | `evidence:uitp_indexer:proc-err-arg` | `Includes/uitp_proc.h:91` | `UITP_PROC_ERR_ARG` | `code-header` |
   271: | `evidence:uitp_indexer:proc-err-cap` | `Includes/uitp_proc.h:92` | `UITP_PROC_ERR_CAP` | `code-header` |
   272: | `evidence:uitp_indexer:proc-err-lock` | `Includes/uitp_proc.h:93` | `UITP_PROC_ERR_LOCK` | `code-header` |
   273: | `evidence:uitp_indexer:proc-err-io` | `Includes/uitp_proc.h:94` | `UITP_PROC_ERR_IO` | `code-header` |
   274: | `evidence:uitp_indexer:proc-err-no-anchor` | `Includes/uitp_proc.h:95` | `UITP_PROC_ERR_NO_ANCHOR` | `code-header` |
   275: | `evidence:uitp_indexer:proc-status-text` | `Includes/uitp_proc.h:99` | `uitp_proc_status_text` | `code-header` |
   276: | `evidence:uitp_indexer:proc-measure` | `Includes/uitp_proc.h:104` | `uitp_proc_measure` | `code-header` |
   277: | `evidence:uitp_indexer:proc-write-index-entry` | `Includes/uitp_proc.h:112` | `uitp_proc_write_index_entry` | `code-header` |
   278: | `evidence:uitp_indexer:proc-check-index` | `Includes/uitp_proc.h:120` | `uitp_proc_check_index` | `code-header` |
   279: | `evidence:uitp_indexer:proc-reanchor` | `Includes/uitp_proc.h:129` | `uitp_proc_reanchor` | `code-header` |
   280: | `evidence:uitp_indexer:fortran-indexer-new` | `Fontes/uitp_indexer_f.f90:8` | `uitp_indexer_new` | `binding` |
   281: | `evidence:uitp_indexer:fortran-indexer-free` | `Fontes/uitp_indexer_f.f90:14` | `uitp_indexer_free` | `binding` |
   282: | `evidence:uitp_indexer:fortran-indexer-init` | `Fontes/uitp_indexer_f.f90:21` | `uitp_indexer_init` | `binding` |
   283: | `evidence:uitp_indexer:fortran-indexer-init-partition` | `Fontes/uitp_indexer_f.f90:32` | `uitp_indexer_init_partition` | `binding` |
   284: | `evidence:uitp_indexer:fortran-indexer-add` | `Fontes/uitp_indexer_f.f90:44` | `uitp_indexer_add` | `binding` |
   285: | `evidence:uitp_indexer:fortran-indexer-need-calculate` | `Fontes/uitp_indexer_f.f90:54` | `uitp_indexer_need_calculate` | `binding` |
   286: | `evidence:uitp_indexer:fortran-indexer-finish` | `Fontes/uitp_indexer_f.f90:61` | `uitp_indexer_finish` | `binding` |
   287: | `evidence:uitp_indexer:fortran-iterator-new` | `Fontes/uitp_indexed_iter_f.f90:7` | `uitp_indexed_iterator_new` | `binding` |
   288: | `evidence:uitp_indexer:fortran-iterator-free` | `Fontes/uitp_indexed_iter_f.f90:13` | `uitp_indexed_iterator_free` | `binding` |
   289: | `evidence:uitp_indexer:fortran-iterator-init` | `Fontes/uitp_indexed_iter_f.f90:21` | `uitp_indexed_iterator_init` | `binding` |
   290: | `evidence:uitp_indexer:fortran-iterator-has-next` | `Fontes/uitp_indexed_iter_f.f90:33` | `uitp_indexed_iterator_has_next` | `binding` |
   291: | `evidence:uitp_indexer:fortran-iterator-next` | `Fontes/uitp_indexed_iter_f.f90:41` | `uitp_indexed_iterator_next` | `binding` |
   292: | `evidence:uitp_indexer:fortran-iterator-next-header` | `Fontes/uitp_indexed_iter_f.f90:50` | `uitp_indexed_iterator_next_header` | `binding` |
   293: | `evidence:uitp_indexer:fortran-iterator-finish` | `Fontes/uitp_indexed_iter_f.f90:59` | `uitp_indexed_iterator_finish` | `binding` |
   294: | `evidence:uitp_indexer:build-project` | `CMakeLists.txt:6` | `uitp_indexer` | `build` |
   295: | `evidence:uitp_indexer:build-lib-sources` | `Fontes/CMakeLists.txt:1` | `lib_srcs` | `build` |
   296: | `evidence:uitp_indexer:build-lib-target` | `Fontes/CMakeLists.txt:17` | `add_library` | `build` |
   297: | `evidence:uitp_indexer:build-alias` | `Fontes/CMakeLists.txt:18` | `uitp_indexer::uitp_indexer` | `build` |
   298: | `evidence:uitp_indexer:build-c-standard` | `Fontes/CMakeLists.txt:44` | `c_std_11` | `build` |
   299: | `evidence:uitp_indexer:build-export-headers` | `Fontes/CMakeLists.txt:25` | `FILE_SET` | `build` |
   300: | `evidence:uitp_indexer:build-links` | `Fontes/CMakeLists.txt:52` | `target_link_libraries` | `build` |
   301: | `evidence:uitp_indexer:build-fortran-modules` | `Fontes/CMakeLists.txt:56` | `Fortran_MODULE_DIRECTORY` | `build` |
   302: | `evidence:uitp_indexer:build-installer` | `Fontes/CMakeLists.txt:63` | `create_installer` | `build` |
   303: | `evidence:uitp_indexer:build-pkg-deps` | `.tgproj/uitp_indexer.pc:23` | `Requires` | `build` |
   304: | `evidence:uitp_indexer:legacy-c-standard` | `Fontes/set_ambiente.sh:27` | `CCFLAGS` | `build` |
   305: | `evidence:uitp_indexer:legacy-fortran-selection` | `Fontes/set_ambiente.sh:16` | `PACOTE` | `build` |
   306: | `evidence:uitp_indexer:legacy-ci` | `.gitlab-ci.yml:11` | `tgmake` | `build` |
   307: | `evidence:uitp_indexer:test-build` | `Testes/CMakeLists.txt:20` | `UITP_TEST_SOURCES` | `build` |
   308: | `evidence:uitp_indexer:test-openmp` | `Testes/CMakeLists.txt:44` | `find_package` | `build` |
   309: | `evidence:uitp_indexer:test-cli-install` | `Testes/CMakeLists.txt:71` | `install` | `build` |
   310: | `evidence:uitp_indexer:test-cli11` | `Testes/CMakeLists.txt:7` | `CLI11` | `build` |
   311: | `evidence:uitp_indexer:test-catch2` | `Testes/CMakeLists.txt:17` | `Catch2` | `build` |
   312: | `evidence:uitp_indexer:test-legacy-basegeof` | `Testes/set_ambiente.sh:33` | `TESTE_LIBS` | `build` |
   313: | `evidence:uitp_indexer:serial-resolve` | `Fontes/uitp_indexer.c:22` | `uitp_partition_words_resolve` | `code-source` |
   314: | `evidence:uitp_indexer:serial-partition-switch` | `Fontes/uitp_indexer.c:136` | `uitp_indexer_add` | `code-source` |
   315: | `evidence:uitp_indexer:serial-record-position` | `Fontes/uitp_indexer.c:165` | `tupi_get_num_reg_part` | `code-source` |
   316: | `evidence:uitp_indexer:serial-write-order` | `Includes/uitp_indexer.h:51` | `tupi_write` | `code-header` |
   317: | `evidence:uitp_indexer:serial-finish-impl` | `Fontes/uitp_indexer.c:181` | `uitp_indexer_finish_status` | `code-source` |
   318: | `evidence:uitp_indexer:serial-finish-void` | `Fontes/uitp_indexer.c:205` | `uitp_indexer_finish` | `code-source` |
   319: | `evidence:uitp_indexer:feed-word-plan` | `Fontes/uitp_indexer_feed.c:61` | `uitp_word_plan` | `code-source` |
   320: | `evidence:uitp_indexer:feed-word-plan-build` | `Fontes/uitp_indexer_feed.c:127` | `word_plan_build` | `code-source` |
   321: | `evidence:uitp_indexer:feed-shared-words` | `Fontes/uitp_indexer_feed.c:422` | `uitp_indexer_words` | `code-source` |
   322: | `evidence:uitp_indexer:feed-words-open-impl` | `Fontes/uitp_indexer_feed.c:468` | `uitp_indexer_words_open` | `code-source` |
   323: | `evidence:uitp_indexer:feed-object` | `Fontes/uitp_indexer_feed.c:513` | `uitp_indexer_feed` | `code-source` |
   324: | `evidence:uitp_indexer:feed-create-impl` | `Fontes/uitp_indexer_feed.c:617` | `uitp_indexer_feed_create_with_words` | `code-source` |
   325: | `evidence:uitp_indexer:feed-plan-copy` | `Fontes/uitp_indexer_feed.c:716` | `word_plan` | `code-source` |
   326: | `evidence:uitp_indexer:feed-destroy-impl` | `Fontes/uitp_indexer_feed.c:734` | `uitp_indexer_feed_destroy` | `code-source` |
   327: | `evidence:uitp_indexer:feed-trace-impl` | `Fontes/uitp_indexer_feed.c:785` | `uitp_indexer_feed_trace` | `code-source` |
   328: | `evidence:uitp_indexer:feed-anchor-impl` | `Fontes/uitp_indexer_feed.c:829` | `write_anchor_entry` | `code-source` |
   329: | `evidence:uitp_indexer:feed-finish-impl` | `Fontes/uitp_indexer_feed.c:868` | `uitp_indexer_feed_finish` | `code-source` |
   330: | `evidence:uitp_indexer:feed-openmp-impl` | `Fontes/uitp_indexer_omp.c:20` | `uitp_indexer_feed_use_openmp` | `code-source` |
   331: | `evidence:uitp_indexer:iterator-global-map` | `Fontes/uitp_indexed_iter.c:27` | `map` | `code-source` |
   332: | `evidence:uitp_indexer:iterator-qsort` | `Fontes/uitp_indexed_iter.c:45` | `sort_indexes` | `code-source` |
   333: | `evidence:uitp_indexer:iterator-multiword` | `Fontes/uitp_indexed_iter.c:126` | `init_iter_multi_word_direct` | `code-source` |
   334: | `evidence:uitp_indexer:iterator-sparse-map` | `Fontes/uitp_indexed_iter.c:439` | `init_sparse_map_from_global_indexes` | `code-source` |
   335: | `evidence:uitp_indexer:iterator-init-impl` | `Fontes/uitp_indexed_iter.c:574` | `uitp_indexed_iterator_init_custom` | `code-source` |
   336: | `evidence:uitp_indexer:iterator-open-words` | `Fontes/uitp_indexed_iter.c:614` | `xtp_read_open_words` | `code-source` |
   337: | `evidence:uitp_indexer:iterator-single-filter` | `Fontes/uitp_indexed_iter.c:627` | `xtp_read_get_range_linear_indexes` | `code-source` |
   338: | `evidence:uitp_indexer:iterator-next-impl` | `Fontes/uitp_indexed_iter.c:736` | `uitp_indexed_iterator_next` | `code-source` |
   339: | `evidence:uitp_indexer:iterator-finish-impl` | `Fontes/uitp_indexed_iter.c:758` | `uitp_indexed_iterator_finish` | `code-source` |
   340: | `evidence:uitp_indexer:iterator-get-index-impl` | `Fontes/uitp_indexed_iter.c:767` | `uitp_indexed_iterator_get_trace_index` | `code-source` |
   341: | `evidence:uitp_indexer:iterator-new-impl` | `Fontes/uitp_indexed_iter.c:778` | `uitp_indexed_iterator_new` | `code-source` |
   342: | `evidence:uitp_indexer:proc-measure-impl` | `Fontes/uitp_proc.c:98` | `uitp_proc_measure` | `code-source` |
   343: | `evidence:uitp_indexer:proc-measure-file` | `Fontes/uitp_proc.c:77` | `measure_file` | `code-source` |
   344: | `evidence:uitp_indexer:proc-partition-format` | `Fontes/uitp_proc.c:54` | `UITP_PROC_PARTITION_FMT` | `code-source` |
   345: | `evidence:uitp_indexer:proc-format-impl` | `Fontes/uitp_proc.c:226` | `assemble_index_line` | `code-source` |
   346: | `evidence:uitp_indexer:proc-append-impl` | `Fontes/uitp_proc.c:423` | `append_attempt` | `code-source` |
   347: | `evidence:uitp_indexer:proc-journal-path` | `Fontes/uitp_proc.c:464` | `index_journal_path` | `code-source` |
   348: | `evidence:uitp_indexer:proc-read-impl` | `Fontes/uitp_proc.c:787` | `read_journal_file` | `code-source` |
   349: | `evidence:uitp_indexer:proc-verdict` | `Fontes/uitp_proc.c:827` | `verdict_from_entries` | `code-source` |
   350: | `evidence:uitp_indexer:proc-check-impl` | `Fontes/uitp_proc.c:901` | `uitp_proc_check_index` | `code-source` |
   351: | `evidence:uitp_indexer:proc-reanchor-impl` | `Fontes/uitp_proc.c:949` | `uitp_proc_reanchor` | `code-source` |
   352: | `evidence:uitp_indexer:proc-json-tree` | `Fontes/uitp_proc_json.h:42` | `uitp_pjson_value` | `code-header` |
   353: | `evidence:uitp_indexer:proc-json-parse` | `Fontes/uitp_proc_json.c:512` | `uitp_pjson_parse` | `code-source` |
   354: | `evidence:uitp_indexer:proc-json-depth` | `Fontes/uitp_proc_json.c:495` | `pjson_parse_value` | `code-source` |
   355: | `evidence:uitp_indexer:proc-json-free` | `Fontes/uitp_proc_json.c:98` | `uitp_pjson_free` | `code-source` |
   356: | `evidence:uitp_indexer:fortran-indexer-module` | `Fontes/uitp_indexer_f.f90:1` | `uitp_indexer` | `binding` |
   357: | `evidence:uitp_indexer:fortran-iterator-module` | `Fontes/uitp_indexed_iter_f.f90:1` | `uitp_indexed_iter` | `binding` |
   358: | `evidence:uitp_indexer:test-feed-byte-identity` | `Testes/test_uitp_indexer_feed.cpp:466` | `feed_index_matches_indexer_api_byte_for_byte` | `code-source` |
   359: | `evidence:uitp_indexer:test-feed-batch` | `Testes/test_uitp_indexer_feed.cpp:489` | `feed_batch_reads_match_per_trace_reads_byte_for_byte` | `code-source` |
   360: | `evidence:uitp_indexer:test-iterator-order` | `Testes/test_uitp_indexed_iter.cpp:97` | `Lexicographic ordering correctness` | `code-source` |
   361: | `evidence:uitp_indexer:test-iterator-position` | `Testes/test_uitp_indexed_iter.cpp:213` | `get_trace_index mapping and direct read consistency` | `code-source` |
   362: | `evidence:uitp_indexer:test-proc-contention` | `Testes/test_uitp_proc.cpp:701` | `write_index_entry_serializes_concurrent_threads_on_one_journal` | `code-source` |
   363: | `evidence:uitp_indexer:test-proc-check` | `Testes/test_uitp_proc.cpp:997` | `check_index_confers_when_the_anchor_matches_the_data` | `code-source` |
   364: | `evidence:uitp_indexer:test-spill-equivalence` | `Testes/teste_spill_bytes.sh:243` | `null` | `code-source` |
   365: | `evidence:uitp_indexer:test-e2e-scope` | `Testes/teste_integracao.sh:11` | `null` | `code-source` |
````

## Guia completo — xtplib_c

**FONTE INTEGRAL:** `/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/baseline-v1/map/bibliotecas/xtplib_c.md`  
**SHA-256:** `139564adbe22d0114caace37987afaa6163b69edf755bf36297b9b161b08cd49`  
Prefixos `linha:` acrescentados; nenhuma linha da fonte foi omitida.

````markdown
     1: # Mapa arquitetural: xtplib_c
     2: 
     3: Canon: [02-canon.json](../../../production-cell-mapeamento/02-canon.json)
     4: 
     5: Mapa JSON correspondente: [xtplib_c.map.json](xtplib_c.map.json).
     6: 
     7: ## Identity and coverage
     8: 
     9: - [fato observado] Projeto `xtplib_c`, checkout selecionado `xtplib_c`, branch `master`, HEAD `8be9a2b1b959f5a1857d015f1e84fed976d425c3` e dirty status clean (`git status --porcelain=v1` vazio). O root commit de identidade é `80a00b0b99671d69c99a6fe25c9c08e3b3ba7bad`, distinto do HEAD (`evidence:xtplib_c:build-root`).
    10: - [fato observado] A biblioteca estática `libxtplib_c.a` usa C11 e exporta oito headers por FILE_SET. Só `xtp_writer_omp.c` recebe flags OpenMP; o build declara `Threads::Threads` como dependência pública (`evidence:xtplib_c:build`, `evidence:xtplib_c:build-make`).
    11: - Cobertura: 18 fontes C de produção agrupadas em 23 módulos, oito public headers, cinco camadas, 163 entradas de public API, 12 objetos de state/ownership, 22 claims de acoplamento e 210 evidências após separar forward declaration e definição de `XTP_Word`.
    12: - O XTP associa a cada partition um diretório `Indice.NNNNNN` com `Descritor`, arquivos `<WORD>.valores` e `<WORD>.indices`; a biblioteca cria, lê e consulta esse formato sem ler os traces sísmicos propriamente ditos (`evidence:xtplib_c:format-constants`, `evidence:xtplib_c:format-descriptor`, `evidence:xtplib_c:legacy-part`).
    13: 
    14: ## Layers and responsibilities
    15: 
    16: - `public-contract` reúne os oito public headers: APIs legacy/Read/Writer/OpenMP, tipos, códigos de retorno e constantes de formato. A divisão segue a FILE_SET exportada, não apenas a existência de headers privados (`evidence:xtplib_c:build`, `evidence:xtplib_c:api-core`, `evidence:xtplib_c:api-read`).
    17: - `read-paths` inclui os readers legacy e compacto, agregação multi-partition, consultas simples e lexicográficas, ranges, cache lazy e travessia mapeada por buckets (`evidence:xtplib_c:legacy-open`, `evidence:xtplib_c:read-open`, `evidence:xtplib_c:read-query`, `evidence:xtplib_c:read-wordmap`).
    18: - `write-paths` cobre writer in-RAM, external sort com runs e k-way merge, planejamento de memória e o hook OpenMP opcional. Ambos usam o mesmo emissor e visam bytes idênticos para os mesmos tuples (`evidence:xtplib_c:writer-spill`, `evidence:xtplib_c:api-write`, `evidence:xtplib_c:writer-openmp`).
    19: - `format-io` concentra codec nativo, descriptors, paths, leitura em lotes, `mmap`, `XTP_Zones` e dimensionamento de blocos; `build-export` concentra produção estática e dependências de build/link (`evidence:xtplib_c:format-bytes`, `evidence:xtplib_c:io-utils`, `evidence:xtplib_c:zones-types`, `evidence:xtplib_c:build`).
    20: - [inferência] Layers e módulos são agrupamentos de navegação sobre unidades reais de compilação; não representam targets ou namespaces formais adicionais.
    21: 
    22: ## Public API
    23: 
    24: - Contagem mecânica do mapa: **163 entradas** — 110 functions C, 18 types C e 35 constants C. Include guards e a macro de deprecation não foram contados como API de domínio.
    25: - `XTP.h` declara os tipos concretos legacy, reader agregado e por partition, writer in-RAM, helpers de estimativa/planejamento e contagem de processos do launcher (`evidence:xtplib_c:api-core`).
    26: - `XTP_read.h` é a superfície preferida de leitura: handles opacos, abertura filtrada por words, metadata, lookup por value, ordenação simples, ranges, queries filtradas e saídas AoS/SoA (`evidence:xtplib_c:api-read`).
    27: - `XTP_write.h` declara o writer opaco de external sort, resolução antecipada de words por id, parallel feed e o contrato `XTP_Parallel_For`; `XTP_write_omp.h` oferece o hook pronto e o relatório da equipe efetivamente concedida (`evidence:xtplib_c:api-write`, `evidence:xtplib_c:api-openmp`).
    28: - As duas entradas públicas de `XTP_Word` são o mesmo tipo C, não `xtp_word` versus `xtp_word_t` nem dois namespaces: `type-xtp-word-forward-declaration` cobre `Includes/XTP.h:23`, enquanto `type-xtp-word-definition` cobre o layout completo em `Includes/xtp_types.h:40`. Os símbolos C permanecem `XTP_Word`; somente `api_id` e a evidência correspondente foram diferenciados (`evidence:xtplib_c:type-xtp-word-forward-declaration`, `evidence:xtplib_c:type-xtp-word-definition`).
    29: - Leitura simples localiza values por binary search, carrega indices somente quando necessário e materializa saídas novas para o chamador. `XTP_Index` conserva `(partition, trace)` base 1; as formas lineares convertem para base 0, e as formas SoA podem substituir o vetor de partitions por `const_partition` (`evidence:xtplib_c:read-common`, `evidence:xtplib_c:read-cache`, `evidence:xtplib_c:api-read`).
    30: - Queries filtradas ordenam os planos por seletividade, intersectam candidatos e executam LSD radix sort estável por bucket ids, preservando estabilidade lexicográfica (`evidence:xtplib_c:read-query`, `evidence:xtplib_c:read-radix`).
    31: - Escrita externa usa records de tamanho fixo em buffer limitado, ordena runs e funde por word. Validação de `parallel_for`, parallel feed e contagem fase 1/fase 2 transforma unidades omitidas ou perda de records em erro, não em índice parcial aceito (`evidence:xtplib_c:writer-spill`, `evidence:xtplib_c:writer-parallel`, `evidence:xtplib_c:api-write`).
    32: - [fato observado] Não há bindings Fortran no source/build principal: CMake declara a linguagem, mas `SRCS_F90` está vazio. O probe de compiler-id em `build-review` não integra fontes de produção (`evidence:xtplib_c:build-root`, `evidence:xtplib_c:build-make`).
    33: 
    34: ## Internal modules
    35: 
    36: - `legacy-reader`, `legacy-part-reader` e `word-tree` mantêm o modelo SGLIB: words por nome, red-black tree de buckets por value, concatenação de partitions e destruição recursiva (`evidence:xtplib_c:legacy-tree`, `evidence:xtplib_c:word-lifecycle`).
    37: - `read-loader` lê descriptors e `.valores`, funde bucket counts linearmente e adia `.indices` até o primeiro uso de cada word. O cache LRU contabiliza entradas anônimas, exclui mappings do teto e nunca descarrega a word que está entrando na consulta atual (`evidence:xtplib_c:read-merge`, `evidence:xtplib_c:read-cache`).
    38: - `read-common` e `read-words` implementam binary search, conversão de posições, metadata, slices AoS/SoA e alocação das respostas; `read-query` planeja filtros e ordenação estável (`evidence:xtplib_c:read-common`, `evidence:xtplib_c:read-query`).
    39: - `read-wordmap` mapeia `.valores` e `.indices` por partition e emite `XTP_Bucket_Run` em ordem de bucket e partition, dispensando materializar a fusão global (`evidence:xtplib_c:read-wordmap`, `evidence:xtplib_c:read-wordmap-types`).
    40: - `read-range` usa `XTP_Zones` para podar partitions, busca as pontas em `.valores`, lê somente a faixa de `.indices` e refaz a fusão por bucket sem popular o cache inteiro (`evidence:xtplib_c:read-range`).
    41: - `writer-core` compartilha descriptor/emitter entre in-RAM e spill; `writer-planning` lê MemTotal e parametriza buffer e async; `writer-openmp` implementa o hook sem o núcleo criar threads para sort/merge (`evidence:xtplib_c:writer-spill`, `evidence:xtplib_c:writer-plan`, `evidence:xtplib_c:writer-openmp`).
    42: - `io-utils`, `properties`, `format-codec`, `zones`, `block-size` e utilitários vendored sustentam os dois lados. A decodificação ocorre em lotes de 65536 itens e paths longos são recusados em vez de truncados (`evidence:xtplib_c:io-utils`, `evidence:xtplib_c:properties`, `evidence:xtplib_c:format-bytes`, `evidence:xtplib_c:zones-write`, `evidence:xtplib_c:block-size`).
    43: 
    44: ## Dependencies
    45: 
    46: - Direção interna: readers e writers consomem constants/codec/io-utils/properties; o reader compacto chama o cache antes de acessar índices e todos os consumidores de slices compartilham o iterador de buckets (`evidence:xtplib_c:read-cache`, `evidence:xtplib_c:read-wordmap-types`, `evidence:xtplib_c:read-common`).
    47: - O writer spill reutiliza a árvore de words, o formato e a emissão compartilhados com in-RAM. O hook OpenMP depende da API `XTP_Parallel_For` do writer, e não o contrário (`evidence:xtplib_c:writer-spill`, `evidence:xtplib_c:api-write`, `evidence:xtplib_c:writer-openmp`).
    48: - Externo comprovado: runtime C/POSIX, `mmap`, filesystem e Threads; OpenMP é uma dependência do hook e de seus consumidores. A suíte liga OpenMP diretamente e verifica que o núcleo não exige esse runtime (`evidence:xtplib_c:build`, `evidence:xtplib_c:build-tests`, `evidence:xtplib_c:io-mmap`).
    49: - SGLIB é vendored e usado pelo modelo legacy/in-RAM; o Read compacto usa arrays e binary search em vez dessa árvore (`evidence:xtplib_c:sglib`, `evidence:xtplib_c:legacy-tree`, `evidence:xtplib_c:read-types`).
    50: - [fato observado delimitado] Includes, listas de fontes e regras de link analisadas não evidenciam aresta para `itp` ou `tupi`; `itp_path` é nome de parâmetro/campo, não dependência. A direção inversa e consumidores externos ficam para o dependency-analyst/consumer census (`evidence:xtplib_c:build`, `evidence:xtplib_c:build-make`, `evidence:xtplib_c:api-core`).
    51: 
    52: ## Ownership and lifetime
    53: 
    54: - `XTP_Data` e `XTP_Part` pertencem externamente ao chamador; a biblioteca possui seus arrays e grafos até `xtp_destroy`/`xtp_part_destroy`, que não liberam o struct externo (`evidence:xtplib_c:api-core`, `evidence:xtplib_c:word-lifecycle`).
    55: - `XTP_Read_Data` e `XTP_Read_Part` são alocados pela biblioteca e destruídos pelo chamador. Metadata vive até destroy; caches entram lazy, podem sair por LRU e exigem `munmap`, `free` ou `xtp_word_map_free` conforme a representação (`evidence:xtplib_c:read-types`, `evidence:xtplib_c:read-cache`).
    56: - `XTP_Part_Writer` possui spill state, words e runs. Destroy faz join da thread antes de liberar buffers/words e remove runs inclusive quando write não ocorreu ou falhou (`evidence:xtplib_c:writer-lifecycle`, `evidence:xtplib_c:writer-async`).
    57: - `XTP_Write_Plan` e `XTP_OpenMP_Team_Report` são objetos opacos criados/destruídos por pares próprios e acessados por getters (`evidence:xtplib_c:writer-plan`, `evidence:xtplib_c:writer-openmp`).
    58: - Vetores de resposta pertencem ao chamador e independem do handle após a cópia; `word_names` inclui strings individuais. O par SoA usa `xtp_read_free_soa`, e `partitions == NULL` exige leitura de `const_partition` (`evidence:xtplib_c:api-read`, `evidence:xtplib_c:read-common`).
    59: - `XTP_Bucket_Run` empresta ponteiros da word, enquanto o iterador possui apenas seus cursores. Unload ou destroy da word termina essa referência; `xtp_bucket_iter_free` continua obrigatório (`evidence:xtplib_c:read-wordmap-types`, `evidence:xtplib_c:read-wordmap`).
    60: 
    61: ## State and concurrency
    62: 
    63: - Handles Read parecem `const` publicamente, mas suas words e `cache_clock` mudam no carregamento lazy. Handles distintos podem operar em paralelo; o mesmo handle exige sincronização externa ou warm-up serial de cada word consultada. Metadata não carrega índices (`evidence:xtplib_c:api-read`, `evidence:xtplib_c:read-cache`).
    64: - `g_cache_limit_memo` memoiza `XTP_READ_CACHE_MAX_BYTES` sem lock, com reset explícito para testes. Mudanças posteriores do ambiente não alteram o teto até invalidação; não houve prova dinâmica de concorrência sobre essa global (`evidence:xtplib_c:read-global`).
    65: - Sort e merge não criam threads. `XTP_Parallel_For` deve executar cada unit exatamente uma vez, terminar tudo antes de retornar e nunca compartilhar um worker entre units simultâneas; a biblioteca detecta omissão, repetição e worker inválido, mas depende do contrato para concorrência do worker (`evidence:xtplib_c:api-write`, `evidence:xtplib_c:writer-parallel`).
    66: - Parallel feed usa slots calculados previamente e thread_id distinto por produtor. A thread criada pela biblioteca limita-se a escrever runs; join fornece a fronteira para obter o código de erro e evitar que state/buffers morram antes dela (`evidence:xtplib_c:writer-spill`, `evidence:xtplib_c:writer-async`).
    67: - Processos podem escrever partitions distintas do mesmo dado, mas não a mesma partition, pois os nomes temporários por word colidem. `XTP_Zones` também é escrito por partition para evitar coordenação (`evidence:xtplib_c:api-write`, `evidence:xtplib_c:zones-types`).
    68: 
    69: ## Coupling and invariants
    70: 
    71: - Cada `.valores` guarda pares `(double, long long)` ordenados por value; bucket length vem da diferença de offsets, com o último fechado por `totalTracos * 8`. `.indices` contém trace indexes em sequência (`evidence:xtplib_c:format-descriptor`, `evidence:xtplib_c:read-merge`, `evidence:xtplib_c:legacy-part`).
    72: - Codec e mapeamento pressupõem representação nativa de oito bytes, sem byte swap; portanto, formato, spill runs, `XTP_Zones` e `mmap` compartilham o acoplamento à endianness/representação nativa (`evidence:xtplib_c:format-bytes`, `evidence:xtplib_c:read-wordmap`).
    73: - O lookup legacy usa comparator com tolerância `DBL_EPSILON`; external sort impõe P1 e recusa valores distintos próximos o suficiente para tornar essa ordem não reproduzível. Isso evita divergência silenciosa entre os writers (`evidence:xtplib_c:legacy-tree`, `evidence:xtplib_c:writer-spill`).
    74: - Tipos concretos legacy expõem ABI/layout no consumidor; os handles novos opaco/opaque preservam liberdade de evolução interna. A Saída SoA evita o padding de `XTP_Index` sem alterar o contrato antigo (`evidence:xtplib_c:api-types`, `evidence:xtplib_c:api-read`).
    75: - O descriptor é o marcador de índice completo: é removido antes da reescrita; data files e novo descriptor usam nomes parciais e rename. Falha deixa a partition sem descriptor, deliberadamente sem restaurar o anterior (`evidence:xtplib_c:writer-commit`, `evidence:xtplib_c:format-writer`).
    76: - `XTP_Zones` apenas super-aproxima a faixa e continua opcional. Ausência, truncamento do cabeçalho ou versão desconhecida seguem sem poda; o filtro por value continua obrigatório (`evidence:xtplib_c:zones-read`, `evidence:xtplib_c:read-range`).
    77: - Erros operacionais seguem `XTP_RET_CODE`, com classes específicas para allocation, descriptor, I/O, spill e `parallel_for`; fallbacks de `mmap` e `XTP_Zones` são exceções explícitas (`evidence:xtplib_c:api-retcodes`, `evidence:xtplib_c:read-cache`, `evidence:xtplib_c:zones-read`).
    78: 
    79: ## Evidence and limitations
    80: 
    81: ### Classificação
    82: 
    83: - **Fato observado**: alegações com os identificadores de evidência deste mapa resolvíveis no checkout/HEAD declarados.
    84: - **Inferência**: somente o agrupamento em layers/modules e a fronteira de leitura arquitetural; não houve inferência de novas APIs ou dependências.
    85: - **Questões abertas**: comportamento concorrente não foi testado dinamicamente, consumidores externos/arestas reversas não foram medidos e a resolução global continua sendo responsabilidade do evidence-verifier.
    86: - Não houve build, testes, benchmarks ou análise de corridas nesta tarefa. A cobertura é estática e focalizada em fontes, headers e regras de build.
    87: 
    88: ### Catálogo de evidências deste mapa
    89: 
    90: Root commit comum: `80a00b0b99671d69c99a6fe25c9c08e3b3ba7bad`; checkout: `xtplib_c`; HEAD declarado: `8be9a2b1b959f5a1857d015f1e84fed976d425c3`. As 210 linhas cumprem `citation`, `symbol` e `source_kind` de `evidence.schema.json`.
    91: 
    92: | Evidence ID | Citation | Symbol | Source kind |
    93: | --- | --- | --- | --- |
    94: | `evidence:xtplib_c:api-core` | `Includes/XTP.h:42` | `XTP_Data` | code-header |
    95: | `evidence:xtplib_c:api-openmp` | `Includes/XTP_write_omp.h:27` | `XTP_OpenMP_Team_Report` | code-header |
    96: | `evidence:xtplib_c:api-read` | `Includes/XTP_read.h:14` | `XTP_Read_Data` | code-header |
    97: | `evidence:xtplib_c:api-retcodes` | `Includes/xtp_ret_codes.h:8` | `XTP_RET_CODE` | code-header |
    98: | `evidence:xtplib_c:api-types` | `Includes/xtp_types.h:40` | `XTP_Word` | code-header |
    99: | `evidence:xtplib_c:api-word` | `Includes/xtp_word.h:13` | `xtp_word_new` | code-header |
   100: | `evidence:xtplib_c:api-write` | `Includes/XTP_write.h:29` | `XTP_Part_Writer` | code-header |
   101: | `evidence:xtplib_c:api-xtp-bucket-new` | `Includes/xtp_word.h:14` | `xtp_bucket_new` | code-header |
   102: | `evidence:xtplib_c:api-xtp-destroy` | `Includes/XTP.h:86` | `xtp_destroy` | code-header |
   103: | `evidence:xtplib_c:api-xtp-find-or-add-word-value` | `Includes/xtp_word.h:15` | `xtp_find_or_add_word_value` | code-header |
   104: | `evidence:xtplib_c:api-xtp-get-min-max` | `Includes/XTP.h:202` | `xtp_get_min_max` | code-header |
   105: | `evidence:xtplib_c:api-xtp-get-num-word-values` | `Includes/XTP.h:115` | `xtp_get_num_word_values` | code-header |
   106: | `evidence:xtplib_c:api-xtp-get-trace-indexes` | `Includes/XTP.h:102` | `xtp_get_trace_indexes` | code-header |
   107: | `evidence:xtplib_c:api-xtp-get-word-values` | `Includes/XTP.h:128` | `xtp_get_word_values` | code-header |
   108: | `evidence:xtplib_c:api-xtp-get-word-values-map` | `Includes/XTP.h:373` | `xtp_get_word_values_map` | code-header |
   109: | `evidence:xtplib_c:api-xtp-get-words` | `Includes/XTP.h:140` | `xtp_get_words` | code-header |
   110: | `evidence:xtplib_c:api-xtp-has-word` | `Includes/XTP.h:151` | `xtp_has_word` | code-header |
   111: | `evidence:xtplib_c:api-xtp-index-cmp` | `Includes/XTP.h:357` | `xtp_index_cmp` | code-header |
   112: | `evidence:xtplib_c:api-xtp-node-process-count` | `Includes/XTP.h:567` | `xtp_node_process_count` | code-header |
   113: | `evidence:xtplib_c:api-xtp-open` | `Includes/XTP.h:77` | `xtp_open` | code-header |
   114: | `evidence:xtplib_c:api-xtp-openmp-default-workers` | `Includes/XTP_write_omp.h:80` | `xtp_openmp_default_workers` | code-header |
   115: | `evidence:xtplib_c:api-xtp-openmp-parallel-for` | `Includes/XTP_write_omp.h:68` | `xtp_openmp_parallel_for` | code-header |
   116: | `evidence:xtplib_c:api-xtp-openmp-team-report-create` | `Includes/XTP_write_omp.h:37` | `xtp_openmp_team_report_create` | code-header |
   117: | `evidence:xtplib_c:api-xtp-openmp-team-report-destroy` | `Includes/XTP_write_omp.h:40` | `xtp_openmp_team_report_destroy` | code-header |
   118: | `evidence:xtplib_c:api-xtp-openmp-team-report-largest-team` | `Includes/XTP_write_omp.h:52` | `xtp_openmp_team_report_largest_team` | code-header |
   119: | `evidence:xtplib_c:api-xtp-openmp-team-report-oversubscribed-regions` | `Includes/XTP_write_omp.h:61` | `xtp_openmp_team_report_oversubscribed_regions` | code-header |
   120: | `evidence:xtplib_c:api-xtp-openmp-team-report-regions` | `Includes/XTP_write_omp.h:43` | `xtp_openmp_team_report_regions` | code-header |
   121: | `evidence:xtplib_c:api-xtp-openmp-team-report-short-regions` | `Includes/XTP_write_omp.h:46` | `xtp_openmp_team_report_short_regions` | code-header |
   122: | `evidence:xtplib_c:api-xtp-openmp-team-report-smallest-cpu-count` | `Includes/XTP_write_omp.h:56` | `xtp_openmp_team_report_smallest_cpu_count` | code-header |
   123: | `evidence:xtplib_c:api-xtp-openmp-team-report-smallest-team` | `Includes/XTP_write_omp.h:49` | `xtp_openmp_team_report_smallest_team` | code-header |
   124: | `evidence:xtplib_c:api-xtp-part-create` | `Includes/XTP.h:297` | `xtp_part_create` | code-header |
   125: | `evidence:xtplib_c:api-xtp-part-destroy` | `Includes/XTP.h:223` | `xtp_part_destroy` | code-header |
   126: | `evidence:xtplib_c:api-xtp-part-get-min-max` | `Includes/XTP.h:288` | `xtp_part_get_min_max` | code-header |
   127: | `evidence:xtplib_c:api-xtp-part-get-trace-indexes` | `Includes/XTP.h:239` | `xtp_part_get_trace_indexes` | code-header |
   128: | `evidence:xtplib_c:api-xtp-part-get-word-values` | `Includes/XTP.h:252` | `xtp_part_get_word_values` | code-header |
   129: | `evidence:xtplib_c:api-xtp-part-get-words` | `Includes/XTP.h:264` | `xtp_part_get_words` | code-header |
   130: | `evidence:xtplib_c:api-xtp-part-has-word` | `Includes/XTP.h:275` | `xtp_part_has_word` | code-header |
   131: | `evidence:xtplib_c:api-xtp-part-open` | `Includes/XTP.h:214` | `xtp_part_open` | code-header |
   132: | `evidence:xtplib_c:api-xtp-part-read-destroy` | `Includes/XTP_read.h:335` | `xtp_part_read_destroy` | code-header |
   133: | `evidence:xtplib_c:api-xtp-part-read-get-min-max` | `Includes/XTP_read.h:398` | `xtp_part_read_get_min_max` | code-header |
   134: | `evidence:xtplib_c:api-xtp-part-read-get-num-word-values` | `Includes/XTP_read.h:357` | `xtp_part_read_get_num_word_values` | code-header |
   135: | `evidence:xtplib_c:api-xtp-part-read-get-ordered-trace-indexes` | `Includes/XTP_read.h:411` | `xtp_part_read_get_ordered_trace_indexes` | code-header |
   136: | `evidence:xtplib_c:api-xtp-part-read-get-range-trace-indexes` | `Includes/XTP_read.h:426` | `xtp_part_read_get_range_trace_indexes` | code-header |
   137: | `evidence:xtplib_c:api-xtp-part-read-get-trace-indexes` | `Includes/XTP_read.h:348` | `xtp_part_read_get_trace_indexes` | code-header |
   138: | `evidence:xtplib_c:api-xtp-part-read-get-word-values` | `Includes/XTP_read.h:369` | `xtp_part_read_get_word_values` | code-header |
   139: | `evidence:xtplib_c:api-xtp-part-read-get-words` | `Includes/XTP_read.h:380` | `xtp_part_read_get_words` | code-header |
   140: | `evidence:xtplib_c:api-xtp-part-read-has-word` | `Includes/XTP_read.h:388` | `xtp_part_read_has_word` | code-header |
   141: | `evidence:xtplib_c:api-xtp-part-read-open` | `Includes/XTP_read.h:328` | `xtp_part_read_open` | code-header |
   142: | `evidence:xtplib_c:api-xtp-part-read-query-trace-indexes` | `Includes/XTP_read.h:445` | `xtp_part_read_query_trace_indexes` | code-header |
   143: | `evidence:xtplib_c:api-xtp-part-read-traces-len` | `Includes/XTP_read.h:454` | `xtp_part_read_traces_len` | code-header |
   144: | `evidence:xtplib_c:api-xtp-part-set-index` | `Includes/XTP.h:320` | `xtp_part_set_index` | code-header |
   145: | `evidence:xtplib_c:api-xtp-part-set-index-single` | `Includes/XTP.h:349` | `xtp_part_set_index_single` | code-header |
   146: | `evidence:xtplib_c:api-xtp-part-set-min-max` | `Includes/XTP.h:307` | `xtp_part_set_min_max` | code-header |
   147: | `evidence:xtplib_c:api-xtp-part-set-path` | `Includes/XTP.h:328` | `xtp_part_set_path` | code-header |
   148: | `evidence:xtplib_c:api-xtp-part-write` | `Includes/XTP.h:338` | `xtp_part_write` | code-header |
   149: | `evidence:xtplib_c:api-xtp-part-writer-create` | `Includes/XTP_write.h:45` | `xtp_part_writer_create` | code-header |
   150: | `evidence:xtplib_c:api-xtp-part-writer-declare-word` | `Includes/XTP_write.h:209` | `xtp_part_writer_declare_word` | code-header |
   151: | `evidence:xtplib_c:api-xtp-part-writer-declare-word-unchecked` | `Includes/XTP_write.h:216` | `xtp_part_writer_declare_word_unchecked` | code-header |
   152: | `evidence:xtplib_c:api-xtp-part-writer-destroy` | `Includes/XTP_write.h:51` | `xtp_part_writer_destroy` | code-header |
   153: | `evidence:xtplib_c:api-xtp-part-writer-feed-begin` | `Includes/XTP_write.h:276` | `xtp_part_writer_feed_begin` | code-header |
   154: | `evidence:xtplib_c:api-xtp-part-writer-feed-end` | `Includes/XTP_write.h:282` | `xtp_part_writer_feed_end` | code-header |
   155: | `evidence:xtplib_c:api-xtp-part-writer-feed-put` | `Includes/XTP_write.h:279` | `xtp_part_writer_feed_put` | code-header |
   156: | `evidence:xtplib_c:api-xtp-part-writer-feed-round-end` | `Includes/XTP_write.h:281` | `xtp_part_writer_feed_round_end` | code-header |
   157: | `evidence:xtplib_c:api-xtp-part-writer-set-async-runs` | `Includes/XTP_write.h:169` | `xtp_part_writer_set_async_runs` | code-header |
   158: | `evidence:xtplib_c:api-xtp-part-writer-set-index-by-id` | `Includes/XTP_write.h:220` | `xtp_part_writer_set_index_by_id` | code-header |
   159: | `evidence:xtplib_c:api-xtp-part-writer-set-index-single` | `Includes/XTP_write.h:225` | `xtp_part_writer_set_index_single` | code-header |
   160: | `evidence:xtplib_c:api-xtp-part-writer-set-min-max` | `Includes/XTP_write.h:229` | `xtp_part_writer_set_min_max` | code-header |
   161: | `evidence:xtplib_c:api-xtp-part-writer-set-parallel-for` | `Includes/XTP_write.h:136` | `xtp_part_writer_set_parallel_for` | code-header |
   162: | `evidence:xtplib_c:api-xtp-part-writer-use-openmp` | `Includes/XTP_write_omp.h:88` | `xtp_part_writer_use_openmp` | code-header |
   163: | `evidence:xtplib_c:api-xtp-part-writer-write` | `Includes/XTP_write.h:286` | `xtp_part_writer_write` | code-header |
   164: | `evidence:xtplib_c:api-xtp-partition-offset` | `Includes/XTP.h:166` | `xtp_partition_offset` | code-header |
   165: | `evidence:xtplib_c:api-xtp-read-destroy` | `Includes/XTP_read.h:118` | `xtp_read_destroy` | code-header |
   166: | `evidence:xtplib_c:api-xtp-read-estimate-open-mem` | `Includes/XTP_read.h:93` | `xtp_read_estimate_open_mem` | code-header |
   167: | `evidence:xtplib_c:api-xtp-read-estimate-query-mem` | `Includes/XTP_read.h:111` | `xtp_read_estimate_query_mem` | code-header |
   168: | `evidence:xtplib_c:api-xtp-read-free-soa` | `Includes/XTP_read.h:494` | `xtp_read_free_soa` | code-header |
   169: | `evidence:xtplib_c:api-xtp-read-get-min-max` | `Includes/XTP_read.h:181` | `xtp_read_get_min_max` | code-header |
   170: | `evidence:xtplib_c:api-xtp-read-get-num-word-values` | `Includes/XTP_read.h:140` | `xtp_read_get_num_word_values` | code-header |
   171: | `evidence:xtplib_c:api-xtp-read-get-ordered-linear-indexes` | `Includes/XTP_read.h:210` | `xtp_read_get_ordered_linear_indexes` | code-header |
   172: | `evidence:xtplib_c:api-xtp-read-get-ordered-trace-indexes` | `Includes/XTP_read.h:196` | `xtp_read_get_ordered_trace_indexes` | code-header |
   173: | `evidence:xtplib_c:api-xtp-read-get-ordered-trace-indexes-soa` | `Includes/XTP_read.h:524` | `xtp_read_get_ordered_trace_indexes_soa` | code-header |
   174: | `evidence:xtplib_c:api-xtp-read-get-range-linear-indexes` | `Includes/XTP_read.h:244` | `xtp_read_get_range_linear_indexes` | code-header |
   175: | `evidence:xtplib_c:api-xtp-read-get-range-trace-indexes` | `Includes/XTP_read.h:227` | `xtp_read_get_range_trace_indexes` | code-header |
   176: | `evidence:xtplib_c:api-xtp-read-get-range-trace-indexes-soa` | `Includes/XTP_read.h:540` | `xtp_read_get_range_trace_indexes_soa` | code-header |
   177: | `evidence:xtplib_c:api-xtp-read-get-trace-indexes` | `Includes/XTP_read.h:131` | `xtp_read_get_trace_indexes` | code-header |
   178: | `evidence:xtplib_c:api-xtp-read-get-trace-indexes-soa` | `Includes/XTP_read.h:509` | `xtp_read_get_trace_indexes_soa` | code-header |
   179: | `evidence:xtplib_c:api-xtp-read-get-word-values` | `Includes/XTP_read.h:152` | `xtp_read_get_word_values` | code-header |
   180: | `evidence:xtplib_c:api-xtp-read-get-words` | `Includes/XTP_read.h:163` | `xtp_read_get_words` | code-header |
   181: | `evidence:xtplib_c:api-xtp-read-has-word` | `Includes/XTP_read.h:171` | `xtp_read_has_word` | code-header |
   182: | `evidence:xtplib_c:api-xtp-read-open` | `Includes/XTP_read.h:40` | `xtp_read_open` | code-header |
   183: | `evidence:xtplib_c:api-xtp-read-open-words` | `Includes/XTP_read.h:66` | `xtp_read_open_words` | code-header |
   184: | `evidence:xtplib_c:api-xtp-read-partition-offset` | `Includes/XTP_read.h:294` | `xtp_read_partition_offset` | code-header |
   185: | `evidence:xtplib_c:api-xtp-read-query-linear-indexes` | `Includes/XTP_read.h:284` | `xtp_read_query_linear_indexes` | code-header |
   186: | `evidence:xtplib_c:api-xtp-read-query-trace-indexes` | `Includes/XTP_read.h:264` | `xtp_read_query_trace_indexes` | code-header |
   187: | `evidence:xtplib_c:api-xtp-read-traces-len` | `Includes/XTP_read.h:301` | `xtp_read_traces_len` | code-header |
   188: | `evidence:xtplib_c:api-xtp-read-traces-len-part` | `Includes/XTP_read.h:309` | `xtp_read_traces_len_part` | code-header |
   189: | `evidence:xtplib_c:api-xtp-traces-len` | `Includes/XTP.h:177` | `xtp_traces_len` | code-header |
   190: | `evidence:xtplib_c:api-xtp-traces-len-part` | `Includes/XTP.h:189` | `xtp_traces_len_part` | code-header |
   191: | `evidence:xtplib_c:api-xtp-word-get-num-values` | `Includes/xtp_word.h:17` | `xtp_word_get_num_values` | code-header |
   192: | `evidence:xtplib_c:api-xtp-word-get-trace-indexes` | `Includes/xtp_word.h:19` | `xtp_word_get_trace_indexes` | code-header |
   193: | `evidence:xtplib_c:api-xtp-word-get-values` | `Includes/xtp_word.h:18` | `xtp_word_get_values` | code-header |
   194: | `evidence:xtplib_c:api-xtp-word-get-words` | `Includes/xtp_word.h:16` | `xtp_word_get_words` | code-header |
   195: | `evidence:xtplib_c:api-xtp-word-has-word` | `Includes/xtp_word.h:20` | `xtp_word_has_word` | code-header |
   196: | `evidence:xtplib_c:api-xtp-word-list-destroy` | `Includes/xtp_word.h:21` | `xtp_word_list_destroy` | code-header |
   197: | `evidence:xtplib_c:api-xtp-word-new` | `Includes/xtp_word.h:13` | `xtp_word_new` | code-header |
   198: | `evidence:xtplib_c:api-xtp-write-estimate-mem` | `Includes/XTP.h:419` | `xtp_write_estimate_mem` | code-header |
   199: | `evidence:xtplib_c:api-xtp-write-max-spill-buffer` | `Includes/XTP.h:549` | `xtp_write_max_spill_buffer` | code-header |
   200: | `evidence:xtplib_c:api-xtp-write-plan` | `Includes/XTP.h:451` | `xtp_write_plan` | code-header |
   201: | `evidence:xtplib_c:api-xtp-write-plan-async-runs` | `Includes/XTP.h:526` | `xtp_write_plan_async_runs` | code-header |
   202: | `evidence:xtplib_c:api-xtp-write-plan-destroy` | `Includes/XTP.h:461` | `xtp_write_plan_destroy` | code-header |
   203: | `evidence:xtplib_c:api-xtp-write-plan-inram-fits` | `Includes/XTP.h:504` | `xtp_write_plan_inram_fits` | code-header |
   204: | `evidence:xtplib_c:api-xtp-write-plan-inram-peak-bytes` | `Includes/XTP.h:468` | `xtp_write_plan_inram_peak_bytes` | code-header |
   205: | `evidence:xtplib_c:api-xtp-write-plan-node-processes` | `Includes/XTP.h:511` | `xtp_write_plan_node_processes` | code-header |
   206: | `evidence:xtplib_c:api-xtp-write-plan-node-ram-bytes` | `Includes/XTP.h:475` | `xtp_write_plan_node_ram_bytes` | code-header |
   207: | `evidence:xtplib_c:api-xtp-write-plan-recommended-spill-bytes` | `Includes/XTP.h:489` | `xtp_write_plan_recommended_spill_bytes` | code-header |
   208: | `evidence:xtplib_c:api-xtp-write-plan-spill-peak-bytes` | `Includes/XTP.h:496` | `xtp_write_plan_spill_peak_bytes` | code-header |
   209: | `evidence:xtplib_c:api-xtp-write-plan-usable-bytes` | `Includes/XTP.h:482` | `xtp_write_plan_usable_bytes` | code-header |
   210: | `evidence:xtplib_c:api-xtp-write-plan-usable-per-process-bytes` | `Includes/XTP.h:518` | `xtp_write_plan_usable_per_process_bytes` | code-header |
   211: | `evidence:xtplib_c:block-size` | `Fontes/xtp_block_size.c:75` | `xtp_index_block_size` | code-source |
   212: | `evidence:xtplib_c:build` | `Fontes/CMakeLists.txt:35` | `structural` | build |
   213: | `evidence:xtplib_c:build-make` | `Fontes/Makefile.mk:8` | `structural` | build |
   214: | `evidence:xtplib_c:build-root` | `CMakeLists.txt:6` | `xtplib_c` | build |
   215: | `evidence:xtplib_c:build-tests` | `Testes/CMakeLists.txt:43` | `xtp_tests` | build |
   216: | `evidence:xtplib_c:constant-descriptor-file-name` | `Includes/xtp_const.h:15` | `DESCRIPTOR_FILE_NAME` | code-header |
   217: | `evidence:xtplib_c:constant-descriptor-file-path-format` | `Includes/xtp_const.h:17` | `DESCRIPTOR_FILE_PATH_FORMAT` | code-header |
   218: | `evidence:xtplib_c:constant-index-directory-format` | `Includes/xtp_const.h:11` | `INDEX_DIRECTORY_FORMAT` | code-header |
   219: | `evidence:xtplib_c:constant-index-directory-path-format` | `Includes/xtp_const.h:12` | `INDEX_DIRECTORY_PATH_FORMAT` | code-header |
   220: | `evidence:xtplib_c:constant-index-directory-prefix` | `Includes/xtp_const.h:7` | `INDEX_DIRECTORY_PREFIX` | code-header |
   221: | `evidence:xtplib_c:constant-indexes-file-name` | `Includes/xtp_const.h:20` | `INDEXES_FILE_NAME` | code-header |
   222: | `evidence:xtplib_c:constant-indexes-file-path-format` | `Includes/xtp_const.h:23` | `INDEXES_FILE_PATH_FORMAT` | code-header |
   223: | `evidence:xtplib_c:constant-number-of-traces-prop` | `Includes/xtp_const.h:32` | `NUMBER_OF_TRACES_PROP` | code-header |
   224: | `evidence:xtplib_c:constant-number-of-words-prop` | `Includes/xtp_const.h:29` | `NUMBER_OF_WORDS_PROP` | code-header |
   225: | `evidence:xtplib_c:constant-partition-name-prop` | `Includes/xtp_const.h:38` | `PARTITION_NAME_PROP` | code-header |
   226: | `evidence:xtplib_c:constant-values-file-name` | `Includes/xtp_const.h:19` | `VALUES_FILE_NAME` | code-header |
   227: | `evidence:xtplib_c:constant-values-file-path-format` | `Includes/xtp_const.h:22` | `VALUES_FILE_PATH_FORMAT` | code-header |
   228: | `evidence:xtplib_c:constant-version-prop` | `Includes/xtp_const.h:26` | `VERSION_PROP` | code-header |
   229: | `evidence:xtplib_c:constant-word-name-prop` | `Includes/xtp_const.h:35` | `WORD_NAME_PROP` | code-header |
   230: | `evidence:xtplib_c:constant-xtp-err-cannot-create-dir` | `Includes/xtp_ret_codes.h:15` | `XTP_ERR_CANNOT_CREATE_DIR` | code-header |
   231: | `evidence:xtplib_c:constant-xtp-err-invalid-argument` | `Includes/xtp_ret_codes.h:20` | `XTP_ERR_INVALID_ARGUMENT` | code-header |
   232: | `evidence:xtplib_c:constant-xtp-err-invalid-descriptor` | `Includes/xtp_ret_codes.h:19` | `XTP_ERR_INVALID_DESCRIPTOR` | code-header |
   233: | `evidence:xtplib_c:constant-xtp-err-io` | `Includes/xtp_ret_codes.h:14` | `XTP_ERR_IO` | code-header |
   234: | `evidence:xtplib_c:constant-xtp-err-malloc` | `Includes/xtp_ret_codes.h:11` | `XTP_ERR_MALLOC` | code-header |
   235: | `evidence:xtplib_c:constant-xtp-err-parallel-for` | `Includes/xtp_ret_codes.h:29` | `XTP_ERR_PARALLEL_FOR` | code-header |
   236: | `evidence:xtplib_c:constant-xtp-err-spill-corrupt` | `Includes/xtp_ret_codes.h:25` | `XTP_ERR_SPILL_CORRUPT` | code-header |
   237: | `evidence:xtplib_c:constant-xtp-err-spill-dir` | `Includes/xtp_ret_codes.h:23` | `XTP_ERR_SPILL_DIR` | code-header |
   238: | `evidence:xtplib_c:constant-xtp-err-spill-fd-limit` | `Includes/xtp_ret_codes.h:28` | `XTP_ERR_SPILL_FD_LIMIT` | code-header |
   239: | `evidence:xtplib_c:constant-xtp-err-spill-io` | `Includes/xtp_ret_codes.h:24` | `XTP_ERR_SPILL_IO` | code-header |
   240: | `evidence:xtplib_c:constant-xtp-err-spill-p1-violation` | `Includes/xtp_ret_codes.h:26` | `XTP_ERR_SPILL_P1_VIOLATION` | code-header |
   241: | `evidence:xtplib_c:constant-xtp-err-spill-unsupported` | `Includes/xtp_ret_codes.h:27` | `XTP_ERR_SPILL_UNSUPPORTED` | code-header |
   242: | `evidence:xtplib_c:constant-xtp-err-trace-count` | `Includes/xtp_ret_codes.h:17` | `XTP_ERR_TRACE_COUNT` | code-header |
   243: | `evidence:xtplib_c:constant-xtp-err-unsup-version` | `Includes/xtp_ret_codes.h:18` | `XTP_ERR_UNSUP_VERSION` | code-header |
   244: | `evidence:xtplib_c:constant-xtp-err-value-not-found` | `Includes/xtp_ret_codes.h:12` | `XTP_ERR_VALUE_NOT_FOUND` | code-header |
   245: | `evidence:xtplib_c:constant-xtp-err-word-count` | `Includes/xtp_ret_codes.h:16` | `XTP_ERR_WORD_COUNT` | code-header |
   246: | `evidence:xtplib_c:constant-xtp-err-word-not-found` | `Includes/xtp_ret_codes.h:13` | `XTP_ERR_WORD_NOT_FOUND` | code-header |
   247: | `evidence:xtplib_c:constant-xtp-max-path-length` | `Includes/xtp_const.h:40` | `XTP_MAX_PATH_LENGTH` | code-header |
   248: | `evidence:xtplib_c:constant-xtp-max-word-desc-size` | `Includes/xtp_const.h:42` | `XTP_MAX_WORD_DESC_SIZE` | code-header |
   249: | `evidence:xtplib_c:constant-xtp-success` | `Includes/xtp_ret_codes.h:10` | `XTP_SUCCESS` | code-header |
   250: | `evidence:xtplib_c:constant-xtp-version` | `Includes/xtp_const.h:4` | `XTP_VERSION` | code-header |
   251: | `evidence:xtplib_c:dyn-array` | `Fontes/dyn_array.c:19` | `append` | code-source |
   252: | `evidence:xtplib_c:format-bytes` | `Fontes/byte_ops.c:16` | `double_to_byte_array` | code-source |
   253: | `evidence:xtplib_c:format-constants` | `Includes/xtp_const.h:11` | `INDEX_DIRECTORY_FORMAT` | code-header |
   254: | `evidence:xtplib_c:format-descriptor` | `Fontes/xtp_io_utils.c:125` | `xtp_io_parse_descriptor_metadata` | code-source |
   255: | `evidence:xtplib_c:format-writer` | `Fontes/xtp_writer.c:2459` | `create_descriptor` | code-source |
   256: | `evidence:xtplib_c:io-mmap` | `Fontes/xtp_io_utils.c:293` | `xtp_map_whole` | code-source |
   257: | `evidence:xtplib_c:io-utils` | `Fontes/xtp_io_utils.c:189` | `xtp_io_decode_indexes_buffered` | code-source |
   258: | `evidence:xtplib_c:legacy-open` | `Fontes/xtp_reader.c:88` | `xtp_open` | code-source |
   259: | `evidence:xtplib_c:legacy-part` | `Fontes/xtp_part_reader.c:283` | `xtp_part_open` | code-source |
   260: | `evidence:xtplib_c:legacy-tree` | `Fontes/xtp_find.c:43` | `SGLIB_DEFINE_RBTREE_FUNCTIONS` | code-source |
   261: | `evidence:xtplib_c:logging` | `Fontes/dbg.h:20` | `log_err` | code-header |
   262: | `evidence:xtplib_c:properties` | `Fontes/properties.h:14` | `properties` | code-header |
   263: | `evidence:xtplib_c:read-cache` | `Fontes/xtp_read_loader.c:680` | `xtp_read_ensure_word_loaded` | code-source |
   264: | `evidence:xtplib_c:read-common` | `Fontes/xtp_read_common.c:21` | `lower_bound_values` | code-source |
   265: | `evidence:xtplib_c:read-global` | `Fontes/xtp_read_loader.c:586` | `g_cache_limit_memo` | code-source |
   266: | `evidence:xtplib_c:read-merge` | `Fontes/xtp_read_loader.c:51` | `merge_bucket_counts` | code-source |
   267: | `evidence:xtplib_c:read-open` | `Fontes/xtp_read_loader.c:1113` | `xtp_read_open` | code-source |
   268: | `evidence:xtplib_c:read-query` | `Fontes/xtp_read_query.c:383` | `query_positions` | code-source |
   269: | `evidence:xtplib_c:read-radix` | `Fontes/xtp_read_query.c:296` | `sort_candidate_positions_by_words` | code-source |
   270: | `evidence:xtplib_c:read-range` | `Fontes/xtp_read_range.c:559` | `xtp_read_range_direct` | code-source |
   271: | `evidence:xtplib_c:read-types` | `Fontes/xtp_read_internal.h:11` | `XTP_Read_Word` | code-header |
   272: | `evidence:xtplib_c:read-wordmap` | `Fontes/xtp_read_wordmap.c:140` | `xtp_bucket_iter_next` | code-source |
   273: | `evidence:xtplib_c:read-wordmap-types` | `Fontes/xtp_read_wordmap.h:79` | `XTP_Bucket_Iter` | code-header |
   274: | `evidence:xtplib_c:sglib` | `Fontes/sglib.h:1890` | `SGLIB_DEFINE_RBTREE_PROTOTYPES` | code-header |
   275: | `evidence:xtplib_c:type-bucket-node` | `Includes/xtp_types.h:22` | `Bucket_Node` | code-header |
   276: | `evidence:xtplib_c:type-xtp-bucket` | `Includes/xtp_types.h:12` | `XTP_Bucket` | code-header |
   277: | `evidence:xtplib_c:type-xtp-data` | `Includes/XTP.h:42` | `XTP_Data` | code-header |
   278: | `evidence:xtplib_c:type-xtp-index` | `Includes/XTP.h:63` | `XTP_Index` | code-header |
   279: | `evidence:xtplib_c:type-xtp-openmp-team-report` | `Includes/XTP_write_omp.h:27` | `XTP_OpenMP_Team_Report` | code-header |
   280: | `evidence:xtplib_c:type-xtp-parallel-body` | `Includes/XTP_write.h:55` | `XTP_Parallel_Body` | code-header |
   281: | `evidence:xtplib_c:type-xtp-parallel-for` | `Includes/XTP_write.h:116` | `XTP_Parallel_For` | code-header |
   282: | `evidence:xtplib_c:type-xtp-part` | `Includes/XTP.h:32` | `XTP_Part` | code-header |
   283: | `evidence:xtplib_c:type-xtp-part-writer` | `Includes/XTP_write.h:29` | `XTP_Part_Writer` | code-header |
   284: | `evidence:xtplib_c:type-xtp-raw-data` | `Includes/xtp_types.h:33` | `XTP_Raw_Data` | code-header |
   285: | `evidence:xtplib_c:type-xtp-read-data` | `Includes/XTP_read.h:14` | `XTP_Read_Data` | code-header |
   286: | `evidence:xtplib_c:type-xtp-read-filter` | `Includes/XTP_read.h:17` | `XTP_Read_Filter` | code-header |
   287: | `evidence:xtplib_c:type-xtp-read-part` | `Includes/XTP_read.h:15` | `XTP_Read_Part` | code-header |
   288: | `evidence:xtplib_c:type-xtp-ret-code` | `Includes/xtp_ret_codes.h:8` | `XTP_RET_CODE` | code-header |
   289: | `evidence:xtplib_c:type-xtp-word-forward-declaration` | `Includes/XTP.h:23` | `XTP_Word` | code-header |
   290: | `evidence:xtplib_c:type-xtp-word-definition` | `Includes/xtp_types.h:40` | `XTP_Word` | code-header |
   291: | `evidence:xtplib_c:type-xtp-word-list` | `Includes/XTP.h:25` | `XTP_Word_List` | code-header |
   292: | `evidence:xtplib_c:type-xtp-write-plan` | `Includes/XTP.h:385` | `XTP_Write_Plan` | code-header |
   293: | `evidence:xtplib_c:word-lifecycle` | `Fontes/xtp_word.c:160` | `xtp_word_list_destroy` | code-source |
   294: | `evidence:xtplib_c:writer-async` | `Fontes/xtp_writer.c:1320` | `spill_run_writer_main` | code-source |
   295: | `evidence:xtplib_c:writer-commit` | `Fontes/xtp_writer.c:2293` | `part_write` | code-source |
   296: | `evidence:xtplib_c:writer-lifecycle` | `Fontes/xtp_writer.c:3039` | `xtp_part_writer_destroy` | code-source |
   297: | `evidence:xtplib_c:writer-openmp` | `Fontes/xtp_writer_omp.c:146` | `xtp_openmp_parallel_for` | code-source |
   298: | `evidence:xtplib_c:writer-parallel` | `Fontes/xtp_writer.c:674` | `spill_run_units` | code-source |
   299: | `evidence:xtplib_c:writer-plan` | `Fontes/xtp_writer.c:3377` | `XTP_Write_Plan` | code-source |
   300: | `evidence:xtplib_c:writer-spill` | `Fontes/xtp_writer.c:487` | `XTP_Spill_State` | code-source |
   301: | `evidence:xtplib_c:zones-read` | `Fontes/xtp_zones.c:233` | `xtp_zones_open` | code-source |
   302: | `evidence:xtplib_c:zones-types` | `Fontes/xtp_zones.h:138` | `XTP_Zones` | code-header |
   303: | `evidence:xtplib_c:zones-write` | `Fontes/xtp_zones.c:127` | `xtp_zones_write` | code-source |
````

## Consolidado — consolidado/index.md

**FONTE INTEGRAL:** `/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/baseline-v1/map/consolidado/index.md`  
**SHA-256:** `75d70be209706528b267476dd8b0e2deb00098d9eb5df7843918f5f0996172d7`  
Prefixos `linha:` acrescentados; nenhuma linha da fonte foi omitida.

````markdown
     1: # Mapa arquitetural consolidado v1
     2: 
     3: Canon: [02-canon.json](../../../production-cell-mapeamento/02-canon.json)
     4: 
     5: Este índice liga os artefatos medidos; não substitui as evidências dos mapas nem declara aceite. A direção de toda dependency edge é **consumer → provider**.
     6: 
     7: ## Cobertura e inventário
     8: 
     9: 10 project identities elegíveis possuem mapa e guia; 3 exclusões automáticas `not-library`; 26 checkouts registrados, incluindo 12 worktrees auxiliares.
    10: 
    11: O [inventário estruturado](../inventario/bibliotecas.json) e seu [relatório](../inventario/README.md) deduplicam project identities. `itp-external` permanece separado de projetos internos homônimos: suas APIs e states usam o namespace `itp-external`, inclusive para `libitp`, `libtupi`, `libuitp_indexer` e `libxtplib_c`.
    12: 
    13: ## Navegação por biblioteca
    14: 
    15: | Project identity | Camadas locais e responsabilidades | APIs/states | Mapa e guia |
    16: | --- | --- | ---: | --- |
    17: | `ent_geovation_sai_geovation` | `entry-integration`: [fato observado] Integra cada perfil ao WebSintesi por FUNCAO_WS, lê os parâmetros do respectivo menu e coordena recursos até a finalização da conversão.; `format-conversion`: [fato observado] Converte Geovation para tupi no perfil de entrada e tupi para Geovation no perfil de saída, com batches de tamanhos diferentes e fronteiras de I/O distintas.; `input-selection-and-geometry`: [fato observado] Restringe traces por filtros compostos e, opcionalmente, converte grid Geovation para um grid temporário associado ao dado de saída; essa camada só existe no perfil de entrada.; `build-support`: [fato observado] Produz um executável por perfil, arquiva metadados tgproj em bibliotecas estáticas próprias e resolve bibliotecas WebSintesi, Geovation, tupi e demais dependências de link. | 2/9 | [JSON](../bibliotecas/ent_geovation_sai_geovation.map.json) · [guia](../bibliotecas/ent_geovation_sai_geovation.md) |
    18: | `ent_itp` | `shared-contract`: [fato observado] Headers compartilhados para grid, time window, filtros e helpers escalares, com tipos tupi/grid na ABI.; `websintesi-input`: [fato observado] Entrada por runtime WebSintesi: parâmetros, leitura tupi, filtros, grid, time window, escrita e layout.; `parallel-index`: [fato observado] Indexação por iterator e parallel feed por rounds do OpenMP, com posições record base 1.; `build-integration`: [fato observado] Biblioteca estática Comum, frontend WebSintesi e metadados tgproj integram o produto. | 35/9 | [JSON](../bibliotecas/ent_itp.map.json) · [guia](../bibliotecas/ent_itp.md) |
    19: | `itp` | `public-contract`: [fato observado] Modelo de valores, resultados, descriptor e hierarquia data/partition/segment exposta pelos headers FILE_SET.; `public-traversal`: [fato observado] Composição de iterators reader/writer e posições globais, sem embasar paralelismo compartilhado.; `physical-io`: [fato observado] Persistência de Descritor e segment files, filesystem, CRC, tolerância e syscalls.; `language-binding`: [fato observado] Adaptação SWIG da superfície selecionada para Fortran e instalação dos módulos gerados. | 419/17 | [JSON](../bibliotecas/itp.map.json) · [guia](../bibliotecas/itp.md) |
    20: | `itp-external` | `snapshot-libitp`: [fato observado] Snapshot external/vendored low-level de data, descriptor, partition, segment e physical I/O.; `snapshot-libtupi`: [fato observado] Snapshot external/vendored high-level que compõe handles e iterators sobre libitp.; `snapshot-libuitp-indexer`: [fato observado] Snapshot external/vendored de criação e consumo de índices sobre ITP/XTP.; `snapshot-libxtplib-c`: [fato observado] Snapshot external/vendored do formato XTP, readers e writer em RAM.; `distribution-examples`: [fato observado] Exemplos de uso da distribuição e da ligação final, sem ampliar library identities. | 505/12 | [JSON](../bibliotecas/itp-external.map.json) · [guia](../bibliotecas/itp-external.md) |
    21: | `pyitp` | `python-facade`: [fato observado] Classes Python para dataset, trace, escrita por partition e utilitários funcionais.; `native-itp-access`: [fato observado] Chamadas diretas ao módulo externo itp, registrado por itp_bindings e exposto por nanobind, para lifecycle, iterators, descriptors e I/O em disco/pipe.; `packaging-and-container`: [fato observado] Wheel pure Python gerado por staging, dependência de wheel nativo externo e imagem Alpine com NumPy. | 70/8 | [JSON](../bibliotecas/pyitp.map.json) · [guia](../bibliotecas/pyitp.md) |
    22: | `sai_itp` | `shared-output-contract`: [fato observado] Biblioteca Comum para validação/remoção, escrita com índice, parallel feed e preenchimento de layout.; `websintesi-output`: [fato observado] Fluxo WebSintesi de leitura, escrita por partition, ordenação e reorder writer estagiado.; `promax-output`: [fato observado] Fluxo Promax com conversão de headers, escrita por partition e geração de grid.; `build-integration`: [fato observado] Biblioteca estática, dois frontends, OpenMP e globais tgproj compõem o produto. | 11/6 | [JSON](../bibliotecas/sai_itp.map.json) · [guia](../bibliotecas/sai_itp.md) |
    23: | `templates` | `extension-contracts`: [fato observado] Classes base e hooks C++ definem parâmetros, algoritmo, I/O e ambientes a serem especializados pelas funções sísmicas.; `seismic-io`: [fato observado] I/O Tupi/ITP cobre traces sequenciais, gathers iterados/random, layout, pipes, índices, remote transfer e partitions físicas/lógicas.; `local-execution`: [fato observado] LocalEnvironment executa serialmente read_inputs → processing_function → write_outputs com progresso.; `distributed-execution`: [fato observado] BaseParallelEnvironment escolhe local/remoto, fatia works, sobrepõe I/O com std::thread e especializa execução por LibEngine ou Work Queue.; `distribution-and-scaffolding`: [fato observado] Build produz libtemplates estática e instala interface por pkg-config; exemplos e newproj distribuem consumidores, sem compor a biblioteca. | 211/10 | [JSON](../bibliotecas/templates.map.json) · [guia](../bibliotecas/templates.md) |
    24: | `tupi` | `c-public-api`: Oferece a public API C/C++ instalada para lifetime do dado, I/O sequencial e random, iteradores, metadata, words, traces e errors; tipos concretos conectam a camada diretamente à ITP.; `binding-api`: Expõe a C API e adaptadores Fortran/Python; os bindings acrescentam conversão de valores e regras próprias de ownership, enquanto pyitp oferece reader/writer e views de metadata.; `positioning-internal`: Mantém por tupi_data o mapa de contagens de records por partition/segment usado em random access e consultas de posição; não implementa segment cache nem batch API.; `support-internal`: Agrupa logging com efeito em errno e especificações SWIG legadas fora da rota principal de build atual. | 260/10 | [JSON](../bibliotecas/tupi.map.json) · [guia](../bibliotecas/tupi.md) |
    25: | `uitp_indexer` | `index-building`: Constrói e atualiza índices XTP por partition, em RAM ou com external sort, resolvendo palavras e posições de traces.; `ordered-reading`: Converte índices persistidos em sequências ordenadas e filtradas de traces e recupera posições de origem.; `provenance`: Persiste e verifica evidência de atualidade do dado-fonte sem alterar o conteúdo XTP.; `language-contracts`: Expõe status comuns e interfaces Fortran bind(c) para as operações serial e de leitura.; `delivery-and-verification`: Empacota a biblioteca e as ferramentas, declara dependências e preserva verificações de comportamento e equivalência. | 79/8 | [JSON](../bibliotecas/uitp_indexer.map.json) · [guia](../bibliotecas/uitp_indexer.md) |
    26: | `xtplib_c` | `public-contract`: Contratos C exportados para leitura, escrita, tipos, erros e constantes do formato XTP.; `read-paths`: Readers legacy e compacto, consultas simples/ordenadas/filtradas, ranges, caches e iteração mapeada.; `write-paths`: Criação de XTP por árvore in-RAM ou external sort, planejamento de recursos e paralelismo pelo chamador.; `format-io`: Formato nativo, I/O de descriptors/values/indexes, XTP_Zones, emissão por blocos e utilitários compartilhados.; `build-export`: Integração estática, exportação de public headers e dependências de build/runtime. | 163/12 | [JSON](../bibliotecas/xtplib_c.map.json) · [guia](../bibliotecas/xtplib_c.md) |
    27: 
    28: ## Camadas do grafo
    29: 
    30: | Layer | Node IDs (o grafo aponta consumer → provider) | Fan-in/fan-out |
    31: | --- | --- | --- |
    32: | 1 | `ent_geovation_sai_geovation:ent`, `ent_geovation_sai_geovation:sai`, `ent_itp`, `itp-external:sample-basic`, `itp-external:sample-index`, `pyitp`, `sai_itp`, `templates`, `uitp_indexer:legacy-tests` | 0/9, 0/5, 0/14, 0/3, 0/6, 0/0, 0/17, 0/20, 0/1 |
    33: | 2 | `external:adaptador_itp`, `external:basegeof`, `external:cctools-workqueue`, `external:grid`, `external:libengine`, `itp-external:libuitp_indexer`, `templates:cli11-vendored`, `uitp_indexer` | 5/0, 6/0, 2/0, 11/0, 3/0, 2/6, 1/0, 9/9 |
    34: | 3 | `itp-external:libtupi`, `itp-external:libxtplib_c`, `tupi`, `xtplib_c` | 6/2, 3/1, 17/3, 11/1 |
    35: | 4 | `itp`, `itp-external:libitp`, `itp-external:sglib-vendored`, `xtplib_c:sglib-vendored` | 13/1, 6/1, 1/0, 1/0 |
    36: | 5 | `itp-external:khash-vendored`, `itp:khash-vendored` | 1/0, 1/0 |
    37: 
    38: As camadas acima são as listas do [grafo estruturado](../dependencias/dependency-graph.json); as camadas locais de cada projeto estão na navegação por biblioteca. Não se fundem esses dois níveis.
    39: 
    40: ## Fan-in/fan-out e acoplamento
    41: 
    42: | Node | fan-in | fan-out | Evidence |
    43: | --- | ---: | ---: | --- |
    44: | `templates` | 0 | 20 | `evidence:templates:build:archive-rule` |
    45: | `tupi` | 17 | 3 | `evidence:tupi:build-static-library` |
    46: | `uitp_indexer` | 9 | 9 | `evidence:uitp_indexer:build-lib-target` |
    47: | `sai_itp` | 0 | 17 | `evidence:sai_itp:build:archive` |
    48: | `ent_itp` | 0 | 14 | `evidence:ent_itp:build:archive` |
    49: | `itp` | 13 | 1 | `evidence:itp:build:target` |
    50: | `xtplib_c` | 11 | 1 | `evidence:xtplib_c:build-root` |
    51: | `external:grid` | 11 | 0 | `evidence:templates:dep:grid-include` |
    52: | `ent_geovation_sai_geovation:ent` | 0 | 9 | `evidence:geovation:ent:build-exe` |
    53: | `itp-external:libtupi` | 6 | 2 | `evidence:itp-external:libtupi:build:target` |
    54: | `itp-external:libuitp_indexer` | 2 | 6 | `evidence:itp-external:libuitp:build:target` |
    55: | `itp-external:libitp` | 6 | 1 | `evidence:itp-external:libitp:build:target` |
    56: | `external:basegeof` | 6 | 0 | `evidence:templates:dep:bsg` |
    57: | `itp-external:sample-index` | 0 | 6 | `evidence:itp-external:samples:index:link` |
    58: | `ent_geovation_sai_geovation:sai` | 0 | 5 | `evidence:geovation:sai:build-exe` |
    59: | `external:adaptador_itp` | 5 | 0 | `evidence:sai_itp:build:web-libs` |
    60: | `itp-external:libxtplib_c` | 3 | 1 | `evidence:itp-external:libxtp:build:target` |
    61: | `external:libengine` | 3 | 0 | `evidence:templates:dep:libengine-include` |
    62: | `itp-external:sample-basic` | 0 | 3 | `evidence:itp-external:samples:basic:link` |
    63: | `external:cctools-workqueue` | 2 | 0 | `evidence:templates:dep:workqueue-header` |
    64: | `itp-external:khash-vendored` | 1 | 0 | `evidence:itp-external:libitp:third-party:khash-license` |
    65: | `itp-external:sglib-vendored` | 1 | 0 | `evidence:itp-external:libxtp:third-party:sglib-license` |
    66: | `itp:khash-vendored` | 1 | 0 | `evidence:dependency:itp:khash-include` |
    67: | `templates:cli11-vendored` | 1 | 0 | `evidence:templates:dep:cli11` |
    68: | `uitp_indexer:legacy-tests` | 0 | 1 | `evidence:uitp_indexer:test-legacy-basegeof` |
    69: | `xtplib_c:sglib-vendored` | 1 | 0 | `evidence:xtplib_c:sglib` |
    70: | `pyitp` | 0 | 0 | `evidence:pyitp:bindings:nanobind` |
    71: 
    72: A leitura de client↔provider, as 99 arestas e os 150 claims de acoplamento estão em [acoplamento.md](acoplamento.md). `pyitp` tem zero arestas no grafo, apesar de seu guia documentar o provider nanobind externo: essa ausência não é complementada por inferência nesta consolidação.
    73: 
    74: ## Catálogos globais
    75: 
    76: A consolidação reúne as [public APIs](../apis/public-apis.json) e o [state ownership](../estado/state-ownership.json) de todos os dez mapas, preservando os `evidence_refs`:
    77: 
    78: | Project identity | APIs | States |
    79: | --- | ---: | ---: |
    80: | `ent_geovation_sai_geovation` | 2 | 9 |
    81: | `ent_itp` | 35 | 9 |
    82: | `itp` | 419 | 17 |
    83: | `itp-external` | 505 | 12 |
    84: | `pyitp` | 70 | 8 |
    85: | `sai_itp` | 11 | 6 |
    86: | `templates` | 211 | 10 |
    87: | `tupi` | 260 | 10 |
    88: | `uitp_indexer` | 79 | 8 |
    89: | `xtplib_c` | 163 | 12 |
    90: | **Total** | **1755** | **101** |
    91: 
    92: Em `xtplib_c`, `xtplib_c:type-xtp-word-forward-declaration` e `xtplib_c:type-xtp-word-definition` continuam entradas distintas do mesmo símbolo C `XTP_Word`, com assinaturas e evidências próprias.
    93: 
    94: ## Diagramas e resultados
    95: 
    96: - [Camadas Mermaid](../diagramas/camadas.mmd) · [SVG](../diagramas/camadas.svg).
    97: - [Dependências Mermaid](../diagramas/dependencias.mmd) · [SVG](../diagramas/dependencias.svg).
    98: - [Diagram consistency](../checks/diagram-consistency.json) mede ids, arestas e hashes dos SVG.
    99: - [Manifest de montagem](../assembly-manifest.json) registra posição, inputs, hashes e estado dos artefatos.
   100: - Resultados de citação, schema e coverage são reemitidos pelo evidence-verifier; dependency-evidence permanece com o dependency-analyst. Um arquivo stale ou ausente não é tratado como gate verde.
   101: 
   102: ## Limitações por projeto
   103: 
   104: ### ent_geovation_sai_geovation
   105: 
   106: - [questão aberta] Não foi executado build nem teste; objetos, archives e executáveis pré-existentes serviram apenas para inspeção suplementar de símbolos, sem provar correspondência binária com os HEADs registrados.
   107: - [questão aberta] A destruição e o ownership final de map_words não estão estabelecidos no adapter; g2_reader_close/g2_writer_close não foram reabertos no backend externo para inferir liberação indireta.
   108: - [questão aberta] A thread safety de FUNCAO_WS e das bibliotecas externas não foi estabelecida. A ausência de criação local de threads não declara os backends thread-safe.
   109: - [questão aberta] O cleanup do diretório temporário usado para o grid convertido não é visível no perfil de entrada; seu ownership posterior não foi estabelecido.
   110: - [questão aberta] Erros retornados por tupi_write, g2_writer_write e extract_query não são propagados por FUNCAO_WS nos call sites lidos; o comportamento interno dessas funções externas não foi inferido.
   111: - [questão aberta] Nenhum header instalado foi localizado nas regras lidas. trace_filter.h tem declarações locais, mas não foi promovido a public header sem evidência de exportação.
   112: - [questão aberta] Dependências manifestadas apenas por PACOTE_LIBS ou G2_INFO_LINK foram distinguidas de uso direto por include/símbolo; a análise não atribuiu includes ou calls inexistentes aos adapters.
   113: - Detalhes e evidências: [guia de ent_geovation_sai_geovation](../bibliotecas/ent_geovation_sai_geovation.md).
   114: 
   115: ### ent_itp
   116: 
   117: - A superfície efetiva foi derivada dos quatro headers Comum compartilhados com frontend/testes e das regras de build; não foi localizado manifesto independente de instalação de headers.
   118: - Não houve build, execução de testes nem nm; a separação entre public API, entry point e linkage auxiliar decorre de headers, fontes e flags rastreados.
   119: - A análise de parallel feed cobre o caminho que abre partition 1; não generaliza o comportamento para múltiplas partitions.
   120: - Thread safety não foi estabelecida para o TRACE_FILTER compartilhado nem para configuração global do provider. Comentários sobre sondas e igualdade byte a byte não foram tratados como resultado medido.
   121: - Reutilização de libent_itp sem o frontend precisa resolver mod_obt_parm_grid_manual e crit_test_parm_grid_manual, declarados Comum e definidos em Websintesi/Fontes.
   122: - Detalhes e evidências: [guia de ent_itp](../bibliotecas/ent_itp.md).
   123: 
   124: ### itp
   125: 
   126: - [fato observado] O mapa usa o checkout feat/leitura-posicional em HEAD 595fc12e; não houve diff tracked, havendo untracked de build, e worktrees/PRs alternativos não foram misturados.
   127: - [fato observado] Os .f90 em Includes/itp são saídas geradas ignoradas e ausentes do HEAD; as evidências das APIs Fortran citam os .i geradores e as regras de build, não a presença dessas saídas no HEAD.
   128: - [fato observado] Símbolos globais no arquivo sem declaração nos headers instalados não foram promovidos a public API; include guards e a macro de compatibilidade restrict também ficaram fora das constantes de domínio.
   129: - [fato observado] Iterators podem sinalizar tanto término quanto erro por NULL ou posição 0; o writer de data documenta explicitamente que NULL não distingue os dois casos.
   130: - [inferência] A hierarquia emprestada exige que data e os objetos-pai permaneçam vivos enquanto partitions, segments e iterators aninhados são usados; decorre dos ponteiros internos, não de contagem de referências.
   131: - [questão aberta] Não foi estabelecido contrato de segurança para uso concorrente do mesmo data/segment/tolerant_file, nem para alterar as globais de retry; somente a exclusão por iterator está documentada.
   132: - [questão aberta] Não foi confirmado se leituras posicionais independentes em objetos distintos são seguras em todos os caminhos, especialmente por error_count e configurações compartilhadas no processo.
   133: - [questão aberta] A menção a BaseGeof em README não foi promovida a dependency edge: o código/CMake atuais lidos não apresentaram include ou link correspondente; cabe ao dependency-analyst procurar outros artefatos de build válidos.
   134: - [questão aberta] Não se executou build nem testes neste mapeamento; exportações foram deduzidas de FILE_SET, install e fontes de binding, sem afirmar resultado de runtime.
   135: - Detalhes e evidências: [guia de itp](../bibliotecas/itp.md).
   136: 
   137: ### itp-external
   138: 
   139: - Não houve compilação nem execução; sucesso de link e comportamento dinâmico não estão verificados.
   140: - Proveniência medida por VCS: libitp corresponde a itp:R1_5_5 e libtupi a tupi:R1_6_3 após remover apenas o prelúdio literal de copyright; isso não funde project identities.
   141: - libuitp_indexer tem 19 commits internos com 5/5 C/H idênticos e nenhum tag completo; libxtplib_c tem dois commits com 22/22 e nenhum tag completo; commit-fonte único não foi estabelecido.
   142: - A comparação nominal de APIs com os projetos internos usa os HEADs locais detalhados no guia, não todos os releases nem produção.
   143: - Sem install manifest: quatro Makefiles independentes, C99 e archives. export_surface=build-export preserva essa limitação.
   144: - Em libxtplib_c, XTP.h é a superfície mínima consumida por outros snapshots; xtp_const.h, xtp_ret_codes.h, xtp_types.h e xtp_word.h foram incluídos como headers públicos distribuídos e análogos ao export interno atual.
   145: - As 35 functions de libxtplib_c no risco de colisão contam XTP.h e xtp_word.h; os 110 nomes do projeto interno atual incluem a expansão Read/Writer.
   146: - A busca local não encontrou referência direta a itp-external nos checkouts internos selecionados; produção remota e consumidores externos não foram pesquisados.
   147: - Fan-in, fan-out, ciclos e o dependency graph global ficam para o dependency-analyst; as arestas comprovadas estão preservadas como consumer → provider em coupling.
   148: - Todos os registros de thread_safety ficam not-established salvo evidência documental posterior; o shared global map permanece acoplamento explícito.
   149: - Detalhes e evidências: [guia de itp-external](../bibliotecas/itp-external.md).
   150: 
   151: ### pyitp
   152: 
   153: - Não houve build, import, execução de testes nem inspeção binária. O código-fonte da extensão nanobind e a wheel publicada não estão neste checkout; exports nativos, GIL e ownership interno C permanecem fora da evidência.
   154: - A working tree tem somente docs/resumo_técnico/ untracked; não há modificações rastreadas. O mapa usa os arquivos do HEAD 306c1e7bed9851f319a0b9cf348a6791d6e54cc6 e não usa os documentos untracked.
   155: - O README não descreve fielmente todo o HEAD: traces_batched está ausente; gathers devolve somente a família, não tupla (chave, família); stack_gather exige objeto com len e monta np.stack, não média incremental de iterator. As entradas do mapa seguem pyitp.py, não essas promessas.
   156: - A wheel gerada reexporta sete nomes; read_all_traces é pública no módulo-fonte mas não no __init__ gerado. A contagem de public API separa essa diferença, sem afirmar compatibilidade com versões anteriores.
   157: - Ownership dos descriptors temporários desc_copy/desc em falhas parciais de create_from/create_new não é determinável somente pelo wrapper; não foi inferido um destructor inexistente no fonte.
   158: - Não se mediu consumo de memória, desempenho, comportamento de pipe nem thread safety. Comentários sobre buffer/cópia são registrados como contrato do código, não como benchmark.
   159: - Detalhes e evidências: [guia de pyitp](../bibliotecas/pyitp.md).
   160: 
   161: ### sai_itp
   162: 
   163: - Escopo exclusivo do HEAD a7c24873ec5182cb400f757c68168ea1a5daaac6. A working tree diverge em Comum/sai_itp.c, Comum/sai_itp.h, Websintesi/Fontes/sai_itp.c e Testes/val_reorder_engine.c, além de Obj/ untracked; essas alterações não entram no mapa.
   164: - A divergência registrada por git diff --stat é de 419 inserções e 13 remoções nos quatro arquivos rastreados; nenhum conteúdo modificado foi usado como evidência do HEAD.
   165: - A superfície efetiva decorre de Comum/sai_itp.h consumido pelos dois frontends/testes e dos links; nenhum manifesto independente de instalação de header foi localizado.
   166: - Não houve build, execução de testes nem nm; entry points, símbolos globais sem header e public API foram separados por fonte e build.
   167: - Thread safety do mesmo contexto e do handle tupi compartilhado no flush fica not established. O mapa registra o padrão de batch, não uma garantia de concorrência externa.
   168: - Após a primeira troca de partition o parallel feed não retoma; não se afirma parallel indexing multi-partition. Resultados de sondas e números de desempenho em comentários não foram tratados como medição.
   169: - Detalhes e evidências: [guia de sai_itp](../bibliotecas/sai_itp.md).
   170: 
   171: ### templates
   172: 
   173: - Não houve build, testes, nm nem inspeção de libtemplates.a: não existe diretório lib/ neste checkout. Exportação ABI decorre de lib.inc/includes, -ltemplates e definições/declarações C++; não se mediu symbol table nem compatibilidade binária.
   174: - A working tree tem docs/resumo_técnico/ e obs_u4w7.md untracked, e master está 47 commits atrás de origin/master. Não há modificações rastreadas. O mapa descreve somente o HEAD 888a07903ba3a369ef0928036ebb19a4114fd0d2, sem consultar a rede nem as revisões posteriores.
   175: - As 13 fontes C++ de src foram lidas por responsabilidade e por todos os pontos usados nas alegações; não se executou call graph dinâmico. Os 228 arquivos fonte/script de examples/newproj foram classificados como consumer code/scaffolding por manifesto e amostras ancoradas, não mapeados como implementação da biblioteca.
   176: - Protected virtual methods não foram contados como public API; eles permanecem extension surface para subclasses, mas esta contagem cobre tipos e métodos públicos, mais macros/enums e funções de namespace. Campos públicos são cobertos por state/coupling.
   177: - Cleanup de XTP_Data em get_part_count, outer filter.words e alguns early returns não está demonstrado pelos pares vistos; o mapa registra essas lacunas sem declarar que os providers não liberam recursos indiretamente.
   178: - Thread safety não foi estabelecida para um mesmo environment/reader/writer nem para providers. std::thread, detached thread e omp critical foram descritos pelo que protegem no código, sem benchmark nem execução concorrente.
   179: - pkg-config não resolve @VERSION@ no template-fonte e nenhum pack_lib foi executado. Dependências transitivas no ambiente final não foram resolvidas; somente include/link/symbol observados são afirmados.
   180: - Detalhes e evidências: [guia de templates](../bibliotecas/templates.md).
   181: 
   182: ### tupi
   183: 
   184: - Checkout medido sem rede nem PR: branch tutorial_fixes, HEAD fc30525a444f9dd385e93e9f855d6ae06e85eeff e project root 0647f4acf044c922930405d6af5f5a3162eb5ec5. Working tree estava dirty com 7 arquivos tracked modificados (Fontes/python/README-dev.md, build.sh, install.sh, itp/itp.py, itp/itp_core.py, tupi.i e Fontes/tgmake_gera.sh), 14 documentos untracked em Docs/resumo_técnico e 4 arquivos untracked em um dataset de Testes/Dados/Out.
   185: - O baseline estrutural C/C++/Fortran é o HEAD identificado; os arquivos nativos usados não estavam modificados. Working-tree state separado: Fontes/python/tupi.i substitui o stub tupi_get_minmax_header_words do HEAD pela função get_minmax_header_words e itp.py acrescenta ItpReader.header_minmax; somente essas duas entradas Python do mapa são exclusivas da working tree e estão prefixadas python-working ou identificadas aqui. As demais modificações não introduziram APIs mapeadas.
   186: - Não houve evidência de segment cache no HEAD nem na working tree pesquisada. Em particular, nenhum conteúdo de PR foi presumido: tupi_data_map armazena apenas contagens para posicionamento e não dados de segment. A pesquisa lexical por segment.?cache, batch e lote em Fontes e Includes retornou zero ocorrências; esse check é uma limitação de cobertura lexical, não prova sobre branches ou PRs.
   187: - Nenhuma batch API para traces está declarada nas public APIs mapeadas nem implementada nos módulos de I/O lidos. Loops de agregação minmax e mapas de posição não foram reclassificados como batch.
   188: - OPEN — intenção versus exportação: tupi_cleanup.h declara-se privado e tupi_has_metadata/tupi_check_metadata/tupi_get_metadata_path são comentados internal, mas o build instala os headers e C exporta os símbolos. Foram incluídos na superfície pública efetiva; os três metadata helpers são omitidos pelo binding Fortran.
   189: - O arquivo estático existente associado ao HEAD contém símbolos globais sem declaração em public headers: tupi_{init,calculate,update,clear}_data_map, tupi_data_map_{start_of,end,first,last}, tupi_exec_metadata, tupi_validate_err_code, tupi_partition_read_direct_kind, tupi_read_direct_kind, tupi_segment_read_direct, tupi_segment_read_direct_header, tupi_segment_read_direct_samples e tupi_segment_read_direct_kind; foram tratados como internal/link-visible, não como public API declarada. Esse binário não foi reconstruído nesta tarefa.
   190: - OPEN — word_ids de tupi_get_sorting_ids é malloc-owned pelo caller C e o wrapper Fortran expõe o mesmo ponteiro via c_f_pointer; nenhuma operação pública específica de liberação foi encontrada no adaptador lido.
   191: - OPEN — tupi_err_msg declara const char* na public API, mas a implementação lida imprime e não tem return; não se atribui válida referência/lifetime de string a esse símbolo.
   192: - Paralelismo foi mapeado apenas quanto ao desenho producer/partition visível no código e no teste com fork. O teste lido define num_parts=1; nenhuma conclusão de escalabilidade, atomicidade multiwriter ou thread-safety foi medida.
   193: - Não foram executados build, testes, SWIG ou benchmarks e não se inspecionou PR/rede. A enumeração binária usou somente artefato local já existente e tags curtas do HEAD; build scripts, fontes e headers são as evidências primárias do mapa.
   194: - A cobertura arquitetural limita-se a fontes mantidos, headers, bindings, build e teste específico de parallel write; exemplos, documentação, datasets, binários gerados e caches de ferramentas não foram promovidos a evidência de comportamento adicional.
   195: - Detalhes e evidências: [guia de tupi](../bibliotecas/tupi.md).
   196: 
   197: ### uitp_indexer
   198: 
   199: - O catálogo global de evidências ainda não existe nesta etapa; as references do mapa são determinísticas e o relatório auxiliar do mapper preserva citation, symbol, source_kind e root_commit para resolução posterior.
   200: - A validação executada nesta produção foi local e estática: schema, integridade estrutural, existência dos source_files e resolução de cada citation na linha citada. Nenhum binário foi reconstruído e nenhum teste foi executado; o build_xtp3 existente é anterior às fontes inspecionadas e não foi usado como evidência de execução.
   201: - A superfície Fortran é mais estreita que a C: não declara feed, provenance, variantes custom nem uitp_indexed_iterator_get_trace_index; uitp_indexer_finish_status também não tem wrapper nos dois módulos inspecionados.
   202: - A âncora Processamentos compara soma de bytes e mtime, não conteúdo; coincidência dessas medidas não distingue datasets diferentes, e reanchor depende da garantia externa de equivalência e quiescência.
   203: - Não foi encontrado um contrato público uniforme para desempate entre traces com todas as palavras iguais: os caminhos qsort e counting sort têm propriedades diferentes e o mapeamento não eleva uma ordem incidental a especificação.
   204: - A thread-safety fora dos contratos explícitos não foi generalizada: o iterador tem estado global temporário em init, o serial compartilha structs mutáveis e a tupi exige handles por thread; comportamento de inserções concorrentes na mesma partition de XTP não foi estabelecido pelo código deste checkout.
   205: - Detalhes e evidências: [guia de uitp_indexer](../bibliotecas/uitp_indexer.md).
   206: 
   207: ### xtplib_c
   208: 
   209: - Evidência de checkout: branch master; HEAD 8be9a2b1b959f5a1857d015f1e84fed976d425c3; dirty status clean (git status --porcelain=v1 vazio). root_commit é a project identity 80a00b0b99671d69c99a6fe25c9c08e3b3ba7bad, não o HEAD.
   210: - Cobertura: leitura focalizada dos oito public headers, 18 fontes C e utilitários internos, regras CMake/Make e testes de build; nenhum teste executado, benchmark reproduzido ou consumer census realizado nesta tarefa.
   211: - Inferência de modelagem: layers e module_ids são agrupamentos arquiteturais do mapper sobre unidades reais de compilação; não representam targets separados nem namespaces formais do projeto.
   212: - Questão aberta: os IDs evidence:xtplib_c:* serão resolvidos no catálogo global pelo evidence-verifier; este artefato não cria esse catálogo nem altera resultados compartilhados de outras fases.
   213: - Questão aberta: não houve validação dinâmica de concorrência; em particular, a interação entre handles paralelos e a memoização global do cache foi estabelecida apenas por leitura do código.
   214: - Questão aberta: a pesquisa de dependências está restrita às fontes/public headers/build de xtplib_c; não mede consumidores externos nem arestas na direção inversa.
   215: - Questão aberta: inclusão de macros públicas limita-se ao formato/limites/enum; include guards e a macro de deprecation não foram promovidos a itens independentes de public API.
   216: - Evidência de escopo Fortran: o único arquivo Fortran localizado é probe de compiler-id em build-review e não entra nos source lists; não havia bindings Fortran a mapear.
   217: - Detalhes e evidências: [guia de xtplib_c](../bibliotecas/xtplib_c.md).
   218: 
````

## Consolidado — consolidado/acoplamento.md

**FONTE INTEGRAL:** `/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/baseline-v1/map/consolidado/acoplamento.md`  
**SHA-256:** `81dde9972f891223e5cfb52ad75f1d4c1113c80eb9261e4bd011ed07bc6c4b62`  
Prefixos `linha:` acrescentados; nenhuma linha da fonte foi omitida.

````markdown
     1: # Acoplamento e client↔provider v1
     2: 
     3: Canon: [02-canon.json](../../../production-cell-mapeamento/02-canon.json)
     4: 
     5: As dependências são transcritas do grafo sem criar arestas por nome de diretório. Scopes `internal` e `external` descrevem a relação declarada pelo analyst, não uma fusão de project identities.
     6: 
     7: ## Arestas consumer → provider
     8: 
     9: | Edge ID | Consumer → provider | Kind/scope | Evidence |
    10: | --- | --- | --- | --- |
    11: | `ent_geovation_sai_geovation:ent>external:basegeof:link` | `ent_geovation_sai_geovation:ent` → `external:basegeof` | `link/external` | `evidence:geovation:ent:link-core` |
    12: | `ent_geovation_sai_geovation:ent>external:grid:include` | `ent_geovation_sai_geovation:ent` → `external:grid` | `include/external` | `evidence:geovation:ent:include-grid` |
    13: | `ent_geovation_sai_geovation:ent>external:grid:link` | `ent_geovation_sai_geovation:ent` → `external:grid` | `link/external` | `evidence:geovation:ent:link-core` |
    14: | `ent_geovation_sai_geovation:ent>external:grid:symbol` | `ent_geovation_sai_geovation:ent` → `external:grid` | `symbol/external` | `evidence:geovation:ent:grid-read`, `evidence:dependency:grid:le-geovation-def` |
    15: | `ent_geovation_sai_geovation:ent>itp:link` | `ent_geovation_sai_geovation:ent` → `itp` | `link/internal` | `evidence:geovation:ent:link-core` |
    16: | `ent_geovation_sai_geovation:ent>tupi:include` | `ent_geovation_sai_geovation:ent` → `tupi` | `include/internal` | `evidence:dependency:geovation-ent:tupi-include` |
    17: | `ent_geovation_sai_geovation:ent>tupi:link` | `ent_geovation_sai_geovation:ent` → `tupi` | `link/internal` | `evidence:geovation:ent:link-core` |
    18: | `ent_geovation_sai_geovation:ent>tupi:symbol` | `ent_geovation_sai_geovation:ent` → `tupi` | `symbol/internal` | `evidence:geovation:ent:data-init` |
    19: | `ent_geovation_sai_geovation:ent>xtplib_c:link` | `ent_geovation_sai_geovation:ent` → `xtplib_c` | `link/internal` | `evidence:geovation:ent:link-core` |
    20: | `ent_geovation_sai_geovation:sai>external:basegeof:link` | `ent_geovation_sai_geovation:sai` → `external:basegeof` | `link/external` | `evidence:geovation:sai:link-core` |
    21: | `ent_geovation_sai_geovation:sai>itp:link` | `ent_geovation_sai_geovation:sai` → `itp` | `link/internal` | `evidence:geovation:sai:link-core` |
    22: | `ent_geovation_sai_geovation:sai>tupi:include` | `ent_geovation_sai_geovation:sai` → `tupi` | `include/internal` | `evidence:dependency:geovation-sai:tupi-include` |
    23: | `ent_geovation_sai_geovation:sai>tupi:link` | `ent_geovation_sai_geovation:sai` → `tupi` | `link/internal` | `evidence:geovation:sai:link-core` |
    24: | `ent_geovation_sai_geovation:sai>tupi:symbol` | `ent_geovation_sai_geovation:sai` → `tupi` | `symbol/internal` | `evidence:geovation:sai:read-batch` |
    25: | `ent_itp>external:basegeof:link` | `ent_itp` → `external:basegeof` | `link/external` | `evidence:ent_itp:build:web-libs` |
    26: | `ent_itp>external:grid:include` | `ent_itp` → `external:grid` | `include/external` | `evidence:ent_itp:grid:grid-include` |
    27: | `ent_itp>external:grid:link` | `ent_itp` → `external:grid` | `link/external` | `evidence:ent_itp:build:web-libs` |
    28: | `ent_itp>external:grid:symbol` | `ent_itp` → `external:grid` | `symbol/external` | `evidence:dependency:ent_itp:grid-symbol`, `evidence:dependency:grid:azimute-def` |
    29: | `ent_itp>itp:link` | `ent_itp` → `itp` | `link/internal` | `evidence:ent_itp:build:web-libs` |
    30: | `ent_itp>tupi:include` | `ent_itp` → `tupi` | `include/internal` | `evidence:ent_itp:grid:tupi-include` |
    31: | `ent_itp>tupi:link` | `ent_itp` → `tupi` | `link/internal` | `evidence:ent_itp:build:web-libs` |
    32: | `ent_itp>tupi:symbol` | `ent_itp` → `tupi` | `symbol/internal` | `evidence:ent_itp:flow:input` |
    33: | `ent_itp>uitp_indexer:include` | `ent_itp` → `uitp_indexer` | `include/internal` | `evidence:dependency:ent_itp:uitp-include` |
    34: | `ent_itp>uitp_indexer:link` | `ent_itp` → `uitp_indexer` | `link/internal` | `evidence:ent_itp:build:web-libs` |
    35: | `ent_itp>uitp_indexer:symbol` | `ent_itp` → `uitp_indexer` | `symbol/internal` | `evidence:ent_itp:index:init`, `evidence:dependency:uitp:indexer-init-def` |
    36: | `ent_itp>xtplib_c:include` | `ent_itp` → `xtplib_c` | `include/internal` | `evidence:dependency:ent_itp:xtp-include` |
    37: | `ent_itp>xtplib_c:link` | `ent_itp` → `xtplib_c` | `link/internal` | `evidence:ent_itp:build:web-libs` |
    38: | `ent_itp>xtplib_c:symbol` | `ent_itp` → `xtplib_c` | `symbol/internal` | `evidence:dependency:ent_itp:layout-symbol`, `evidence:ent_itp:spill:global`, `evidence:dependency:xtp:open-def` |
    39: | `itp-external:libitp>itp-external:khash-vendored:include` | `itp-external:libitp` → `itp-external:khash-vendored` | `include/external` | `evidence:itp-external:libitp:descriptor:khash`, `evidence:itp-external:libitp:third-party:khash-license` |
    40: | `itp-external:libtupi>itp-external:libitp:include` | `itp-external:libtupi` → `itp-external:libitp` | `include/external` | `evidence:itp-external:libtupi:dependency:itp-include` |
    41: | `itp-external:libtupi>itp-external:libitp:symbol` | `itp-external:libtupi` → `itp-external:libitp` | `symbol/external` | `evidence:itp-external:libtupi:data:descriptor-free` |
    42: | `itp-external:libuitp_indexer>itp-external:libitp:include` | `itp-external:libuitp_indexer` → `itp-external:libitp` | `include/external` | `evidence:itp-external:libuitp:dependency:itp-include` |
    43: | `itp-external:libuitp_indexer>itp-external:libitp:symbol` | `itp-external:libuitp_indexer` → `itp-external:libitp` | `symbol/external` | `evidence:itp-external:libuitp:dependency:itp-symbol` |
    44: | `itp-external:libuitp_indexer>itp-external:libtupi:include` | `itp-external:libuitp_indexer` → `itp-external:libtupi` | `include/external` | `evidence:itp-external:libuitp:dependency:tupi-include` |
    45: | `itp-external:libuitp_indexer>itp-external:libtupi:symbol` | `itp-external:libuitp_indexer` → `itp-external:libtupi` | `symbol/external` | `evidence:itp-external:libuitp:dependency:tupi-symbol` |
    46: | `itp-external:libuitp_indexer>itp-external:libxtplib_c:include` | `itp-external:libuitp_indexer` → `itp-external:libxtplib_c` | `include/external` | `evidence:itp-external:libuitp:dependency:xtp-include` |
    47: | `itp-external:libuitp_indexer>itp-external:libxtplib_c:symbol` | `itp-external:libuitp_indexer` → `itp-external:libxtplib_c` | `symbol/external` | `evidence:itp-external:libuitp:dependency:xtp-symbol` |
    48: | `itp-external:libxtplib_c>itp-external:sglib-vendored:include` | `itp-external:libxtplib_c` → `itp-external:sglib-vendored` | `include/external` | `evidence:itp-external:libxtp:third-party:sglib-include`, `evidence:itp-external:libxtp:third-party:sglib-license` |
    49: | `itp-external:sample-basic>itp-external:libitp:link` | `itp-external:sample-basic` → `itp-external:libitp` | `link/external` | `evidence:itp-external:samples:basic:link` |
    50: | `itp-external:sample-basic>itp-external:libtupi:include` | `itp-external:sample-basic` → `itp-external:libtupi` | `include/external` | `evidence:itp-external:samples:basic:includes` |
    51: | `itp-external:sample-basic>itp-external:libtupi:link` | `itp-external:sample-basic` → `itp-external:libtupi` | `link/external` | `evidence:itp-external:samples:basic:link` |
    52: | `itp-external:sample-index>itp-external:libitp:link` | `itp-external:sample-index` → `itp-external:libitp` | `link/external` | `evidence:itp-external:samples:index:link` |
    53: | `itp-external:sample-index>itp-external:libtupi:include` | `itp-external:sample-index` → `itp-external:libtupi` | `include/external` | `evidence:itp-external:samples:index:includes` |
    54: | `itp-external:sample-index>itp-external:libtupi:link` | `itp-external:sample-index` → `itp-external:libtupi` | `link/external` | `evidence:itp-external:samples:index:link` |
    55: | `itp-external:sample-index>itp-external:libuitp_indexer:include` | `itp-external:sample-index` → `itp-external:libuitp_indexer` | `include/external` | `evidence:dependency:external-sample:uitp-include` |
    56: | `itp-external:sample-index>itp-external:libuitp_indexer:link` | `itp-external:sample-index` → `itp-external:libuitp_indexer` | `link/external` | `evidence:itp-external:samples:index:link` |
    57: | `itp-external:sample-index>itp-external:libxtplib_c:link` | `itp-external:sample-index` → `itp-external:libxtplib_c` | `link/external` | `evidence:itp-external:samples:index:link` |
    58: | `itp>itp:khash-vendored:include` | `itp` → `itp:khash-vendored` | `include/external` | `evidence:dependency:itp:khash-include` |
    59: | `sai_itp>external:adaptador_itp:include` | `sai_itp` → `external:adaptador_itp` | `include/external` | `evidence:dependency:sai_itp:adaptador-include` |
    60: | `sai_itp>external:adaptador_itp:link` | `sai_itp` → `external:adaptador_itp` | `link/external` | `evidence:sai_itp:build:web-libs`, `evidence:sai_itp:build:promax-libs` |
    61: | `sai_itp>external:adaptador_itp:symbol` | `sai_itp` → `external:adaptador_itp` | `symbol/external` | `evidence:dependency:sai_itp:adaptador-symbol`, `evidence:dependency:adaptador:fatal-def` |
    62: | `sai_itp>external:basegeof:link` | `sai_itp` → `external:basegeof` | `link/external` | `evidence:sai_itp:build:web-libs`, `evidence:sai_itp:build:promax-libs` |
    63: | `sai_itp>external:grid:include` | `sai_itp` → `external:grid` | `include/external` | `evidence:dependency:sai_itp:grid-include` |
    64: | `sai_itp>external:grid:link` | `sai_itp` → `external:grid` | `link/external` | `evidence:sai_itp:build:web-libs`, `evidence:sai_itp:build:promax-libs` |
    65: | `sai_itp>itp:include` | `sai_itp` → `itp` | `include/internal` | `evidence:sai_itp:web:itp-include`, `evidence:sai_itp:promax:itp-include` |
    66: | `sai_itp>itp:link` | `sai_itp` → `itp` | `link/internal` | `evidence:sai_itp:build:web-libs`, `evidence:sai_itp:build:promax-libs` |
    67: | `sai_itp>tupi:include` | `sai_itp` → `tupi` | `include/internal` | `evidence:sai_itp:public:tupi-include` |
    68: | `sai_itp>tupi:link` | `sai_itp` → `tupi` | `link/internal` | `evidence:sai_itp:build:web-libs`, `evidence:sai_itp:build:promax-libs` |
    69: | `sai_itp>tupi:symbol` | `sai_itp` → `tupi` | `symbol/internal` | `evidence:sai_itp:write` |
    70: | `sai_itp>uitp_indexer:include` | `sai_itp` → `uitp_indexer` | `include/internal` | `evidence:sai_itp:public:uitp-include` |
    71: | `sai_itp>uitp_indexer:link` | `sai_itp` → `uitp_indexer` | `link/internal` | `evidence:sai_itp:build:web-libs`, `evidence:sai_itp:build:promax-libs` |
    72: | `sai_itp>uitp_indexer:symbol` | `sai_itp` → `uitp_indexer` | `symbol/internal` | `evidence:sai_itp:ctx:create`, `evidence:dependency:uitp:indexer-init-partition-def` |
    73: | `sai_itp>xtplib_c:include` | `sai_itp` → `xtplib_c` | `include/internal` | `evidence:dependency:sai_itp:xtp-include` |
    74: | `sai_itp>xtplib_c:link` | `sai_itp` → `xtplib_c` | `link/internal` | `evidence:sai_itp:build:web-libs`, `evidence:sai_itp:build:promax-libs` |
    75: | `sai_itp>xtplib_c:symbol` | `sai_itp` → `xtplib_c` | `symbol/internal` | `evidence:sai_itp:layout`, `evidence:dependency:xtp:open-def` |
    76: | `templates>external:adaptador_itp:include` | `templates` → `external:adaptador_itp` | `include/external` | `evidence:dependency:templates:adaptador-include` |
    77: | `templates>external:adaptador_itp:link` | `templates` → `external:adaptador_itp` | `link/external` | `evidence:templates:build:pc-requires` |
    78: | `templates>external:basegeof:link` | `templates` → `external:basegeof` | `link/external` | `evidence:templates:build:pc-requires` |
    79: | `templates>external:cctools-workqueue:include` | `templates` → `external:cctools-workqueue` | `include/external` | `evidence:templates:dep:workqueue-header` |
    80: | `templates>external:cctools-workqueue:symbol` | `templates` → `external:cctools-workqueue` | `symbol/external` | `evidence:templates:dep:workqueue-create`, `evidence:dependency:cctools:work-queue-create-def` |
    81: | `templates>external:grid:include` | `templates` → `external:grid` | `include/external` | `evidence:templates:dep:grid-include` |
    82: | `templates>external:grid:link` | `templates` → `external:grid` | `link/external` | `evidence:templates:build:pc-requires` |
    83: | `templates>external:grid:symbol` | `templates` → `external:grid` | `symbol/external` | `evidence:templates:dep:grid-symbol`, `evidence:dependency:grid:le-grid-def` |
    84: | `templates>external:libengine:include` | `templates` → `external:libengine` | `include/external` | `evidence:templates:dep:libengine-include` |
    85: | `templates>external:libengine:link` | `templates` → `external:libengine` | `link/external` | `evidence:templates:build:pc-requires` |
    86: | `templates>external:libengine:symbol` | `templates` → `external:libengine` | `symbol/external` | `evidence:templates:dep:libengine-create`, `evidence:dependency:libengine:create-def` |
    87: | `templates>itp:include` | `templates` → `itp` | `include/internal` | `evidence:templates:dep:itp-include` |
    88: | `templates>itp:symbol` | `templates` → `itp` | `symbol/internal` | `evidence:templates:dep:itp-symbol`, `evidence:dependency:itp:config-build-def` |
    89: | `templates>templates:cli11-vendored:include` | `templates` → `templates:cli11-vendored` | `include/external` | `evidence:templates:dep:cli11` |
    90: | `templates>tupi:include` | `templates` → `tupi` | `include/internal` | `evidence:templates:dep:tupi-include` |
    91: | `templates>tupi:symbol` | `templates` → `tupi` | `symbol/internal` | `evidence:templates:dep:tupi-symbol`, `evidence:dependency:tupi:open-write-def` |
    92: | `templates>uitp_indexer:include` | `templates` → `uitp_indexer` | `include/internal` | `evidence:templates:dep:indexer-include` |
    93: | `templates>uitp_indexer:link` | `templates` → `uitp_indexer` | `link/internal` | `evidence:templates:build:pc-requires` |
    94: | `templates>uitp_indexer:symbol` | `templates` → `uitp_indexer` | `symbol/internal` | `evidence:templates:dep:indexer-symbol`, `evidence:dependency:uitp:indexer-init-partition-def` |
    95: | `templates>xtplib_c:symbol` | `templates` → `xtplib_c` | `symbol/internal` | `evidence:templates:dep:xtp-symbol`, `evidence:dependency:xtp:open-def` |
    96: | `tupi>itp:include` | `tupi` → `itp` | `include/internal` | `evidence:tupi:itp-public-includes` |
    97: | `tupi>itp:link` | `tupi` → `itp` | `link/internal` | `evidence:tupi:itp-link-target` |
    98: | `tupi>itp:symbol` | `tupi` → `itp` | `symbol/internal` | `evidence:tupi:io-open-impl`, `evidence:tupi:word-direct-forward` |
    99: | `uitp_indexer:legacy-tests>external:basegeof:link` | `uitp_indexer:legacy-tests` → `external:basegeof` | `link/external` | `evidence:uitp_indexer:test-legacy-basegeof` |
   100: | `uitp_indexer>itp:include` | `uitp_indexer` → `itp` | `include/internal` | `evidence:dependency:uitp:itp-include` |
   101: | `uitp_indexer>itp:link` | `uitp_indexer` → `itp` | `link/internal` | `evidence:uitp_indexer:build-links` |
   102: | `uitp_indexer>itp:symbol` | `uitp_indexer` → `itp` | `symbol/internal` | `evidence:dependency:uitp:itp-symbol`, `evidence:dependency:itp:value-to-double-def` |
   103: | `uitp_indexer>tupi:include` | `uitp_indexer` → `tupi` | `include/internal` | `evidence:dependency:uitp:tupi-include` |
   104: | `uitp_indexer>tupi:link` | `uitp_indexer` → `tupi` | `link/internal` | `evidence:uitp_indexer:build-links` |
   105: | `uitp_indexer>tupi:symbol` | `uitp_indexer` → `tupi` | `symbol/internal` | `evidence:uitp_indexer:serial-record-position`, `evidence:dependency:tupi:get-num-reg-part-def` |
   106: | `uitp_indexer>xtplib_c:include` | `uitp_indexer` → `xtplib_c` | `include/internal` | `evidence:dependency:uitp:xtp-include` |
   107: | `uitp_indexer>xtplib_c:link` | `uitp_indexer` → `xtplib_c` | `link/internal` | `evidence:uitp_indexer:build-links` |
   108: | `uitp_indexer>xtplib_c:symbol` | `uitp_indexer` → `xtplib_c` | `symbol/internal` | `evidence:uitp_indexer:iterator-open-words`, `evidence:dependency:xtp:read-open-words-def` |
   109: | `xtplib_c>xtplib_c:sglib-vendored:include` | `xtplib_c` → `xtplib_c:sglib-vendored` | `include/external` | `evidence:dependency:xtp:sglib-include`, `evidence:xtplib_c:sglib` |
   110: 
   111: ## Claims de acoplamento dos mapas
   112: 
   113: ## ent_geovation_sai_geovation
   114: 
   115: - `asymmetric-batch-boundaries` (`io`): [fato observado] Entrada usa batches de 100000 na leitura Geovation mas chama tupi_write por trace; saída usa batches de 1000 na leitura tupi e delega o batch inteiro a g2_writer_write. Evidence: `evidence:geovation:ent:batch-size`, `evidence:geovation:ent:reader-batch`, `evidence:geovation:ent:write`, `evidence:geovation:sai:batch-size`, `evidence:geovation:sai:read-batch`, `evidence:geovation:sai:write-batch`.
   116: - `dataset-global-state` (`shared-state`): [fato observado] set_global_word altera metadata global do objeto tupi_data passado por ponteiro, não estado global de processo; cursor e modo de I/O permanecem encapsulados pelas operações tupi. Evidence: `evidence:geovation:ent:set-global-word`, `evidence:geovation:ent:metadata`, `evidence:geovation:sai:pipe`, `evidence:geovation:sai:read-batch`.
   117: - `descriptor-format-bridge` (`format`): [fato observado] O descriptor de tupi_data atravessa a fronteira de conversão: entra na criação de g2_reader no perfil de entrada e de g2_writer no perfil de saída. Evidence: `evidence:geovation:ent:reader-init`, `evidence:geovation:sai:writer-open`.
   118: - `entrypoint-not-header-api` (`public-type`): [fato observado] A integração pública é o entrypoint FUNCAO_WS de dois executáveis separados, não uma C header API: os headers homônimos não declaram FUNCAO_WS e o build não exporta headers. Evidence: `evidence:geovation:ent:entry`, `evidence:geovation:sai:entry`, `evidence:geovation:ent:header`, `evidence:geovation:sai:header`, `evidence:geovation:ent:build-exe`, `evidence:geovation:sai:build-exe`, `evidence:geovation:ent:deploy`, `evidence:geovation:sai:deploy`.
   119: - `framework-error-boundary` (`other`): [fato observado] Parâmetros e falhas fatais atravessam WS_critRet ou WS_aborta; parte das chamadas tupi usa tupi_hoe ou comparação explícita com TUPI_SUCCESS. Não há contrato de erro unificado por valor de retorno em FUNCAO_WS. Evidence: `evidence:geovation:ent:params`, `evidence:geovation:ent:set-global-word`, `evidence:geovation:sai:data-error`, `evidence:geovation:sai:read-error`.
   120: - `pipe-and-disk-io` (`io`): [fato observado] O perfil de entrada escolhe explicitamente tupi_open_write_pipe ou tupi_open_write por flag_pipe; o de saída abre leitura sequencial e consulta tupi_is_pipe para reportar o modo detectado. Evidence: `evidence:geovation:ent:open-output`, `evidence:geovation:sai:open-read`, `evidence:geovation:sai:pipe`.
   121: - `profile-specific-link-surface` (`build`): [fato observado] A entrada declara dependências de link para CONVPROJCOOR, grid, itp_header_summary_lib e xtplib_c além da base comum; a saída mantém uma lista menor e não inclui esses quatro artefatos em PACOTE_LIBS. Evidence: `evidence:geovation:ent:link-core`, `evidence:geovation:ent:include-grid`, `evidence:geovation:ent:include-summary`, `evidence:geovation:sai:link-core`.
   122: - `sequential-flow-no-local-parallelism` (`threading`): [fato observado] Os loops de conversão são sequenciais e não criam workers, threads ou regiões paralelas no código dos adapters; eventual concorrência dentro das bibliotecas consumidas não fica estabelecida por este mapa. Evidence: `evidence:geovation:ent:reader-batch`, `evidence:geovation:ent:write`, `evidence:geovation:sai:read-batch`, `evidence:geovation:sai:write-batch`.
   123: 
   124: ## ent_itp
   125: 
   126: - `abi-tupi-grid` (`public-type`): [fato observado] A public ABI contém tupi_data, tupi_trace, tupi_header_word, itp_value_t, PROJ_PARM e GRID_TP_GRID3D concretos. Evidence: `evidence:ent_itp:grid:types`, `evidence:ent_itp:time:type`, `evidence:ent_itp:filter:types`.
   127: - `archive-and-frontend-definitions` (`build`): [fato observado] libent_itp reúne Comum, mas mod_obt/crit_test residem no frontend; a shared API não é inteiramente autossuficiente na biblioteca estática. Evidence: `evidence:ent_itp:build:archive`, `evidence:ent_itp:params:grid-defs`, `evidence:ent_itp:params:grid-obt-def`.
   128: - `errors-mixed` (`other`): [fato observado] TUPI_ERR_NUMBER, inteiros e booleanos convivem com WS_aborta; time_window_write retorna o erro ao caller, que decide abortar. Evidence: `evidence:ent_itp:time:write`, `evidence:ent_itp:flow:process`, `evidence:ent_itp:grid:info`.
   129: - `feed-positions` (`format`): [fato observado] Parallel feed atribui reg = 1 + base + k e slot = k * words_per_trace, desacoplando posição lógica do worker que processa o trace. Evidence: `evidence:ent_itp:feed:position`, `evidence:ent_itp:feed:trace`.
   130: - `filter-shared-mutation` (`shared-state`): [fato observado] filter_trace escreve curr_tr_filter-&gt;word.index; em parallel feed o mesmo tr_filter é passado aos workers sem sincronização local. Evidence: `evidence:ent_itp:filter:mutation`, `evidence:ent_itp:feed:trace`.
   131: - `index-indices` (`format`): [fato observado] A leitura direta usa posição record base 1; os helpers de time window convertem índices de amostra base 1 para cálculo 0-based. Evidence: `evidence:ent_itp:feed:position`, `evidence:ent_itp:api:function-map-indices-to-range`.
   132: - `indexer-xtp` (`format`): [fato observado] uitp_indexer e xtplib_c constroem o índice e alimentam layout; são consumidos por includes, links e chamadas diretas. Evidence: `evidence:ent_itp:flow:indexed-read`, `evidence:ent_itp:index:init`, `evidence:ent_itp:index:layout`, `evidence:ent_itp:build:web-libs`.
   133: - `openmp-build` (`threading`): [fato observado] O pragma parallel for requer TGPLAT_OPENMPFLAG tanto na compilação quanto no link; num_threads configura o pedido, não prova a equipe concedida. Evidence: `evidence:ent_itp:build:openmp`, `evidence:ent_itp:feed:loop`.
   134: - `shell-side-effects` (`io`): [fato observado] O frontend executa comandos shell para grid e pipe, além da I/O delegada a tupi. Evidence: `evidence:ent_itp:system:shell-copy`, `evidence:ent_itp:system:shell-remove`.
   135: - `spill-global` (`shared-state`): [fato observado] O ajuste de spill chama configuração global de xtplib_c antes de uitp_indexer_init. Evidence: `evidence:ent_itp:spill:global`, `evidence:ent_itp:index:init`.
   136: - `tupi-io` (`io`): [fato observado] O fluxo usa tupi para leitura sequencial/random, escrita sequencial/pipe, headers, words e metadata. Evidence: `evidence:ent_itp:flow:input`, `evidence:ent_itp:flow:sequential-read`, `evidence:ent_itp:flow:output`.
   137: 
   138: ## itp
   139: 
   140: - `bulk-io` (`io`): [fato observado] Batch usa chunks de até ITP_BULK_CHUNK_RECORDS com preadv/pwritev, CRC por record e NREG alterado somente após sucesso; o limite lógico de leitura exclui trailers min/max. Evidence: `evidence:itp:segment:bulk-read`, `evidence:itp:segment-file:bulk-read`, `evidence:itp:segment-file:bulk-write`, `evidence:itp:segment:bulk-write`.
   141: - `disk-layout` (`format`): [fato observado] Particao.%06d e três nomes Segmento por record kind, preamble com NREG/TAMREG/FLAG e offset record+CRC fixam o acoplamento ao formato físico; min/max são trailers lógicos. Evidence: `evidence:itp:segment-file:format`, `evidence:itp:segment-file:offset`, `evidence:itp:segment:close-write`.
   142: - `fortran-link` (`build`): [fato observado] O target itp é STATIC e declara link PUBLIC contra itp_fortran quando o binding está habilitado; sete interfaces são geradas por SWIG e módulos .mod são instalados junto aos headers FILE_SET. Evidence: `evidence:itp:build:target`, `evidence:itp:build:fortran`, `evidence:itp:build:headers`, `evidence:itp:build:fortran-install`.
   143: - `global-retry-knobs` (`shared-state`): [fato observado] Três globais mutáveis fora de headers controlam retentativas CRC/descriptor para teste/diagnóstico; são compartilhadas pelo processo e sua escrita concorrente não tem contrato de sincronização estabelecido. Evidence: `evidence:itp:tolerant-io:globals`, `evidence:itp:descriptor:wait-global`.
   144: - `index-base` (`other`): [fato observado] Records, partitions, segments, traces e word ids são 1-based; posição 0 marca antes-do-primeiro nos iterators e é rejeitada como record físico; descriptor word iterators são índices 0-based distintos. Evidence: `evidence:itp:segment:read`, `evidence:itp:partition-iterator:new`, `evidence:itp:descriptor:word-iter-index`, `evidence:itp:partition:open-segment`.
   145: - `iterator-runtime-state` (`threading`): [fato observado] Os headers marcam iterators como not thread-safe; eles ainda carregam cursor, total e objetos anexados/detached. Evidence: `evidence:itp:partition-iterator:thread`, `evidence:itp:segment-iterator:thread`, `evidence:itp:segment-trace-iterator:thread`, `evidence:itp:partition-trace-iterator:thread`, `evidence:itp:data-trace-iterator:thread`.
   146: - `online-counts` (`shared-state`): [fato observado] Em dados offline, contagens são snapshots na abertura; online, consultas reavaliam diretórios, enquanto iterators atualizam o total ao avançar. Evidence: `evidence:itp:data:counts`, `evidence:itp:partition-iterator:new`.
   147: - `positional-io` (`io`): [fato observado] ACCESS_RANDOM seleciona abertura posicional; leitura unitária despacha para preadv sem alterar o cursor; demais modos usam stdio bufferizado. Evidence: `evidence:itp:segment-file:read`, `evidence:itp:tolerant-io:preadv`, `evidence:itp:segment:pread`.
   148: - `posix-platform` (`io`): [fato observado] O I/O interno chama diretamente interfaces POSIX/Linux como preadv/pwritev, fileno, fdopen, nftw e scandir; portabilidade depende dessa plataforma. Evidence: `evidence:itp:segment-file:bulk-write`, `evidence:itp:tolerant-io:open`, `evidence:itp:filesystem:items`.
   149: - `public-object-graph` (`public-type`): [fato observado] data → partition → segment forma a cadeia pública; as duas últimas estruturas guardam referências emprestadas ao objeto anterior e ao descriptor/config do dado. Evidence: `evidence:itp:data:fields`, `evidence:itp:partition:fields`, `evidence:itp:segment:fields`.
   150: - `result-and-assertions` (`other`): [fato observado] Erros operacionais usam itp_result_t, tabela de mensagens e macros públicas-internas de retorno/logging; pré-condições de vários pontos usam assert, logo não equivalem a validação garantida em NDEBUG. Evidence: `evidence:itp:result:type`, `evidence:itp:errors:macros`, `evidence:itp:segment:read`.
   151: - `simd-only` (`threading`): [fato observado] O build habilita somente diretivas OpenMP SIMD no checksum e o comentário explicita ausência de runtime/threading. Evidence: `evidence:itp:build:openmp`, `evidence:itp:checksum:record`.
   152: 
   153: ## itp-external
   154: 
   155: - `archive-boundary` (`build`): [fato observado] Cada snapshot produz archive estático sem install/export manifest; a resolução final fica nos programas de ligação. Evidence: `evidence:itp-external:libitp:build:flags`, `evidence:itp-external:libtupi:build:flags`, `evidence:itp-external:libuitp:build:flags`, `evidence:itp-external:libxtp:build:flags`, `evidence:itp-external:samples:index:link`.
   156: - `collision-libitp` (`public-type`): [fato observado] Os 109 function names C de libitp repetem a superfície homônima interna; não misturar headers/archives sem controle de ABI. Evidence: `evidence:itp-external:libitp:data:open`.
   157: - `collision-libtupi` (`public-type`): [fato observado] Os 121 function names C de libtupi repetem a superfície homônima interna; não misturar headers/archives sem controle de ABI. Evidence: `evidence:itp-external:libtupi:data:new`.
   158: - `collision-libuitp` (`public-type`): [fato observado] Os 11 function names C de libuitp_indexer repetem a superfície homônima interna; XTP_Part embutido amplia acoplamento ABI. Evidence: `evidence:itp-external:libuitp:indexer:fields`.
   159: - `collision-libxtp` (`public-type`): [fato observado] As 35 functions da superfície selecionada de libxtplib_c repetem nomes internos; layouts XTP concretos exigem coerência de headers. Evidence: `evidence:itp-external:libxtp:data:fields`, `evidence:itp-external:libxtp:part:fields`, `evidence:itp-external:libxtp:word:fields`.
   160: - `dep-examples-link` (`build`): [fato observado] Exemplos ligam os archives; CFLAGS isoladamente não prova aresta link entre bibliotecas. Evidence: `evidence:itp-external:samples:basic:link`, `evidence:itp-external:samples:index:link`, `evidence:itp-external:libtupi:build:flags`, `evidence:itp-external:libuitp:build:flags`.
   161: - `dep-libtupi-libitp-include` (`build`): [fato observado] consumer itp-external:libtupi → provider itp-external:libitp, kind include e symbol. Evidence: `evidence:itp-external:libtupi:dependency:itp-include`, `evidence:itp-external:libtupi:data:descriptor-free`.
   162: - `dep-libuitp-libitp` (`build`): [fato observado] consumer itp-external:libuitp_indexer → provider itp-external:libitp, kind include e symbol. Evidence: `evidence:itp-external:libuitp:dependency:itp-include`, `evidence:itp-external:libuitp:dependency:itp-symbol`.
   163: - `dep-libuitp-libtupi` (`build`): [fato observado] consumer itp-external:libuitp_indexer → provider itp-external:libtupi, kind include e symbol. Evidence: `evidence:itp-external:libuitp:dependency:tupi-include`, `evidence:itp-external:libuitp:dependency:tupi-symbol`.
   164: - `dep-libuitp-libxtp` (`build`): [fato observado] consumer itp-external:libuitp_indexer → provider itp-external:libxtplib_c, kind include e symbol. Evidence: `evidence:itp-external:libuitp:dependency:xtp-include`, `evidence:itp-external:libuitp:dependency:xtp-symbol`.
   165: - `dep-third-party` (`other`): [fato observado] libitp consome khash sob MIT e libxtplib_c consome SGLIB sob seus termos declarados. Evidence: `evidence:itp-external:libitp:descriptor:khash`, `evidence:itp-external:libitp:third-party:khash-license`, `evidence:itp-external:libxtp:third-party:sglib-include`, `evidence:itp-external:libxtp:third-party:sglib-license`, `evidence:itp-external:libxtp:dependency:math-symbol`.
   166: - `external-vendored` (`other`): [fato observado] itp-external é external/vendored: reference by default; quatro snapshots não são quatro project identities novas. Evidence: `evidence:itp-external:libitp:build:target`, `evidence:itp-external:libtupi:build:target`, `evidence:itp-external:libuitp:build:target`, `evidence:itp-external:libxtp:build:target`.
   167: - `format-not-release` (`format`): [fato observado] ITP_VERSION 89 e XTP_VERSION 1 são versões de formato persistido, não releases dos snapshots. Evidence: `evidence:itp-external:libitp:format:version`, `evidence:itp-external:libxtp:format:version`.
   168: - `march-native` (`build`): [fato observado] Todos os snapshots fixam -march=native, acoplando otimização ao host de build. Evidence: `evidence:itp-external:libitp:build:flags`, `evidence:itp-external:libtupi:build:flags`, `evidence:itp-external:libuitp:build:flags`, `evidence:itp-external:libxtp:build:flags`.
   169: - `posix-pipe` (`io`): [fato observado] Named pipe POSIX usa mkfifo, file descriptors e EOT; não é implementação HTTP/proxy. Evidence: `evidence:itp-external:libitp:data:pipe-create`, `evidence:itp-external:libitp:data:pipe-eot`.
   170: - `public-tupi-data` (`public-type`): [fato observado] tupi_data expõe ponteiros low-level, posições, estados e iterators no layout público. Evidence: `evidence:itp-external:libtupi:data:fields`.
   171: - `returned-buffers` (`other`): [fato observado] Arrays retornados por consultas XTP são alocados e transferidos ao caller para liberação. Evidence: `evidence:itp-external:libxtp:word:outputs`.
   172: - `shared-map` (`shared-state`): [fato observado] O global map é escrito por init_map e lido pela ordenação; construção concorrente de iterators não tem isolamento estabelecido. Evidence: `evidence:itp-external:libuitp:iterator:global-map`, `evidence:itp-external:libuitp:iterator:init-map`.
   173: 
   174: ## pyitp
   175: 
   176: - `copy-semantics` (`public-type`): [fato observado] copy=False evita apenas a cópia NumPy adicional: o docstring registra que cada helper binding ainda devolve bytes novos por leitura; portanto não há zero-copy C comprovado. Evidence: `evidence:pyitp:state:trace-copy`, `evidence:pyitp:api:method-itp-data-traces`.
   177: - `descriptor-borrowing` (`shared-state`): [fato observado] Traces carregam o descriptor do dataset para get/set_header; fechar ItpData zera o descriptor no wrapper e invalida esse caminho. Evidence: `evidence:pyitp:state:trace-descriptor`, `evidence:pyitp:state:data-close`, `evidence:pyitp:limits:descriptor-comment`.
   178: - `errors-mixed` (`other`): [fato observado] Python usa ItpError e ValueError, enquanto erros de retorno C são convertidos em alguns pontos e exceções do binding podem propagar; close marca _closed em finally. Evidence: `evidence:pyitp:errors:type`, `evidence:pyitp:errors:access`, `evidence:pyitp:errors:close-finally`.
   179: - `gather-contiguity` (`format`): [fato observado] gathers agrupa por mudança de valor contíguo, sem prova de ordenação global; famílias lazy têm consumo serial e materialize=True muda ownership/memória. Evidence: `evidence:pyitp:api:method-itp-data-gathers`, `evidence:pyitp:state:gather`, `evidence:pyitp:state:gather-skip`.
   180: - `memory-forms` (`io`): [fato observado] traces/partition_traces são lazy, headers materializa um segment, materialize=True e stack_gather materializam a família, e read_all_traces materializa o dataset. Evidence: `evidence:pyitp:state:reader-finally`, `evidence:pyitp:io:batch-headers-memory`, `evidence:pyitp:state:stack-buffer`, `evidence:pyitp:state:all-traces`.
   181: - `native-abi` (`public-type`): [fato observado] A facade importa itp como módulo nanobind externo e passa pointers de data, descriptor, partition, segment e iterators; não contém fonte C/C++ nem SWIG. Evidence: `evidence:pyitp:bindings:nanobind`, `evidence:pyitp:bindings:itp-handle`, `evidence:pyitp:bindings:native-read`.
   182: - `no-local-thread-contract` (`threading`): [fato observado] O wrapper não cria threads nem sincronização; compartilhar ItpData, descriptors ou writers entre threads não tem contrato estabelecido no checkout. Evidence: `evidence:pyitp:limits:no-threading`, `evidence:pyitp:state:data-fields`, `evidence:pyitp:bindings:nanobind`.
   183: - `pipe-access-retry` (`io`): [fato observado] Leitura aceita SEQUENTIAL/RANDOM/STREAM; retry offline de pipe degrada RANDOM para SEQUENTIAL, e leitura/escrita pipe usa helpers próprios. Evidence: `evidence:pyitp:io:read-access`, `evidence:pyitp:io:pipe-retry`, `evidence:pyitp:io:pipe-read`, `evidence:pyitp:io:pipe-write`.
   184: - `record-partition-one-based` (`format`): [fato observado] open_read_partition/partition_traces/partition_writer recebem partition base 1 e headers abre segments em range(1, seg_count+1). Evidence: `evidence:pyitp:io:partition-index`, `evidence:pyitp:api:method-itp-data-partition-traces`, `evidence:pyitp:api:method-itp-data-headers`.
   185: - `source-wheel-surface` (`build`): [fato observado] O __init__ gerado reexporta ItpError, ItpData, PartitionWriter, Trace, merge_traces, stack_gather e summary; read_all_traces existe no módulo-fonte mas não nessa lista. Evidence: `evidence:pyitp:build:exports`, `evidence:pyitp:api:function-read-all-traces`.
   186: - `wheel-native-boundary` (`build`): [fato observado] O pacote publicado é Python puro e importa itp_bindings antes de reexportar a facade; desenvolvimento impõe cp311 porque o wheel nativo é cp311, embora setup declare Python &gt;=3.9. Evidence: `evidence:pyitp:build:pure-wheel`, `evidence:pyitp:build:bindings-loader`, `evidence:pyitp:build:dependency`, `evidence:pyitp:build:development-python`.
   187: 
   188: ## sai_itp
   189: 
   190: - `archive-frontends` (`build`): [fato observado] libsai_itp é arquivada de Comum e consumida por links WebSintesi e Promax; não há instalação separada declarada nesses arquivos. Evidence: `evidence:sai_itp:build:archive`, `evidence:sai_itp:build:web-libs`, `evidence:sai_itp:build:promax-libs`.
   191: - `base-one-position` (`format`): [fato observado] A public API de feed explicita record base 1; o reorder engine converte fwd[p] base 0 somando 1. Evidence: `evidence:sai_itp:api:function-feed`, `evidence:sai_itp:web:feed-position`.
   192: - `batch-feed` (`threading`): [fato observado] pending_batch bufferiza headers e posições; flush executa parallel for por k, atomic write para erro e feed_round_end fora da região. Evidence: `evidence:sai_itp:ctx:alloc`, `evidence:sai_itp:ctx:flush`.
   193: - `errors-frontends` (`other`): [fato observado] Comum usa aip_fatal_error para falhas fatais e tupi_fill_layout retorna 0/1; os frontends usam WS_aborta e stErrFatal. Evidence: `evidence:sai_itp:ctx:flush`, `evidence:sai_itp:layout`, `evidence:sai_itp:web:write-loop`, `evidence:sai_itp:promax:conversion`.
   194: - `external-partitions` (`threading`): [fato observado] WebSintesi/Promax paralelizam por invocações e partitions, desligam sort no modo paralelo WebSintesi e reutilizam a saída sem removê-la. Evidence: `evidence:sai_itp:web:no-sort`, `evidence:sai_itp:web:remove-output`, `evidence:sai_itp:promax:rank`.
   195: - `openmp-build` (`threading`): [fato observado] Comum e consumidores recebem TGPLAT_OPENMPFLAG para pragma e runtime, sem medir a equipe concedida. Evidence: `evidence:sai_itp:build:openmp`, `evidence:sai_itp:build:web-libs`, `evidence:sai_itp:ctx:flush`.
   196: - `partition-fallback` (`format`): [fato observado] Na primeira mudança de partition o ctx drena/fecha feed e usa uitp_indexer_add definitivamente. Evidence: `evidence:sai_itp:feed:partition`.
   197: - `public-provider-types` (`public-type`): [fato observado] A public API inclui tupi_types e uitp_indexer e expõe tupi_data/tupi_trace concretos, mantendo apenas o ctx opaco. Evidence: `evidence:sai_itp:public:tupi-include`, `evidence:sai_itp:public:uitp-include`, `evidence:sai_itp:public:ctx`, `evidence:sai_itp:api:function-indexer`.
   198: - `reorder-ownership` (`io`): [fato observado] No motor estagiado o writer possui criação/escrita/fechamento da saída, enquanto sai_itp_feed apenas indexa sem tupi_write. Evidence: `evidence:sai_itp:web:writer-open`, `evidence:sai_itp:web:writer-close`, `evidence:sai_itp:feed`.
   199: - `spill-global` (`shared-state`): [fato observado] Override opcional altera configuração global xtplib_c antes de init_partition; parsing inválido silencia o override. Evidence: `evidence:sai_itp:spill:env`, `evidence:sai_itp:spill:set`, `evidence:sai_itp:ctx:create`.
   200: - `write-then-index` (`io`): [fato observado] sai_itp_write primeiro grava com tupi_write e depois indexa a posição atual; sai_itp_feed separa indexação sem escrita. Evidence: `evidence:sai_itp:write`, `evidence:sai_itp:feed`.
   201: 
   202: ## templates
   203: 
   204: - `busy-waits` (`threading`): [fato observado] open índex inexistente e input_filename_is_pipe usam busy waits; outras esperas remotas usam sleep. Não há cancellation/thread-safety contract nesses loops. Evidence: `evidence:templates:thread:poll-index`, `evidence:templates:io:read-open`, `evidence:templates:thread:remote-read`.
   205: - `default-backend` (`build`): [fato observado] USE_LIBENGINE_PARALLEL_ENVIRONMENT faz ParallelEnvironment ser alias de ParallelEnvironmentLibEngine; WorkQueue continua implementação pública explícita e os dois backends são compilados no arquivo. Evidence: `evidence:templates:bindings:default-environment`, `evidence:templates:dep:libengine-create`, `evidence:templates:dep:workqueue-create`.
   206: - `gather-contiguity-and-flat-space` (`format`): [fato observado] Gather lazy/iterator compara words do lookahead; logical work usa espaço cartesiano de XTP values e divisores por chave. Pipe exige ordenação, arquivo indexado usa iterator. Evidence: `evidence:templates:io:gather-read`, `evidence:templates:io:unique-flat-range`, `evidence:templates:dep:indexer-symbol`.
   207: - `index-write-order` (`format`): [fato observado] Escrita indexada chama tupi_write antes de uitp_indexer_add por trace e finaliza indexer no close; pipe suprime a indexação. Evidence: `evidence:templates:io:index-write`, `evidence:templates:state:indexer-close`.
   208: - `local-read-process-write` (`io`): [fato observado] LocalEnvironment executa serialmente leitura, consistency, process, escrita e progresso; BaseParallelEnvironment preserva a mesma composição dentro de cada work. Evidence: `evidence:templates:io:read-process-write`, `evidence:templates:io:parallel-read-process-write`.
   209: - `manual-vs-generated-code` (`other`): [fato observado] libtemplates é implementação C++ manual. newproj copia modelos e substitui placeholders; exemplos e métodos geofísicos dos consumidores não são geração da biblioteca nem fazem parte dos 13 objetos arquivados. Evidence: `evidence:templates:scaffold:newproj-copy`, `evidence:templates:scaffold:model-function`, `evidence:templates:scaffold:example-manual`, `evidence:templates:build:sources`.
   210: - `mixed-errors` (`other`): [fato observado] A maioria das operações retorna int com bsg_msg_OcorreErro; constructors de environments convertem configure failure em std::runtime_error, e threads também lançam runtime_error. CLI11 tem conversão própria para exit status. Evidence: `evidence:templates:errors:constructor`, `evidence:templates:errors:bsg-return`, `evidence:templates:errors:cli`.
   211: - `omp-only-init` (`threading`): [fato observado] RandomGather protege somente uitp_indexed_iterator_init com omp critical; o build inclui OPENMPFLAG, mas isso não cobre leitura de this-&gt;traces nem providers em geral. Evidence: `evidence:templates:thread:omp-critical`, `evidence:templates:io:random-read`, `evidence:templates:build:openmp`.
   212: - `overlap-writes` (`threading`): [fato observado] BaseParallelEnvironment inicia write_data em std::thread e lê/processa a próxima task antes do join, que ocorre antes do próximo do_task e no fim; isto não prova thread safety de reader/writer compartilhados. Evidence: `evidence:templates:thread:write-overlap`, `evidence:templates:thread:write-join`.
   213: - `partitions-two-models` (`format`): [fato observado] BaseReaderWriterTupi traduz part=0 para partition física 1, enquanto sequential/indexed strategies constroem logical parts por uniques e XTP values; part não é sempre diretório físico. Evidence: `evidence:templates:io:physical-partition`, `evidence:templates:io:logical-parts`, `evidence:templates:io:unique-flat-range`, `evidence:templates:io:seq-read`.
   214: - `pc-not-whole-dependency-set` (`build`): [fato observado] Requires declara adaptador_itp, BaseGeof, grid, LibEngine e uitp_indexer, mas tupi/itp includes, xtp_* symbols e work_queue/Boost também são dependências diretas de código; metadados e uso devem ser analisados separadamente. Evidence: `evidence:templates:build:pc-requires`, `evidence:templates:dep:tupi-include`, `evidence:templates:dep:itp-include`, `evidence:templates:dep:xtp-symbol`, `evidence:templates:dep:workqueue-header`, `evidence:templates:dep:boost`.
   215: - `public-concrete-abi` (`public-type`): [fato observado] A public ABI C++ expõe tupi_data/tupi_trace, uitp_indexer/iterator, GRID_TP_*, CLI::App, work_queue e Boost. Consumidores compilam com esses layouts e precisam dos includes correspondentes. Evidence: `evidence:templates:dep:tupi-include`, `evidence:templates:dep:indexer-include`, `evidence:templates:dep:grid-include`, `evidence:templates:dep:cli11`, `evidence:templates:dep:workqueue-header`, `evidence:templates:bindings:cpp-abi`.
   216: - `remote-read-and-detach` (`threading`): [fato observado] Remote output é lido num std::thread joined após wait_remote_finish; WorkQueue worker launch usa thread detached sem join, criando lifetime adicional para this. Evidence: `evidence:templates:thread:remote-read`, `evidence:templates:thread:wq-detach`.
   217: - `shell-and-platform-io` (`io`): [fato observado] Remote backends usam popen/ssh/sbatch/srun/sacct, arquivos temporários, FIFO ITP, links e Boost.Filesystem; parâmetros e progresso também viram arquivos compartilhados entre processos. Evidence: `evidence:templates:dep:shell`, `evidence:templates:io:pipe-reference`, `evidence:templates:state:progress`.
   218: - `static-library` (`build`): [fato observado] O produto é libtemplates.a de 13 implementações .cpp; src não tem Fortran nem bindings C/SWIG autorais. O único extern "C" envolve o header de CCTools. Evidence: `evidence:templates:build:archive-rule`, `evidence:templates:build:sources`, `evidence:templates:bindings:workqueue-c`, `evidence:templates:build:no-fortran`.
   219: 
   220: ## tupi
   221: 
   222: - `binding-ownership` (`public-type`): Fortran new/delete aloca e libera também o struct tupi_data, diferente do caller-provided struct C; Python Trace expõe NumPy views sobre buffers reutilizados pelo reader, exigindo lifetime emprestado. Evidence: `evidence:tupi:fortran-data-lifetime`, `evidence:tupi:fortran-data-free`, `evidence:tupi:python-reader-traces`, `evidence:tupi:python-trace-buffer`.
   223: - `build-dual-config` (`build`): CMake produz tupi STATIC e tupi_fortran com c_std_11; tgmake usa C99 e outras opções e gera Python por SWIG separadamente, então superfície/exportação deve ser lida por rota de build e não por um único artefato presumido. Evidence: `evidence:tupi:build-static-library`, `evidence:tupi:build-fortran-target`, `evidence:tupi:cmake-c11`, `evidence:tupi:tgmake-c99`, `evidence:tupi:tgmake-python-generation`.
   224: - `errors-coarse-stateful` (`other`): A maioria das operações retorna TUPI_ERR_NUMBER, traduz resultados ITP em grupos de erro e frequentemente marca DATA_ERROR; há ainda sentinels 0/-1/bool e tupi_halt_on_err que faz cleanup seguido de exit. Evidence: `evidence:tupi:error-enum`, `evidence:tupi:error-msg-impl`, `evidence:tupi:io-random-kind`, `evidence:tupi:error-halt`, `evidence:tupi:io-num-record-sentinel`.
   225: - `itp-link-include` (`build`): tupi depends on internal provider itp by public includes, find_package(itp REQUIRED) and public link of both tupi and tupi_fortran to itp::itp. Evidence: `evidence:tupi:itp-public-includes`, `evidence:tupi:itp-find-package`, `evidence:tupi:itp-link-target`.
   226: - `itp-symbol-usage` (`other`): A camada não apenas reexporta tipos: open/read/write chamam itp_data_*, itp_partition_* e itp_segment_* diretamente, enquanto word chama operações do descriptor ITP. Evidence: `evidence:tupi:io-open-impl`, `evidence:tupi:io-write-impl`, `evidence:tupi:word-direct-forward`.
   227: - `legacy-binding-routes` (`build`): tupi_swig.h é indicado como old Python binding no CMake, enquanto tgmake gera a partir de Fontes/python/tupi.i; não se deve somar legacy-swig à superfície principal sem build que o prove. Evidence: `evidence:tupi:legacy-old-binding`, `evidence:tupi:tgmake-python-generation`, `evidence:tupi:build-python-setup`.
   228: - `map-reuse-not-cache` (`shared-state`): A cache-like state presente é somente o mapa de contagens: offline entradas completas são reutilizadas, online último segment é recalculado; nenhum buffer de segment é retido nessa estrutura. Evidence: `evidence:tupi:map-public-layout`, `evidence:tupi:map-calc`, `evidence:tupi:map-clear`.
   229: - `metadata-posix-shell` (`io`): Metadata e Grid dependem de POSIX access/open/close e de system/popen com cp/find/ls/grep, adicionando comportamento de processo e filesystem fora da ITP. Evidence: `evidence:tupi:metadata-exec`, `evidence:tupi:metadata-check`, `evidence:tupi:io-grid-system`.
   230: - `online-polling` (`io`): is_online=true configura max_attempts=-1 e passa configuração à ITP para espera por dados; metadata implementa polling próprio com sleep(wait_sec), mostrando duas esperas em camadas diferentes. Evidence: `evidence:tupi:io-online-open`, `evidence:tupi:io-open-impl`, `evidence:tupi:metadata-check`.
   231: - `parallel-partitions` (`threading`): O modelo de paralelismo evidenciado é producer por partition com objetos/processos distintos e write marcando last partition; o teste usa fork, não threads internas, e está configurado com num_parts=1, portanto thread-safety não é estabelecida. Evidence: `evidence:tupi:test-parallel-fork`, `evidence:tupi:test-parallel-count`, `evidence:tupi:io-write-impl`, `evidence:tupi:map-init`.
   232: - `partition-segment-transition` (`io`): Troca sequencial de partition/segment fecha e reabre handles ITP; random access também pode fechar/reabrir tupi_data ao mudar de partition e substituir o current_segment ao mudar de segment. Evidence: `evidence:tupi:iterator-next-part`, `evidence:tupi:iterator-next-segment`, `evidence:tupi:io-partition-kind`, `evidence:tupi:io-random-kind`.
   233: - `pipe-flat-stream` (`io`): Pipe usa itp_data_read_pipe/write_pipe como stream sem current_partition/current_segment e rejeita has/next de partition/segment; EOT ajusta record_count ao cursor atual. Evidence: `evidence:tupi:io-read-pipe`, `evidence:tupi:io-open-impl`, `evidence:tupi:iterator-next-part`, `evidence:tupi:io-write-impl`.
   234: - `public-itp-abi` (`public-type`): A public ABI expõe aliases para tipos ITP e structs tupi_data concretas com itp_descriptor_t, itp_data_t, itp_partition_t e itp_segment_t; consumer fica acoplado aos headers e invariantes de 1-based positions. Evidence: `evidence:tupi:itp-public-includes`, `evidence:tupi:types-data`, `evidence:tupi:types-1based`.
   235: - `public-private-ambiguity` (`public-type`): tupi_cleanup.h diz privativo e três declarações de metadata dizem internal, mas os headers estão no FILE_SET público; o mapa segue a exportação efetiva C e marca a intenção conflitante como questão aberta. Evidence: `evidence:tupi:cleanup-private-comment`, `evidence:tupi:metadata-internal-comment`, `evidence:tupi:metadata-fortran-ignore`, `evidence:tupi:build-file-set`.
   236: - `python-numpy` (`build`): pyitp declara dependência numpy&gt;=1.19.5 e usa ctypes para criar arrays sem cópia; o provider é externo ao workspace mapeado. Evidence: `evidence:tupi:python-numpy-dependency`, `evidence:tupi:python-ctypes-import`, `evidence:tupi:python-trace-buffer`.
   237: - `random-map-invariant` (`io`): Random access por dataset/partition exige ACCESS_RANDOM e mantém mapa por tupi_data; o cálculo record→segment assume que todos os segments, exceto o último, têm a mesma quantidade de records. Evidence: `evidence:tupi:io-random-open`, `evidence:tupi:io-random-kind`, `evidence:tupi:io-partition-kind`, `evidence:tupi:map-calc`.
   238: - `shared-globals` (`shared-state`): TUPI_ERROR_MESSAGES e TUPI_METADATA_NAME têm storage global compartilhado e slots de ponteiro mutáveis, enquanto log_err escreve stderr e zera errno; esses efeitos ficam fora do isolamento por tupi_data. Evidence: `evidence:tupi:error-global-table`, `evidence:tupi:metadata-global-table-coupling`, `evidence:tupi:logging-errno`.
   239: - `shared-iterator-context` (`shared-state`): Iteradores de dataset, partition e segment compartilham it_part_start, it_seg_start e it_rec_start em tupi_data, sem contextos independentes; has/next também altera handles e posição corrente. Evidence: `evidence:tupi:types-data`, `evidence:tupi:iterator-comments`, `evidence:tupi:iterator-next-part`, `evidence:tupi:iterator-next-segment`.
   240: - `trivial-word-forwarders` (`other`): Casos triviais incluem aliases de tipos e forwarders diretos de contagens e acesso a words para ITP; agregações minmax e coordenação de estado/I/O são composições tupi, não simples renomeações. Evidence: `evidence:tupi:word-direct-forward`, `evidence:tupi:word-global-minmax`, `evidence:tupi:itp-public-includes`, `evidence:tupi:io-open-impl`.
   241: 
   242: ## uitp_indexer
   243: 
   244: - `assert-only-preconditions` (`other`): Parte das precondições do indexador serial e do iterador é verificada somente por assert: tamanho e ordem do vetor de filtros, ponteiros e limites de get_trace_index ficam sob responsabilidade do chamador quando NDEBUG remove essas checagens. Evidence: `evidence:uitp_indexer:iterator-init`, `evidence:uitp_indexer:iterator-get-trace-index`, `evidence:uitp_indexer:indexer-init-partition`, `evidence:uitp_indexer:iterator-get-index-impl`.
   245: - `basegeof-legacy-test-link` (`build`): O vínculo nominal encontrado para BaseGeof é -lBaseGeof na lista de link dos testes tgmake, ao lado de uitp_indexer, xtplib_c, tupi e itp. Sem evidence include ou de símbolo no código de produção mapeado, esse link não foi promovido a aresta direta da biblioteca. Evidence: `evidence:uitp_indexer:test-legacy-basegeof`, `evidence:uitp_indexer:build-links`, `evidence:uitp_indexer:build-lib-sources`.
   246: - `dual-build-contracts` (`build`): CMake declara biblioteca estática C11 e exporta cinco headers, módulos Fortran e alias; tgmake mantém C99 e suprime bindings em Geovation/Tecgraf; a CI executa tgmake, portanto os dois caminhos precisam ser distinguidos ao validar compatibilidade. Evidence: `evidence:uitp_indexer:build-lib-target`, `evidence:uitp_indexer:build-alias`, `evidence:uitp_indexer:build-c-standard`, `evidence:uitp_indexer:build-export-headers`, `evidence:uitp_indexer:build-fortran-modules`, `evidence:uitp_indexer:legacy-c-standard`, `evidence:uitp_indexer:legacy-fortran-selection`, `evidence:uitp_indexer:legacy-ci`.
   247: - `equivalence-evidence` (`other`): Os testes corroboram identidade byte a byte entre serial e feed, leituras batch e por trace, variação de buffers e threads, ordem/posição do iterador e append concorrente; o script E2E adiciona dataset grande e cópia fiel. Eles evidenciam comportamento coberto, não criam garantias para configurações não exercitadas. Evidence: `evidence:uitp_indexer:test-feed-byte-identity`, `evidence:uitp_indexer:test-feed-batch`, `evidence:uitp_indexer:test-spill-equivalence`, `evidence:uitp_indexer:test-iterator-order`, `evidence:uitp_indexer:test-iterator-position`, `evidence:uitp_indexer:test-proc-contention`, `evidence:uitp_indexer:test-e2e-scope`.
   248: - `error-translation` (`other`): As APIs C traduzem falhas de dependência para uitp_indexer_status e uitp_proc_result; o finish serial histórico é void e apenas registra falha no stderr, enquanto finish_status preserva ERR_XTP; check_index converte dados ou journal não mensuráveis em UNKNOWN com resultado OK. Evidence: `evidence:uitp_indexer:indexer-status-type`, `evidence:uitp_indexer:serial-finish-void`, `evidence:uitp_indexer:indexer-finish-status`, `evidence:uitp_indexer:proc-result-type`, `evidence:uitp_indexer:proc-check-impl`, `evidence:uitp_indexer:feed-finish-impl`.
   249: - `feed-anchor-best-effort` (`io`): O feed mede a origem antes da leitura e grava a âncora somente depois do XTP. Falha de medição deixa o índice sem prova; falha ao montar as chaves ou gravar o journal emite aviso. Nenhuma dessas falhas transforma um XTP já gravado em erro de finish. Evidence: `evidence:uitp_indexer:feed-create-impl`, `evidence:uitp_indexer:feed-anchor-impl`, `evidence:uitp_indexer:feed-finish-impl`, `evidence:uitp_indexer:proc-check-impl`.
   250: - `feed-concurrency-model` (`threading`): As threads de alimentação pertencem ao chamador e usam handles tupi e thread_id próprios; feed_trace lê campos imutáveis durante a round e delega slots ao writer. O objeto words é somente leitura após open; callbacks de ordenação/fusão e a thread assíncrona de runs são configurados separadamente. Evidence: `evidence:uitp_indexer:feed-trace-impl`, `evidence:uitp_indexer:feed-trace`, `evidence:uitp_indexer:feed-shared-words`, `evidence:uitp_indexer:feed-set-parallel-for`, `evidence:uitp_indexer:feed-set-async-runs`, `evidence:uitp_indexer:feed-use-openmp`.
   251: - `incremental-index-split` (`format`): A indexação incremental diverge por API: o indexador serial abre um XTP existente e adiciona as palavras faltantes; o feed só cria índice novo e retorna ERR_XTP quando faltam palavras em um índice existente. Evidence: `evidence:uitp_indexer:serial-resolve`, `evidence:uitp_indexer:serial-partition-switch`, `evidence:uitp_indexer:feed-create-impl`.
   252: - `iterator-memory-and-io` (`io`): A inicialização abre somente as palavras solicitadas, mas materializa toda a permutação filtrada em trace_list; cada next faz tupi_read_direct ou tupi_read_direct_header na posição armazenada, portanto o controle de memória e o I/O aleatório pertencem a essa fronteira. Evidence: `evidence:uitp_indexer:iterator-open-words`, `evidence:uitp_indexer:iterator-init-impl`, `evidence:uitp_indexer:iterator-next-impl`, `evidence:uitp_indexer:iterator-type`.
   253: - `iterator-order-algorithms` (`other`): Com f == NULL, single-word reutiliza a ordem linear da xtplib_c e multi-word aplica counting sort estável por buckets da última à primeira palavra. Single-word com um filtro ativo consulta o range diretamente; os demais filtros ativos constroem um mapa esparso e usam qsort lexicográfico antes da leitura posicional. Evidence: `evidence:uitp_indexer:iterator-multiword`, `evidence:uitp_indexer:iterator-single-filter`, `evidence:uitp_indexer:iterator-sparse-map`, `evidence:uitp_indexer:iterator-qsort`, `evidence:uitp_indexer:iterator-init-impl`, `evidence:uitp_indexer:iterator-open-words`.
   254: - `iterator-shared-init-state` (`shared-state`): O ponteiro global map e o comparator que o lê tornam a inicialização do iterador não thread-safe nos caminhos que usam esse mapa; o estado não pertence a cada instância e precisa de serialização externa. Evidence: `evidence:uitp_indexer:iterator-global-map`, `evidence:uitp_indexer:iterator-qsort`, `evidence:uitp_indexer:iterator-sparse-map`, `evidence:uitp_indexer:iterator-init-impl`.
   255: - `itp-word-layout` (`public-type`): O plano otimizado do feed reproduz offsets e conversões de itp_word_t; o índice da palavra é 1-based e convertido explicitamente para offset 0-based, com fallback para tupi/itp quando a validação do plano falha. Evidence: `evidence:uitp_indexer:feed-word-plan`, `evidence:uitp_indexer:feed-word-plan-build`, `evidence:uitp_indexer:feed-trace-impl`.
   256: - `journal-io-durability` (`io`): O append monta a linha antes de abrir, limita 64 KiB, usa F_OFD_SETLKW no arquivo inteiro, uma única write em O_APPEND, fsync, leitura de verificação e fsync do diretório na criação; o leitor usa chunks de 16 KiB e descarta cauda incompleta. Evidence: `evidence:uitp_indexer:proc-max-line`, `evidence:uitp_indexer:proc-append-impl`, `evidence:uitp_indexer:proc-read-impl`, `evidence:uitp_indexer:test-proc-contention`.
   257: - `journal-persistent-format` (`format`): Cada entrada contém particao, palavras e medicao com bytes e mtime int64; a identidade é partition mais o conjunto de palavras, insensível à ordem e a duplicatas. A última entrada casada determina o veredito: medição ilegível ou divergente resulta DIVERGED; ausência de entrada resulta UNKNOWN. Evidence: `evidence:uitp_indexer:proc-format-impl`, `evidence:uitp_indexer:proc-read-impl`, `evidence:uitp_indexer:proc-verdict`, `evidence:uitp_indexer:proc-check-impl`, `evidence:uitp_indexer:test-proc-check`.
   258: - `measurement-filesystem-scope` (`io`): A medição percorre apenas o nível plano de Particao.NNNNNN, ignora dotfiles e objetos não regulares e falha quando nenhum byte mensurável resta; check_index converte essa falha em UNKNOWN, não em MATCHES com medição zero. Evidence: `evidence:uitp_indexer:proc-measure-file`, `evidence:uitp_indexer:proc-measure-impl`, `evidence:uitp_indexer:proc-check-impl`.
   259: - `openmp-link-boundary` (`build`): OpenMP fica atrás do símbolo uitp_indexer_feed_use_openmp em objeto próprio; a biblioteca não o propaga como dependência pública, mas testes e CLIs que usam esse caminho ligam OpenMP explicitamente. Evidence: `evidence:uitp_indexer:feed-openmp-impl`, `evidence:uitp_indexer:build-links`, `evidence:uitp_indexer:test-openmp`.
   260: - `partition-path-formats` (`format`): Processamentos deriva Indice.NNNNNN pelo INDEX_DIRECTORY_PATH_FORMAT de xtp_const; a medição reproduz localmente Particao.%06d, constante privada do itp, acoplando a leitura da âncora aos dois layouts de diretório. Evidence: `evidence:uitp_indexer:proc-journal-path`, `evidence:uitp_indexer:proc-partition-format`, `evidence:uitp_indexer:proc-measure-impl`.
   261: - `public-tupi-xtp-types` (`public-type`): Os headers públicos incorporam tupi_data, tupi_header_word, tupi_trace, XTP_Part e XTP_Parallel_For; as structs públicas uitp_indexer e uitp_indexed_iterator expõem layout e handles de tupi/xtplib_c, enquanto feed e words são opacos. Evidence: `evidence:uitp_indexer:indexer-type`, `evidence:uitp_indexer:feed-type`, `evidence:uitp_indexer:iterator-type`, `evidence:uitp_indexer:iterator-next`, `evidence:uitp_indexer:feed-set-parallel-for`, `evidence:uitp_indexer:build-links`.
   262: - `record-index-bases` (`other`): As fronteiras misturam bases deliberadamente: partitions e trace_index públicos são 1-based; o feed recebe trace_index 1-based; o iterador guarda posições 0-based e soma um ao ler ou responder get_trace_index; o plano de palavras também converte de 1-based para offset 0-based. Evidence: `evidence:uitp_indexer:serial-record-position`, `evidence:uitp_indexer:feed-word-plan-build`, `evidence:uitp_indexer:feed-trace`, `evidence:uitp_indexer:iterator-get-index-impl`, `evidence:uitp_indexer:iterator-next-impl`, `evidence:uitp_indexer:proc-measure`.
   263: - `serial-write-order` (`io`): O indexador serial usa tupi_get_num_reg_part como posição do trace; durante a criação do dataset, tupi_write precisa ocorrer antes de uitp_indexer_add para que o registro corrente aponte para o trace recém-escrito. Evidence: `evidence:uitp_indexer:serial-write-order`, `evidence:uitp_indexer:serial-record-position`, `evidence:uitp_indexer:serial-partition-switch`.
   264: - `tool-only-dependencies` (`build`): CLI11 é obtido para as duas ferramentas e OpenMP é exigido por testes e ferramentas; Catch2 permanece vendorizado na suíte. Essas dependências não são requisitos pkg-config da biblioteca, que declara xtplib_c, tupi e itp. Evidence: `evidence:uitp_indexer:test-cli11`, `evidence:uitp_indexer:test-openmp`, `evidence:uitp_indexer:test-catch2`, `evidence:uitp_indexer:build-pkg-deps`.
   265: - `words-dataset-identity` (`shared-state`): O objeto words congela uma chave lexical com classe de caminho absoluto ou relativo; create_with_words rejeita outro caminho, mas essa chave não detecta mutação in-place do mesmo dataset nem resolve identidade por filesystem. Evidence: `evidence:uitp_indexer:feed-shared-words`, `evidence:uitp_indexer:feed-words-open-impl`, `evidence:uitp_indexer:feed-create-impl`, `evidence:uitp_indexer:words-type`.
   266: - `xtp-persistence-owner` (`format`): A serialização XTP e suas consultas permanecem na xtplib_c: este projeto chama XTP_Part, XTP_Part_Writer e XTP_Read_Data em vez de implementar o formato; a persistência adicional própria é somente Processamentos. Evidence: `evidence:uitp_indexer:serial-resolve`, `evidence:uitp_indexer:feed-trace-impl`, `evidence:uitp_indexer:iterator-open-words`, `evidence:uitp_indexer:proc-journal-path`, `evidence:uitp_indexer:build-links`.
   267: 
   268: ## xtplib_c
   269: 
   270: - `direct-range-zones` (`io`): Evidência: XTP_Zones é opcional/aditivo e só super-aproxima; ausência/truncated/version desconhecida seguem sem poda, e direct range filtra novamente por value e não popula cache inteiro. Evidence: `evidence:xtplib_c:zones-types`, `evidence:xtplib_c:zones-read`, `evidence:xtplib_c:read-range`.
   271: - `external-threads` (`build`): Evidência: a static library C11 produz libxtplib_c.a e declara Threads::Threads PUBLIC; apenas xtp_writer_omp.c recebe flags OpenMP e o runtime OpenMP não é propagado pelo target da biblioteca. Evidence: `evidence:xtplib_c:build`, `evidence:xtplib_c:writer-openmp`, `evidence:xtplib_c:build-tests`.
   272: - `format-index-bases` (`public-type`): Evidência: partition e trace em XTP_Index são base 1; posições linearizadas são base 0 e convertidas por part_traces_acc; descriptor words são palavra.N começando em 1. Evidence: `evidence:xtplib_c:api-core`, `evidence:xtplib_c:read-common`, `evidence:xtplib_c:format-descriptor`, `evidence:xtplib_c:read-range`.
   273: - `format-layout` (`format`): Evidência: dataset XTP usa Indice.NNNNNN/Descritor, &lt;WORD&gt;.valores com pares (double value, long long offset) e &lt;WORD&gt;.indices com long longs contíguos; bucket length vem da diferença de offsets e o último fecha em totalTracos * 8. Evidence: `evidence:xtplib_c:format-constants`, `evidence:xtplib_c:format-descriptor`, `evidence:xtplib_c:read-merge`, `evidence:xtplib_c:legacy-part`.
   274: - `format-native-endian` (`format`): Evidência: a codec copia a representação nativa de double/long long sem byte swap; o mesmo pressuposto permite tratar .indices mapeado como uint64_t[] e acopla portabilidade à endianness/arquitetura nativa. Evidence: `evidence:xtplib_c:format-bytes`, `evidence:xtplib_c:io-mmap`, `evidence:xtplib_c:read-wordmap`.
   275: - `fortran-surface` (`build`): Evidência: o projeto declara Fortran entre linguagens CMake, mas SRCS_F90 está vazio e não há módulo/bindings Fortran no source/build principal; C é a public binding evidenciada e headers principais usam extern C quando apropriado. Evidence: `evidence:xtplib_c:build-root`, `evidence:xtplib_c:build-make`, `evidence:xtplib_c:api-core`, `evidence:xtplib_c:api-read`.
   276: - `io-batching` (`io`): Evidência: leitura de índices decodifica 65536 itens por lote; runs e word emitter usam blocos para evitar I/O por record; merge exige orçamento de descritores em vez de reduzir o pool do chamador. Evidence: `evidence:xtplib_c:io-utils`, `evidence:xtplib_c:writer-spill`, `evidence:xtplib_c:writer-parallel`.
   277: - `itp-tupi-independence` (`other`): Evidência delimitada: as listas de fontes/includes e regras de link da biblioteca não declaram include ou link com itp/tupi; itp_path é identificador de path, não uma aresta de dependência. Nenhuma dependência interna a itp/tupi foi evidenciada neste escopo. Evidence: `evidence:xtplib_c:build`, `evidence:xtplib_c:build-make`, `evidence:xtplib_c:api-core`, `evidence:xtplib_c:io-utils`.
   278: - `legacy-balanced-tree` (`format`): Evidência: lookup legacy usa lista SGLIB de words e red-black tree de Bucket_Node; comparator de values trata diferença &lt; DBL_EPSILON como igualdade, enquanto o novo reader usa arrays ordenados e binary search. Evidence: `evidence:xtplib_c:legacy-tree`, `evidence:xtplib_c:read-common`, `evidence:xtplib_c:read-merge`.
   279: - `legacy-public-abi` (`public-type`): Evidência: XTP_Part/XTP_Data/XTP_Word e nós têm layout concreto em headers instalados e ficam compilados no consumidor; XTP_Part_Writer, XTP_Write_Plan, XTP_Read_Data e XTP_OpenMP_Team_Report são opacos e ocultam evolução de layout. Evidence: `evidence:xtplib_c:api-core`, `evidence:xtplib_c:api-types`, `evidence:xtplib_c:api-read`, `evidence:xtplib_c:api-write`, `evidence:xtplib_c:api-openmp`.
   280: - `optional-openmp-link` (`build`): Evidência: consumidores do hook OpenMP precisam ligar o runtime; a suíte liga OpenMP diretamente e check_core_without_openmp diferencia núcleo sem runtime do objeto opcional. Evidence: `evidence:xtplib_c:build`, `evidence:xtplib_c:build-tests`, `evidence:xtplib_c:api-openmp`.
   281: - `read-cache-eviction` (`shared-state`): Evidência: cache limita acúmulo e não o working set da consulta atual; nunca despeja a word entrando, paths mmap contam zero contra o teto e entradas podem viver até destroy ou unload por LRU. Evidence: `evidence:xtplib_c:read-cache`, `evidence:xtplib_c:read-types`.
   282: - `read-cache-global` (`shared-state`): Evidência: g_cache_limit_memo é process-global e memoiza XTP_READ_CACHE_MAX_BYTES sem lock; o reset existe para testes, portanto mudanças de ambiente dentro do processo não têm efeito até invalidação. Evidence: `evidence:xtplib_c:read-global`, `evidence:xtplib_c:read-cache`.
   283: - `read-lazy-threading` (`threading`): Evidência: handles Read são const na API mas mutam cache e cache_clock; handles separados podem operar em paralelo e um handle compartilhado precisa warm-up serial por word ou sincronização externa; metadata não força índices. Evidence: `evidence:xtplib_c:api-read`, `evidence:xtplib_c:read-cache`, `evidence:xtplib_c:read-types`.
   284: - `spill-epsilon-precondition` (`format`): Evidência: external sort não reproduz comparator epsilon-tolerante potencialmente intransitivo; exige P1 e aborta com XTP_ERR_SPILL_P1_VIOLATION para valores distintos dentro de DBL_EPSILON ou zero de sinais opostos. Evidence: `evidence:xtplib_c:legacy-tree`, `evidence:xtplib_c:writer-spill`, `evidence:xtplib_c:api-retcodes`.
   285: - `typed-errors` (`other`): Evidência: APIs não triviais retornam XTP_RET_CODE com sucesso 0 e erros de allocation, metadata, I/O, argumentos, spill e parallel_for; dbg.h provê diagnóstico, e paths de fallback mmap/XTP_Zones são exceções explícitas a falhar por indisponibilidade. Evidence: `evidence:xtplib_c:api-retcodes`, `evidence:xtplib_c:logging`, `evidence:xtplib_c:read-cache`, `evidence:xtplib_c:zones-read`.
   286: - `vendored-sglib` (`build`): Evidência: SGLIB é vendored e instancia red-black tree/list para o caminho legacy e in-RAM; os novos readers compactos não dependem dessa árvore para lookup. Evidence: `evidence:xtplib_c:sglib`, `evidence:xtplib_c:legacy-tree`, `evidence:xtplib_c:read-types`.
   287: - `writer-async-thread` (`threading`): Evidência: a única thread criada pela biblioteca escreve runs; job isola o trabalho, join estabelece happens-before, trip-wire atômico interrompe feed e async muda pico de 2x para 3x buffer sem mudar bytes. Evidence: `evidence:xtplib_c:api-write`, `evidence:xtplib_c:writer-async`, `evidence:xtplib_c:writer-spill`.
   288: - `writer-commit` (`io`): Evidência: Descritor é commit marker: é removido antes de reescrever, word files e novo Descritor usam partial+rename; falha não deixa índice abrível e uma reindexação interrompida não restaura o descriptor antigo. Evidence: `evidence:xtplib_c:writer-commit`, `evidence:xtplib_c:format-writer`, `evidence:xtplib_c:format-descriptor`.
   289: - `writer-feed` (`threading`): Evidência: parallel feed usa posições pré-calculadas e thread_id por produtor, não append concorrente; round_end recusa buracos e exige words declaradas, preservando ordem e identidade de bytes. Evidence: `evidence:xtplib_c:api-write`, `evidence:xtplib_c:writer-spill`.
   290: - `writer-parallel-contract` (`threading`): Evidência: sort and merge não criam threads; XTP_Parallel_For deve executar toda unit uma única vez, terminá-las antes de retornar e usar workers distintos simultaneamente; unidades omitidas/repetidas/bad worker viram XTP_ERR_PARALLEL_FOR. Evidence: `evidence:xtplib_c:api-write`, `evidence:xtplib_c:writer-parallel`, `evidence:xtplib_c:api-retcodes`.
   291: - `writer-partition-exclusion` (`threading`): Evidência: processos distintos podem escrever partitions distintas, mas não a mesma partition porque nomes temporários por word colidiriam; XTP_Zones permanece um arquivo por partition. Evidence: `evidence:xtplib_c:api-write`, `evidence:xtplib_c:zones-types`.
   292: 
   293: ## Limites desta leitura
   294: 
   295: Fan-in/fan-out não mede criticidade, desempenho ou legitimidade do acoplamento. Ciclos declarados no grafo são dados estruturais; esta versão contém 0 ciclos. As limitações específicas ficam nos guias ligados pelo [índice consolidado](index.md), e as gates pendentes não são convertidas em aceite.
````

## Dependency graph — fonte estruturada integral

**FONTE INTEGRAL:** `/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/baseline-v1/map/dependencias/dependency-graph.json`  
**SHA-256:** `1f30f1fd13e106ef6c378a7da4921451f21a59d2b46f0e64c98880ce9e0d9000`  
Prefixos `linha:` acrescentados; nenhuma linha da fonte foi omitida.

````json
     1: {
     2:   "contract_version": "1",
     3:   "version": "v1",
     4:   "nodes": [
     5:     {
     6:       "node_id": "ent_geovation_sai_geovation:ent",
     7:       "library_id": "ent_geovation_sai_geovation",
     8:       "root_commit": "cb2d1f381149185d0062da14b1bc5a54a68f85ab",
     9:       "fan_in": 0,
    10:       "fan_out": 9,
    11:       "evidence_refs": [
    12:         "evidence:geovation:ent:build-exe"
    13:       ]
    14:     },
    15:     {
    16:       "node_id": "ent_geovation_sai_geovation:sai",
    17:       "library_id": "ent_geovation_sai_geovation",
    18:       "root_commit": "cb2d1f381149185d0062da14b1bc5a54a68f85ab",
    19:       "fan_in": 0,
    20:       "fan_out": 5,
    21:       "evidence_refs": [
    22:         "evidence:geovation:sai:build-exe"
    23:       ]
    24:     },
    25:     {
    26:       "node_id": "ent_itp",
    27:       "library_id": "ent_itp",
    28:       "root_commit": "79a490cb8a33cc09c0be7a711467fbce249dc773",
    29:       "fan_in": 0,
    30:       "fan_out": 14,
    31:       "evidence_refs": [
    32:         "evidence:ent_itp:build:archive"
    33:       ]
    34:     },
    35:     {
    36:       "node_id": "itp",
    37:       "library_id": "itp",
    38:       "root_commit": "2823a4759a1c3893adab361cddce7b6213d3019e",
    39:       "fan_in": 13,
    40:       "fan_out": 1,
    41:       "evidence_refs": [
    42:         "evidence:itp:build:target"
    43:       ]
    44:     },
    45:     {
    46:       "node_id": "itp-external:libitp",
    47:       "library_id": "itp-external",
    48:       "root_commit": "aeb1c3fc79999918e65020782df1532e52a613e7",
    49:       "fan_in": 6,
    50:       "fan_out": 1,
    51:       "evidence_refs": [
    52:         "evidence:itp-external:libitp:build:target"
    53:       ]
    54:     },
    55:     {
    56:       "node_id": "itp-external:libtupi",
    57:       "library_id": "itp-external",
    58:       "root_commit": "aeb1c3fc79999918e65020782df1532e52a613e7",
    59:       "fan_in": 6,
    60:       "fan_out": 2,
    61:       "evidence_refs": [
    62:         "evidence:itp-external:libtupi:build:target"
    63:       ]
    64:     },
    65:     {
    66:       "node_id": "itp-external:libuitp_indexer",
    67:       "library_id": "itp-external",
    68:       "root_commit": "aeb1c3fc79999918e65020782df1532e52a613e7",
    69:       "fan_in": 2,
    70:       "fan_out": 6,
    71:       "evidence_refs": [
    72:         "evidence:itp-external:libuitp:build:target"
    73:       ]
    74:     },
    75:     {
    76:       "node_id": "itp-external:libxtplib_c",
    77:       "library_id": "itp-external",
    78:       "root_commit": "aeb1c3fc79999918e65020782df1532e52a613e7",
    79:       "fan_in": 3,
    80:       "fan_out": 1,
    81:       "evidence_refs": [
    82:         "evidence:itp-external:libxtp:build:target"
    83:       ]
    84:     },
    85:     {
    86:       "node_id": "itp-external:sample-basic",
    87:       "library_id": "itp-external",
    88:       "root_commit": "aeb1c3fc79999918e65020782df1532e52a613e7",
    89:       "fan_in": 0,
    90:       "fan_out": 3,
    91:       "evidence_refs": [
    92:         "evidence:itp-external:samples:basic:link"
    93:       ]
    94:     },
    95:     {
    96:       "node_id": "itp-external:sample-index",
    97:       "library_id": "itp-external",
    98:       "root_commit": "aeb1c3fc79999918e65020782df1532e52a613e7",
    99:       "fan_in": 0,
   100:       "fan_out": 6,
   101:       "evidence_refs": [
   102:         "evidence:itp-external:samples:index:link"
   103:       ]
   104:     },
   105:     {
   106:       "node_id": "pyitp",
   107:       "library_id": "pyitp",
   108:       "root_commit": "d69dc55f3a55eb38c02ea7c54b1d0b349744ce01",
   109:       "fan_in": 0,
   110:       "fan_out": 0,
   111:       "evidence_refs": [
   112:         "evidence:pyitp:bindings:nanobind"
   113:       ]
   114:     },
   115:     {
   116:       "node_id": "sai_itp",
   117:       "library_id": "sai_itp",
   118:       "root_commit": "c68847ade5270e586db7718a68e78d6cb5ef7492",
   119:       "fan_in": 0,
   120:       "fan_out": 17,
   121:       "evidence_refs": [
   122:         "evidence:sai_itp:build:archive"
   123:       ]
   124:     },
   125:     {
   126:       "node_id": "templates",
   127:       "library_id": "templates",
   128:       "root_commit": "afe59b9320a94eeb9f6c72ab2594d5da451a83e8",
   129:       "fan_in": 0,
   130:       "fan_out": 20,
   131:       "evidence_refs": [
   132:         "evidence:templates:build:archive-rule"
   133:       ]
   134:     },
   135:     {
   136:       "node_id": "tupi",
   137:       "library_id": "tupi",
   138:       "root_commit": "0647f4acf044c922930405d6af5f5a3162eb5ec5",
   139:       "fan_in": 17,
   140:       "fan_out": 3,
   141:       "evidence_refs": [
   142:         "evidence:tupi:build-static-library"
   143:       ]
   144:     },
   145:     {
   146:       "node_id": "uitp_indexer",
   147:       "library_id": "uitp_indexer",
   148:       "root_commit": "cd7c4b517a8d04e3663bd41b4101f3a97648b18c",
   149:       "fan_in": 9,
   150:       "fan_out": 9,
   151:       "evidence_refs": [
   152:         "evidence:uitp_indexer:build-lib-target"
   153:       ]
   154:     },
   155:     {
   156:       "node_id": "uitp_indexer:legacy-tests",
   157:       "library_id": "uitp_indexer",
   158:       "root_commit": "cd7c4b517a8d04e3663bd41b4101f3a97648b18c",
   159:       "fan_in": 0,
   160:       "fan_out": 1,
   161:       "evidence_refs": [
   162:         "evidence:uitp_indexer:test-legacy-basegeof"
   163:       ]
   164:     },
   165:     {
   166:       "node_id": "xtplib_c",
   167:       "library_id": "xtplib_c",
   168:       "root_commit": "80a00b0b99671d69c99a6fe25c9c08e3b3ba7bad",
   169:       "fan_in": 11,
   170:       "fan_out": 1,
   171:       "evidence_refs": [
   172:         "evidence:xtplib_c:build-root"
   173:       ]
   174:     },
   175:     {
   176:       "node_id": "external:adaptador_itp",
   177:       "library_id": "adaptador_itp",
   178:       "root_commit": "a6e64220c79c7dae8a537f6f750a6a058b89a137",
   179:       "fan_in": 5,
   180:       "fan_out": 0,
   181:       "evidence_refs": [
   182:         "evidence:sai_itp:build:web-libs"
   183:       ]
   184:     },
   185:     {
   186:       "node_id": "external:basegeof",
   187:       "library_id": "basegeof",
   188:       "root_commit": "9ab88f560089560f374d75fdbf224946b4a75284",
   189:       "fan_in": 6,
   190:       "fan_out": 0,
   191:       "evidence_refs": [
   192:         "evidence:templates:dep:bsg"
   193:       ]
   194:     },
   195:     {
   196:       "node_id": "external:grid",
   197:       "library_id": "grid",
   198:       "root_commit": "a93ea98a609b179cfb9978c2b0a207f7391382fa",
   199:       "fan_in": 11,
   200:       "fan_out": 0,
   201:       "evidence_refs": [
   202:         "evidence:templates:dep:grid-include"
   203:       ]
   204:     },
   205:     {
   206:       "node_id": "external:libengine",
   207:       "library_id": "libengine",
   208:       "root_commit": "70106f977e82542e36fdc10140e3d0d2fb6634ab",
   209:       "fan_in": 3,
   210:       "fan_out": 0,
   211:       "evidence_refs": [
   212:         "evidence:templates:dep:libengine-include"
   213:       ]
   214:     },
   215:     {
   216:       "node_id": "external:cctools-workqueue",
   217:       "library_id": "cctools-7.4",
   218:       "root_commit": "332d4b7fe9df8bc583e2fac3e3e77b2fcb421881",
   219:       "fan_in": 2,
   220:       "fan_out": 0,
   221:       "evidence_refs": [
   222:         "evidence:templates:dep:workqueue-header"
   223:       ]
   224:     },
   225:     {
   226:       "node_id": "templates:cli11-vendored",
   227:       "library_id": "templates",
   228:       "root_commit": "afe59b9320a94eeb9f6c72ab2594d5da451a83e8",
   229:       "fan_in": 1,
   230:       "fan_out": 0,
   231:       "evidence_refs": [
   232:         "evidence:templates:dep:cli11"
   233:       ]
   234:     },
   235:     {
   236:       "node_id": "itp:khash-vendored",
   237:       "library_id": "itp",
   238:       "root_commit": "2823a4759a1c3893adab361cddce7b6213d3019e",
   239:       "fan_in": 1,
   240:       "fan_out": 0,
   241:       "evidence_refs": [
   242:         "evidence:dependency:itp:khash-include"
   243:       ]
   244:     },
   245:     {
   246:       "node_id": "xtplib_c:sglib-vendored",
   247:       "library_id": "xtplib_c",
   248:       "root_commit": "80a00b0b99671d69c99a6fe25c9c08e3b3ba7bad",
   249:       "fan_in": 1,
   250:       "fan_out": 0,
   251:       "evidence_refs": [
   252:         "evidence:xtplib_c:sglib"
   253:       ]
   254:     },
   255:     {
   256:       "node_id": "itp-external:khash-vendored",
   257:       "library_id": "itp-external",
   258:       "root_commit": "aeb1c3fc79999918e65020782df1532e52a613e7",
   259:       "fan_in": 1,
   260:       "fan_out": 0,
   261:       "evidence_refs": [
   262:         "evidence:itp-external:libitp:third-party:khash-license"
   263:       ]
   264:     },
   265:     {
   266:       "node_id": "itp-external:sglib-vendored",
   267:       "library_id": "itp-external",
   268:       "root_commit": "aeb1c3fc79999918e65020782df1532e52a613e7",
   269:       "fan_in": 1,
   270:       "fan_out": 0,
   271:       "evidence_refs": [
   272:         "evidence:itp-external:libxtp:third-party:sglib-license"
   273:       ]
   274:     }
   275:   ],
   276:   "edges": [
   277:     {
   278:       "edge_id": "ent_geovation_sai_geovation:ent>tupi:include",
   279:       "consumer": "ent_geovation_sai_geovation:ent",
   280:       "provider": "tupi",
   281:       "kind": "include",
   282:       "scope": "internal",
   283:       "evidence_refs": [
   284:         "evidence:dependency:geovation-ent:tupi-include"
   285:       ]
   286:     },
   287:     {
   288:       "edge_id": "ent_geovation_sai_geovation:ent>tupi:symbol",
   289:       "consumer": "ent_geovation_sai_geovation:ent",
   290:       "provider": "tupi",
   291:       "kind": "symbol",
   292:       "scope": "internal",
   293:       "evidence_refs": [
   294:         "evidence:geovation:ent:data-init"
   295:       ]
   296:     },
   297:     {
   298:       "edge_id": "ent_geovation_sai_geovation:ent>tupi:link",
   299:       "consumer": "ent_geovation_sai_geovation:ent",
   300:       "provider": "tupi",
   301:       "kind": "link",
   302:       "scope": "internal",
   303:       "evidence_refs": [
   304:         "evidence:geovation:ent:link-core"
   305:       ]
   306:     },
   307:     {
   308:       "edge_id": "ent_geovation_sai_geovation:ent>itp:link",
   309:       "consumer": "ent_geovation_sai_geovation:ent",
   310:       "provider": "itp",
   311:       "kind": "link",
   312:       "scope": "internal",
   313:       "evidence_refs": [
   314:         "evidence:geovation:ent:link-core"
   315:       ]
   316:     },
   317:     {
   318:       "edge_id": "ent_geovation_sai_geovation:ent>external:grid:include",
   319:       "consumer": "ent_geovation_sai_geovation:ent",
   320:       "provider": "external:grid",
   321:       "kind": "include",
   322:       "scope": "external",
   323:       "evidence_refs": [
   324:         "evidence:geovation:ent:include-grid"
   325:       ]
   326:     },
   327:     {
   328:       "edge_id": "ent_geovation_sai_geovation:ent>external:grid:symbol",
   329:       "consumer": "ent_geovation_sai_geovation:ent",
   330:       "provider": "external:grid",
   331:       "kind": "symbol",
   332:       "scope": "external",
   333:       "evidence_refs": [
   334:         "evidence:geovation:ent:grid-read",
   335:         "evidence:dependency:grid:le-geovation-def"
   336:       ]
   337:     },
   338:     {
   339:       "edge_id": "ent_geovation_sai_geovation:ent>external:grid:link",
   340:       "consumer": "ent_geovation_sai_geovation:ent",
   341:       "provider": "external:grid",
   342:       "kind": "link",
   343:       "scope": "external",
   344:       "evidence_refs": [
   345:         "evidence:geovation:ent:link-core"
   346:       ]
   347:     },
   348:     {
   349:       "edge_id": "ent_geovation_sai_geovation:ent>external:basegeof:link",
   350:       "consumer": "ent_geovation_sai_geovation:ent",
   351:       "provider": "external:basegeof",
   352:       "kind": "link",
   353:       "scope": "external",
   354:       "evidence_refs": [
   355:         "evidence:geovation:ent:link-core"
   356:       ]
   357:     },
   358:     {
   359:       "edge_id": "ent_geovation_sai_geovation:ent>xtplib_c:link",
   360:       "consumer": "ent_geovation_sai_geovation:ent",
   361:       "provider": "xtplib_c",
   362:       "kind": "link",
   363:       "scope": "internal",
   364:       "evidence_refs": [
   365:         "evidence:geovation:ent:link-core"
   366:       ]
   367:     },
   368:     {
   369:       "edge_id": "ent_geovation_sai_geovation:sai>tupi:include",
   370:       "consumer": "ent_geovation_sai_geovation:sai",
   371:       "provider": "tupi",
   372:       "kind": "include",
   373:       "scope": "internal",
   374:       "evidence_refs": [
   375:         "evidence:dependency:geovation-sai:tupi-include"
   376:       ]
   377:     },
   378:     {
   379:       "edge_id": "ent_geovation_sai_geovation:sai>tupi:symbol",
   380:       "consumer": "ent_geovation_sai_geovation:sai",
   381:       "provider": "tupi",
   382:       "kind": "symbol",
   383:       "scope": "internal",
   384:       "evidence_refs": [
   385:         "evidence:geovation:sai:read-batch"
   386:       ]
   387:     },
   388:     {
   389:       "edge_id": "ent_geovation_sai_geovation:sai>tupi:link",
   390:       "consumer": "ent_geovation_sai_geovation:sai",
   391:       "provider": "tupi",
   392:       "kind": "link",
   393:       "scope": "internal",
   394:       "evidence_refs": [
   395:         "evidence:geovation:sai:link-core"
   396:       ]
   397:     },
   398:     {
   399:       "edge_id": "ent_geovation_sai_geovation:sai>itp:link",
   400:       "consumer": "ent_geovation_sai_geovation:sai",
   401:       "provider": "itp",
   402:       "kind": "link",
   403:       "scope": "internal",
   404:       "evidence_refs": [
   405:         "evidence:geovation:sai:link-core"
   406:       ]
   407:     },
   408:     {
   409:       "edge_id": "ent_geovation_sai_geovation:sai>external:basegeof:link",
   410:       "consumer": "ent_geovation_sai_geovation:sai",
   411:       "provider": "external:basegeof",
   412:       "kind": "link",
   413:       "scope": "external",
   414:       "evidence_refs": [
   415:         "evidence:geovation:sai:link-core"
   416:       ]
   417:     },
   418:     {
   419:       "edge_id": "ent_itp>tupi:include",
   420:       "consumer": "ent_itp",
   421:       "provider": "tupi",
   422:       "kind": "include",
   423:       "scope": "internal",
   424:       "evidence_refs": [
   425:         "evidence:ent_itp:grid:tupi-include"
   426:       ]
   427:     },
   428:     {
   429:       "edge_id": "ent_itp>tupi:symbol",
   430:       "consumer": "ent_itp",
   431:       "provider": "tupi",
   432:       "kind": "symbol",
   433:       "scope": "internal",
   434:       "evidence_refs": [
   435:         "evidence:ent_itp:flow:input"
   436:       ]
   437:     },
   438:     {
   439:       "edge_id": "ent_itp>tupi:link",
   440:       "consumer": "ent_itp",
   441:       "provider": "tupi",
   442:       "kind": "link",
   443:       "scope": "internal",
   444:       "evidence_refs": [
   445:         "evidence:ent_itp:build:web-libs"
   446:       ]
   447:     },
   448:     {
   449:       "edge_id": "ent_itp>uitp_indexer:include",
   450:       "consumer": "ent_itp",
   451:       "provider": "uitp_indexer",
   452:       "kind": "include",
   453:       "scope": "internal",
   454:       "evidence_refs": [
   455:         "evidence:dependency:ent_itp:uitp-include"
   456:       ]
   457:     },
   458:     {
   459:       "edge_id": "ent_itp>uitp_indexer:symbol",
   460:       "consumer": "ent_itp",
   461:       "provider": "uitp_indexer",
   462:       "kind": "symbol",
   463:       "scope": "internal",
   464:       "evidence_refs": [
   465:         "evidence:ent_itp:index:init",
   466:         "evidence:dependency:uitp:indexer-init-def"
   467:       ]
   468:     },
   469:     {
   470:       "edge_id": "ent_itp>uitp_indexer:link",
   471:       "consumer": "ent_itp",
   472:       "provider": "uitp_indexer",
   473:       "kind": "link",
   474:       "scope": "internal",
   475:       "evidence_refs": [
   476:         "evidence:ent_itp:build:web-libs"
   477:       ]
   478:     },
   479:     {
   480:       "edge_id": "ent_itp>xtplib_c:include",
   481:       "consumer": "ent_itp",
   482:       "provider": "xtplib_c",
   483:       "kind": "include",
   484:       "scope": "internal",
   485:       "evidence_refs": [
   486:         "evidence:dependency:ent_itp:xtp-include"
   487:       ]
   488:     },
   489:     {
   490:       "edge_id": "ent_itp>xtplib_c:symbol",
   491:       "consumer": "ent_itp",
   492:       "provider": "xtplib_c",
   493:       "kind": "symbol",
   494:       "scope": "internal",
   495:       "evidence_refs": [
   496:         "evidence:dependency:ent_itp:layout-symbol",
   497:         "evidence:ent_itp:spill:global",
   498:         "evidence:dependency:xtp:open-def"
   499:       ]
   500:     },
   501:     {
   502:       "edge_id": "ent_itp>xtplib_c:link",
   503:       "consumer": "ent_itp",
   504:       "provider": "xtplib_c",
   505:       "kind": "link",
   506:       "scope": "internal",
   507:       "evidence_refs": [
   508:         "evidence:ent_itp:build:web-libs"
   509:       ]
   510:     },
   511:     {
   512:       "edge_id": "ent_itp>itp:link",
   513:       "consumer": "ent_itp",
   514:       "provider": "itp",
   515:       "kind": "link",
   516:       "scope": "internal",
   517:       "evidence_refs": [
   518:         "evidence:ent_itp:build:web-libs"
   519:       ]
   520:     },
   521:     {
   522:       "edge_id": "ent_itp>external:grid:include",
   523:       "consumer": "ent_itp",
   524:       "provider": "external:grid",
   525:       "kind": "include",
   526:       "scope": "external",
   527:       "evidence_refs": [
   528:         "evidence:ent_itp:grid:grid-include"
   529:       ]
   530:     },
   531:     {
   532:       "edge_id": "ent_itp>external:grid:symbol",
   533:       "consumer": "ent_itp",
   534:       "provider": "external:grid",
   535:       "kind": "symbol",
   536:       "scope": "external",
   537:       "evidence_refs": [
   538:         "evidence:dependency:ent_itp:grid-symbol",
   539:         "evidence:dependency:grid:azimute-def"
   540:       ]
   541:     },
   542:     {
   543:       "edge_id": "ent_itp>external:grid:link",
   544:       "consumer": "ent_itp",
   545:       "provider": "external:grid",
   546:       "kind": "link",
   547:       "scope": "external",
   548:       "evidence_refs": [
   549:         "evidence:ent_itp:build:web-libs"
   550:       ]
   551:     },
   552:     {
   553:       "edge_id": "ent_itp>external:basegeof:link",
   554:       "consumer": "ent_itp",
   555:       "provider": "external:basegeof",
   556:       "kind": "link",
   557:       "scope": "external",
   558:       "evidence_refs": [
   559:         "evidence:ent_itp:build:web-libs"
   560:       ]
   561:     },
   562:     {
   563:       "edge_id": "sai_itp>tupi:include",
   564:       "consumer": "sai_itp",
   565:       "provider": "tupi",
   566:       "kind": "include",
   567:       "scope": "internal",
   568:       "evidence_refs": [
   569:         "evidence:sai_itp:public:tupi-include"
   570:       ]
   571:     },
   572:     {
   573:       "edge_id": "sai_itp>tupi:symbol",
   574:       "consumer": "sai_itp",
   575:       "provider": "tupi",
   576:       "kind": "symbol",
   577:       "scope": "internal",
   578:       "evidence_refs": [
   579:         "evidence:sai_itp:write"
   580:       ]
   581:     },
   582:     {
   583:       "edge_id": "sai_itp>tupi:link",
   584:       "consumer": "sai_itp",
   585:       "provider": "tupi",
   586:       "kind": "link",
   587:       "scope": "internal",
   588:       "evidence_refs": [
   589:         "evidence:sai_itp:build:web-libs",
   590:         "evidence:sai_itp:build:promax-libs"
   591:       ]
   592:     },
   593:     {
   594:       "edge_id": "sai_itp>uitp_indexer:include",
   595:       "consumer": "sai_itp",
   596:       "provider": "uitp_indexer",
   597:       "kind": "include",
   598:       "scope": "internal",
   599:       "evidence_refs": [
   600:         "evidence:sai_itp:public:uitp-include"
   601:       ]
   602:     },
   603:     {
   604:       "edge_id": "sai_itp>uitp_indexer:symbol",
   605:       "consumer": "sai_itp",
   606:       "provider": "uitp_indexer",
   607:       "kind": "symbol",
   608:       "scope": "internal",
   609:       "evidence_refs": [
   610:         "evidence:sai_itp:ctx:create",
   611:         "evidence:dependency:uitp:indexer-init-partition-def"
   612:       ]
   613:     },
   614:     {
   615:       "edge_id": "sai_itp>uitp_indexer:link",
   616:       "consumer": "sai_itp",
   617:       "provider": "uitp_indexer",
   618:       "kind": "link",
   619:       "scope": "internal",
   620:       "evidence_refs": [
   621:         "evidence:sai_itp:build:web-libs",
   622:         "evidence:sai_itp:build:promax-libs"
   623:       ]
   624:     },
   625:     {
   626:       "edge_id": "sai_itp>xtplib_c:include",
   627:       "consumer": "sai_itp",
   628:       "provider": "xtplib_c",
   629:       "kind": "include",
   630:       "scope": "internal",
   631:       "evidence_refs": [
   632:         "evidence:dependency:sai_itp:xtp-include"
   633:       ]
   634:     },
   635:     {
   636:       "edge_id": "sai_itp>xtplib_c:symbol",
   637:       "consumer": "sai_itp",
   638:       "provider": "xtplib_c",
   639:       "kind": "symbol",
   640:       "scope": "internal",
   641:       "evidence_refs": [
   642:         "evidence:sai_itp:layout",
   643:         "evidence:dependency:xtp:open-def"
   644:       ]
   645:     },
   646:     {
   647:       "edge_id": "sai_itp>xtplib_c:link",
   648:       "consumer": "sai_itp",
   649:       "provider": "xtplib_c",
   650:       "kind": "link",
   651:       "scope": "internal",
   652:       "evidence_refs": [
   653:         "evidence:sai_itp:build:web-libs",
   654:         "evidence:sai_itp:build:promax-libs"
   655:       ]
   656:     },
   657:     {
   658:       "edge_id": "sai_itp>itp:include",
   659:       "consumer": "sai_itp",
   660:       "provider": "itp",
   661:       "kind": "include",
   662:       "scope": "internal",
   663:       "evidence_refs": [
   664:         "evidence:sai_itp:web:itp-include",
   665:         "evidence:sai_itp:promax:itp-include"
   666:       ]
   667:     },
   668:     {
   669:       "edge_id": "sai_itp>itp:link",
   670:       "consumer": "sai_itp",
   671:       "provider": "itp",
   672:       "kind": "link",
   673:       "scope": "internal",
   674:       "evidence_refs": [
   675:         "evidence:sai_itp:build:web-libs",
   676:         "evidence:sai_itp:build:promax-libs"
   677:       ]
   678:     },
   679:     {
   680:       "edge_id": "sai_itp>external:adaptador_itp:include",
   681:       "consumer": "sai_itp",
   682:       "provider": "external:adaptador_itp",
   683:       "kind": "include",
   684:       "scope": "external",
   685:       "evidence_refs": [
   686:         "evidence:dependency:sai_itp:adaptador-include"
   687:       ]
   688:     },
   689:     {
   690:       "edge_id": "sai_itp>external:adaptador_itp:symbol",
   691:       "consumer": "sai_itp",
   692:       "provider": "external:adaptador_itp",
   693:       "kind": "symbol",
   694:       "scope": "external",
   695:       "evidence_refs": [
   696:         "evidence:dependency:sai_itp:adaptador-symbol",
   697:         "evidence:dependency:adaptador:fatal-def"
   698:       ]
   699:     },
   700:     {
   701:       "edge_id": "sai_itp>external:adaptador_itp:link",
   702:       "consumer": "sai_itp",
   703:       "provider": "external:adaptador_itp",
   704:       "kind": "link",
   705:       "scope": "external",
   706:       "evidence_refs": [
   707:         "evidence:sai_itp:build:web-libs",
   708:         "evidence:sai_itp:build:promax-libs"
   709:       ]
   710:     },
   711:     {
   712:       "edge_id": "sai_itp>external:grid:include",
   713:       "consumer": "sai_itp",
   714:       "provider": "external:grid",
   715:       "kind": "include",
   716:       "scope": "external",
   717:       "evidence_refs": [
   718:         "evidence:dependency:sai_itp:grid-include"
   719:       ]
   720:     },
   721:     {
   722:       "edge_id": "sai_itp>external:grid:link",
   723:       "consumer": "sai_itp",
   724:       "provider": "external:grid",
   725:       "kind": "link",
   726:       "scope": "external",
   727:       "evidence_refs": [
   728:         "evidence:sai_itp:build:web-libs",
   729:         "evidence:sai_itp:build:promax-libs"
   730:       ]
   731:     },
   732:     {
   733:       "edge_id": "sai_itp>external:basegeof:link",
   734:       "consumer": "sai_itp",
   735:       "provider": "external:basegeof",
   736:       "kind": "link",
   737:       "scope": "external",
   738:       "evidence_refs": [
   739:         "evidence:sai_itp:build:web-libs",
   740:         "evidence:sai_itp:build:promax-libs"
   741:       ]
   742:     },
   743:     {
   744:       "edge_id": "templates>tupi:include",
   745:       "consumer": "templates",
   746:       "provider": "tupi",
   747:       "kind": "include",
   748:       "scope": "internal",
   749:       "evidence_refs": [
   750:         "evidence:templates:dep:tupi-include"
   751:       ]
   752:     },
   753:     {
   754:       "edge_id": "templates>tupi:symbol",
   755:       "consumer": "templates",
   756:       "provider": "tupi",
   757:       "kind": "symbol",
   758:       "scope": "internal",
   759:       "evidence_refs": [
   760:         "evidence:templates:dep:tupi-symbol",
   761:         "evidence:dependency:tupi:open-write-def"
   762:       ]
   763:     },
   764:     {
   765:       "edge_id": "templates>itp:include",
   766:       "consumer": "templates",
   767:       "provider": "itp",
   768:       "kind": "include",
   769:       "scope": "internal",
   770:       "evidence_refs": [
   771:         "evidence:templates:dep:itp-include"
   772:       ]
   773:     },
   774:     {
   775:       "edge_id": "templates>itp:symbol",
   776:       "consumer": "templates",
   777:       "provider": "itp",
   778:       "kind": "symbol",
   779:       "scope": "internal",
   780:       "evidence_refs": [
   781:         "evidence:templates:dep:itp-symbol",
   782:         "evidence:dependency:itp:config-build-def"
   783:       ]
   784:     },
   785:     {
   786:       "edge_id": "templates>uitp_indexer:include",
   787:       "consumer": "templates",
   788:       "provider": "uitp_indexer",
   789:       "kind": "include",
   790:       "scope": "internal",
   791:       "evidence_refs": [
   792:         "evidence:templates:dep:indexer-include"
   793:       ]
   794:     },
   795:     {
   796:       "edge_id": "templates>uitp_indexer:symbol",
   797:       "consumer": "templates",
   798:       "provider": "uitp_indexer",
   799:       "kind": "symbol",
   800:       "scope": "internal",
   801:       "evidence_refs": [
   802:         "evidence:templates:dep:indexer-symbol",
   803:         "evidence:dependency:uitp:indexer-init-partition-def"
   804:       ]
   805:     },
   806:     {
   807:       "edge_id": "templates>uitp_indexer:link",
   808:       "consumer": "templates",
   809:       "provider": "uitp_indexer",
   810:       "kind": "link",
   811:       "scope": "internal",
   812:       "evidence_refs": [
   813:         "evidence:templates:build:pc-requires"
   814:       ]
   815:     },
   816:     {
   817:       "edge_id": "templates>xtplib_c:symbol",
   818:       "consumer": "templates",
   819:       "provider": "xtplib_c",
   820:       "kind": "symbol",
   821:       "scope": "internal",
   822:       "evidence_refs": [
   823:         "evidence:templates:dep:xtp-symbol",
   824:         "evidence:dependency:xtp:open-def"
   825:       ]
   826:     },
   827:     {
   828:       "edge_id": "templates>external:grid:include",
   829:       "consumer": "templates",
   830:       "provider": "external:grid",
   831:       "kind": "include",
   832:       "scope": "external",
   833:       "evidence_refs": [
   834:         "evidence:templates:dep:grid-include"
   835:       ]
   836:     },
   837:     {
   838:       "edge_id": "templates>external:grid:symbol",
   839:       "consumer": "templates",
   840:       "provider": "external:grid",
   841:       "kind": "symbol",
   842:       "scope": "external",
   843:       "evidence_refs": [
   844:         "evidence:templates:dep:grid-symbol",
   845:         "evidence:dependency:grid:le-grid-def"
   846:       ]
   847:     },
   848:     {
   849:       "edge_id": "templates>external:grid:link",
   850:       "consumer": "templates",
   851:       "provider": "external:grid",
   852:       "kind": "link",
   853:       "scope": "external",
   854:       "evidence_refs": [
   855:         "evidence:templates:build:pc-requires"
   856:       ]
   857:     },
   858:     {
   859:       "edge_id": "templates>external:libengine:include",
   860:       "consumer": "templates",
   861:       "provider": "external:libengine",
   862:       "kind": "include",
   863:       "scope": "external",
   864:       "evidence_refs": [
   865:         "evidence:templates:dep:libengine-include"
   866:       ]
   867:     },
   868:     {
   869:       "edge_id": "templates>external:libengine:symbol",
   870:       "consumer": "templates",
   871:       "provider": "external:libengine",
   872:       "kind": "symbol",
   873:       "scope": "external",
   874:       "evidence_refs": [
   875:         "evidence:templates:dep:libengine-create",
   876:         "evidence:dependency:libengine:create-def"
   877:       ]
   878:     },
   879:     {
   880:       "edge_id": "templates>external:libengine:link",
   881:       "consumer": "templates",
   882:       "provider": "external:libengine",
   883:       "kind": "link",
   884:       "scope": "external",
   885:       "evidence_refs": [
   886:         "evidence:templates:build:pc-requires"
   887:       ]
   888:     },
   889:     {
   890:       "edge_id": "templates>external:cctools-workqueue:include",
   891:       "consumer": "templates",
   892:       "provider": "external:cctools-workqueue",
   893:       "kind": "include",
   894:       "scope": "external",
   895:       "evidence_refs": [
   896:         "evidence:templates:dep:workqueue-header"
   897:       ]
   898:     },
   899:     {
   900:       "edge_id": "templates>external:cctools-workqueue:symbol",
   901:       "consumer": "templates",
   902:       "provider": "external:cctools-workqueue",
   903:       "kind": "symbol",
   904:       "scope": "external",
   905:       "evidence_refs": [
   906:         "evidence:templates:dep:workqueue-create",
   907:         "evidence:dependency:cctools:work-queue-create-def"
   908:       ]
   909:     },
   910:     {
   911:       "edge_id": "templates>external:basegeof:link",
   912:       "consumer": "templates",
   913:       "provider": "external:basegeof",
   914:       "kind": "link",
   915:       "scope": "external",
   916:       "evidence_refs": [
   917:         "evidence:templates:build:pc-requires"
   918:       ]
   919:     },
   920:     {
   921:       "edge_id": "templates>external:adaptador_itp:include",
   922:       "consumer": "templates",
   923:       "provider": "external:adaptador_itp",
   924:       "kind": "include",
   925:       "scope": "external",
   926:       "evidence_refs": [
   927:         "evidence:dependency:templates:adaptador-include"
   928:       ]
   929:     },
   930:     {
   931:       "edge_id": "templates>external:adaptador_itp:link",
   932:       "consumer": "templates",
   933:       "provider": "external:adaptador_itp",
   934:       "kind": "link",
   935:       "scope": "external",
   936:       "evidence_refs": [
   937:         "evidence:templates:build:pc-requires"
   938:       ]
   939:     },
   940:     {
   941:       "edge_id": "templates>templates:cli11-vendored:include",
   942:       "consumer": "templates",
   943:       "provider": "templates:cli11-vendored",
   944:       "kind": "include",
   945:       "scope": "external",
   946:       "evidence_refs": [
   947:         "evidence:templates:dep:cli11"
   948:       ]
   949:     },
   950:     {
   951:       "edge_id": "tupi>itp:include",
   952:       "consumer": "tupi",
   953:       "provider": "itp",
   954:       "kind": "include",
   955:       "scope": "internal",
   956:       "evidence_refs": [
   957:         "evidence:tupi:itp-public-includes"
   958:       ]
   959:     },
   960:     {
   961:       "edge_id": "tupi>itp:link",
   962:       "consumer": "tupi",
   963:       "provider": "itp",
   964:       "kind": "link",
   965:       "scope": "internal",
   966:       "evidence_refs": [
   967:         "evidence:tupi:itp-link-target"
   968:       ]
   969:     },
   970:     {
   971:       "edge_id": "tupi>itp:symbol",
   972:       "consumer": "tupi",
   973:       "provider": "itp",
   974:       "kind": "symbol",
   975:       "scope": "internal",
   976:       "evidence_refs": [
   977:         "evidence:tupi:io-open-impl",
   978:         "evidence:tupi:word-direct-forward"
   979:       ]
   980:     },
   981:     {
   982:       "edge_id": "uitp_indexer>itp:include",
   983:       "consumer": "uitp_indexer",
   984:       "provider": "itp",
   985:       "kind": "include",
   986:       "scope": "internal",
   987:       "evidence_refs": [
   988:         "evidence:dependency:uitp:itp-include"
   989:       ]
   990:     },
   991:     {
   992:       "edge_id": "uitp_indexer>itp:link",
   993:       "consumer": "uitp_indexer",
   994:       "provider": "itp",
   995:       "kind": "link",
   996:       "scope": "internal",
   997:       "evidence_refs": [
   998:         "evidence:uitp_indexer:build-links"
   999:       ]
  1000:     },
  1001:     {
  1002:       "edge_id": "uitp_indexer>itp:symbol",
  1003:       "consumer": "uitp_indexer",
  1004:       "provider": "itp",
  1005:       "kind": "symbol",
  1006:       "scope": "internal",
  1007:       "evidence_refs": [
  1008:         "evidence:dependency:uitp:itp-symbol",
  1009:         "evidence:dependency:itp:value-to-double-def"
  1010:       ]
  1011:     },
  1012:     {
  1013:       "edge_id": "uitp_indexer>tupi:include",
  1014:       "consumer": "uitp_indexer",
  1015:       "provider": "tupi",
  1016:       "kind": "include",
  1017:       "scope": "internal",
  1018:       "evidence_refs": [
  1019:         "evidence:dependency:uitp:tupi-include"
  1020:       ]
  1021:     },
  1022:     {
  1023:       "edge_id": "uitp_indexer>tupi:link",
  1024:       "consumer": "uitp_indexer",
  1025:       "provider": "tupi",
  1026:       "kind": "link",
  1027:       "scope": "internal",
  1028:       "evidence_refs": [
  1029:         "evidence:uitp_indexer:build-links"
  1030:       ]
  1031:     },
  1032:     {
  1033:       "edge_id": "uitp_indexer>tupi:symbol",
  1034:       "consumer": "uitp_indexer",
  1035:       "provider": "tupi",
  1036:       "kind": "symbol",
  1037:       "scope": "internal",
  1038:       "evidence_refs": [
  1039:         "evidence:uitp_indexer:serial-record-position",
  1040:         "evidence:dependency:tupi:get-num-reg-part-def"
  1041:       ]
  1042:     },
  1043:     {
  1044:       "edge_id": "uitp_indexer>xtplib_c:include",
  1045:       "consumer": "uitp_indexer",
  1046:       "provider": "xtplib_c",
  1047:       "kind": "include",
  1048:       "scope": "internal",
  1049:       "evidence_refs": [
  1050:         "evidence:dependency:uitp:xtp-include"
  1051:       ]
  1052:     },
  1053:     {
  1054:       "edge_id": "uitp_indexer>xtplib_c:link",
  1055:       "consumer": "uitp_indexer",
  1056:       "provider": "xtplib_c",
  1057:       "kind": "link",
  1058:       "scope": "internal",
  1059:       "evidence_refs": [
  1060:         "evidence:uitp_indexer:build-links"
  1061:       ]
  1062:     },
  1063:     {
  1064:       "edge_id": "uitp_indexer>xtplib_c:symbol",
  1065:       "consumer": "uitp_indexer",
  1066:       "provider": "xtplib_c",
  1067:       "kind": "symbol",
  1068:       "scope": "internal",
  1069:       "evidence_refs": [
  1070:         "evidence:uitp_indexer:iterator-open-words",
  1071:         "evidence:dependency:xtp:read-open-words-def"
  1072:       ]
  1073:     },
  1074:     {
  1075:       "edge_id": "uitp_indexer:legacy-tests>external:basegeof:link",
  1076:       "consumer": "uitp_indexer:legacy-tests",
  1077:       "provider": "external:basegeof",
  1078:       "kind": "link",
  1079:       "scope": "external",
  1080:       "evidence_refs": [
  1081:         "evidence:uitp_indexer:test-legacy-basegeof"
  1082:       ]
  1083:     },
  1084:     {
  1085:       "edge_id": "itp>itp:khash-vendored:include",
  1086:       "consumer": "itp",
  1087:       "provider": "itp:khash-vendored",
  1088:       "kind": "include",
  1089:       "scope": "external",
  1090:       "evidence_refs": [
  1091:         "evidence:dependency:itp:khash-include"
  1092:       ]
  1093:     },
  1094:     {
  1095:       "edge_id": "xtplib_c>xtplib_c:sglib-vendored:include",
  1096:       "consumer": "xtplib_c",
  1097:       "provider": "xtplib_c:sglib-vendored",
  1098:       "kind": "include",
  1099:       "scope": "external",
  1100:       "evidence_refs": [
  1101:         "evidence:dependency:xtp:sglib-include",
  1102:         "evidence:xtplib_c:sglib"
  1103:       ]
  1104:     },
  1105:     {
  1106:       "edge_id": "itp-external:libtupi>itp-external:libitp:include",
  1107:       "consumer": "itp-external:libtupi",
  1108:       "provider": "itp-external:libitp",
  1109:       "kind": "include",
  1110:       "scope": "external",
  1111:       "evidence_refs": [
  1112:         "evidence:itp-external:libtupi:dependency:itp-include"
  1113:       ]
  1114:     },
  1115:     {
  1116:       "edge_id": "itp-external:libtupi>itp-external:libitp:symbol",
  1117:       "consumer": "itp-external:libtupi",
  1118:       "provider": "itp-external:libitp",
  1119:       "kind": "symbol",
  1120:       "scope": "external",
  1121:       "evidence_refs": [
  1122:         "evidence:itp-external:libtupi:data:descriptor-free"
  1123:       ]
  1124:     },
  1125:     {
  1126:       "edge_id": "itp-external:libuitp_indexer>itp-external:libtupi:include",
  1127:       "consumer": "itp-external:libuitp_indexer",
  1128:       "provider": "itp-external:libtupi",
  1129:       "kind": "include",
  1130:       "scope": "external",
  1131:       "evidence_refs": [
  1132:         "evidence:itp-external:libuitp:dependency:tupi-include"
  1133:       ]
  1134:     },
  1135:     {
  1136:       "edge_id": "itp-external:libuitp_indexer>itp-external:libtupi:symbol",
  1137:       "consumer": "itp-external:libuitp_indexer",
  1138:       "provider": "itp-external:libtupi",
  1139:       "kind": "symbol",
  1140:       "scope": "external",
  1141:       "evidence_refs": [
  1142:         "evidence:itp-external:libuitp:dependency:tupi-symbol"
  1143:       ]
  1144:     },
  1145:     {
  1146:       "edge_id": "itp-external:libuitp_indexer>itp-external:libitp:include",
  1147:       "consumer": "itp-external:libuitp_indexer",
  1148:       "provider": "itp-external:libitp",
  1149:       "kind": "include",
  1150:       "scope": "external",
  1151:       "evidence_refs": [
  1152:         "evidence:itp-external:libuitp:dependency:itp-include"
  1153:       ]
  1154:     },
  1155:     {
  1156:       "edge_id": "itp-external:libuitp_indexer>itp-external:libitp:symbol",
  1157:       "consumer": "itp-external:libuitp_indexer",
  1158:       "provider": "itp-external:libitp",
  1159:       "kind": "symbol",
  1160:       "scope": "external",
  1161:       "evidence_refs": [
  1162:         "evidence:itp-external:libuitp:dependency:itp-symbol"
  1163:       ]
  1164:     },
  1165:     {
  1166:       "edge_id": "itp-external:libuitp_indexer>itp-external:libxtplib_c:include",
  1167:       "consumer": "itp-external:libuitp_indexer",
  1168:       "provider": "itp-external:libxtplib_c",
  1169:       "kind": "include",
  1170:       "scope": "external",
  1171:       "evidence_refs": [
  1172:         "evidence:itp-external:libuitp:dependency:xtp-include"
  1173:       ]
  1174:     },
  1175:     {
  1176:       "edge_id": "itp-external:libuitp_indexer>itp-external:libxtplib_c:symbol",
  1177:       "consumer": "itp-external:libuitp_indexer",
  1178:       "provider": "itp-external:libxtplib_c",
  1179:       "kind": "symbol",
  1180:       "scope": "external",
  1181:       "evidence_refs": [
  1182:         "evidence:itp-external:libuitp:dependency:xtp-symbol"
  1183:       ]
  1184:     },
  1185:     {
  1186:       "edge_id": "itp-external:sample-basic>itp-external:libtupi:include",
  1187:       "consumer": "itp-external:sample-basic",
  1188:       "provider": "itp-external:libtupi",
  1189:       "kind": "include",
  1190:       "scope": "external",
  1191:       "evidence_refs": [
  1192:         "evidence:itp-external:samples:basic:includes"
  1193:       ]
  1194:     },
  1195:     {
  1196:       "edge_id": "itp-external:sample-basic>itp-external:libtupi:link",
  1197:       "consumer": "itp-external:sample-basic",
  1198:       "provider": "itp-external:libtupi",
  1199:       "kind": "link",
  1200:       "scope": "external",
  1201:       "evidence_refs": [
  1202:         "evidence:itp-external:samples:basic:link"
  1203:       ]
  1204:     },
  1205:     {
  1206:       "edge_id": "itp-external:sample-basic>itp-external:libitp:link",
  1207:       "consumer": "itp-external:sample-basic",
  1208:       "provider": "itp-external:libitp",
  1209:       "kind": "link",
  1210:       "scope": "external",
  1211:       "evidence_refs": [
  1212:         "evidence:itp-external:samples:basic:link"
  1213:       ]
  1214:     },
  1215:     {
  1216:       "edge_id": "itp-external:sample-index>itp-external:libtupi:include",
  1217:       "consumer": "itp-external:sample-index",
  1218:       "provider": "itp-external:libtupi",
  1219:       "kind": "include",
  1220:       "scope": "external",
  1221:       "evidence_refs": [
  1222:         "evidence:itp-external:samples:index:includes"
  1223:       ]
  1224:     },
  1225:     {
  1226:       "edge_id": "itp-external:sample-index>itp-external:libuitp_indexer:include",
  1227:       "consumer": "itp-external:sample-index",
  1228:       "provider": "itp-external:libuitp_indexer",
  1229:       "kind": "include",
  1230:       "scope": "external",
  1231:       "evidence_refs": [
  1232:         "evidence:dependency:external-sample:uitp-include"
  1233:       ]
  1234:     },
  1235:     {
  1236:       "edge_id": "itp-external:sample-index>itp-external:libtupi:link",
  1237:       "consumer": "itp-external:sample-index",
  1238:       "provider": "itp-external:libtupi",
  1239:       "kind": "link",
  1240:       "scope": "external",
  1241:       "evidence_refs": [
  1242:         "evidence:itp-external:samples:index:link"
  1243:       ]
  1244:     },
  1245:     {
  1246:       "edge_id": "itp-external:sample-index>itp-external:libitp:link",
  1247:       "consumer": "itp-external:sample-index",
  1248:       "provider": "itp-external:libitp",
  1249:       "kind": "link",
  1250:       "scope": "external",
  1251:       "evidence_refs": [
  1252:         "evidence:itp-external:samples:index:link"
  1253:       ]
  1254:     },
  1255:     {
  1256:       "edge_id": "itp-external:sample-index>itp-external:libuitp_indexer:link",
  1257:       "consumer": "itp-external:sample-index",
  1258:       "provider": "itp-external:libuitp_indexer",
  1259:       "kind": "link",
  1260:       "scope": "external",
  1261:       "evidence_refs": [
  1262:         "evidence:itp-external:samples:index:link"
  1263:       ]
  1264:     },
  1265:     {
  1266:       "edge_id": "itp-external:sample-index>itp-external:libxtplib_c:link",
  1267:       "consumer": "itp-external:sample-index",
  1268:       "provider": "itp-external:libxtplib_c",
  1269:       "kind": "link",
  1270:       "scope": "external",
  1271:       "evidence_refs": [
  1272:         "evidence:itp-external:samples:index:link"
  1273:       ]
  1274:     },
  1275:     {
  1276:       "edge_id": "itp-external:libitp>itp-external:khash-vendored:include",
  1277:       "consumer": "itp-external:libitp",
  1278:       "provider": "itp-external:khash-vendored",
  1279:       "kind": "include",
  1280:       "scope": "external",
  1281:       "evidence_refs": [
  1282:         "evidence:itp-external:libitp:descriptor:khash",
  1283:         "evidence:itp-external:libitp:third-party:khash-license"
  1284:       ]
  1285:     },
  1286:     {
  1287:       "edge_id": "itp-external:libxtplib_c>itp-external:sglib-vendored:include",
  1288:       "consumer": "itp-external:libxtplib_c",
  1289:       "provider": "itp-external:sglib-vendored",
  1290:       "kind": "include",
  1291:       "scope": "external",
  1292:       "evidence_refs": [
  1293:         "evidence:itp-external:libxtp:third-party:sglib-include",
  1294:         "evidence:itp-external:libxtp:third-party:sglib-license"
  1295:       ]
  1296:     }
  1297:   ],
  1298:   "layers": [
  1299:     [
  1300:       "ent_geovation_sai_geovation:ent",
  1301:       "ent_geovation_sai_geovation:sai",
  1302:       "ent_itp",
  1303:       "itp-external:sample-basic",
  1304:       "itp-external:sample-index",
  1305:       "pyitp",
  1306:       "sai_itp",
  1307:       "templates",
  1308:       "uitp_indexer:legacy-tests"
  1309:     ],
  1310:     [
  1311:       "external:adaptador_itp",
  1312:       "external:basegeof",
  1313:       "external:cctools-workqueue",
  1314:       "external:grid",
  1315:       "external:libengine",
  1316:       "itp-external:libuitp_indexer",
  1317:       "templates:cli11-vendored",
  1318:       "uitp_indexer"
  1319:     ],
  1320:     [
  1321:       "itp-external:libtupi",
  1322:       "itp-external:libxtplib_c",
  1323:       "tupi",
  1324:       "xtplib_c"
  1325:     ],
  1326:     [
  1327:       "itp",
  1328:       "itp-external:libitp",
  1329:       "itp-external:sglib-vendored",
  1330:       "xtplib_c:sglib-vendored"
  1331:     ],
  1332:     [
  1333:       "itp-external:khash-vendored",
  1334:       "itp:khash-vendored"
  1335:     ]
  1336:   ],
  1337:   "cycles": []
  1338: }
````

## Assembly manifest global — integral

**FONTE INTEGRAL, JSON RESSERIALIZADO SEM ALTERAR DADOS:** `/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/baseline-v1/map/assembly-manifest.json`  
**SHA-256 do arquivo original:** `651e636eeb84024a226e223cc2c8e7967ea82cd6384a123fc9aa019978a241d0`  
A whitespace foi compactada para caber no dossiê; nenhum membro, valor ou ordem de array foi removido. Use JSON Pointer para localização.

````json
{"contract_version":"1","version":"v1","topological_order":["owner-decisions","library-inventory","inventory-report","library-maps","library-map-guides","public-api-catalog","state-ownership-analysis","dependency-graph","architecture-diagrams","consolidated-map","evidence-report","evidence-guide","evidence-results","assembly-manifest","independent-review","open-notes","notes-status","review-result","acceptance-record"],"entries":[{"artifact":"library-inventory","path":"inventario/bibliotecas.json","position_key":"v1:library-inventory","inputs":[{"path":"02-canon.json","sha256":"5f659c20cb085231e6400b15f1ec51a65e03543f4924110fd0a02aeeeb99cead"},{"path":"05-contracts/library-inventory.schema.json","sha256":"f841a0f9e7c53950541b78cf91aad6d6198d851c11dcfcc00970037a9bfb24cb"},{"path":"state/owner-decisions.jsonl","sha256":"cf2b104d3df0c7322f595ae0a85618643d0f7845ce430f95968b7af4052cdee3"}],"output_sha256":"eefe69eb6e31be9e1b12451052f177c427df6b61e6bb49c7fdbf86d71b470ebd","status":"stale"},{"artifact":"inventory-report","path":"inventario/README.md","position_key":"v1:inventory-report","inputs":[{"path":"../mapeamento/v1/inventario/bibliotecas.json","sha256":"eefe69eb6e31be9e1b12451052f177c427df6b61e6bb49c7fdbf86d71b470ebd"},{"path":"02-canon.json","sha256":"5f659c20cb085231e6400b15f1ec51a65e03543f4924110fd0a02aeeeb99cead"}],"output_sha256":"d34bf2834f8f5f00dfe46bb96a090316ff60447265c07f88c895cc5b4c2fa3b8","status":"stale"},{"artifact":"library-maps","path":"bibliotecas/ent_geovation_sai_geovation.map.json","position_key":"v1:ent_geovation_sai_geovation:map","inputs":[{"path":"../mapeamento/v1/inventario/bibliotecas.json","sha256":"eefe69eb6e31be9e1b12451052f177c427df6b61e6bb49c7fdbf86d71b470ebd"},{"path":"02-canon.json","sha256":"5f659c20cb085231e6400b15f1ec51a65e03543f4924110fd0a02aeeeb99cead"},{"path":"05-contracts/library-map.schema.json","sha256":"5587e1a0bf30fefa508ebae4ff62ed523ac70388a29564e44665db6948165972"}],"output_sha256":"4f1d68836c93b68240630f0710b2b73c0275ec2ccdb2e91819e9b4cb88ffd905","status":"stale"},{"artifact":"library-maps","path":"bibliotecas/ent_itp.map.json","position_key":"v1:ent_itp:map","inputs":[{"path":"../mapeamento/v1/inventario/bibliotecas.json","sha256":"eefe69eb6e31be9e1b12451052f177c427df6b61e6bb49c7fdbf86d71b470ebd"},{"path":"02-canon.json","sha256":"5f659c20cb085231e6400b15f1ec51a65e03543f4924110fd0a02aeeeb99cead"},{"path":"05-contracts/library-map.schema.json","sha256":"5587e1a0bf30fefa508ebae4ff62ed523ac70388a29564e44665db6948165972"}],"output_sha256":"f3cece30680a24fdaa5fba1a70cf3dcbc09052d28c55be8d516515b99f3ae5dd","status":"stale"},{"artifact":"library-maps","path":"bibliotecas/itp-external.map.json","position_key":"v1:itp-external:map","inputs":[{"path":"../mapeamento/v1/inventario/bibliotecas.json","sha256":"eefe69eb6e31be9e1b12451052f177c427df6b61e6bb49c7fdbf86d71b470ebd"},{"path":"02-canon.json","sha256":"5f659c20cb085231e6400b15f1ec51a65e03543f4924110fd0a02aeeeb99cead"},{"path":"05-contracts/library-map.schema.json","sha256":"5587e1a0bf30fefa508ebae4ff62ed523ac70388a29564e44665db6948165972"}],"output_sha256":"1ba29a11df184e216c977ca64a231611ec7ad5a93dd4741558b60a7d63fe356e","status":"stale"},{"artifact":"library-maps","path":"bibliotecas/itp.map.json","position_key":"v1:itp:map","inputs":[{"path":"../mapeamento/v1/inventario/bibliotecas.json","sha256":"eefe69eb6e31be9e1b12451052f177c427df6b61e6bb49c7fdbf86d71b470ebd"},{"path":"02-canon.json","sha256":"5f659c20cb085231e6400b15f1ec51a65e03543f4924110fd0a02aeeeb99cead"},{"path":"05-contracts/library-map.schema.json","sha256":"5587e1a0bf30fefa508ebae4ff62ed523ac70388a29564e44665db6948165972"}],"output_sha256":"d3e6772d296db0c84b9a732f2eb8272aa993c51147d550f8fb58587bce1600c2","status":"stale"},{"artifact":"library-maps","path":"bibliotecas/pyitp.map.json","position_key":"v1:pyitp:map","inputs":[{"path":"../mapeamento/v1/inventario/bibliotecas.json","sha256":"eefe69eb6e31be9e1b12451052f177c427df6b61e6bb49c7fdbf86d71b470ebd"},{"path":"02-canon.json","sha256":"5f659c20cb085231e6400b15f1ec51a65e03543f4924110fd0a02aeeeb99cead"},{"path":"05-contracts/library-map.schema.json","sha256":"5587e1a0bf30fefa508ebae4ff62ed523ac70388a29564e44665db6948165972"}],"output_sha256":"7ff3e8693fd5e295724e4c1f5d45fb0f8ea8468e5a54122fffc21738d1cd18d7","status":"stale"},{"artifact":"library-maps","path":"bibliotecas/sai_itp.map.json","position_key":"v1:sai_itp:map","inputs":[{"path":"../mapeamento/v1/inventario/bibliotecas.json","sha256":"eefe69eb6e31be9e1b12451052f177c427df6b61e6bb49c7fdbf86d71b470ebd"},{"path":"02-canon.json","sha256":"5f659c20cb085231e6400b15f1ec51a65e03543f4924110fd0a02aeeeb99cead"},{"path":"05-contracts/library-map.schema.json","sha256":"5587e1a0bf30fefa508ebae4ff62ed523ac70388a29564e44665db6948165972"}],"output_sha256":"c996c6874d4c99abe6c7982a2e3a58359a294e4419ad3b5bd08d77d6badde260","status":"stale"},{"artifact":"library-maps","path":"bibliotecas/templates.map.json","position_key":"v1:templates:map","inputs":[{"path":"../mapeamento/v1/inventario/bibliotecas.json","sha256":"eefe69eb6e31be9e1b12451052f177c427df6b61e6bb49c7fdbf86d71b470ebd"},{"path":"02-canon.json","sha256":"5f659c20cb085231e6400b15f1ec51a65e03543f4924110fd0a02aeeeb99cead"},{"path":"05-contracts/library-map.schema.json","sha256":"5587e1a0bf30fefa508ebae4ff62ed523ac70388a29564e44665db6948165972"}],"output_sha256":"c728f53618157aec89b6e43e253e66f3bb0f85fe805620c5ef6b3d3ec30c6067","status":"stale"},{"artifact":"library-maps","path":"bibliotecas/tupi.map.json","position_key":"v1:tupi:map","inputs":[{"path":"../mapeamento/v1/inventario/bibliotecas.json","sha256":"eefe69eb6e31be9e1b12451052f177c427df6b61e6bb49c7fdbf86d71b470ebd"},{"path":"02-canon.json","sha256":"5f659c20cb085231e6400b15f1ec51a65e03543f4924110fd0a02aeeeb99cead"},{"path":"05-contracts/library-map.schema.json","sha256":"5587e1a0bf30fefa508ebae4ff62ed523ac70388a29564e44665db6948165972"}],"output_sha256":"218c633726a069f6826c1856338fc0831b79d4daf7d6ccae417193051af040b5","status":"stale"},{"artifact":"library-maps","path":"bibliotecas/uitp_indexer.map.json","position_key":"v1:uitp_indexer:map","inputs":[{"path":"../mapeamento/v1/inventario/bibliotecas.json","sha256":"eefe69eb6e31be9e1b12451052f177c427df6b61e6bb49c7fdbf86d71b470ebd"},{"path":"02-canon.json","sha256":"5f659c20cb085231e6400b15f1ec51a65e03543f4924110fd0a02aeeeb99cead"},{"path":"05-contracts/library-map.schema.json","sha256":"5587e1a0bf30fefa508ebae4ff62ed523ac70388a29564e44665db6948165972"}],"output_sha256":"e34a5757f30a0210af4a411a5426f657641a6275c6268d980c6765699e082fd6","status":"stale"},{"artifact":"library-maps","path":"bibliotecas/xtplib_c.map.json","position_key":"v1:xtplib_c:map","inputs":[{"path":"../mapeamento/v1/inventario/bibliotecas.json","sha256":"eefe69eb6e31be9e1b12451052f177c427df6b61e6bb49c7fdbf86d71b470ebd"},{"path":"02-canon.json","sha256":"5f659c20cb085231e6400b15f1ec51a65e03543f4924110fd0a02aeeeb99cead"},{"path":"05-contracts/library-map.schema.json","sha256":"5587e1a0bf30fefa508ebae4ff62ed523ac70388a29564e44665db6948165972"}],"output_sha256":"ce5d0c27ce0f430b19bd59455db4e324e716955b1bc451ab630d727daf91f4de","status":"stale"},{"artifact":"library-map-guides","path":"bibliotecas/ent_geovation_sai_geovation.md","position_key":"v1:ent_geovation_sai_geovation:guide","inputs":[{"path":"../mapeamento/v1/bibliotecas/ent_geovation_sai_geovation.map.json","sha256":"4f1d68836c93b68240630f0710b2b73c0275ec2ccdb2e91819e9b4cb88ffd905"},{"path":"../mapeamento/v1/bibliotecas/ent_itp.map.json","sha256":"f3cece30680a24fdaa5fba1a70cf3dcbc09052d28c55be8d516515b99f3ae5dd"},{"path":"../mapeamento/v1/bibliotecas/itp-external.map.json","sha256":"1ba29a11df184e216c977ca64a231611ec7ad5a93dd4741558b60a7d63fe356e"},{"path":"../mapeamento/v1/bibliotecas/itp.map.json","sha256":"d3e6772d296db0c84b9a732f2eb8272aa993c51147d550f8fb58587bce1600c2"},{"path":"../mapeamento/v1/bibliotecas/pyitp.map.json","sha256":"7ff3e8693fd5e295724e4c1f5d45fb0f8ea8468e5a54122fffc21738d1cd18d7"},{"path":"../mapeamento/v1/bibliotecas/sai_itp.map.json","sha256":"c996c6874d4c99abe6c7982a2e3a58359a294e4419ad3b5bd08d77d6badde260"},{"path":"../mapeamento/v1/bibliotecas/templates.map.json","sha256":"c728f53618157aec89b6e43e253e66f3bb0f85fe805620c5ef6b3d3ec30c6067"},{"path":"../mapeamento/v1/bibliotecas/tupi.map.json","sha256":"218c633726a069f6826c1856338fc0831b79d4daf7d6ccae417193051af040b5"},{"path":"../mapeamento/v1/bibliotecas/uitp_indexer.map.json","sha256":"e34a5757f30a0210af4a411a5426f657641a6275c6268d980c6765699e082fd6"},{"path":"../mapeamento/v1/bibliotecas/xtplib_c.map.json","sha256":"ce5d0c27ce0f430b19bd59455db4e324e716955b1bc451ab630d727daf91f4de"},{"path":"02-canon.json","sha256":"5f659c20cb085231e6400b15f1ec51a65e03543f4924110fd0a02aeeeb99cead"}],"output_sha256":"87703bbaccc35d48421687935292af549e1ba2f546406b7ac10436f60af40859","status":"stale"},{"artifact":"library-map-guides","path":"bibliotecas/ent_itp.md","position_key":"v1:ent_itp:guide","inputs":[{"path":"../mapeamento/v1/bibliotecas/ent_geovation_sai_geovation.map.json","sha256":"4f1d68836c93b68240630f0710b2b73c0275ec2ccdb2e91819e9b4cb88ffd905"},{"path":"../mapeamento/v1/bibliotecas/ent_itp.map.json","sha256":"f3cece30680a24fdaa5fba1a70cf3dcbc09052d28c55be8d516515b99f3ae5dd"},{"path":"../mapeamento/v1/bibliotecas/itp-external.map.json","sha256":"1ba29a11df184e216c977ca64a231611ec7ad5a93dd4741558b60a7d63fe356e"},{"path":"../mapeamento/v1/bibliotecas/itp.map.json","sha256":"d3e6772d296db0c84b9a732f2eb8272aa993c51147d550f8fb58587bce1600c2"},{"path":"../mapeamento/v1/bibliotecas/pyitp.map.json","sha256":"7ff3e8693fd5e295724e4c1f5d45fb0f8ea8468e5a54122fffc21738d1cd18d7"},{"path":"../mapeamento/v1/bibliotecas/sai_itp.map.json","sha256":"c996c6874d4c99abe6c7982a2e3a58359a294e4419ad3b5bd08d77d6badde260"},{"path":"../mapeamento/v1/bibliotecas/templates.map.json","sha256":"c728f53618157aec89b6e43e253e66f3bb0f85fe805620c5ef6b3d3ec30c6067"},{"path":"../mapeamento/v1/bibliotecas/tupi.map.json","sha256":"218c633726a069f6826c1856338fc0831b79d4daf7d6ccae417193051af040b5"},{"path":"../mapeamento/v1/bibliotecas/uitp_indexer.map.json","sha256":"e34a5757f30a0210af4a411a5426f657641a6275c6268d980c6765699e082fd6"},{"path":"../mapeamento/v1/bibliotecas/xtplib_c.map.json","sha256":"ce5d0c27ce0f430b19bd59455db4e324e716955b1bc451ab630d727daf91f4de"},{"path":"02-canon.json","sha256":"5f659c20cb085231e6400b15f1ec51a65e03543f4924110fd0a02aeeeb99cead"}],"output_sha256":"29b45c1fc9ddc02ced894a4286238ff87acdc75a4e1d0f8089015b77450cf49f","status":"stale"},{"artifact":"library-map-guides","path":"bibliotecas/itp-external.md","position_key":"v1:itp-external:guide","inputs":[{"path":"../mapeamento/v1/bibliotecas/ent_geovation_sai_geovation.map.json","sha256":"4f1d68836c93b68240630f0710b2b73c0275ec2ccdb2e91819e9b4cb88ffd905"},{"path":"../mapeamento/v1/bibliotecas/ent_itp.map.json","sha256":"f3cece30680a24fdaa5fba1a70cf3dcbc09052d28c55be8d516515b99f3ae5dd"},{"path":"../mapeamento/v1/bibliotecas/itp-external.map.json","sha256":"1ba29a11df184e216c977ca64a231611ec7ad5a93dd4741558b60a7d63fe356e"},{"path":"../mapeamento/v1/bibliotecas/itp.map.json","sha256":"d3e6772d296db0c84b9a732f2eb8272aa993c51147d550f8fb58587bce1600c2"},{"path":"../mapeamento/v1/bibliotecas/pyitp.map.json","sha256":"7ff3e8693fd5e295724e4c1f5d45fb0f8ea8468e5a54122fffc21738d1cd18d7"},{"path":"../mapeamento/v1/bibliotecas/sai_itp.map.json","sha256":"c996c6874d4c99abe6c7982a2e3a58359a294e4419ad3b5bd08d77d6badde260"},{"path":"../mapeamento/v1/bibliotecas/templates.map.json","sha256":"c728f53618157aec89b6e43e253e66f3bb0f85fe805620c5ef6b3d3ec30c6067"},{"path":"../mapeamento/v1/bibliotecas/tupi.map.json","sha256":"218c633726a069f6826c1856338fc0831b79d4daf7d6ccae417193051af040b5"},{"path":"../mapeamento/v1/bibliotecas/uitp_indexer.map.json","sha256":"e34a5757f30a0210af4a411a5426f657641a6275c6268d980c6765699e082fd6"},{"path":"../mapeamento/v1/bibliotecas/xtplib_c.map.json","sha256":"ce5d0c27ce0f430b19bd59455db4e324e716955b1bc451ab630d727daf91f4de"},{"path":"02-canon.json","sha256":"5f659c20cb085231e6400b15f1ec51a65e03543f4924110fd0a02aeeeb99cead"}],"output_sha256":"7f04b3f6de101f4f20288e223c9a85df3963973dc576e79fdc9580a0b51a312b","status":"stale"},{"artifact":"library-map-guides","path":"bibliotecas/itp.md","position_key":"v1:itp:guide","inputs":[{"path":"../mapeamento/v1/bibliotecas/ent_geovation_sai_geovation.map.json","sha256":"4f1d68836c93b68240630f0710b2b73c0275ec2ccdb2e91819e9b4cb88ffd905"},{"path":"../mapeamento/v1/bibliotecas/ent_itp.map.json","sha256":"f3cece30680a24fdaa5fba1a70cf3dcbc09052d28c55be8d516515b99f3ae5dd"},{"path":"../mapeamento/v1/bibliotecas/itp-external.map.json","sha256":"1ba29a11df184e216c977ca64a231611ec7ad5a93dd4741558b60a7d63fe356e"},{"path":"../mapeamento/v1/bibliotecas/itp.map.json","sha256":"d3e6772d296db0c84b9a732f2eb8272aa993c51147d550f8fb58587bce1600c2"},{"path":"../mapeamento/v1/bibliotecas/pyitp.map.json","sha256":"7ff3e8693fd5e295724e4c1f5d45fb0f8ea8468e5a54122fffc21738d1cd18d7"},{"path":"../mapeamento/v1/bibliotecas/sai_itp.map.json","sha256":"c996c6874d4c99abe6c7982a2e3a58359a294e4419ad3b5bd08d77d6badde260"},{"path":"../mapeamento/v1/bibliotecas/templates.map.json","sha256":"c728f53618157aec89b6e43e253e66f3bb0f85fe805620c5ef6b3d3ec30c6067"},{"path":"../mapeamento/v1/bibliotecas/tupi.map.json","sha256":"218c633726a069f6826c1856338fc0831b79d4daf7d6ccae417193051af040b5"},{"path":"../mapeamento/v1/bibliotecas/uitp_indexer.map.json","sha256":"e34a5757f30a0210af4a411a5426f657641a6275c6268d980c6765699e082fd6"},{"path":"../mapeamento/v1/bibliotecas/xtplib_c.map.json","sha256":"ce5d0c27ce0f430b19bd59455db4e324e716955b1bc451ab630d727daf91f4de"},{"path":"02-canon.json","sha256":"5f659c20cb085231e6400b15f1ec51a65e03543f4924110fd0a02aeeeb99cead"}],"output_sha256":"aecffa9c75a2cfcd29b07e5f09225ec52a3d63f9849ebe11b99a91a08ec2b1c7","status":"stale"},{"artifact":"library-map-guides","path":"bibliotecas/pyitp.md","position_key":"v1:pyitp:guide","inputs":[{"path":"../mapeamento/v1/bibliotecas/ent_geovation_sai_geovation.map.json","sha256":"4f1d68836c93b68240630f0710b2b73c0275ec2ccdb2e91819e9b4cb88ffd905"},{"path":"../mapeamento/v1/bibliotecas/ent_itp.map.json","sha256":"f3cece30680a24fdaa5fba1a70cf3dcbc09052d28c55be8d516515b99f3ae5dd"},{"path":"../mapeamento/v1/bibliotecas/itp-external.map.json","sha256":"1ba29a11df184e216c977ca64a231611ec7ad5a93dd4741558b60a7d63fe356e"},{"path":"../mapeamento/v1/bibliotecas/itp.map.json","sha256":"d3e6772d296db0c84b9a732f2eb8272aa993c51147d550f8fb58587bce1600c2"},{"path":"../mapeamento/v1/bibliotecas/pyitp.map.json","sha256":"7ff3e8693fd5e295724e4c1f5d45fb0f8ea8468e5a54122fffc21738d1cd18d7"},{"path":"../mapeamento/v1/bibliotecas/sai_itp.map.json","sha256":"c996c6874d4c99abe6c7982a2e3a58359a294e4419ad3b5bd08d77d6badde260"},{"path":"../mapeamento/v1/bibliotecas/templates.map.json","sha256":"c728f53618157aec89b6e43e253e66f3bb0f85fe805620c5ef6b3d3ec30c6067"},{"path":"../mapeamento/v1/bibliotecas/tupi.map.json","sha256":"218c633726a069f6826c1856338fc0831b79d4daf7d6ccae417193051af040b5"},{"path":"../mapeamento/v1/bibliotecas/uitp_indexer.map.json","sha256":"e34a5757f30a0210af4a411a5426f657641a6275c6268d980c6765699e082fd6"},{"path":"../mapeamento/v1/bibliotecas/xtplib_c.map.json","sha256":"ce5d0c27ce0f430b19bd59455db4e324e716955b1bc451ab630d727daf91f4de"},{"path":"02-canon.json","sha256":"5f659c20cb085231e6400b15f1ec51a65e03543f4924110fd0a02aeeeb99cead"}],"output_sha256":"ee756ba5d38a29343a080192a49eaf81767b5e8fea1eabb24ac7d80b9360242e","status":"stale"},{"artifact":"library-map-guides","path":"bibliotecas/sai_itp.md","position_key":"v1:sai_itp:guide","inputs":[{"path":"../mapeamento/v1/bibliotecas/ent_geovation_sai_geovation.map.json","sha256":"4f1d68836c93b68240630f0710b2b73c0275ec2ccdb2e91819e9b4cb88ffd905"},{"path":"../mapeamento/v1/bibliotecas/ent_itp.map.json","sha256":"f3cece30680a24fdaa5fba1a70cf3dcbc09052d28c55be8d516515b99f3ae5dd"},{"path":"../mapeamento/v1/bibliotecas/itp-external.map.json","sha256":"1ba29a11df184e216c977ca64a231611ec7ad5a93dd4741558b60a7d63fe356e"},{"path":"../mapeamento/v1/bibliotecas/itp.map.json","sha256":"d3e6772d296db0c84b9a732f2eb8272aa993c51147d550f8fb58587bce1600c2"},{"path":"../mapeamento/v1/bibliotecas/pyitp.map.json","sha256":"7ff3e8693fd5e295724e4c1f5d45fb0f8ea8468e5a54122fffc21738d1cd18d7"},{"path":"../mapeamento/v1/bibliotecas/sai_itp.map.json","sha256":"c996c6874d4c99abe6c7982a2e3a58359a294e4419ad3b5bd08d77d6badde260"},{"path":"../mapeamento/v1/bibliotecas/templates.map.json","sha256":"c728f53618157aec89b6e43e253e66f3bb0f85fe805620c5ef6b3d3ec30c6067"},{"path":"../mapeamento/v1/bibliotecas/tupi.map.json","sha256":"218c633726a069f6826c1856338fc0831b79d4daf7d6ccae417193051af040b5"},{"path":"../mapeamento/v1/bibliotecas/uitp_indexer.map.json","sha256":"e34a5757f30a0210af4a411a5426f657641a6275c6268d980c6765699e082fd6"},{"path":"../mapeamento/v1/bibliotecas/xtplib_c.map.json","sha256":"ce5d0c27ce0f430b19bd59455db4e324e716955b1bc451ab630d727daf91f4de"},{"path":"02-canon.json","sha256":"5f659c20cb085231e6400b15f1ec51a65e03543f4924110fd0a02aeeeb99cead"}],"output_sha256":"bf484beab7f14541157528fe7514c7f73a958b1425d8f4c9f46cb86417fe207c","status":"stale"},{"artifact":"library-map-guides","path":"bibliotecas/templates.md","position_key":"v1:templates:guide","inputs":[{"path":"../mapeamento/v1/bibliotecas/ent_geovation_sai_geovation.map.json","sha256":"4f1d68836c93b68240630f0710b2b73c0275ec2ccdb2e91819e9b4cb88ffd905"},{"path":"../mapeamento/v1/bibliotecas/ent_itp.map.json","sha256":"f3cece30680a24fdaa5fba1a70cf3dcbc09052d28c55be8d516515b99f3ae5dd"},{"path":"../mapeamento/v1/bibliotecas/itp-external.map.json","sha256":"1ba29a11df184e216c977ca64a231611ec7ad5a93dd4741558b60a7d63fe356e"},{"path":"../mapeamento/v1/bibliotecas/itp.map.json","sha256":"d3e6772d296db0c84b9a732f2eb8272aa993c51147d550f8fb58587bce1600c2"},{"path":"../mapeamento/v1/bibliotecas/pyitp.map.json","sha256":"7ff3e8693fd5e295724e4c1f5d45fb0f8ea8468e5a54122fffc21738d1cd18d7"},{"path":"../mapeamento/v1/bibliotecas/sai_itp.map.json","sha256":"c996c6874d4c99abe6c7982a2e3a58359a294e4419ad3b5bd08d77d6badde260"},{"path":"../mapeamento/v1/bibliotecas/templates.map.json","sha256":"c728f53618157aec89b6e43e253e66f3bb0f85fe805620c5ef6b3d3ec30c6067"},{"path":"../mapeamento/v1/bibliotecas/tupi.map.json","sha256":"218c633726a069f6826c1856338fc0831b79d4daf7d6ccae417193051af040b5"},{"path":"../mapeamento/v1/bibliotecas/uitp_indexer.map.json","sha256":"e34a5757f30a0210af4a411a5426f657641a6275c6268d980c6765699e082fd6"},{"path":"../mapeamento/v1/bibliotecas/xtplib_c.map.json","sha256":"ce5d0c27ce0f430b19bd59455db4e324e716955b1bc451ab630d727daf91f4de"},{"path":"02-canon.json","sha256":"5f659c20cb085231e6400b15f1ec51a65e03543f4924110fd0a02aeeeb99cead"}],"output_sha256":"bde8ce173d131e10915c7fbde4f335e3e2957e99002565fb5d5425532fe06260","status":"stale"},{"artifact":"library-map-guides","path":"bibliotecas/tupi.md","position_key":"v1:tupi:guide","inputs":[{"path":"../mapeamento/v1/bibliotecas/ent_geovation_sai_geovation.map.json","sha256":"4f1d68836c93b68240630f0710b2b73c0275ec2ccdb2e91819e9b4cb88ffd905"},{"path":"../mapeamento/v1/bibliotecas/ent_itp.map.json","sha256":"f3cece30680a24fdaa5fba1a70cf3dcbc09052d28c55be8d516515b99f3ae5dd"},{"path":"../mapeamento/v1/bibliotecas/itp-external.map.json","sha256":"1ba29a11df184e216c977ca64a231611ec7ad5a93dd4741558b60a7d63fe356e"},{"path":"../mapeamento/v1/bibliotecas/itp.map.json","sha256":"d3e6772d296db0c84b9a732f2eb8272aa993c51147d550f8fb58587bce1600c2"},{"path":"../mapeamento/v1/bibliotecas/pyitp.map.json","sha256":"7ff3e8693fd5e295724e4c1f5d45fb0f8ea8468e5a54122fffc21738d1cd18d7"},{"path":"../mapeamento/v1/bibliotecas/sai_itp.map.json","sha256":"c996c6874d4c99abe6c7982a2e3a58359a294e4419ad3b5bd08d77d6badde260"},{"path":"../mapeamento/v1/bibliotecas/templates.map.json","sha256":"c728f53618157aec89b6e43e253e66f3bb0f85fe805620c5ef6b3d3ec30c6067"},{"path":"../mapeamento/v1/bibliotecas/tupi.map.json","sha256":"218c633726a069f6826c1856338fc0831b79d4daf7d6ccae417193051af040b5"},{"path":"../mapeamento/v1/bibliotecas/uitp_indexer.map.json","sha256":"e34a5757f30a0210af4a411a5426f657641a6275c6268d980c6765699e082fd6"},{"path":"../mapeamento/v1/bibliotecas/xtplib_c.map.json","sha256":"ce5d0c27ce0f430b19bd59455db4e324e716955b1bc451ab630d727daf91f4de"},{"path":"02-canon.json","sha256":"5f659c20cb085231e6400b15f1ec51a65e03543f4924110fd0a02aeeeb99cead"}],"output_sha256":"49a7291221b68f124f713a185ad0c3938d77ecd3e12cbd3efd307d008bf7a5c9","status":"stale"},{"artifact":"library-map-guides","path":"bibliotecas/uitp_indexer.md","position_key":"v1:uitp_indexer:guide","inputs":[{"path":"../mapeamento/v1/bibliotecas/ent_geovation_sai_geovation.map.json","sha256":"4f1d68836c93b68240630f0710b2b73c0275ec2ccdb2e91819e9b4cb88ffd905"},{"path":"../mapeamento/v1/bibliotecas/ent_itp.map.json","sha256":"f3cece30680a24fdaa5fba1a70cf3dcbc09052d28c55be8d516515b99f3ae5dd"},{"path":"../mapeamento/v1/bibliotecas/itp-external.map.json","sha256":"1ba29a11df184e216c977ca64a231611ec7ad5a93dd4741558b60a7d63fe356e"},{"path":"../mapeamento/v1/bibliotecas/itp.map.json","sha256":"d3e6772d296db0c84b9a732f2eb8272aa993c51147d550f8fb58587bce1600c2"},{"path":"../mapeamento/v1/bibliotecas/pyitp.map.json","sha256":"7ff3e8693fd5e295724e4c1f5d45fb0f8ea8468e5a54122fffc21738d1cd18d7"},{"path":"../mapeamento/v1/bibliotecas/sai_itp.map.json","sha256":"c996c6874d4c99abe6c7982a2e3a58359a294e4419ad3b5bd08d77d6badde260"},{"path":"../mapeamento/v1/bibliotecas/templates.map.json","sha256":"c728f53618157aec89b6e43e253e66f3bb0f85fe805620c5ef6b3d3ec30c6067"},{"path":"../mapeamento/v1/bibliotecas/tupi.map.json","sha256":"218c633726a069f6826c1856338fc0831b79d4daf7d6ccae417193051af040b5"},{"path":"../mapeamento/v1/bibliotecas/uitp_indexer.map.json","sha256":"e34a5757f30a0210af4a411a5426f657641a6275c6268d980c6765699e082fd6"},{"path":"../mapeamento/v1/bibliotecas/xtplib_c.map.json","sha256":"ce5d0c27ce0f430b19bd59455db4e324e716955b1bc451ab630d727daf91f4de"},{"path":"02-canon.json","sha256":"5f659c20cb085231e6400b15f1ec51a65e03543f4924110fd0a02aeeeb99cead"}],"output_sha256":"bf3e1326a0d73dccec086d821afea44963c047d536666da7e6d6e92948aff185","status":"stale"},{"artifact":"library-map-guides","path":"bibliotecas/xtplib_c.md","position_key":"v1:xtplib_c:guide","inputs":[{"path":"../mapeamento/v1/bibliotecas/ent_geovation_sai_geovation.map.json","sha256":"4f1d68836c93b68240630f0710b2b73c0275ec2ccdb2e91819e9b4cb88ffd905"},{"path":"../mapeamento/v1/bibliotecas/ent_itp.map.json","sha256":"f3cece30680a24fdaa5fba1a70cf3dcbc09052d28c55be8d516515b99f3ae5dd"},{"path":"../mapeamento/v1/bibliotecas/itp-external.map.json","sha256":"1ba29a11df184e216c977ca64a231611ec7ad5a93dd4741558b60a7d63fe356e"},{"path":"../mapeamento/v1/bibliotecas/itp.map.json","sha256":"d3e6772d296db0c84b9a732f2eb8272aa993c51147d550f8fb58587bce1600c2"},{"path":"../mapeamento/v1/bibliotecas/pyitp.map.json","sha256":"7ff3e8693fd5e295724e4c1f5d45fb0f8ea8468e5a54122fffc21738d1cd18d7"},{"path":"../mapeamento/v1/bibliotecas/sai_itp.map.json","sha256":"c996c6874d4c99abe6c7982a2e3a58359a294e4419ad3b5bd08d77d6badde260"},{"path":"../mapeamento/v1/bibliotecas/templates.map.json","sha256":"c728f53618157aec89b6e43e253e66f3bb0f85fe805620c5ef6b3d3ec30c6067"},{"path":"../mapeamento/v1/bibliotecas/tupi.map.json","sha256":"218c633726a069f6826c1856338fc0831b79d4daf7d6ccae417193051af040b5"},{"path":"../mapeamento/v1/bibliotecas/uitp_indexer.map.json","sha256":"e34a5757f30a0210af4a411a5426f657641a6275c6268d980c6765699e082fd6"},{"path":"../mapeamento/v1/bibliotecas/xtplib_c.map.json","sha256":"ce5d0c27ce0f430b19bd59455db4e324e716955b1bc451ab630d727daf91f4de"},{"path":"02-canon.json","sha256":"5f659c20cb085231e6400b15f1ec51a65e03543f4924110fd0a02aeeeb99cead"}],"output_sha256":"139564adbe22d0114caace37987afaa6163b69edf755bf36297b9b161b08cd49","status":"stale"},{"artifact":"public-api-catalog","path":"apis/public-apis.json","position_key":"v1:public-api-catalog","inputs":[{"path":"../mapeamento/v1/bibliotecas/ent_geovation_sai_geovation.map.json","sha256":"4f1d68836c93b68240630f0710b2b73c0275ec2ccdb2e91819e9b4cb88ffd905"},{"path":"../mapeamento/v1/bibliotecas/ent_itp.map.json","sha256":"f3cece30680a24fdaa5fba1a70cf3dcbc09052d28c55be8d516515b99f3ae5dd"},{"path":"../mapeamento/v1/bibliotecas/itp-external.map.json","sha256":"1ba29a11df184e216c977ca64a231611ec7ad5a93dd4741558b60a7d63fe356e"},{"path":"../mapeamento/v1/bibliotecas/itp.map.json","sha256":"d3e6772d296db0c84b9a732f2eb8272aa993c51147d550f8fb58587bce1600c2"},{"path":"../mapeamento/v1/bibliotecas/pyitp.map.json","sha256":"7ff3e8693fd5e295724e4c1f5d45fb0f8ea8468e5a54122fffc21738d1cd18d7"},{"path":"../mapeamento/v1/bibliotecas/sai_itp.map.json","sha256":"c996c6874d4c99abe6c7982a2e3a58359a294e4419ad3b5bd08d77d6badde260"},{"path":"../mapeamento/v1/bibliotecas/templates.map.json","sha256":"c728f53618157aec89b6e43e253e66f3bb0f85fe805620c5ef6b3d3ec30c6067"},{"path":"../mapeamento/v1/bibliotecas/tupi.map.json","sha256":"218c633726a069f6826c1856338fc0831b79d4daf7d6ccae417193051af040b5"},{"path":"../mapeamento/v1/bibliotecas/uitp_indexer.map.json","sha256":"e34a5757f30a0210af4a411a5426f657641a6275c6268d980c6765699e082fd6"},{"path":"../mapeamento/v1/bibliotecas/xtplib_c.map.json","sha256":"ce5d0c27ce0f430b19bd59455db4e324e716955b1bc451ab630d727daf91f4de"},{"path":"02-canon.json","sha256":"5f659c20cb085231e6400b15f1ec51a65e03543f4924110fd0a02aeeeb99cead"},{"path":"05-contracts/public-api-catalog.schema.json","sha256":"54c5073d5e3f0a19c5b7ab496665668b2fa5a0911c5c9844b265100e01f14f08"}],"output_sha256":"5d3cc4f62a368e3d8dc3456a1ee6a60d33fabf0984b01d0b57822ee9265bee14","status":"stale"},{"artifact":"state-ownership-analysis","path":"estado/state-ownership.json","position_key":"v1:state-ownership-analysis","inputs":[{"path":"../mapeamento/v1/bibliotecas/ent_geovation_sai_geovation.map.json","sha256":"4f1d68836c93b68240630f0710b2b73c0275ec2ccdb2e91819e9b4cb88ffd905"},{"path":"../mapeamento/v1/bibliotecas/ent_itp.map.json","sha256":"f3cece30680a24fdaa5fba1a70cf3dcbc09052d28c55be8d516515b99f3ae5dd"},{"path":"../mapeamento/v1/bibliotecas/itp-external.map.json","sha256":"1ba29a11df184e216c977ca64a231611ec7ad5a93dd4741558b60a7d63fe356e"},{"path":"../mapeamento/v1/bibliotecas/itp.map.json","sha256":"d3e6772d296db0c84b9a732f2eb8272aa993c51147d550f8fb58587bce1600c2"},{"path":"../mapeamento/v1/bibliotecas/pyitp.map.json","sha256":"7ff3e8693fd5e295724e4c1f5d45fb0f8ea8468e5a54122fffc21738d1cd18d7"},{"path":"../mapeamento/v1/bibliotecas/sai_itp.map.json","sha256":"c996c6874d4c99abe6c7982a2e3a58359a294e4419ad3b5bd08d77d6badde260"},{"path":"../mapeamento/v1/bibliotecas/templates.map.json","sha256":"c728f53618157aec89b6e43e253e66f3bb0f85fe805620c5ef6b3d3ec30c6067"},{"path":"../mapeamento/v1/bibliotecas/tupi.map.json","sha256":"218c633726a069f6826c1856338fc0831b79d4daf7d6ccae417193051af040b5"},{"path":"../mapeamento/v1/bibliotecas/uitp_indexer.map.json","sha256":"e34a5757f30a0210af4a411a5426f657641a6275c6268d980c6765699e082fd6"},{"path":"../mapeamento/v1/bibliotecas/xtplib_c.map.json","sha256":"ce5d0c27ce0f430b19bd59455db4e324e716955b1bc451ab630d727daf91f4de"},{"path":"02-canon.json","sha256":"5f659c20cb085231e6400b15f1ec51a65e03543f4924110fd0a02aeeeb99cead"},{"path":"05-contracts/state-ownership.schema.json","sha256":"12fc92f1f5f3aaccc096396ca2efffb9797e44070b8ab56e932a63f3a233352a"}],"output_sha256":"60de2d3130632f0c0943a9ef8bc464cb73607adf9fe9081c2e9070b96875937b","status":"stale"},{"artifact":"dependency-graph","path":"dependencias/dependency-graph.json","position_key":"v1:dependency-graph","inputs":[{"path":"../mapeamento/v1/apis/public-apis.json","sha256":"5d3cc4f62a368e3d8dc3456a1ee6a60d33fabf0984b01d0b57822ee9265bee14"},{"path":"../mapeamento/v1/bibliotecas/ent_geovation_sai_geovation.map.json","sha256":"4f1d68836c93b68240630f0710b2b73c0275ec2ccdb2e91819e9b4cb88ffd905"},{"path":"../mapeamento/v1/bibliotecas/ent_itp.map.json","sha256":"f3cece30680a24fdaa5fba1a70cf3dcbc09052d28c55be8d516515b99f3ae5dd"},{"path":"../mapeamento/v1/bibliotecas/itp-external.map.json","sha256":"1ba29a11df184e216c977ca64a231611ec7ad5a93dd4741558b60a7d63fe356e"},{"path":"../mapeamento/v1/bibliotecas/itp.map.json","sha256":"d3e6772d296db0c84b9a732f2eb8272aa993c51147d550f8fb58587bce1600c2"},{"path":"../mapeamento/v1/bibliotecas/pyitp.map.json","sha256":"7ff3e8693fd5e295724e4c1f5d45fb0f8ea8468e5a54122fffc21738d1cd18d7"},{"path":"../mapeamento/v1/bibliotecas/sai_itp.map.json","sha256":"c996c6874d4c99abe6c7982a2e3a58359a294e4419ad3b5bd08d77d6badde260"},{"path":"../mapeamento/v1/bibliotecas/templates.map.json","sha256":"c728f53618157aec89b6e43e253e66f3bb0f85fe805620c5ef6b3d3ec30c6067"},{"path":"../mapeamento/v1/bibliotecas/tupi.map.json","sha256":"218c633726a069f6826c1856338fc0831b79d4daf7d6ccae417193051af040b5"},{"path":"../mapeamento/v1/bibliotecas/uitp_indexer.map.json","sha256":"e34a5757f30a0210af4a411a5426f657641a6275c6268d980c6765699e082fd6"},{"path":"../mapeamento/v1/bibliotecas/xtplib_c.map.json","sha256":"ce5d0c27ce0f430b19bd59455db4e324e716955b1bc451ab630d727daf91f4de"},{"path":"../mapeamento/v1/inventario/bibliotecas.json","sha256":"eefe69eb6e31be9e1b12451052f177c427df6b61e6bb49c7fdbf86d71b470ebd"},{"path":"02-canon.json","sha256":"5f659c20cb085231e6400b15f1ec51a65e03543f4924110fd0a02aeeeb99cead"},{"path":"05-contracts/dependency-graph.schema.json","sha256":"62f684e62fb6a638dae8e4413c788692dc6528509db2aaf146ef87785ef026d8"}],"output_sha256":"1f30f1fd13e106ef6c378a7da4921451f21a59d2b46f0e64c98880ce9e0d9000","status":"stale"},{"artifact":"architecture-diagrams","path":"diagramas/camadas.mmd","position_key":"v1:camadas:mmd","inputs":[{"path":"../mapeamento/v1/bibliotecas/ent_geovation_sai_geovation.map.json","sha256":"4f1d68836c93b68240630f0710b2b73c0275ec2ccdb2e91819e9b4cb88ffd905"},{"path":"../mapeamento/v1/bibliotecas/ent_itp.map.json","sha256":"f3cece30680a24fdaa5fba1a70cf3dcbc09052d28c55be8d516515b99f3ae5dd"},{"path":"../mapeamento/v1/bibliotecas/itp-external.map.json","sha256":"1ba29a11df184e216c977ca64a231611ec7ad5a93dd4741558b60a7d63fe356e"},{"path":"../mapeamento/v1/bibliotecas/itp.map.json","sha256":"d3e6772d296db0c84b9a732f2eb8272aa993c51147d550f8fb58587bce1600c2"},{"path":"../mapeamento/v1/bibliotecas/pyitp.map.json","sha256":"7ff3e8693fd5e295724e4c1f5d45fb0f8ea8468e5a54122fffc21738d1cd18d7"},{"path":"../mapeamento/v1/bibliotecas/sai_itp.map.json","sha256":"c996c6874d4c99abe6c7982a2e3a58359a294e4419ad3b5bd08d77d6badde260"},{"path":"../mapeamento/v1/bibliotecas/templates.map.json","sha256":"c728f53618157aec89b6e43e253e66f3bb0f85fe805620c5ef6b3d3ec30c6067"},{"path":"../mapeamento/v1/bibliotecas/tupi.map.json","sha256":"218c633726a069f6826c1856338fc0831b79d4daf7d6ccae417193051af040b5"},{"path":"../mapeamento/v1/bibliotecas/uitp_indexer.map.json","sha256":"e34a5757f30a0210af4a411a5426f657641a6275c6268d980c6765699e082fd6"},{"path":"../mapeamento/v1/bibliotecas/xtplib_c.map.json","sha256":"ce5d0c27ce0f430b19bd59455db4e324e716955b1bc451ab630d727daf91f4de"},{"path":"../mapeamento/v1/dependencias/dependency-graph.json","sha256":"1f30f1fd13e106ef6c378a7da4921451f21a59d2b46f0e64c98880ce9e0d9000"},{"path":"02-canon.json","sha256":"5f659c20cb085231e6400b15f1ec51a65e03543f4924110fd0a02aeeeb99cead"}],"output_sha256":"7645f9d03811257fcb04cafc9c5a0bd026e88c2e24b2cf18c0a9106d1d7d48b4","status":"current"},{"artifact":"architecture-diagrams","path":"diagramas/dependencias.mmd","position_key":"v1:dependencias:mmd","inputs":[{"path":"../mapeamento/v1/bibliotecas/ent_geovation_sai_geovation.map.json","sha256":"4f1d68836c93b68240630f0710b2b73c0275ec2ccdb2e91819e9b4cb88ffd905"},{"path":"../mapeamento/v1/bibliotecas/ent_itp.map.json","sha256":"f3cece30680a24fdaa5fba1a70cf3dcbc09052d28c55be8d516515b99f3ae5dd"},{"path":"../mapeamento/v1/bibliotecas/itp-external.map.json","sha256":"1ba29a11df184e216c977ca64a231611ec7ad5a93dd4741558b60a7d63fe356e"},{"path":"../mapeamento/v1/bibliotecas/itp.map.json","sha256":"d3e6772d296db0c84b9a732f2eb8272aa993c51147d550f8fb58587bce1600c2"},{"path":"../mapeamento/v1/bibliotecas/pyitp.map.json","sha256":"7ff3e8693fd5e295724e4c1f5d45fb0f8ea8468e5a54122fffc21738d1cd18d7"},{"path":"../mapeamento/v1/bibliotecas/sai_itp.map.json","sha256":"c996c6874d4c99abe6c7982a2e3a58359a294e4419ad3b5bd08d77d6badde260"},{"path":"../mapeamento/v1/bibliotecas/templates.map.json","sha256":"c728f53618157aec89b6e43e253e66f3bb0f85fe805620c5ef6b3d3ec30c6067"},{"path":"../mapeamento/v1/bibliotecas/tupi.map.json","sha256":"218c633726a069f6826c1856338fc0831b79d4daf7d6ccae417193051af040b5"},{"path":"../mapeamento/v1/bibliotecas/uitp_indexer.map.json","sha256":"e34a5757f30a0210af4a411a5426f657641a6275c6268d980c6765699e082fd6"},{"path":"../mapeamento/v1/bibliotecas/xtplib_c.map.json","sha256":"ce5d0c27ce0f430b19bd59455db4e324e716955b1bc451ab630d727daf91f4de"},{"path":"../mapeamento/v1/dependencias/dependency-graph.json","sha256":"1f30f1fd13e106ef6c378a7da4921451f21a59d2b46f0e64c98880ce9e0d9000"},{"path":"02-canon.json","sha256":"5f659c20cb085231e6400b15f1ec51a65e03543f4924110fd0a02aeeeb99cead"}],"output_sha256":"89b97bc633e284b9d7e57ac3f3bb532f05aaa2b6041e0576b4d25b12d6da5ffd","status":"current"},{"artifact":"architecture-diagrams","path":"diagramas/camadas.svg","position_key":"v1:camadas:svg","inputs":[{"path":"../mapeamento/v1/bibliotecas/ent_geovation_sai_geovation.map.json","sha256":"4f1d68836c93b68240630f0710b2b73c0275ec2ccdb2e91819e9b4cb88ffd905"},{"path":"../mapeamento/v1/bibliotecas/ent_itp.map.json","sha256":"f3cece30680a24fdaa5fba1a70cf3dcbc09052d28c55be8d516515b99f3ae5dd"},{"path":"../mapeamento/v1/bibliotecas/itp-external.map.json","sha256":"1ba29a11df184e216c977ca64a231611ec7ad5a93dd4741558b60a7d63fe356e"},{"path":"../mapeamento/v1/bibliotecas/itp.map.json","sha256":"d3e6772d296db0c84b9a732f2eb8272aa993c51147d550f8fb58587bce1600c2"},{"path":"../mapeamento/v1/bibliotecas/pyitp.map.json","sha256":"7ff3e8693fd5e295724e4c1f5d45fb0f8ea8468e5a54122fffc21738d1cd18d7"},{"path":"../mapeamento/v1/bibliotecas/sai_itp.map.json","sha256":"c996c6874d4c99abe6c7982a2e3a58359a294e4419ad3b5bd08d77d6badde260"},{"path":"../mapeamento/v1/bibliotecas/templates.map.json","sha256":"c728f53618157aec89b6e43e253e66f3bb0f85fe805620c5ef6b3d3ec30c6067"},{"path":"../mapeamento/v1/bibliotecas/tupi.map.json","sha256":"218c633726a069f6826c1856338fc0831b79d4daf7d6ccae417193051af040b5"},{"path":"../mapeamento/v1/bibliotecas/uitp_indexer.map.json","sha256":"e34a5757f30a0210af4a411a5426f657641a6275c6268d980c6765699e082fd6"},{"path":"../mapeamento/v1/bibliotecas/xtplib_c.map.json","sha256":"ce5d0c27ce0f430b19bd59455db4e324e716955b1bc451ab630d727daf91f4de"},{"path":"../mapeamento/v1/dependencias/dependency-graph.json","sha256":"1f30f1fd13e106ef6c378a7da4921451f21a59d2b46f0e64c98880ce9e0d9000"},{"path":"02-canon.json","sha256":"5f659c20cb085231e6400b15f1ec51a65e03543f4924110fd0a02aeeeb99cead"}],"output_sha256":"bac0b34c67a2e0f5c878f23b17106e977343498db80594f3a1ff7af6abb28533","status":"current"},{"artifact":"architecture-diagrams","path":"diagramas/dependencias.svg","position_key":"v1:dependencias:svg","inputs":[{"path":"../mapeamento/v1/bibliotecas/ent_geovation_sai_geovation.map.json","sha256":"4f1d68836c93b68240630f0710b2b73c0275ec2ccdb2e91819e9b4cb88ffd905"},{"path":"../mapeamento/v1/bibliotecas/ent_itp.map.json","sha256":"f3cece30680a24fdaa5fba1a70cf3dcbc09052d28c55be8d516515b99f3ae5dd"},{"path":"../mapeamento/v1/bibliotecas/itp-external.map.json","sha256":"1ba29a11df184e216c977ca64a231611ec7ad5a93dd4741558b60a7d63fe356e"},{"path":"../mapeamento/v1/bibliotecas/itp.map.json","sha256":"d3e6772d296db0c84b9a732f2eb8272aa993c51147d550f8fb58587bce1600c2"},{"path":"../mapeamento/v1/bibliotecas/pyitp.map.json","sha256":"7ff3e8693fd5e295724e4c1f5d45fb0f8ea8468e5a54122fffc21738d1cd18d7"},{"path":"../mapeamento/v1/bibliotecas/sai_itp.map.json","sha256":"c996c6874d4c99abe6c7982a2e3a58359a294e4419ad3b5bd08d77d6badde260"},{"path":"../mapeamento/v1/bibliotecas/templates.map.json","sha256":"c728f53618157aec89b6e43e253e66f3bb0f85fe805620c5ef6b3d3ec30c6067"},{"path":"../mapeamento/v1/bibliotecas/tupi.map.json","sha256":"218c633726a069f6826c1856338fc0831b79d4daf7d6ccae417193051af040b5"},{"path":"../mapeamento/v1/bibliotecas/uitp_indexer.map.json","sha256":"e34a5757f30a0210af4a411a5426f657641a6275c6268d980c6765699e082fd6"},{"path":"../mapeamento/v1/bibliotecas/xtplib_c.map.json","sha256":"ce5d0c27ce0f430b19bd59455db4e324e716955b1bc451ab630d727daf91f4de"},{"path":"../mapeamento/v1/dependencias/dependency-graph.json","sha256":"1f30f1fd13e106ef6c378a7da4921451f21a59d2b46f0e64c98880ce9e0d9000"},{"path":"02-canon.json","sha256":"5f659c20cb085231e6400b15f1ec51a65e03543f4924110fd0a02aeeeb99cead"}],"output_sha256":"b46448e2fa438514b0d0b5686d3c29a36cd59a8b0e8db16183ca6a9fa0cfa59b","status":"current"},{"artifact":"consolidated-map","path":"consolidado/index.md","position_key":"v1:index","inputs":[{"path":"../mapeamento/v1/apis/public-apis.json","sha256":"5d3cc4f62a368e3d8dc3456a1ee6a60d33fabf0984b01d0b57822ee9265bee14"},{"path":"../mapeamento/v1/bibliotecas/ent_geovation_sai_geovation.md","sha256":"87703bbaccc35d48421687935292af549e1ba2f546406b7ac10436f60af40859"},{"path":"../mapeamento/v1/bibliotecas/ent_itp.md","sha256":"29b45c1fc9ddc02ced894a4286238ff87acdc75a4e1d0f8089015b77450cf49f"},{"path":"../mapeamento/v1/bibliotecas/itp-external.md","sha256":"7f04b3f6de101f4f20288e223c9a85df3963973dc576e79fdc9580a0b51a312b"},{"path":"../mapeamento/v1/bibliotecas/itp.md","sha256":"aecffa9c75a2cfcd29b07e5f09225ec52a3d63f9849ebe11b99a91a08ec2b1c7"},{"path":"../mapeamento/v1/bibliotecas/pyitp.md","sha256":"ee756ba5d38a29343a080192a49eaf81767b5e8fea1eabb24ac7d80b9360242e"},{"path":"../mapeamento/v1/bibliotecas/sai_itp.md","sha256":"bf484beab7f14541157528fe7514c7f73a958b1425d8f4c9f46cb86417fe207c"},{"path":"../mapeamento/v1/bibliotecas/templates.md","sha256":"bde8ce173d131e10915c7fbde4f335e3e2957e99002565fb5d5425532fe06260"},{"path":"../mapeamento/v1/bibliotecas/tupi.md","sha256":"49a7291221b68f124f713a185ad0c3938d77ecd3e12cbd3efd307d008bf7a5c9"},{"path":"../mapeamento/v1/bibliotecas/uitp_indexer.md","sha256":"bf3e1326a0d73dccec086d821afea44963c047d536666da7e6d6e92948aff185"},{"path":"../mapeamento/v1/bibliotecas/xtplib_c.md","sha256":"139564adbe22d0114caace37987afaa6163b69edf755bf36297b9b161b08cd49"},{"path":"../mapeamento/v1/dependencias/dependency-graph.json","sha256":"1f30f1fd13e106ef6c378a7da4921451f21a59d2b46f0e64c98880ce9e0d9000"},{"path":"../mapeamento/v1/diagramas/camadas.mmd","sha256":"7645f9d03811257fcb04cafc9c5a0bd026e88c2e24b2cf18c0a9106d1d7d48b4"},{"path":"../mapeamento/v1/diagramas/camadas.svg","sha256":"bac0b34c67a2e0f5c878f23b17106e977343498db80594f3a1ff7af6abb28533"},{"path":"../mapeamento/v1/diagramas/dependencias.mmd","sha256":"89b97bc633e284b9d7e57ac3f3bb532f05aaa2b6041e0576b4d25b12d6da5ffd"},{"path":"../mapeamento/v1/diagramas/dependencias.svg","sha256":"b46448e2fa438514b0d0b5686d3c29a36cd59a8b0e8db16183ca6a9fa0cfa59b"},{"path":"../mapeamento/v1/estado/state-ownership.json","sha256":"60de2d3130632f0c0943a9ef8bc464cb73607adf9fe9081c2e9070b96875937b"},{"path":"../mapeamento/v1/inventario/bibliotecas.json","sha256":"eefe69eb6e31be9e1b12451052f177c427df6b61e6bb49c7fdbf86d71b470ebd"},{"path":"02-canon.json","sha256":"5f659c20cb085231e6400b15f1ec51a65e03543f4924110fd0a02aeeeb99cead"}],"output_sha256":"75d70be209706528b267476dd8b0e2deb00098d9eb5df7843918f5f0996172d7","status":"stale"},{"artifact":"consolidated-map","path":"consolidado/acoplamento.md","position_key":"v1:acoplamento","inputs":[{"path":"../mapeamento/v1/apis/public-apis.json","sha256":"5d3cc4f62a368e3d8dc3456a1ee6a60d33fabf0984b01d0b57822ee9265bee14"},{"path":"../mapeamento/v1/bibliotecas/ent_geovation_sai_geovation.md","sha256":"87703bbaccc35d48421687935292af549e1ba2f546406b7ac10436f60af40859"},{"path":"../mapeamento/v1/bibliotecas/ent_itp.md","sha256":"29b45c1fc9ddc02ced894a4286238ff87acdc75a4e1d0f8089015b77450cf49f"},{"path":"../mapeamento/v1/bibliotecas/itp-external.md","sha256":"7f04b3f6de101f4f20288e223c9a85df3963973dc576e79fdc9580a0b51a312b"},{"path":"../mapeamento/v1/bibliotecas/itp.md","sha256":"aecffa9c75a2cfcd29b07e5f09225ec52a3d63f9849ebe11b99a91a08ec2b1c7"},{"path":"../mapeamento/v1/bibliotecas/pyitp.md","sha256":"ee756ba5d38a29343a080192a49eaf81767b5e8fea1eabb24ac7d80b9360242e"},{"path":"../mapeamento/v1/bibliotecas/sai_itp.md","sha256":"bf484beab7f14541157528fe7514c7f73a958b1425d8f4c9f46cb86417fe207c"},{"path":"../mapeamento/v1/bibliotecas/templates.md","sha256":"bde8ce173d131e10915c7fbde4f335e3e2957e99002565fb5d5425532fe06260"},{"path":"../mapeamento/v1/bibliotecas/tupi.md","sha256":"49a7291221b68f124f713a185ad0c3938d77ecd3e12cbd3efd307d008bf7a5c9"},{"path":"../mapeamento/v1/bibliotecas/uitp_indexer.md","sha256":"bf3e1326a0d73dccec086d821afea44963c047d536666da7e6d6e92948aff185"},{"path":"../mapeamento/v1/bibliotecas/xtplib_c.md","sha256":"139564adbe22d0114caace37987afaa6163b69edf755bf36297b9b161b08cd49"},{"path":"../mapeamento/v1/dependencias/dependency-graph.json","sha256":"1f30f1fd13e106ef6c378a7da4921451f21a59d2b46f0e64c98880ce9e0d9000"},{"path":"../mapeamento/v1/diagramas/camadas.mmd","sha256":"7645f9d03811257fcb04cafc9c5a0bd026e88c2e24b2cf18c0a9106d1d7d48b4"},{"path":"../mapeamento/v1/diagramas/camadas.svg","sha256":"bac0b34c67a2e0f5c878f23b17106e977343498db80594f3a1ff7af6abb28533"},{"path":"../mapeamento/v1/diagramas/dependencias.mmd","sha256":"89b97bc633e284b9d7e57ac3f3bb532f05aaa2b6041e0576b4d25b12d6da5ffd"},{"path":"../mapeamento/v1/diagramas/dependencias.svg","sha256":"b46448e2fa438514b0d0b5686d3c29a36cd59a8b0e8db16183ca6a9fa0cfa59b"},{"path":"../mapeamento/v1/estado/state-ownership.json","sha256":"60de2d3130632f0c0943a9ef8bc464cb73607adf9fe9081c2e9070b96875937b"},{"path":"../mapeamento/v1/inventario/bibliotecas.json","sha256":"eefe69eb6e31be9e1b12451052f177c427df6b61e6bb49c7fdbf86d71b470ebd"},{"path":"02-canon.json","sha256":"5f659c20cb085231e6400b15f1ec51a65e03543f4924110fd0a02aeeeb99cead"}],"output_sha256":"81dde9972f891223e5cfb52ad75f1d4c1113c80eb9261e4bd011ed07bc6c4b62","status":"stale"},{"artifact":"evidence-report","path":"evidencias/evidence-report.json","position_key":"v1:evidence-report","inputs":[{"path":"../mapeamento/v1/apis/public-apis.json","sha256":"5d3cc4f62a368e3d8dc3456a1ee6a60d33fabf0984b01d0b57822ee9265bee14"},{"path":"../mapeamento/v1/bibliotecas/ent_geovation_sai_geovation.map.json","sha256":"4f1d68836c93b68240630f0710b2b73c0275ec2ccdb2e91819e9b4cb88ffd905"},{"path":"../mapeamento/v1/bibliotecas/ent_itp.map.json","sha256":"f3cece30680a24fdaa5fba1a70cf3dcbc09052d28c55be8d516515b99f3ae5dd"},{"path":"../mapeamento/v1/bibliotecas/itp-external.map.json","sha256":"1ba29a11df184e216c977ca64a231611ec7ad5a93dd4741558b60a7d63fe356e"},{"path":"../mapeamento/v1/bibliotecas/itp.map.json","sha256":"d3e6772d296db0c84b9a732f2eb8272aa993c51147d550f8fb58587bce1600c2"},{"path":"../mapeamento/v1/bibliotecas/pyitp.map.json","sha256":"7ff3e8693fd5e295724e4c1f5d45fb0f8ea8468e5a54122fffc21738d1cd18d7"},{"path":"../mapeamento/v1/bibliotecas/sai_itp.map.json","sha256":"c996c6874d4c99abe6c7982a2e3a58359a294e4419ad3b5bd08d77d6badde260"},{"path":"../mapeamento/v1/bibliotecas/templates.map.json","sha256":"c728f53618157aec89b6e43e253e66f3bb0f85fe805620c5ef6b3d3ec30c6067"},{"path":"../mapeamento/v1/bibliotecas/tupi.map.json","sha256":"218c633726a069f6826c1856338fc0831b79d4daf7d6ccae417193051af040b5"},{"path":"../mapeamento/v1/bibliotecas/uitp_indexer.map.json","sha256":"e34a5757f30a0210af4a411a5426f657641a6275c6268d980c6765699e082fd6"},{"path":"../mapeamento/v1/bibliotecas/xtplib_c.map.json","sha256":"ce5d0c27ce0f430b19bd59455db4e324e716955b1bc451ab630d727daf91f4de"},{"path":"../mapeamento/v1/consolidado/acoplamento.md","sha256":"81dde9972f891223e5cfb52ad75f1d4c1113c80eb9261e4bd011ed07bc6c4b62"},{"path":"../mapeamento/v1/consolidado/index.md","sha256":"75d70be209706528b267476dd8b0e2deb00098d9eb5df7843918f5f0996172d7"},{"path":"../mapeamento/v1/dependencias/dependency-graph.json","sha256":"1f30f1fd13e106ef6c378a7da4921451f21a59d2b46f0e64c98880ce9e0d9000"},{"path":"../mapeamento/v1/estado/state-ownership.json","sha256":"60de2d3130632f0c0943a9ef8bc464cb73607adf9fe9081c2e9070b96875937b"},{"path":"../mapeamento/v1/inventario/bibliotecas.json","sha256":"eefe69eb6e31be9e1b12451052f177c427df6b61e6bb49c7fdbf86d71b470ebd"},{"path":"02-canon.json","sha256":"5f659c20cb085231e6400b15f1ec51a65e03543f4924110fd0a02aeeeb99cead"},{"path":"05-contracts/evidence-report.schema.json","sha256":"8358371086e1792b51cac07e600ce42e4ab0918352cb18bd9d2319e7bf602347"}],"output_sha256":"28b3574e18bafe16019a40244c15834cbbcf61d8985ed96b24814bac654ee96f","status":"stale"},{"artifact":"evidence-guide","path":"evidencias/README.md","position_key":"v1:evidence-guide","inputs":[{"path":"../mapeamento/v1/evidencias/evidence-report.json","sha256":"28b3574e18bafe16019a40244c15834cbbcf61d8985ed96b24814bac654ee96f"},{"path":"02-canon.json","sha256":"5f659c20cb085231e6400b15f1ec51a65e03543f4924110fd0a02aeeeb99cead"}],"output_sha256":"37a8931fc26d39ca2a9153f91371aafd25cf8f6e4581ac2659cc4fc0907bf7c4","status":"stale"},{"artifact":"evidence-results","path":"checks/citation-resolution.json","position_key":"v1:checks:d-citation-resolution","inputs":[{"path":"../mapeamento/v1/consolidado/acoplamento.md","sha256":"81dde9972f891223e5cfb52ad75f1d4c1113c80eb9261e4bd011ed07bc6c4b62"},{"path":"../mapeamento/v1/consolidado/index.md","sha256":"75d70be209706528b267476dd8b0e2deb00098d9eb5df7843918f5f0996172d7"},{"path":"../mapeamento/v1/diagramas/camadas.mmd","sha256":"7645f9d03811257fcb04cafc9c5a0bd026e88c2e24b2cf18c0a9106d1d7d48b4"},{"path":"../mapeamento/v1/diagramas/camadas.svg","sha256":"bac0b34c67a2e0f5c878f23b17106e977343498db80594f3a1ff7af6abb28533"},{"path":"../mapeamento/v1/diagramas/dependencias.mmd","sha256":"89b97bc633e284b9d7e57ac3f3bb532f05aaa2b6041e0576b4d25b12d6da5ffd"},{"path":"../mapeamento/v1/diagramas/dependencias.svg","sha256":"b46448e2fa438514b0d0b5686d3c29a36cd59a8b0e8db16183ca6a9fa0cfa59b"},{"path":"../mapeamento/v1/evidencias/README.md","sha256":"37a8931fc26d39ca2a9153f91371aafd25cf8f6e4581ac2659cc4fc0907bf7c4"},{"path":"../mapeamento/v1/evidencias/evidence-report.json","sha256":"28b3574e18bafe16019a40244c15834cbbcf61d8985ed96b24814bac654ee96f"},{"path":"02-canon.json","sha256":"5f659c20cb085231e6400b15f1ec51a65e03543f4924110fd0a02aeeeb99cead"},{"path":"05-contracts/domain-result.schema.json","sha256":"a0a6866a9a5e60c9a80b7ed735ef6e80c3b4bcae62a1444b3cbcf732e3aae42f"}],"output_sha256":"480749ddcd63cbf68a9053cc63280c45a4dfd66808b23de00cf02b2240c306d9","status":"stale"},{"artifact":"evidence-results","path":"checks/coverage.json","position_key":"v1:checks:d-coverage","inputs":[{"path":"../mapeamento/v1/consolidado/acoplamento.md","sha256":"81dde9972f891223e5cfb52ad75f1d4c1113c80eb9261e4bd011ed07bc6c4b62"},{"path":"../mapeamento/v1/consolidado/index.md","sha256":"75d70be209706528b267476dd8b0e2deb00098d9eb5df7843918f5f0996172d7"},{"path":"../mapeamento/v1/diagramas/camadas.mmd","sha256":"7645f9d03811257fcb04cafc9c5a0bd026e88c2e24b2cf18c0a9106d1d7d48b4"},{"path":"../mapeamento/v1/diagramas/camadas.svg","sha256":"bac0b34c67a2e0f5c878f23b17106e977343498db80594f3a1ff7af6abb28533"},{"path":"../mapeamento/v1/diagramas/dependencias.mmd","sha256":"89b97bc633e284b9d7e57ac3f3bb532f05aaa2b6041e0576b4d25b12d6da5ffd"},{"path":"../mapeamento/v1/diagramas/dependencias.svg","sha256":"b46448e2fa438514b0d0b5686d3c29a36cd59a8b0e8db16183ca6a9fa0cfa59b"},{"path":"../mapeamento/v1/evidencias/README.md","sha256":"37a8931fc26d39ca2a9153f91371aafd25cf8f6e4581ac2659cc4fc0907bf7c4"},{"path":"../mapeamento/v1/evidencias/evidence-report.json","sha256":"28b3574e18bafe16019a40244c15834cbbcf61d8985ed96b24814bac654ee96f"},{"path":"02-canon.json","sha256":"5f659c20cb085231e6400b15f1ec51a65e03543f4924110fd0a02aeeeb99cead"},{"path":"05-contracts/domain-result.schema.json","sha256":"a0a6866a9a5e60c9a80b7ed735ef6e80c3b4bcae62a1444b3cbcf732e3aae42f"}],"output_sha256":"7acde7d08cbc3f1416661fa9000e75dff84a3ca8e9aafd665c3acf9a9141207f","status":"current"},{"artifact":"evidence-results","path":"checks/dependency-evidence.json","position_key":"v1:checks:d-dependency-evidence","inputs":[{"path":"../mapeamento/v1/consolidado/acoplamento.md","sha256":"81dde9972f891223e5cfb52ad75f1d4c1113c80eb9261e4bd011ed07bc6c4b62"},{"path":"../mapeamento/v1/consolidado/index.md","sha256":"75d70be209706528b267476dd8b0e2deb00098d9eb5df7843918f5f0996172d7"},{"path":"../mapeamento/v1/diagramas/camadas.mmd","sha256":"7645f9d03811257fcb04cafc9c5a0bd026e88c2e24b2cf18c0a9106d1d7d48b4"},{"path":"../mapeamento/v1/diagramas/camadas.svg","sha256":"bac0b34c67a2e0f5c878f23b17106e977343498db80594f3a1ff7af6abb28533"},{"path":"../mapeamento/v1/diagramas/dependencias.mmd","sha256":"89b97bc633e284b9d7e57ac3f3bb532f05aaa2b6041e0576b4d25b12d6da5ffd"},{"path":"../mapeamento/v1/diagramas/dependencias.svg","sha256":"b46448e2fa438514b0d0b5686d3c29a36cd59a8b0e8db16183ca6a9fa0cfa59b"},{"path":"../mapeamento/v1/evidencias/README.md","sha256":"37a8931fc26d39ca2a9153f91371aafd25cf8f6e4581ac2659cc4fc0907bf7c4"},{"path":"../mapeamento/v1/evidencias/evidence-report.json","sha256":"28b3574e18bafe16019a40244c15834cbbcf61d8985ed96b24814bac654ee96f"},{"path":"02-canon.json","sha256":"5f659c20cb085231e6400b15f1ec51a65e03543f4924110fd0a02aeeeb99cead"},{"path":"05-contracts/domain-result.schema.json","sha256":"a0a6866a9a5e60c9a80b7ed735ef6e80c3b4bcae62a1444b3cbcf732e3aae42f"}],"output_sha256":"57806383c9b91a58358ae27c82f1130d1a54959fbe88590fdc663fe1fac960e4","status":"current"},{"artifact":"evidence-results","path":"checks/schema-validation.json","position_key":"v1:checks:d-schema-validation","inputs":[{"path":"../mapeamento/v1/consolidado/acoplamento.md","sha256":"81dde9972f891223e5cfb52ad75f1d4c1113c80eb9261e4bd011ed07bc6c4b62"},{"path":"../mapeamento/v1/consolidado/index.md","sha256":"75d70be209706528b267476dd8b0e2deb00098d9eb5df7843918f5f0996172d7"},{"path":"../mapeamento/v1/diagramas/camadas.mmd","sha256":"7645f9d03811257fcb04cafc9c5a0bd026e88c2e24b2cf18c0a9106d1d7d48b4"},{"path":"../mapeamento/v1/diagramas/camadas.svg","sha256":"bac0b34c67a2e0f5c878f23b17106e977343498db80594f3a1ff7af6abb28533"},{"path":"../mapeamento/v1/diagramas/dependencias.mmd","sha256":"89b97bc633e284b9d7e57ac3f3bb532f05aaa2b6041e0576b4d25b12d6da5ffd"},{"path":"../mapeamento/v1/diagramas/dependencias.svg","sha256":"b46448e2fa438514b0d0b5686d3c29a36cd59a8b0e8db16183ca6a9fa0cfa59b"},{"path":"../mapeamento/v1/evidencias/README.md","sha256":"37a8931fc26d39ca2a9153f91371aafd25cf8f6e4581ac2659cc4fc0907bf7c4"},{"path":"../mapeamento/v1/evidencias/evidence-report.json","sha256":"28b3574e18bafe16019a40244c15834cbbcf61d8985ed96b24814bac654ee96f"},{"path":"02-canon.json","sha256":"5f659c20cb085231e6400b15f1ec51a65e03543f4924110fd0a02aeeeb99cead"},{"path":"05-contracts/domain-result.schema.json","sha256":"a0a6866a9a5e60c9a80b7ed735ef6e80c3b4bcae62a1444b3cbcf732e3aae42f"}],"output_sha256":"f11fdd5a83ab03f1fa18204046b47ece1e3e91fec909ddce087c33c1d02129ba","status":"stale"},{"artifact":"evidence-results","path":"checks/diagram-consistency.json","position_key":"v1:checks:d-diagram-consistency","inputs":[{"path":"../mapeamento/v1/consolidado/acoplamento.md","sha256":"81dde9972f891223e5cfb52ad75f1d4c1113c80eb9261e4bd011ed07bc6c4b62"},{"path":"../mapeamento/v1/consolidado/index.md","sha256":"75d70be209706528b267476dd8b0e2deb00098d9eb5df7843918f5f0996172d7"},{"path":"../mapeamento/v1/diagramas/camadas.mmd","sha256":"7645f9d03811257fcb04cafc9c5a0bd026e88c2e24b2cf18c0a9106d1d7d48b4"},{"path":"../mapeamento/v1/diagramas/camadas.svg","sha256":"bac0b34c67a2e0f5c878f23b17106e977343498db80594f3a1ff7af6abb28533"},{"path":"../mapeamento/v1/diagramas/dependencias.mmd","sha256":"89b97bc633e284b9d7e57ac3f3bb532f05aaa2b6041e0576b4d25b12d6da5ffd"},{"path":"../mapeamento/v1/diagramas/dependencias.svg","sha256":"b46448e2fa438514b0d0b5686d3c29a36cd59a8b0e8db16183ca6a9fa0cfa59b"},{"path":"../mapeamento/v1/evidencias/README.md","sha256":"37a8931fc26d39ca2a9153f91371aafd25cf8f6e4581ac2659cc4fc0907bf7c4"},{"path":"../mapeamento/v1/evidencias/evidence-report.json","sha256":"28b3574e18bafe16019a40244c15834cbbcf61d8985ed96b24814bac654ee96f"},{"path":"02-canon.json","sha256":"5f659c20cb085231e6400b15f1ec51a65e03543f4924110fd0a02aeeeb99cead"},{"path":"05-contracts/domain-result.schema.json","sha256":"a0a6866a9a5e60c9a80b7ed735ef6e80c3b4bcae62a1444b3cbcf732e3aae42f"}],"output_sha256":"29b7cb301b546f46cab0b50ea20a44481c0513fd675e84f60c00a9e722cf4fab","status":"current"},{"artifact":"independent-review","path":"revisao/independente.md","position_key":"v1:independent-review","inputs":[{"path":"../mapeamento/v1/checks/citation-resolution.json","sha256":"480749ddcd63cbf68a9053cc63280c45a4dfd66808b23de00cf02b2240c306d9"},{"path":"../mapeamento/v1/checks/coverage.json","sha256":"7acde7d08cbc3f1416661fa9000e75dff84a3ca8e9aafd665c3acf9a9141207f"},{"path":"../mapeamento/v1/checks/dependency-evidence.json","sha256":"57806383c9b91a58358ae27c82f1130d1a54959fbe88590fdc663fe1fac960e4"},{"path":"../mapeamento/v1/checks/diagram-consistency.json","sha256":"29b7cb301b546f46cab0b50ea20a44481c0513fd675e84f60c00a9e722cf4fab"},{"path":"../mapeamento/v1/checks/schema-validation.json","sha256":"f11fdd5a83ab03f1fa18204046b47ece1e3e91fec909ddce087c33c1d02129ba"},{"path":"../mapeamento/v1/consolidado/acoplamento.md","sha256":"81dde9972f891223e5cfb52ad75f1d4c1113c80eb9261e4bd011ed07bc6c4b62"},{"path":"../mapeamento/v1/consolidado/index.md","sha256":"75d70be209706528b267476dd8b0e2deb00098d9eb5df7843918f5f0996172d7"},{"path":"../mapeamento/v1/evidencias/evidence-report.json","sha256":"28b3574e18bafe16019a40244c15834cbbcf61d8985ed96b24814bac654ee96f"},{"path":"02-canon.json","sha256":"5f659c20cb085231e6400b15f1ec51a65e03543f4924110fd0a02aeeeb99cead"},{"path":"state/owner-decisions.jsonl","sha256":"cf2b104d3df0c7322f595ae0a85618643d0f7845ce430f95968b7af4052cdee3"}],"output_sha256":null,"status":"pending"},{"artifact":"review-result","path":"checks/review-findings.json","position_key":"v1:checks:d-review-findings","inputs":[{"path":"02-canon.json","sha256":"5f659c20cb085231e6400b15f1ec51a65e03543f4924110fd0a02aeeeb99cead"},{"path":"05-contracts/domain-result.schema.json","sha256":"a0a6866a9a5e60c9a80b7ed735ef6e80c3b4bcae62a1444b3cbcf732e3aae42f"},{"path":"open-notes.json","sha256":"040cd94430ae39b6474f7229a0dd05ec703a78755755cccf473e4c702ad06d16"},{"path":"state/notes-status.jsonl","sha256":"445654fd84d067c490d2f747d10e2e4c4969497cde330416fa13f3030765a6d4"},{"path":"state/owner-decisions.jsonl","sha256":"cf2b104d3df0c7322f595ae0a85618643d0f7845ce430f95968b7af4052cdee3"}],"output_sha256":null,"status":"pending"}]}
````

### Manifest — contagens por status — SUMÁRIO DERIVADO

**Contagens calculadas do JSON integral acima; as 40 entradas completas estão no bloco resserializado.**

````json
{
  "entry_count": 40,
  "status_counts": {
    "current": 7,
    "pending": 2,
    "stale": 31
  }
}
````

## Resultado de domínio — citation-resolution.json

**FONTE INTEGRAL:** `/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/baseline-v1/map/checks/citation-resolution.json`  
**SHA-256:** `f05ca8fbc7c74ca338fd42f9f29f421ede2f497981a50f1d4b25e8f68237426c`  
Prefixos `linha:` acrescentados; nenhuma linha da fonte foi omitida.

````json
     1: {
     2:   "contract_version": "1",
     3:   "gate": "d-citation-resolution",
     4:   "magnitude": "100.00% of 2422 citations resolved (2422 verified, 0 failed); 0 unknown evidence references; 0 unreferenced structural claims; 0 failed claims; 0 missing guides",
     5:   "limit": "100% resolved; 0 unreferenced structural claims",
     6:   "result": "pass",
     7:   "inputs": [
     8:     {
     9:       "path": "../../../../../home2/tmp/mapeamento-arquitetural/dependency-analyst/dependency_graph_data.py",
    10:       "sha256": "f9e8851f005d5ce0ec07ea1c85014d762039bfd63e65d6ffc2db9b725da3b512"
    11:     },
    12:     {
    13:       "path": "../mapeamento/v1/apis/public-apis.json",
    14:       "sha256": "5d3cc4f62a368e3d8dc3456a1ee6a60d33fabf0984b01d0b57822ee9265bee14"
    15:     },
    16:     {
    17:       "path": "../mapeamento/v1/assembly-manifest.json",
    18:       "sha256": "651e636eeb84024a226e223cc2c8e7967ea82cd6384a123fc9aa019978a241d0"
    19:     },
    20:     {
    21:       "path": "../mapeamento/v1/bibliotecas/ent_geovation_sai_geovation.map.json",
    22:       "sha256": "4f1d68836c93b68240630f0710b2b73c0275ec2ccdb2e91819e9b4cb88ffd905"
    23:     },
    24:     {
    25:       "path": "../mapeamento/v1/bibliotecas/ent_geovation_sai_geovation.md",
    26:       "sha256": "87703bbaccc35d48421687935292af549e1ba2f546406b7ac10436f60af40859"
    27:     },
    28:     {
    29:       "path": "../mapeamento/v1/bibliotecas/ent_itp.map.json",
    30:       "sha256": "f3cece30680a24fdaa5fba1a70cf3dcbc09052d28c55be8d516515b99f3ae5dd"
    31:     },
    32:     {
    33:       "path": "../mapeamento/v1/bibliotecas/ent_itp.md",
    34:       "sha256": "29b45c1fc9ddc02ced894a4286238ff87acdc75a4e1d0f8089015b77450cf49f"
    35:     },
    36:     {
    37:       "path": "../mapeamento/v1/bibliotecas/itp-external.map.json",
    38:       "sha256": "1ba29a11df184e216c977ca64a231611ec7ad5a93dd4741558b60a7d63fe356e"
    39:     },
    40:     {
    41:       "path": "../mapeamento/v1/bibliotecas/itp-external.md",
    42:       "sha256": "7f04b3f6de101f4f20288e223c9a85df3963973dc576e79fdc9580a0b51a312b"
    43:     },
    44:     {
    45:       "path": "../mapeamento/v1/bibliotecas/itp.map.json",
    46:       "sha256": "d3e6772d296db0c84b9a732f2eb8272aa993c51147d550f8fb58587bce1600c2"
    47:     },
    48:     {
    49:       "path": "../mapeamento/v1/bibliotecas/itp.md",
    50:       "sha256": "aecffa9c75a2cfcd29b07e5f09225ec52a3d63f9849ebe11b99a91a08ec2b1c7"
    51:     },
    52:     {
    53:       "path": "../mapeamento/v1/bibliotecas/pyitp.map.json",
    54:       "sha256": "7ff3e8693fd5e295724e4c1f5d45fb0f8ea8468e5a54122fffc21738d1cd18d7"
    55:     },
    56:     {
    57:       "path": "../mapeamento/v1/bibliotecas/pyitp.md",
    58:       "sha256": "ee756ba5d38a29343a080192a49eaf81767b5e8fea1eabb24ac7d80b9360242e"
    59:     },
    60:     {
    61:       "path": "../mapeamento/v1/bibliotecas/sai_itp.map.json",
    62:       "sha256": "c996c6874d4c99abe6c7982a2e3a58359a294e4419ad3b5bd08d77d6badde260"
    63:     },
    64:     {
    65:       "path": "../mapeamento/v1/bibliotecas/sai_itp.md",
    66:       "sha256": "bf484beab7f14541157528fe7514c7f73a958b1425d8f4c9f46cb86417fe207c"
    67:     },
    68:     {
    69:       "path": "../mapeamento/v1/bibliotecas/templates.map.json",
    70:       "sha256": "c728f53618157aec89b6e43e253e66f3bb0f85fe805620c5ef6b3d3ec30c6067"
    71:     },
    72:     {
    73:       "path": "../mapeamento/v1/bibliotecas/templates.md",
    74:       "sha256": "bde8ce173d131e10915c7fbde4f335e3e2957e99002565fb5d5425532fe06260"
    75:     },
    76:     {
    77:       "path": "../mapeamento/v1/bibliotecas/tupi.map.json",
    78:       "sha256": "218c633726a069f6826c1856338fc0831b79d4daf7d6ccae417193051af040b5"
    79:     },
    80:     {
    81:       "path": "../mapeamento/v1/bibliotecas/tupi.md",
    82:       "sha256": "49a7291221b68f124f713a185ad0c3938d77ecd3e12cbd3efd307d008bf7a5c9"
    83:     },
    84:     {
    85:       "path": "../mapeamento/v1/bibliotecas/uitp_indexer.map.json",
    86:       "sha256": "e34a5757f30a0210af4a411a5426f657641a6275c6268d980c6765699e082fd6"
    87:     },
    88:     {
    89:       "path": "../mapeamento/v1/bibliotecas/uitp_indexer.md",
    90:       "sha256": "bf3e1326a0d73dccec086d821afea44963c047d536666da7e6d6e92948aff185"
    91:     },
    92:     {
    93:       "path": "../mapeamento/v1/bibliotecas/xtplib_c.map.json",
    94:       "sha256": "ce5d0c27ce0f430b19bd59455db4e324e716955b1bc451ab630d727daf91f4de"
    95:     },
    96:     {
    97:       "path": "../mapeamento/v1/bibliotecas/xtplib_c.md",
    98:       "sha256": "139564adbe22d0114caace37987afaa6163b69edf755bf36297b9b161b08cd49"
    99:     },
   100:     {
   101:       "path": "../mapeamento/v1/consolidado/acoplamento.md",
   102:       "sha256": "81dde9972f891223e5cfb52ad75f1d4c1113c80eb9261e4bd011ed07bc6c4b62"
   103:     },
   104:     {
   105:       "path": "../mapeamento/v1/consolidado/index.md",
   106:       "sha256": "75d70be209706528b267476dd8b0e2deb00098d9eb5df7843918f5f0996172d7"
   107:     },
   108:     {
   109:       "path": "../mapeamento/v1/dependencias/dependency-graph.json",
   110:       "sha256": "1f30f1fd13e106ef6c378a7da4921451f21a59d2b46f0e64c98880ce9e0d9000"
   111:     },
   112:     {
   113:       "path": "../mapeamento/v1/estado/state-ownership.json",
   114:       "sha256": "60de2d3130632f0c0943a9ef8bc464cb73607adf9fe9081c2e9070b96875937b"
   115:     },
   116:     {
   117:       "path": "../mapeamento/v1/evidencias/README.md",
   118:       "sha256": "37a8931fc26d39ca2a9153f91371aafd25cf8f6e4581ac2659cc4fc0907bf7c4"
   119:     },
   120:     {
   121:       "path": "../mapeamento/v1/evidencias/evidence-report.json",
   122:       "sha256": "28b3574e18bafe16019a40244c15834cbbcf61d8985ed96b24814bac654ee96f"
   123:     },
   124:     {
   125:       "path": "../mapeamento/v1/evidencias/source-snapshots.json",
   126:       "sha256": "6240b20cc48cef4f005cda137a301195f4a48752b470ade5d5270f0ba90f80e1"
   127:     },
   128:     {
   129:       "path": "../mapeamento/v1/inventario/README.md",
   130:       "sha256": "d34bf2834f8f5f00dfe46bb96a090316ff60447265c07f88c895cc5b4c2fa3b8"
   131:     },
   132:     {
   133:       "path": "../mapeamento/v1/inventario/bibliotecas.json",
   134:       "sha256": "eefe69eb6e31be9e1b12451052f177c427df6b61e6bb49c7fdbf86d71b470ebd"
   135:     },
   136:     {
   137:       "path": "05-contracts/assembly-manifest.schema.json",
   138:       "sha256": "4986bce04a4f76db195787799e2d7ce1807410e3b8d2525878d7ad33c719ce4e"
   139:     },
   140:     {
   141:       "path": "05-contracts/dependency-graph.schema.json",
   142:       "sha256": "62f684e62fb6a638dae8e4413c788692dc6528509db2aaf146ef87785ef026d8"
   143:     },
   144:     {
   145:       "path": "05-contracts/evidence-report.schema.json",
   146:       "sha256": "8358371086e1792b51cac07e600ce42e4ab0918352cb18bd9d2319e7bf602347"
   147:     },
   148:     {
   149:       "path": "05-contracts/evidence.schema.json",
   150:       "sha256": "68441e942779eda9469e7d553eb970e58cc2340374d6df12b1ef09b6320d269e"
   151:     },
   152:     {
   153:       "path": "05-contracts/library-inventory.schema.json",
   154:       "sha256": "f841a0f9e7c53950541b78cf91aad6d6198d851c11dcfcc00970037a9bfb24cb"
   155:     },
   156:     {
   157:       "path": "05-contracts/library-map.schema.json",
   158:       "sha256": "5587e1a0bf30fefa508ebae4ff62ed523ac70388a29564e44665db6948165972"
   159:     },
   160:     {
   161:       "path": "05-contracts/public-api-catalog.schema.json",
   162:       "sha256": "54c5073d5e3f0a19c5b7ab496665668b2fa5a0911c5c9844b265100e01f14f08"
   163:     },
   164:     {
   165:       "path": "05-contracts/state-ownership.schema.json",
   166:       "sha256": "12fc92f1f5f3aaccc096396ca2efffb9797e44070b8ab56e932a63f3a233352a"
   167:     }
   168:   ]
   169: }
````

## Resultado de domínio — coverage.json

**FONTE INTEGRAL:** `/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/baseline-v1/map/checks/coverage.json`  
**SHA-256:** `7acde7d08cbc3f1416661fa9000e75dff84a3ca8e9aafd665c3acf9a9141207f`  
Prefixos `linha:` acrescentados; nenhuma linha da fonte foi omitida.

````json
     1: {
     2:   "contract_version": "1",
     3:   "gate": "d-coverage",
     4:   "magnitude": "100.00% of 10 eligible identities accounted (10 real maps, 0 owner exclusions); 0 unexplained; 3 automatic not-library exclusions; 0 stale pending statuses",
     5:   "limit": "100% accounted; 0 unexplained eligible target",
     6:   "result": "pass",
     7:   "inputs": [
     8:     {
     9:       "path": "../mapeamento/v1/bibliotecas/ent_geovation_sai_geovation.map.json",
    10:       "sha256": "4f1d68836c93b68240630f0710b2b73c0275ec2ccdb2e91819e9b4cb88ffd905"
    11:     },
    12:     {
    13:       "path": "../mapeamento/v1/bibliotecas/ent_itp.map.json",
    14:       "sha256": "f3cece30680a24fdaa5fba1a70cf3dcbc09052d28c55be8d516515b99f3ae5dd"
    15:     },
    16:     {
    17:       "path": "../mapeamento/v1/bibliotecas/itp-external.map.json",
    18:       "sha256": "1ba29a11df184e216c977ca64a231611ec7ad5a93dd4741558b60a7d63fe356e"
    19:     },
    20:     {
    21:       "path": "../mapeamento/v1/bibliotecas/itp.map.json",
    22:       "sha256": "d3e6772d296db0c84b9a732f2eb8272aa993c51147d550f8fb58587bce1600c2"
    23:     },
    24:     {
    25:       "path": "../mapeamento/v1/bibliotecas/pyitp.map.json",
    26:       "sha256": "7ff3e8693fd5e295724e4c1f5d45fb0f8ea8468e5a54122fffc21738d1cd18d7"
    27:     },
    28:     {
    29:       "path": "../mapeamento/v1/bibliotecas/sai_itp.map.json",
    30:       "sha256": "c996c6874d4c99abe6c7982a2e3a58359a294e4419ad3b5bd08d77d6badde260"
    31:     },
    32:     {
    33:       "path": "../mapeamento/v1/bibliotecas/templates.map.json",
    34:       "sha256": "c728f53618157aec89b6e43e253e66f3bb0f85fe805620c5ef6b3d3ec30c6067"
    35:     },
    36:     {
    37:       "path": "../mapeamento/v1/bibliotecas/tupi.map.json",
    38:       "sha256": "218c633726a069f6826c1856338fc0831b79d4daf7d6ccae417193051af040b5"
    39:     },
    40:     {
    41:       "path": "../mapeamento/v1/bibliotecas/uitp_indexer.map.json",
    42:       "sha256": "e34a5757f30a0210af4a411a5426f657641a6275c6268d980c6765699e082fd6"
    43:     },
    44:     {
    45:       "path": "../mapeamento/v1/bibliotecas/xtplib_c.map.json",
    46:       "sha256": "ce5d0c27ce0f430b19bd59455db4e324e716955b1bc451ab630d727daf91f4de"
    47:     },
    48:     {
    49:       "path": "../mapeamento/v1/inventario/bibliotecas.json",
    50:       "sha256": "eefe69eb6e31be9e1b12451052f177c427df6b61e6bb49c7fdbf86d71b470ebd"
    51:     },
    52:     {
    53:       "path": "02-canon.json",
    54:       "sha256": "5f659c20cb085231e6400b15f1ec51a65e03543f4924110fd0a02aeeeb99cead"
    55:     },
    56:     {
    57:       "path": "05-contracts/library-inventory.schema.json",
    58:       "sha256": "f841a0f9e7c53950541b78cf91aad6d6198d851c11dcfcc00970037a9bfb24cb"
    59:     },
    60:     {
    61:       "path": "05-contracts/library-map.schema.json",
    62:       "sha256": "5587e1a0bf30fefa508ebae4ff62ed523ac70388a29564e44665db6948165972"
    63:     },
    64:     {
    65:       "path": "state/owner-decisions.jsonl",
    66:       "sha256": "cf2b104d3df0c7322f595ae0a85618643d0f7845ce430f95968b7af4052cdee3"
    67:     }
    68:   ]
    69: }
````

## Resultado de domínio — dependency-evidence.json

**FONTE INTEGRAL:** `/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/baseline-v1/map/checks/dependency-evidence.json`  
**SHA-256:** `57806383c9b91a58358ae27c82f1130d1a54959fbe88590fdc663fe1fac960e4`  
Prefixos `linha:` acrescentados; nenhuma linha da fonte foi omitida.

````json
     1: {
     2:   "contract_version": "1",
     3:   "gate": "d-dependency-evidence",
     4:   "magnitude": "0 unsupported edges; 0 reversed edges; 0 fan-in/fan-out mismatches; 0 cycles; scope: 99/99 edges supported by 108 resolved evidence references (36 include, 37 link, 26 symbol); 27 nodes",
     5:   "limit": "0 unsupported edges; 0 reversed edges",
     6:   "result": "pass",
     7:   "inputs": [
     8:     {
     9:       "path": "../../../../../../up21/LibEngine/Fontes/mod_Paralelismo_c.f90",
    10:       "sha256": "6fe0b4c1d42d368902ab4b0d07738abee01cd89bd1ee22a314d97d4171b390f5"
    11:     },
    12:     {
    13:       "path": "../../../../../../up21/adaptador_itp/Fontes/adaptador_itp.c",
    14:       "sha256": "d0b44c0c3faaf9708a54b74996c00a89be74cf6e8faeaca2dbe4f5dfe76c7db5"
    15:     },
    16:     {
    17:       "path": "../../../../../../up21/cctools-7.4/work_queue/src/work_queue.c",
    18:       "sha256": "559aae6e1cbb74a62c657ff1dfe3cfe569478aec5763ad8c48a4f1c354a7e621"
    19:     },
    20:     {
    21:       "path": "../../../../../../up21/grid/Fontes/grid.c",
    22:       "sha256": "6f6dd5d03e66967c1321b182289a77676bc5dd92bc24057792e21c6fcf6b620c"
    23:     },
    24:     {
    25:       "path": "../../../../../home2/tmp/mapeamento-arquitetural/dependency-analyst/dependency_graph_data.py",
    26:       "sha256": "f9e8851f005d5ce0ec07ea1c85014d762039bfd63e65d6ffc2db9b725da3b512"
    27:     },
    28:     {
    29:       "path": "../../../../../home2/tmp/mapeamento-arquitetural/mapper-uitp-indexer.md",
    30:       "sha256": "fbc57aa3680e9491cfdffc4cc99844edf94e7e1eb8e2772225de5a88ebdd80f1"
    31:     },
    32:     {
    33:       "path": "../../../../../home2/tmp/mapeamento-arquitetural/mapper-xtplib-c.md",
    34:       "sha256": "16b3e5fbe8e6eb271817311f04991a0dde86450444c837adb3be4f683938d4c4"
    35:     },
    36:     {
    37:       "path": "../../../../../home2/tmp/mapeamento-arquitetural/sai_itp-head/Comum/Makefile",
    38:       "sha256": "ec03a4de37032f94e8e18aa143256666ded1be21a709f9a062d3e42fd59d8264"
    39:     },
    40:     {
    41:       "path": "../../../../../home2/tmp/mapeamento-arquitetural/sai_itp-head/Comum/sai_itp.c",
    42:       "sha256": "7dcfe2edcceeec69212f0a8472b69e07391d56a44bf308799cd5b8e933b5b938"
    43:     },
    44:     {
    45:       "path": "../../../../../home2/tmp/mapeamento-arquitetural/sai_itp-head/Comum/sai_itp.h",
    46:       "sha256": "c2691bfc0cf1aa0887c3b820d4915178c5da5e791ca1949c901fb60acf4d99a1"
    47:     },
    48:     {
    49:       "path": "../../../../../home2/tmp/mapeamento-arquitetural/sai_itp-head/Promax/Makefile",
    50:       "sha256": "8c38a84a7891715e0b223bd740a31ee0551ecce11c81740973aeaa957364d926"
    51:     },
    52:     {
    53:       "path": "../../../../../home2/tmp/mapeamento-arquitetural/sai_itp-head/Promax/sai.c",
    54:       "sha256": "018a9352d4d1dadc329b8d29dfc0593e1af648efb1e1abbe1111d7b1fe436a1c"
    55:     },
    56:     {
    57:       "path": "../../../../../home2/tmp/mapeamento-arquitetural/sai_itp-head/Websintesi/Fontes/sai_itp.c",
    58:       "sha256": "67c0f7d0ea450dabacfecbd168ebe7c244c89fac3e3c2c26aa2ca2fdf17e8d30"
    59:     },
    60:     {
    61:       "path": "../../../../../home2/tmp/mapeamento-arquitetural/sai_itp-head/Websintesi/Fontes/tgmake_usr_set_ambiente.sh",
    62:       "sha256": "1be127613006dfc64fe1bbdef173246a696852442de23f4fcff3ad677c7a0202"
    63:     },
    64:     {
    65:       "path": "../../../../../home2/tmp/mapper-tupi-evidence.json",
    66:       "sha256": "a19f930745833ffac489ffe808abed8db2fe5933e91b3dbaa88b14cab28c068d"
    67:     },
    68:     {
    69:       "path": "../../../ent_geovation/Websintesi/Fontes/Makefile",
    70:       "sha256": "22f120b8b62332d64e6882a3eb1b81f87faa9a432f4faa84ef2e357cab1a43cb"
    71:     },
    72:     {
    73:       "path": "../../../ent_geovation/Websintesi/Fontes/ent_geovation.c",
    74:       "sha256": "c64638280c2228b1f58c7c7315a8065e72bd66e3b5ee1a12868875a53d385839"
    75:     },
    76:     {
    77:       "path": "../../../ent_geovation/Websintesi/Fontes/set_ambiente.sh",
    78:       "sha256": "652e44cb145a0c2e9d24f45024f7345f77171e3582dd62ccc0fa9c0e0e07b503"
    79:     },
    80:     {
    81:       "path": "../../../ent_itp/Comum/Makefile",
    82:       "sha256": "736fce8f26f717b47077d8d9a25f3078861a26be064b2ae6b175dd2f72ef94dc"
    83:     },
    84:     {
    85:       "path": "../../../ent_itp/Comum/itp_grid.c",
    86:       "sha256": "b3cc231ac43d060c9cf29dea1255a0337829b459eb3389208161d0ab57b35b8c"
    87:     },
    88:     {
    89:       "path": "../../../ent_itp/Comum/itp_grid.h",
    90:       "sha256": "32b780db7c4eae2aa2e921733ddc02475528e9420867cf74fec3ed00705b44ac"
    91:     },
    92:     {
    93:       "path": "../../../ent_itp/Websintesi/Fontes/ent.c",
    94:       "sha256": "b9ccb8c1ee2c7ac300cf4dd1ed5ca128036002b5a3751b3934d0ee5309ee0214"
    95:     },
    96:     {
    97:       "path": "../../../ent_itp/Websintesi/Fontes/tgmake_usr_set_ambiente.sh",
    98:       "sha256": "555a73c094188fbff818b977abb312990305a3f9e8ddc48da1fb440da53f1ee7"
    99:     },
   100:     {
   101:       "path": "../../../itp-external/code-samples/sample/Makefile",
   102:       "sha256": "47ed4e78599ced2c6ec33b871bfee7461f939f4d284772af1098ab16ff12e46f"
   103:     },
   104:     {
   105:       "path": "../../../itp-external/code-samples/sample/sample.c",
   106:       "sha256": "1dd871b0d59894d5c097d018b55fe3cc2b9dcc55eb9e9362c548b98d1eed21b3"
   107:     },
   108:     {
   109:       "path": "../../../itp-external/code-samples/sample_index/Makefile",
   110:       "sha256": "885d620fcfcedd87832691c2477492e658404c0ce4a8cdb06d5cd96217065d83"
   111:     },
   112:     {
   113:       "path": "../../../itp-external/code-samples/sample_index/sample_index.c",
   114:       "sha256": "778f9037b5970d222b2b68923b01fb0014dc008264e58520f57efd6e573c4173"
   115:     },
   116:     {
   117:       "path": "../../../itp-external/libitp/Makefile",
   118:       "sha256": "2ba8fe7a4aaed99800229a61e196a6cc3aa874f81b07bb37dca436fe759905a2"
   119:     },
   120:     {
   121:       "path": "../../../itp-external/libitp/descriptor_file.c",
   122:       "sha256": "82a5dc5aed247ee1cdcffca1036c91516110bdcf33f910477f6a636e618963ad"
   123:     },
   124:     {
   125:       "path": "../../../itp-external/libitp/khash.h",
   126:       "sha256": "9b668d465e323b64d074e061e9f5cdbe3e91b2568f5d688a91b3975f909428e8"
   127:     },
   128:     {
   129:       "path": "../../../itp-external/libtupi/Makefile",
   130:       "sha256": "34ba19649b272f91f362bc48937a2d41a35bc579bb6f0d0e762a0941ecd210cd"
   131:     },
   132:     {
   133:       "path": "../../../itp-external/libtupi/tupi_data_map.c",
   134:       "sha256": "cbe0fff6e3c9bdacadd439e61d6696e4c4c69729f47eaab9c45f54dbd182ae58"
   135:     },
   136:     {
   137:       "path": "../../../itp-external/libtupi/tupi_io.c",
   138:       "sha256": "36a1ed85999832b6d77cb2566ef9e53d944b5a5a60350afd798fe99039878e8a"
   139:     },
   140:     {
   141:       "path": "../../../itp-external/libuitp_indexer/Makefile",
   142:       "sha256": "691374cd6e718eff2129617125e6f5776a286cdce99e6837bab4a194b5652897"
   143:     },
   144:     {
   145:       "path": "../../../itp-external/libuitp_indexer/uitp_indexed_iter.c",
   146:       "sha256": "172b144a456ae8a5b060b4dd93356725c15af12bd73ac5f45bee86ab245a19e8"
   147:     },
   148:     {
   149:       "path": "../../../itp-external/libuitp_indexer/uitp_indexer.c",
   150:       "sha256": "329d91c0742f4e1608fe4ec7ad7315fe2be1142b2904d2c606f99e401e73db23"
   151:     },
   152:     {
   153:       "path": "../../../itp-external/libuitp_indexer/uitp_indexer.h",
   154:       "sha256": "a1fe8344b8062f96e986f4ba41c150807df7d7bd6eec18c7d6159754c6fc1915"
   155:     },
   156:     {
   157:       "path": "../../../itp-external/libxtplib_c/Makefile",
   158:       "sha256": "cd67481cc255a66de62ee60b87f5ade7e9849afdf85381199e60aea6cf9f5221"
   159:     },
   160:     {
   161:       "path": "../../../itp-external/libxtplib_c/sglib.h",
   162:       "sha256": "588b5a9e262fae5cca9c10caf5d24140210d0566109e5575368b88a210a01c28"
   163:     },
   164:     {
   165:       "path": "../../../itp-external/libxtplib_c/xtp_reader.c",
   166:       "sha256": "7ff232dd1b79916977606881c4093d059683b57bb7552c05dcfaf3fe17a83866"
   167:     },
   168:     {
   169:       "path": "../../../itp/Fontes/CMakeLists.txt",
   170:       "sha256": "5f95dff7cb127d1d5092fe7469c5d35f0b7d7b0d6b474af7f5501b6d2fd57e6f"
   171:     },
   172:     {
   173:       "path": "../../../itp/Fontes/data.c",
   174:       "sha256": "572d1644e8fa7ae6fbff32e2151ee738bff2386508b953a1a945121f98322642"
   175:     },
   176:     {
   177:       "path": "../../../itp/Fontes/descriptor_file.c",
   178:       "sha256": "8fb35bd628219fe49646e92e2e65eef495ef856f8215f9be5ea31d2bb07a62a9"
   179:     },
   180:     {
   181:       "path": "../../../itp/Includes/itp/word.h",
   182:       "sha256": "116cdea8004b634d8bdb7bc1ced31d5ec5cd16420b06dd81823db5816f4a1c8c"
   183:     },
   184:     {
   185:       "path": "../../../pyitp/pyitp.py",
   186:       "sha256": "f8f026aee6b41bca1a8c7ad8699a857de90fd91555de5b49614bae19a73fced0"
   187:     },
   188:     {
   189:       "path": "../../../sai_geovation/Websintesi/Fontes/Makefile",
   190:       "sha256": "837374660b38d51ad56e0bbaf1b2be6804dad4131fc4abf41c015b656f41c334"
   191:     },
   192:     {
   193:       "path": "../../../sai_geovation/Websintesi/Fontes/sai_geovation.c",
   194:       "sha256": "0b79177ecb16740c3125913df07f7bfbccc3af6ee44329860cf8d75de3774a3c"
   195:     },
   196:     {
   197:       "path": "../../../sai_geovation/Websintesi/Fontes/set_ambiente.sh",
   198:       "sha256": "a57318aeaeec072f8c46c64d8f47d8f10dc8540ba4bd832937af1df68f008749"
   199:     },
   200:     {
   201:       "path": "../../../templates/.tgproj/templates.pc",
   202:       "sha256": "f17b0a3fdb8d847464f5981f39a0cb8281ff42b633a7dfb15042d1dec18c52c2"
   203:     },
   204:     {
   205:       "path": "../../../templates/includes/environment/ParallelEnvironmentWorkQueue.h",
   206:       "sha256": "80f8efbe22e6055c0b71a0fc413ea3e22c041d2659bce2efc1f25ced23a52fc6"
   207:     },
   208:     {
   209:       "path": "../../../templates/includes/io/BaseReaderWriterIndexedTupi.h",
   210:       "sha256": "8d5a04521ed29b5ef1f4072de1f9fcbdda32c75c8bb319947d9f56bfae232968"
   211:     },
   212:     {
   213:       "path": "../../../templates/includes/io/BaseReaderWriterTupi.h",
   214:       "sha256": "2cb097b819517f6e5813448f042b0604c83aef2c5b4c473b03e8b6bc30fbfd4a"
   215:     },
   216:     {
   217:       "path": "../../../templates/includes/io/IOSeismicFunction.h",
   218:       "sha256": "b560f4e053a340fdbe22a7a0d20a58dd49aee9f216f63e379ed3585c7a4bc8bb"
   219:     },
   220:     {
   221:       "path": "../../../templates/includes/parameter/CmdLineParameterSeismicFunction.h",
   222:       "sha256": "473d4e9fe76c1863ec3fe32fb9cfd1c2568e5da586cbc08a22b070076fe46b5d"
   223:     },
   224:     {
   225:       "path": "../../../templates/src/Makefile",
   226:       "sha256": "af1e0e5dbed154177caeb5a27378660a671861a37170a32387ff2c8e21dac068"
   227:     },
   228:     {
   229:       "path": "../../../templates/src/environment/ParallelEnvironmentLibEngine.cpp",
   230:       "sha256": "12dfa392e221347f44c3983e5fb8e8844e8e27d79b9a0205ff4bb96098eb5988"
   231:     },
   232:     {
   233:       "path": "../../../templates/src/environment/ParallelEnvironmentWorkQueue.cpp",
   234:       "sha256": "8387fe4fe40a4415e20bc56300d704898d12a40ae121c16cc7c3332fe708ffac"
   235:     },
   236:     {
   237:       "path": "../../../templates/src/io/BaseReaderWriterIndexedTupi.cpp",
   238:       "sha256": "a3dfc6c7f833594618df125531926149ccf95c27e1c2d42f5f26074c9418a2e1"
   239:     },
   240:     {
   241:       "path": "../../../templates/src/io/BaseReaderWriterTupi.cpp",
   242:       "sha256": "a79bd09a4e5d4d2cc56fd9bb5b0d2dffc46df36a0b9ce04d53f880019fbfc904"
   243:     },
   244:     {
   245:       "path": "../../../templates/src/io/IOSeismicFunction.cpp",
   246:       "sha256": "46a5918caf44b47495480eee50887d18324c57cbca00773cf2f93e07f19d9fe0"
   247:     },
   248:     {
   249:       "path": "../../../templates/src/io/ReaderWriterTupiIndexedGatherIterator.cpp",
   250:       "sha256": "9e542bfafa7afb6ff1ddff7f7076a00d7e54faf1bc5426776d31809f69fbc572"
   251:     },
   252:     {
   253:       "path": "../../../tupi/Fontes/CMakeLists.txt",
   254:       "sha256": "0e66dd7b3d0d59bddb2d6d1fb1305ae4e93fdd458094a456dbde165a49a9f570"
   255:     },
   256:     {
   257:       "path": "../../../tupi/Fontes/tupi_io.c",
   258:       "sha256": "d890fc234a861656afb9e3e5f691b9b6ba4e5c0cea2a0a796457d807aafa8ecd"
   259:     },
   260:     {
   261:       "path": "../../../tupi/Fontes/tupi_word.c",
   262:       "sha256": "b9b2c6678eea234d291244b657e391f092e384bb353310ec8a183387a71d323a"
   263:     },
   264:     {
   265:       "path": "../../../tupi/Includes/tupi/tupi_types.h",
   266:       "sha256": "ace124bd5ef5193a6e75199eea1854607cc9d26fa727a7c4c27eba0d5ecd1985"
   267:     },
   268:     {
   269:       "path": "../../../uitp_indexer/Fontes/CMakeLists.txt",
   270:       "sha256": "76158361bf4ea4cbd15147d1de228aa5809d696d63529e22df8d5fa3bf4ec3b1"
   271:     },
   272:     {
   273:       "path": "../../../uitp_indexer/Fontes/uitp_indexed_iter.c",
   274:       "sha256": "f346b1fec92ebb0a967014efd8654d6479ef52ec318d6e3c5a62bbbbd99d4228"
   275:     },
   276:     {
   277:       "path": "../../../uitp_indexer/Fontes/uitp_indexer.c",
   278:       "sha256": "8978e8ee7892125668bcba2c11a28873c30730e24975cbeb33421366e0496508"
   279:     },
   280:     {
   281:       "path": "../../../uitp_indexer/Includes/uitp_indexer.h",
   282:       "sha256": "856ebdbb1c727e29e09634b82e421fa09e6d296b2a6fa0c557f35ee769f9275a"
   283:     },
   284:     {
   285:       "path": "../../../uitp_indexer/Testes/set_ambiente.sh",
   286:       "sha256": "6983da4bba03f209c62a2f3ce9cf7f58f55cd1af3aedd5170ceb6579dcd4bb89"
   287:     },
   288:     {
   289:       "path": "../../../xtplib_c/CMakeLists.txt",
   290:       "sha256": "b8b325868014eb3286ffdd33ec8f2dce5f71b74e6b5c293eefc5fd14a32a8023"
   291:     },
   292:     {
   293:       "path": "../../../xtplib_c/Fontes/sglib.h",
   294:       "sha256": "588b5a9e262fae5cca9c10caf5d24140210d0566109e5575368b88a210a01c28"
   295:     },
   296:     {
   297:       "path": "../../../xtplib_c/Fontes/xtp_read_loader.c",
   298:       "sha256": "f088d6886ded59a48b6f39a943a964f07263828ccc943df2e1e5fcb9bc17b712"
   299:     },
   300:     {
   301:       "path": "../../../xtplib_c/Fontes/xtp_reader.c",
   302:       "sha256": "3f845695950bb8d770b5a560bd283e0717ce7dabc96e3ea6b71dfe13046e2426"
   303:     },
   304:     {
   305:       "path": "../mapeamento/v1/bibliotecas/ent_geovation_sai_geovation.md",
   306:       "sha256": "87703bbaccc35d48421687935292af549e1ba2f546406b7ac10436f60af40859"
   307:     },
   308:     {
   309:       "path": "../mapeamento/v1/bibliotecas/ent_itp.md",
   310:       "sha256": "29b45c1fc9ddc02ced894a4286238ff87acdc75a4e1d0f8089015b77450cf49f"
   311:     },
   312:     {
   313:       "path": "../mapeamento/v1/bibliotecas/itp-external.md",
   314:       "sha256": "7f04b3f6de101f4f20288e223c9a85df3963973dc576e79fdc9580a0b51a312b"
   315:     },
   316:     {
   317:       "path": "../mapeamento/v1/bibliotecas/itp.md",
   318:       "sha256": "aecffa9c75a2cfcd29b07e5f09225ec52a3d63f9849ebe11b99a91a08ec2b1c7"
   319:     },
   320:     {
   321:       "path": "../mapeamento/v1/bibliotecas/pyitp.md",
   322:       "sha256": "ee756ba5d38a29343a080192a49eaf81767b5e8fea1eabb24ac7d80b9360242e"
   323:     },
   324:     {
   325:       "path": "../mapeamento/v1/bibliotecas/sai_itp.md",
   326:       "sha256": "bf484beab7f14541157528fe7514c7f73a958b1425d8f4c9f46cb86417fe207c"
   327:     },
   328:     {
   329:       "path": "../mapeamento/v1/bibliotecas/templates.md",
   330:       "sha256": "bde8ce173d131e10915c7fbde4f335e3e2957e99002565fb5d5425532fe06260"
   331:     },
   332:     {
   333:       "path": "../mapeamento/v1/dependencias/dependency-graph.json",
   334:       "sha256": "1f30f1fd13e106ef6c378a7da4921451f21a59d2b46f0e64c98880ce9e0d9000"
   335:     },
   336:     {
   337:       "path": "../mapeamento/v1/inventario/bibliotecas.json",
   338:       "sha256": "eefe69eb6e31be9e1b12451052f177c427df6b61e6bb49c7fdbf86d71b470ebd"
   339:     },
   340:     {
   341:       "path": "05-contracts/dependency-edge.schema.json",
   342:       "sha256": "febf54bdab9201082452037d9dd4c62484532ec85e52bb4b20c1590b5b1ddea4"
   343:     },
   344:     {
   345:       "path": "05-contracts/dependency-graph.schema.json",
   346:       "sha256": "62f684e62fb6a638dae8e4413c788692dc6528509db2aaf146ef87785ef026d8"
   347:     },
   348:     {
   349:       "path": "05-contracts/domain-result.schema.json",
   350:       "sha256": "a0a6866a9a5e60c9a80b7ed735ef6e80c3b4bcae62a1444b3cbcf732e3aae42f"
   351:     },
   352:     {
   353:       "path": "05-contracts/evidence.schema.json",
   354:       "sha256": "68441e942779eda9469e7d553eb970e58cc2340374d6df12b1ef09b6320d269e"
   355:     }
   356:   ]
   357: }
````

## Resultado de domínio — diagram-consistency.json

**FONTE INTEGRAL:** `/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/baseline-v1/map/checks/diagram-consistency.json`  
**SHA-256:** `29b7cb301b546f46cab0b50ea20a44481c0513fd675e84f60c00a9e722cf4fab`  
Prefixos `linha:` acrescentados; nenhuma linha da fonte foi omitida.

````json
     1: {
     2:   "contract_version": "1",
     3:   "gate": "d-diagram-consistency",
     4:   "magnitude": "0 divergent IDs; 0 divergent edges; 0 stale images; scope: 27 nodes/99 edges across 4 artifacts",
     5:   "limit": "0 divergent ids or edges; 0 stale images",
     6:   "result": "pass",
     7:   "inputs": [
     8:     {
     9:       "path": "../mapeamento/v1/dependencias/dependency-graph.json",
    10:       "sha256": "1f30f1fd13e106ef6c378a7da4921451f21a59d2b46f0e64c98880ce9e0d9000"
    11:     },
    12:     {
    13:       "path": "../mapeamento/v1/diagramas/camadas.mmd",
    14:       "sha256": "7645f9d03811257fcb04cafc9c5a0bd026e88c2e24b2cf18c0a9106d1d7d48b4"
    15:     },
    16:     {
    17:       "path": "../mapeamento/v1/diagramas/camadas.svg",
    18:       "sha256": "bac0b34c67a2e0f5c878f23b17106e977343498db80594f3a1ff7af6abb28533"
    19:     },
    20:     {
    21:       "path": "../mapeamento/v1/diagramas/dependencias.mmd",
    22:       "sha256": "89b97bc633e284b9d7e57ac3f3bb532f05aaa2b6041e0576b4d25b12d6da5ffd"
    23:     },
    24:     {
    25:       "path": "../mapeamento/v1/diagramas/dependencias.svg",
    26:       "sha256": "b46448e2fa438514b0d0b5686d3c29a36cd59a8b0e8db16183ca6a9fa0cfa59b"
    27:     }
    28:   ]
    29: }
````

## Resultado de domínio — schema-validation.json

**FONTE INTEGRAL:** `/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/baseline-v1/map/checks/schema-validation.json`  
**SHA-256:** `5f8d048993e79fe994da7d5440e1323afeadb4208023574e37b742cd8f33dc7a`  
Prefixos `linha:` acrescentados; nenhuma linha da fonte foi omitida.

````json
     1: {
     2:   "contract_version": "1",
     3:   "gate": "d-schema-validation",
     4:   "magnitude": "0 invalid documents/relationships across 16 schema documents; 0 unknown fields",
     5:   "limit": "0 invalid documents; 0 unknown fields",
     6:   "result": "pass",
     7:   "inputs": [
     8:     {
     9:       "path": "../mapeamento/v1/apis/public-apis.json",
    10:       "sha256": "5d3cc4f62a368e3d8dc3456a1ee6a60d33fabf0984b01d0b57822ee9265bee14"
    11:     },
    12:     {
    13:       "path": "../mapeamento/v1/assembly-manifest.json",
    14:       "sha256": "651e636eeb84024a226e223cc2c8e7967ea82cd6384a123fc9aa019978a241d0"
    15:     },
    16:     {
    17:       "path": "../mapeamento/v1/bibliotecas/ent_geovation_sai_geovation.map.json",
    18:       "sha256": "4f1d68836c93b68240630f0710b2b73c0275ec2ccdb2e91819e9b4cb88ffd905"
    19:     },
    20:     {
    21:       "path": "../mapeamento/v1/bibliotecas/ent_itp.map.json",
    22:       "sha256": "f3cece30680a24fdaa5fba1a70cf3dcbc09052d28c55be8d516515b99f3ae5dd"
    23:     },
    24:     {
    25:       "path": "../mapeamento/v1/bibliotecas/itp-external.map.json",
    26:       "sha256": "1ba29a11df184e216c977ca64a231611ec7ad5a93dd4741558b60a7d63fe356e"
    27:     },
    28:     {
    29:       "path": "../mapeamento/v1/bibliotecas/itp.map.json",
    30:       "sha256": "d3e6772d296db0c84b9a732f2eb8272aa993c51147d550f8fb58587bce1600c2"
    31:     },
    32:     {
    33:       "path": "../mapeamento/v1/bibliotecas/pyitp.map.json",
    34:       "sha256": "7ff3e8693fd5e295724e4c1f5d45fb0f8ea8468e5a54122fffc21738d1cd18d7"
    35:     },
    36:     {
    37:       "path": "../mapeamento/v1/bibliotecas/sai_itp.map.json",
    38:       "sha256": "c996c6874d4c99abe6c7982a2e3a58359a294e4419ad3b5bd08d77d6badde260"
    39:     },
    40:     {
    41:       "path": "../mapeamento/v1/bibliotecas/templates.map.json",
    42:       "sha256": "c728f53618157aec89b6e43e253e66f3bb0f85fe805620c5ef6b3d3ec30c6067"
    43:     },
    44:     {
    45:       "path": "../mapeamento/v1/bibliotecas/tupi.map.json",
    46:       "sha256": "218c633726a069f6826c1856338fc0831b79d4daf7d6ccae417193051af040b5"
    47:     },
    48:     {
    49:       "path": "../mapeamento/v1/bibliotecas/uitp_indexer.map.json",
    50:       "sha256": "e34a5757f30a0210af4a411a5426f657641a6275c6268d980c6765699e082fd6"
    51:     },
    52:     {
    53:       "path": "../mapeamento/v1/bibliotecas/xtplib_c.map.json",
    54:       "sha256": "ce5d0c27ce0f430b19bd59455db4e324e716955b1bc451ab630d727daf91f4de"
    55:     },
    56:     {
    57:       "path": "../mapeamento/v1/dependencias/dependency-graph.json",
    58:       "sha256": "1f30f1fd13e106ef6c378a7da4921451f21a59d2b46f0e64c98880ce9e0d9000"
    59:     },
    60:     {
    61:       "path": "../mapeamento/v1/estado/state-ownership.json",
    62:       "sha256": "60de2d3130632f0c0943a9ef8bc464cb73607adf9fe9081c2e9070b96875937b"
    63:     },
    64:     {
    65:       "path": "../mapeamento/v1/evidencias/evidence-report.json",
    66:       "sha256": "28b3574e18bafe16019a40244c15834cbbcf61d8985ed96b24814bac654ee96f"
    67:     },
    68:     {
    69:       "path": "../mapeamento/v1/inventario/bibliotecas.json",
    70:       "sha256": "eefe69eb6e31be9e1b12451052f177c427df6b61e6bb49c7fdbf86d71b470ebd"
    71:     },
    72:     {
    73:       "path": "05-contracts/assembly-manifest.schema.json",
    74:       "sha256": "4986bce04a4f76db195787799e2d7ce1807410e3b8d2525878d7ad33c719ce4e"
    75:     },
    76:     {
    77:       "path": "05-contracts/dependency-graph.schema.json",
    78:       "sha256": "62f684e62fb6a638dae8e4413c788692dc6528509db2aaf146ef87785ef026d8"
    79:     },
    80:     {
    81:       "path": "05-contracts/evidence-report.schema.json",
    82:       "sha256": "8358371086e1792b51cac07e600ce42e4ab0918352cb18bd9d2319e7bf602347"
    83:     },
    84:     {
    85:       "path": "05-contracts/library-inventory.schema.json",
    86:       "sha256": "f841a0f9e7c53950541b78cf91aad6d6198d851c11dcfcc00970037a9bfb24cb"
    87:     },
    88:     {
    89:       "path": "05-contracts/library-map.schema.json",
    90:       "sha256": "5587e1a0bf30fefa508ebae4ff62ed523ac70388a29564e44665db6948165972"
    91:     },
    92:     {
    93:       "path": "05-contracts/public-api-catalog.schema.json",
    94:       "sha256": "54c5073d5e3f0a19c5b7ab496665668b2fa5a0911c5c9844b265100e01f14f08"
    95:     },
    96:     {
    97:       "path": "05-contracts/state-ownership.schema.json",
    98:       "sha256": "12fc92f1f5f3aaccc096396ca2efffb9797e44070b8ab56e932a63f3a233352a"
    99:     }
   100:   ]
   101: }
````

## Último validator integral — validator-round3-final.md

**FONTE INTEGRAL:** `/tgdesenv/src/proj0/u4w7/home2/tmp/mapeamento-arquitetural/validator-round3-final.md`  
**SHA-256:** `73d3c18ddd4165ee73d64e4af84445c476a3ac473073d6ffe00f6c96c5423918`  
Prefixos `linha:` acrescentados; nenhuma linha da fonte foi omitida.

````markdown
     1: # Validator report
     2: 
     3: Generated by `08-validator/validator.py`. Deterministic: no date, relative paths,
     4: sorted by document and gate. The prior method document and the list of forbidden
     5: identifiers are passed as arguments and are not quoted here. A pending gate was not
     6: measured, because its input was not provided; it is neither a pass nor a fail.
     7: 
     8: ## Measurements
     9: 
    10: | Document | Gate | Magnitude | Limit | Result |
    11: | --- | --- | --- | --- | --- |
    12: | `../mapeamento/v1/assembly-manifest.json` | `p-contract-shape` | 0 violations | 0 | pass |
    13: | `../mapeamento/v1/bibliotecas/*.map.json` | `p-declared` | proposed, not yet produced | exists | pending |
    14: | `../mapeamento/v1/bibliotecas/*.md` | `p-declared` | proposed, not yet produced | exists | pending |
    15: | `../mapeamento/v1/checks/citation-resolution.json` | `d-citation-resolution` | 100.00% of 2422 citations resolved (2422 verified, 0 failed); 0 unknown evidence references; 0 unreferenced structural claims; 0 failed claims; 0 missing guides | 100% resolved; 0 unreferenced structural claims | pass |
    16: | `../mapeamento/v1/checks/citation-resolution.json` | `p-contract-shape` | 0 violations | 0 | pass |
    17: | `../mapeamento/v1/checks/coverage.json` | `d-coverage` | 100.00% of 10 eligible identities accounted (10 real maps, 0 owner exclusions); 0 unexplained; 3 automatic not-library exclusions; 0 stale pending statuses | 100% accounted; 0 unexplained eligible target | pass |
    18: | `../mapeamento/v1/checks/coverage.json` | `p-contract-shape` | 0 violations | 0 | pass |
    19: | `../mapeamento/v1/checks/dependency-evidence.json` | `d-dependency-evidence` | 0 unsupported edges; 0 reversed edges; 0 fan-in/fan-out mismatches; 0 cycles; scope: 99/99 edges supported by 108 resolved evidence references (36 include, 37 link, 26 symbol); 27 nodes | 0 unsupported edges; 0 reversed edges | pass |
    20: | `../mapeamento/v1/checks/dependency-evidence.json` | `p-contract-shape` | 0 violations | 0 | pass |
    21: | `../mapeamento/v1/checks/diagram-consistency.json` | `d-diagram-consistency` | 0 divergent IDs; 0 divergent edges; 0 stale images; scope: 27 nodes/99 edges across 4 artifacts | 0 divergent ids or edges; 0 stale images | pass |
    22: | `../mapeamento/v1/checks/diagram-consistency.json` | `p-contract-shape` | 0 violations | 0 | pass |
    23: | `../mapeamento/v1/checks/review-findings.json` | `p-declared` | proposed, not yet produced | exists | pending |
    24: | `../mapeamento/v1/checks/schema-validation.json` | `d-schema-validation` | 0 invalid documents/relationships across 16 schema documents; 0 unknown fields | 0 invalid documents; 0 unknown fields | pass |
    25: | `../mapeamento/v1/checks/schema-validation.json` | `p-contract-shape` | 0 violations | 0 | pass |
    26: | `../mapeamento/v1/consolidado/acoplamento.md` | `p-canon-link` | 1 resolved, 0 unresolved | ≥ 1 resolved, 0 unresolved | pass |
    27: | `../mapeamento/v1/consolidado/acoplamento.md` | `p-form` | 0 | 0 | pass |
    28: | `../mapeamento/v1/consolidado/acoplamento.md` | `p-terms` | 0 | 0 | pass |
    29: | `../mapeamento/v1/consolidado/index.md` | `p-canon-link` | 1 resolved, 0 unresolved | ≥ 1 resolved, 0 unresolved | pass |
    30: | `../mapeamento/v1/consolidado/index.md` | `p-form` | 0 | 0 | pass |
    31: | `../mapeamento/v1/consolidado/index.md` | `p-terms` | 0 | 0 | pass |
    32: | `../mapeamento/v1/evidencias/README.md` | `p-canon-link` | 1 resolved, 0 unresolved | ≥ 1 resolved, 0 unresolved | pass |
    33: | `../mapeamento/v1/evidencias/README.md` | `p-form` | 0 | 0 | pass |
    34: | `../mapeamento/v1/evidencias/README.md` | `p-terms` | 0 | 0 | pass |
    35: | `../mapeamento/v1/inventario/README.md` | `p-canon-link` | 1 resolved, 0 unresolved | ≥ 1 resolved, 0 unresolved | pass |
    36: | `../mapeamento/v1/inventario/README.md` | `p-form` | 0 | 0 | pass |
    37: | `../mapeamento/v1/inventario/README.md` | `p-terms` | 0 | 0 | pass |
    38: | `../mapeamento/v1/owner/acceptance.json` | `p-declared` | proposed, not yet produced | exists | pending |
    39: | `../mapeamento/v1/revisao/independente.md` | `p-declared` | proposed, not yet produced | exists | pending |
    40: | `00-brief.md` | `p-anonymity` | 0 paths and dates; identifiers not measured (no list) | 0 | pending |
    41: | `00-brief.md` | `p-canon-link` | 1 resolved, 0 unresolved | ≥ 1 resolved, 0 unresolved | pass |
    42: | `00-brief.md` | `p-efficacy-mark` | 0 | 0 | pass |
    43: | `00-brief.md` | `p-form` | 0 | 0 | pass |
    44: | `00-brief.md` | `p-terms` | 0 | 0 | pass |
    45: | `02-canon.json` | `p-contract-shape` | 0 violations | 0 | pass |
    46: | `03-artifacts.json` | `p-contract-shape` | 16 schema cells, 0 broken | 0 broken | pass |
    47: | `03-artifacts.json` | `p-declared` | 55 files in 29 artifacts, 0 unmapped, shared or unmeasured | 0 | pass |
    48: | `03-artifacts.json` | `p-references` | 0 | 0 | pass |
    49: | `04-roles/dependency-analyst.md` | `p-canon-link` | 1 resolved, 0 unresolved | ≥ 1 resolved, 0 unresolved | pass |
    50: | `04-roles/dependency-analyst.md` | `p-card` | 0 fields missing, 0 placeholders | 0 | pass |
    51: | `04-roles/dependency-analyst.md` | `p-form` | 0 | 0 | pass |
    52: | `04-roles/dependency-analyst.md` | `p-references` | 0 | 0 | pass |
    53: | `04-roles/dependency-analyst.md` | `p-terms` | 0 | 0 | pass |
    54: | `04-roles/evidence-verifier.md` | `p-canon-link` | 1 resolved, 0 unresolved | ≥ 1 resolved, 0 unresolved | pass |
    55: | `04-roles/evidence-verifier.md` | `p-card` | 0 fields missing, 0 placeholders | 0 | pass |
    56: | `04-roles/evidence-verifier.md` | `p-form` | 0 | 0 | pass |
    57: | `04-roles/evidence-verifier.md` | `p-references` | 0 | 0 | pass |
    58: | `04-roles/evidence-verifier.md` | `p-terms` | 0 | 0 | pass |
    59: | `04-roles/independent-reviewer.md` | `p-canon-link` | 1 resolved, 0 unresolved | ≥ 1 resolved, 0 unresolved | pass |
    60: | `04-roles/independent-reviewer.md` | `p-card` | 0 fields missing, 0 placeholders | 0 | pass |
    61: | `04-roles/independent-reviewer.md` | `p-form` | 0 | 0 | pass |
    62: | `04-roles/independent-reviewer.md` | `p-references` | 0 | 0 | pass |
    63: | `04-roles/independent-reviewer.md` | `p-terms` | 0 | 0 | pass |
    64: | `04-roles/integrator.md` | `p-canon-link` | 1 resolved, 0 unresolved | ≥ 1 resolved, 0 unresolved | pass |
    65: | `04-roles/integrator.md` | `p-card` | 0 fields missing, 0 placeholders | 0 | pass |
    66: | `04-roles/integrator.md` | `p-form` | 0 | 0 | pass |
    67: | `04-roles/integrator.md` | `p-references` | 0 | 0 | pass |
    68: | `04-roles/integrator.md` | `p-terms` | 0 | 0 | pass |
    69: | `04-roles/inventory-cartographer.md` | `p-canon-link` | 1 resolved, 0 unresolved | ≥ 1 resolved, 0 unresolved | pass |
    70: | `04-roles/inventory-cartographer.md` | `p-card` | 0 fields missing, 0 placeholders | 0 | pass |
    71: | `04-roles/inventory-cartographer.md` | `p-form` | 0 | 0 | pass |
    72: | `04-roles/inventory-cartographer.md` | `p-references` | 0 | 0 | pass |
    73: | `04-roles/inventory-cartographer.md` | `p-terms` | 0 | 0 | pass |
    74: | `04-roles/library-mapper.md` | `p-canon-link` | 1 resolved, 0 unresolved | ≥ 1 resolved, 0 unresolved | pass |
    75: | `04-roles/library-mapper.md` | `p-card` | 0 fields missing, 0 placeholders | 0 | pass |
    76: | `04-roles/library-mapper.md` | `p-form` | 0 | 0 | pass |
    77: | `04-roles/library-mapper.md` | `p-references` | 0 | 0 | pass |
    78: | `04-roles/library-mapper.md` | `p-terms` | 0 | 0 | pass |
    79: | `05-contracts/02-canon.schema.json` | `p-contract-shape` | 10 keywords, 0 unsupported | 0 unsupported | pass |
    80: | `05-contracts/acceptance-record.schema.json` | `p-contract-shape` | 12 keywords, 0 unsupported | 0 unsupported | pass |
    81: | `05-contracts/assembly-manifest.schema.json` | `p-contract-shape` | 12 keywords, 0 unsupported | 0 unsupported | pass |
    82: | `05-contracts/dependency-edge.schema.json` | `p-contract-shape` | 12 keywords, 0 unsupported | 0 unsupported | pass |
    83: | `05-contracts/dependency-graph.schema.json` | `p-contract-shape` | 13 keywords, 0 unsupported | 0 unsupported | pass |
    84: | `05-contracts/domain-result.schema.json` | `p-contract-shape` | 12 keywords, 0 unsupported | 0 unsupported | pass |
    85: | `05-contracts/evidence-report.schema.json` | `p-contract-shape` | 13 keywords, 0 unsupported | 0 unsupported | pass |
    86: | `05-contracts/evidence.schema.json` | `p-contract-shape` | 11 keywords, 0 unsupported | 0 unsupported | pass |
    87: | `05-contracts/library-inventory.schema.json` | `p-contract-shape` | 12 keywords, 0 unsupported | 0 unsupported | pass |
    88: | `05-contracts/library-map.schema.json` | `p-contract-shape` | 12 keywords, 0 unsupported | 0 unsupported | pass |
    89: | `05-contracts/notes-status.schema.json` | `p-contract-shape` | 12 keywords, 0 unsupported | 0 unsupported | pass |
    90: | `05-contracts/notes.schema.json` | `p-contract-shape` | 12 keywords, 0 unsupported | 0 unsupported | pass |
    91: | `05-contracts/owner-decisions.schema.json` | `p-contract-shape` | 12 keywords, 0 unsupported | 0 unsupported | pass |
    92: | `05-contracts/public-api-catalog.schema.json` | `p-contract-shape` | 12 keywords, 0 unsupported | 0 unsupported | pass |
    93: | `05-contracts/registry.schema.json` | `p-contract-shape` | 12 keywords, 0 unsupported | 0 unsupported | pass |
    94: | `05-contracts/round-record.schema.json` | `p-contract-shape` | 13 keywords, 0 unsupported | 0 unsupported | pass |
    95: | `05-contracts/state-ownership.schema.json` | `p-contract-shape` | 12 keywords, 0 unsupported | 0 unsupported | pass |
    96: | `06-gates.md` | `d-review-findings` | not measured (no domain result for this gate under the layout key domain-results) | a result file | pending |
    97: | `06-gates.md` | `p-canon-link` | 1 resolved, 0 unresolved | ≥ 1 resolved, 0 unresolved | pass |
    98: | `06-gates.md` | `p-form` | 0 | 0 | pass |
    99: | `06-gates.md` | `p-limit` | 0 | 0 | pass |
   100: | `06-gates.md` | `p-references` | 0 | 0 | pass |
   101: | `06-gates.md` | `p-terms` | 0 | 0 | pass |
   102: | `07-rubric.md` | `p-frozen-rubric` | equal | equal | pass |
   103: | `08-validator/sensitivity.md` | `p-sensitivity` | 12 of 12 gates covered, 32 of 101 pairs (31 %), 0 missed of 32, 0 noisy | every gate covered, ≥ 25 % of pairs, 0 missed, 0 noisy | pass |
   104: | `09-engine/README.md` | `p-canon-link` | 1 resolved, 0 unresolved | ≥ 1 resolved, 0 unresolved | pass |
   105: | `09-engine/README.md` | `p-form` | 0 | 0 | pass |
   106: | `09-engine/README.md` | `p-terms` | 0 | 0 | pass |
   107: | `open-notes.json` | `p-contract-shape` | 0 violations | 0 | pass |
   108: | `open-notes.json` | `p-notes` | 19 notes, 0 invalid | 0 invalid | pass |
   109: | `priors.json` | `p-contract-shape` | 0 violations | 0 | pass |
   110: | `state/notes-status.jsonl` | `p-contract-shape` | 38 lines, 0 violations | 0 | pass |
   111: | `state/notes-status.jsonl` | `p-notes` | 0 open, 19 fixed, 0 disputed, 0 out of scope; 0 invalid | every note tracked, 0 invalid | pass |
   112: | `state/owner-decisions.jsonl` | `p-contract-shape` | 4 lines, 0 violations | 0 | pass |
   113: | `state/round-record.jsonl` | `p-contract-shape` | 2 lines, 0 violations | 0 | pass |
   114: 
   115: Pending accepted by the caller (--allow-pending): none.
   116: Pending not accepted: `d-review-findings` (1 row), `p-anonymity` (1 row), `p-declared` (5 rows); the run exits 4 unless a note exits 1.
   117: 
   118: ## Instrument measurement
   119: 
   120: `m-determinism` measures the instrument (this validator: two runs
   121: on the same input produce the same report), not an artifact of the
   122: corpus; it is a measurement, not a gate, and it is not measured
   123: unless --determinism was passed.
   124: 
   125: | Measurement | Artifact | Magnitude | Expected | Result |
   126: | --- | --- | --- | --- | --- |
   127: | `m-determinism` | `08-validator/report.md` | sha256 equal in 2 runs | equal | pass |
   128: 
   129: Self-test: 185 checks passed. Test suite sha256: no test suite next to the validator.
   130: 
   131: ## Notes
   132: 
   133: Count: 0 blocking, 0 high, 0 medium, 0 low.
   134: 
   135: No notes.
````

## Último validator — exit code registrado

**FONTE INTEGRAL:** `/tgdesenv/src/proj0/u4w7/home2/tmp/mapeamento-arquitetural/validator-round3-final.txt`  
**SHA-256:** `d68243f5d671380d5e6c69cee50193e5fc0317a9ca6bd99422d0a38a5671b85c`  
Prefixos `linha:` acrescentados; nenhuma linha da fonte foi omitida.

````text
     1: validator: exit 4; notes: 0 blocking, 0 high, 0 medium, 0 low; pending not accepted: `d-review-findings` (1 row), `p-anonymity` (1 row), `p-declared` (5 rows)
````

## Catálogos estruturados por biblioteca — SUMÁRIO DERIVADO

Os dez `*.map.json` são grandes e foram substituídos **somente nesta seção** por contagens exatas de seus arrays. Os guias completos acima continuam sendo a fonte narrativa integral. Os JSON estruturados permanecem congelados no baseline, mas não devem ser presumidos disponíveis ao revisor sem ferramentas.

**SUMÁRIO DERIVADO — contagens por mapa.**

````json
[
  {
    "source": "/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/baseline-v1/map/bibliotecas/ent_geovation_sai_geovation.map.json",
    "sha256": "4f1d68836c93b68240630f0710b2b73c0275ec2ccdb2e91819e9b4cb88ffd905",
    "library_id": "ent_geovation_sai_geovation",
    "root_commit": "cb2d1f381149185d0062da14b1bc5a54a68f85ab",
    "layers_count": 4,
    "modules_count": 8,
    "public_apis_count": 2,
    "states_count": 9,
    "coupling_count": 8,
    "limitations_count": 7,
    "evidence_refs_count": 59
  },
  {
    "source": "/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/baseline-v1/map/bibliotecas/ent_itp.map.json",
    "sha256": "f3cece30680a24fdaa5fba1a70cf3dcbc09052d28c55be8d516515b99f3ae5dd",
    "library_id": "ent_itp",
    "root_commit": "79a490cb8a33cc09c0be7a711467fbce249dc773",
    "layers_count": 4,
    "modules_count": 8,
    "public_apis_count": 35,
    "states_count": 9,
    "coupling_count": 11,
    "limitations_count": 5,
    "evidence_refs_count": 89
  },
  {
    "source": "/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/baseline-v1/map/bibliotecas/itp-external.map.json",
    "sha256": "1ba29a11df184e216c977ca64a231611ec7ad5a93dd4741558b60a7d63fe356e",
    "library_id": "itp-external",
    "root_commit": "aeb1c3fc79999918e65020782df1532e52a613e7",
    "layers_count": 5,
    "modules_count": 27,
    "public_apis_count": 505,
    "states_count": 12,
    "coupling_count": 18,
    "limitations_count": 10,
    "evidence_refs_count": 575
  },
  {
    "source": "/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/baseline-v1/map/bibliotecas/itp.map.json",
    "sha256": "d3e6772d296db0c84b9a732f2eb8272aa993c51147d550f8fb58587bce1600c2",
    "library_id": "itp",
    "root_commit": "2823a4759a1c3893adab361cddce7b6213d3019e",
    "layers_count": 4,
    "modules_count": 19,
    "public_apis_count": 419,
    "states_count": 17,
    "coupling_count": 12,
    "limitations_count": 9,
    "evidence_refs_count": 501
  },
  {
    "source": "/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/baseline-v1/map/bibliotecas/pyitp.map.json",
    "sha256": "7ff3e8693fd5e295724e4c1f5d45fb0f8ea8468e5a54122fffc21738d1cd18d7",
    "library_id": "pyitp",
    "root_commit": "d69dc55f3a55eb38c02ea7c54b1d0b349744ce01",
    "layers_count": 3,
    "modules_count": 8,
    "public_apis_count": 70,
    "states_count": 8,
    "coupling_count": 11,
    "limitations_count": 6,
    "evidence_refs_count": 111
  },
  {
    "source": "/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/baseline-v1/map/bibliotecas/sai_itp.map.json",
    "sha256": "c996c6874d4c99abe6c7982a2e3a58359a294e4419ad3b5bd08d77d6badde260",
    "library_id": "sai_itp",
    "root_commit": "c68847ade5270e586db7718a68e78d6cb5ef7492",
    "layers_count": 4,
    "modules_count": 7,
    "public_apis_count": 11,
    "states_count": 6,
    "coupling_count": 11,
    "limitations_count": 6,
    "evidence_refs_count": 56
  },
  {
    "source": "/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/baseline-v1/map/bibliotecas/templates.map.json",
    "sha256": "c728f53618157aec89b6e43e253e66f3bb0f85fe805620c5ef6b3d3ec30c6067",
    "library_id": "templates",
    "root_commit": "afe59b9320a94eeb9f6c72ab2594d5da451a83e8",
    "layers_count": 5,
    "modules_count": 14,
    "public_apis_count": 211,
    "states_count": 10,
    "coupling_count": 15,
    "limitations_count": 7,
    "evidence_refs_count": 292
  },
  {
    "source": "/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/baseline-v1/map/bibliotecas/tupi.map.json",
    "sha256": "218c633726a069f6826c1856338fc0831b79d4daf7d6ccae417193051af040b5",
    "library_id": "tupi",
    "root_commit": "0647f4acf044c922930405d6af5f5a3162eb5ec5",
    "layers_count": 4,
    "modules_count": 13,
    "public_apis_count": 260,
    "states_count": 10,
    "coupling_count": 19,
    "limitations_count": 11,
    "evidence_refs_count": 328
  },
  {
    "source": "/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/baseline-v1/map/bibliotecas/uitp_indexer.map.json",
    "sha256": "e34a5757f30a0210af4a411a5426f657641a6275c6268d980c6765699e082fd6",
    "library_id": "uitp_indexer",
    "root_commit": "cd7c4b517a8d04e3663bd41b4101f3a97648b18c",
    "layers_count": 5,
    "modules_count": 13,
    "public_apis_count": 79,
    "states_count": 8,
    "coupling_count": 23,
    "limitations_count": 6,
    "evidence_refs_count": 151
  },
  {
    "source": "/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/baseline-v1/map/bibliotecas/xtplib_c.map.json",
    "sha256": "ce5d0c27ce0f430b19bd59455db4e324e716955b1bc451ab630d727daf91f4de",
    "library_id": "xtplib_c",
    "root_commit": "80a00b0b99671d69c99a6fe25c9c08e3b3ba7bad",
    "layers_count": 5,
    "modules_count": 23,
    "public_apis_count": 163,
    "states_count": 12,
    "coupling_count": 22,
    "limitations_count": 8,
    "evidence_refs_count": 210
  }
]
````

**AMOSTRAS E LIMITAÇÕES — cada array `limitations` é integral; `first_coupling_record` é um registro de amostra, não seleção por importância.**

````json
{
  "ent_geovation_sai_geovation": {
    "limitations_integral": [
      "[questão aberta] Não foi executado build nem teste; objetos, archives e executáveis pré-existentes serviram apenas para inspeção suplementar de símbolos, sem provar correspondência binária com os HEADs registrados.",
      "[questão aberta] A destruição e o ownership final de map_words não estão estabelecidos no adapter; g2_reader_close/g2_writer_close não foram reabertos no backend externo para inferir liberação indireta.",
      "[questão aberta] A thread safety de FUNCAO_WS e das bibliotecas externas não foi estabelecida. A ausência de criação local de threads não declara os backends thread-safe.",
      "[questão aberta] O cleanup do diretório temporário usado para o grid convertido não é visível no perfil de entrada; seu ownership posterior não foi estabelecido.",
      "[questão aberta] Erros retornados por tupi_write, g2_writer_write e extract_query não são propagados por FUNCAO_WS nos call sites lidos; o comportamento interno dessas funções externas não foi inferido.",
      "[questão aberta] Nenhum header instalado foi localizado nas regras lidas. trace_filter.h tem declarações locais, mas não foi promovido a public header sem evidência de exportação.",
      "[questão aberta] Dependências manifestadas apenas por PACOTE_LIBS ou G2_INFO_LINK foram distinguidas de uso direto por include/símbolo; a análise não atribuiu includes ou calls inexistentes aos adapters."
    ],
    "first_coupling_record_in_persisted_order": {
      "coupling_id": "entrypoint-not-header-api",
      "topic": "public-type",
      "claim": "[fato observado] A integração pública é o entrypoint FUNCAO_WS de dois executáveis separados, não uma C header API: os headers homônimos não declaram FUNCAO_WS e o build não exporta headers.",
      "evidence_refs": [
        "evidence:geovation:ent:entry",
        "evidence:geovation:sai:entry",
        "evidence:geovation:ent:header",
        "evidence:geovation:sai:header",
        "evidence:geovation:ent:build-exe",
        "evidence:geovation:sai:build-exe",
        "evidence:geovation:ent:deploy",
        "evidence:geovation:sai:deploy"
      ]
    }
  },
  "ent_itp": {
    "limitations_integral": [
      "A superfície efetiva foi derivada dos quatro headers Comum compartilhados com frontend/testes e das regras de build; não foi localizado manifesto independente de instalação de headers.",
      "Não houve build, execução de testes nem nm; a separação entre public API, entry point e linkage auxiliar decorre de headers, fontes e flags rastreados.",
      "A análise de parallel feed cobre o caminho que abre partition 1; não generaliza o comportamento para múltiplas partitions.",
      "Thread safety não foi estabelecida para o TRACE_FILTER compartilhado nem para configuração global do provider. Comentários sobre sondas e igualdade byte a byte não foram tratados como resultado medido.",
      "Reutilização de libent_itp sem o frontend precisa resolver mod_obt_parm_grid_manual e crit_test_parm_grid_manual, declarados Comum e definidos em Websintesi/Fontes."
    ],
    "first_coupling_record_in_persisted_order": {
      "coupling_id": "abi-tupi-grid",
      "topic": "public-type",
      "claim": "[fato observado] A public ABI contém tupi_data, tupi_trace, tupi_header_word, itp_value_t, PROJ_PARM e GRID_TP_GRID3D concretos.",
      "evidence_refs": [
        "evidence:ent_itp:grid:types",
        "evidence:ent_itp:time:type",
        "evidence:ent_itp:filter:types"
      ]
    }
  },
  "itp-external": {
    "limitations_integral": [
      "Não houve compilação nem execução; sucesso de link e comportamento dinâmico não estão verificados.",
      "Proveniência medida por VCS: libitp corresponde a itp:R1_5_5 e libtupi a tupi:R1_6_3 após remover apenas o prelúdio literal de copyright; isso não funde project identities.",
      "libuitp_indexer tem 19 commits internos com 5/5 C/H idênticos e nenhum tag completo; libxtplib_c tem dois commits com 22/22 e nenhum tag completo; commit-fonte único não foi estabelecido.",
      "A comparação nominal de APIs com os projetos internos usa os HEADs locais detalhados no guia, não todos os releases nem produção.",
      "Sem install manifest: quatro Makefiles independentes, C99 e archives. export_surface=build-export preserva essa limitação.",
      "Em libxtplib_c, XTP.h é a superfície mínima consumida por outros snapshots; xtp_const.h, xtp_ret_codes.h, xtp_types.h e xtp_word.h foram incluídos como headers públicos distribuídos e análogos ao export interno atual.",
      "As 35 functions de libxtplib_c no risco de colisão contam XTP.h e xtp_word.h; os 110 nomes do projeto interno atual incluem a expansão Read/Writer.",
      "A busca local não encontrou referência direta a itp-external nos checkouts internos selecionados; produção remota e consumidores externos não foram pesquisados.",
      "Fan-in, fan-out, ciclos e o dependency graph global ficam para o dependency-analyst; as arestas comprovadas estão preservadas como consumer → provider em coupling.",
      "Todos os registros de thread_safety ficam not-established salvo evidência documental posterior; o shared global map permanece acoplamento explícito."
    ],
    "first_coupling_record_in_persisted_order": {
      "coupling_id": "external-vendored",
      "topic": "other",
      "claim": "[fato observado] itp-external é external/vendored: reference by default; quatro snapshots não são quatro project identities novas.",
      "evidence_refs": [
        "evidence:itp-external:libitp:build:target",
        "evidence:itp-external:libtupi:build:target",
        "evidence:itp-external:libuitp:build:target",
        "evidence:itp-external:libxtp:build:target"
      ]
    }
  },
  "itp": {
    "limitations_integral": [
      "[fato observado] O mapa usa o checkout feat/leitura-posicional em HEAD 595fc12e; não houve diff tracked, havendo untracked de build, e worktrees/PRs alternativos não foram misturados.",
      "[fato observado] Os .f90 em Includes/itp são saídas geradas ignoradas e ausentes do HEAD; as evidências das APIs Fortran citam os .i geradores e as regras de build, não a presença dessas saídas no HEAD.",
      "[fato observado] Símbolos globais no arquivo sem declaração nos headers instalados não foram promovidos a public API; include guards e a macro de compatibilidade restrict também ficaram fora das constantes de domínio.",
      "[fato observado] Iterators podem sinalizar tanto término quanto erro por NULL ou posição 0; o writer de data documenta explicitamente que NULL não distingue os dois casos.",
      "[inferência] A hierarquia emprestada exige que data e os objetos-pai permaneçam vivos enquanto partitions, segments e iterators aninhados são usados; decorre dos ponteiros internos, não de contagem de referências.",
      "[questão aberta] Não foi estabelecido contrato de segurança para uso concorrente do mesmo data/segment/tolerant_file, nem para alterar as globais de retry; somente a exclusão por iterator está documentada.",
      "[questão aberta] Não foi confirmado se leituras posicionais independentes em objetos distintos são seguras em todos os caminhos, especialmente por error_count e configurações compartilhadas no processo.",
      "[questão aberta] A menção a BaseGeof em README não foi promovida a dependency edge: o código/CMake atuais lidos não apresentaram include ou link correspondente; cabe ao dependency-analyst procurar outros artefatos de build válidos.",
      "[questão aberta] Não se executou build nem testes neste mapeamento; exportações foram deduzidas de FILE_SET, install e fontes de binding, sem afirmar resultado de runtime."
    ],
    "first_coupling_record_in_persisted_order": {
      "coupling_id": "public-object-graph",
      "topic": "public-type",
      "claim": "[fato observado] data → partition → segment forma a cadeia pública; as duas últimas estruturas guardam referências emprestadas ao objeto anterior e ao descriptor/config do dado.",
      "evidence_refs": [
        "evidence:itp:data:fields",
        "evidence:itp:partition:fields",
        "evidence:itp:segment:fields"
      ]
    }
  },
  "pyitp": {
    "limitations_integral": [
      "Não houve build, import, execução de testes nem inspeção binária. O código-fonte da extensão nanobind e a wheel publicada não estão neste checkout; exports nativos, GIL e ownership interno C permanecem fora da evidência.",
      "A working tree tem somente docs/resumo_técnico/ untracked; não há modificações rastreadas. O mapa usa os arquivos do HEAD 306c1e7bed9851f319a0b9cf348a6791d6e54cc6 e não usa os documentos untracked.",
      "O README não descreve fielmente todo o HEAD: traces_batched está ausente; gathers devolve somente a família, não tupla (chave, família); stack_gather exige objeto com len e monta np.stack, não média incremental de iterator. As entradas do mapa seguem pyitp.py, não essas promessas.",
      "A wheel gerada reexporta sete nomes; read_all_traces é pública no módulo-fonte mas não no __init__ gerado. A contagem de public API separa essa diferença, sem afirmar compatibilidade com versões anteriores.",
      "Ownership dos descriptors temporários desc_copy/desc em falhas parciais de create_from/create_new não é determinável somente pelo wrapper; não foi inferido um destructor inexistente no fonte.",
      "Não se mediu consumo de memória, desempenho, comportamento de pipe nem thread safety. Comentários sobre buffer/cópia são registrados como contrato do código, não como benchmark."
    ],
    "first_coupling_record_in_persisted_order": {
      "coupling_id": "native-abi",
      "topic": "public-type",
      "claim": "[fato observado] A facade importa itp como módulo nanobind externo e passa pointers de data, descriptor, partition, segment e iterators; não contém fonte C/C++ nem SWIG.",
      "evidence_refs": [
        "evidence:pyitp:bindings:nanobind",
        "evidence:pyitp:bindings:itp-handle",
        "evidence:pyitp:bindings:native-read"
      ]
    }
  },
  "sai_itp": {
    "limitations_integral": [
      "Escopo exclusivo do HEAD a7c24873ec5182cb400f757c68168ea1a5daaac6. A working tree diverge em Comum/sai_itp.c, Comum/sai_itp.h, Websintesi/Fontes/sai_itp.c e Testes/val_reorder_engine.c, além de Obj/ untracked; essas alterações não entram no mapa.",
      "A divergência registrada por git diff --stat é de 419 inserções e 13 remoções nos quatro arquivos rastreados; nenhum conteúdo modificado foi usado como evidência do HEAD.",
      "A superfície efetiva decorre de Comum/sai_itp.h consumido pelos dois frontends/testes e dos links; nenhum manifesto independente de instalação de header foi localizado.",
      "Não houve build, execução de testes nem nm; entry points, símbolos globais sem header e public API foram separados por fonte e build.",
      "Thread safety do mesmo contexto e do handle tupi compartilhado no flush fica not established. O mapa registra o padrão de batch, não uma garantia de concorrência externa.",
      "Após a primeira troca de partition o parallel feed não retoma; não se afirma parallel indexing multi-partition. Resultados de sondas e números de desempenho em comentários não foram tratados como medição."
    ],
    "first_coupling_record_in_persisted_order": {
      "coupling_id": "public-provider-types",
      "topic": "public-type",
      "claim": "[fato observado] A public API inclui tupi_types e uitp_indexer e expõe tupi_data/tupi_trace concretos, mantendo apenas o ctx opaco.",
      "evidence_refs": [
        "evidence:sai_itp:public:tupi-include",
        "evidence:sai_itp:public:uitp-include",
        "evidence:sai_itp:public:ctx",
        "evidence:sai_itp:api:function-indexer"
      ]
    }
  },
  "templates": {
    "limitations_integral": [
      "Não houve build, testes, nm nem inspeção de libtemplates.a: não existe diretório lib/ neste checkout. Exportação ABI decorre de lib.inc/includes, -ltemplates e definições/declarações C++; não se mediu symbol table nem compatibilidade binária.",
      "A working tree tem docs/resumo_técnico/ e obs_u4w7.md untracked, e master está 47 commits atrás de origin/master. Não há modificações rastreadas. O mapa descreve somente o HEAD 888a07903ba3a369ef0928036ebb19a4114fd0d2, sem consultar a rede nem as revisões posteriores.",
      "As 13 fontes C++ de src foram lidas por responsabilidade e por todos os pontos usados nas alegações; não se executou call graph dinâmico. Os 228 arquivos fonte/script de examples/newproj foram classificados como consumer code/scaffolding por manifesto e amostras ancoradas, não mapeados como implementação da biblioteca.",
      "Protected virtual methods não foram contados como public API; eles permanecem extension surface para subclasses, mas esta contagem cobre tipos e métodos públicos, mais macros/enums e funções de namespace. Campos públicos são cobertos por state/coupling.",
      "Cleanup de XTP_Data em get_part_count, outer filter.words e alguns early returns não está demonstrado pelos pares vistos; o mapa registra essas lacunas sem declarar que os providers não liberam recursos indiretamente.",
      "Thread safety não foi estabelecida para um mesmo environment/reader/writer nem para providers. std::thread, detached thread e omp critical foram descritos pelo que protegem no código, sem benchmark nem execução concorrente.",
      "pkg-config não resolve @VERSION@ no template-fonte e nenhum pack_lib foi executado. Dependências transitivas no ambiente final não foram resolvidas; somente include/link/symbol observados são afirmados."
    ],
    "first_coupling_record_in_persisted_order": {
      "coupling_id": "public-concrete-abi",
      "topic": "public-type",
      "claim": "[fato observado] A public ABI C++ expõe tupi_data/tupi_trace, uitp_indexer/iterator, GRID_TP_*, CLI::App, work_queue e Boost. Consumidores compilam com esses layouts e precisam dos includes correspondentes.",
      "evidence_refs": [
        "evidence:templates:dep:tupi-include",
        "evidence:templates:dep:indexer-include",
        "evidence:templates:dep:grid-include",
        "evidence:templates:dep:cli11",
        "evidence:templates:dep:workqueue-header",
        "evidence:templates:bindings:cpp-abi"
      ]
    }
  },
  "tupi": {
    "limitations_integral": [
      "Checkout medido sem rede nem PR: branch tutorial_fixes, HEAD fc30525a444f9dd385e93e9f855d6ae06e85eeff e project root 0647f4acf044c922930405d6af5f5a3162eb5ec5. Working tree estava dirty com 7 arquivos tracked modificados (Fontes/python/README-dev.md, build.sh, install.sh, itp/itp.py, itp/itp_core.py, tupi.i e Fontes/tgmake_gera.sh), 14 documentos untracked em Docs/resumo_técnico e 4 arquivos untracked em um dataset de Testes/Dados/Out.",
      "O baseline estrutural C/C++/Fortran é o HEAD identificado; os arquivos nativos usados não estavam modificados. Working-tree state separado: Fontes/python/tupi.i substitui o stub tupi_get_minmax_header_words do HEAD pela função get_minmax_header_words e itp.py acrescenta ItpReader.header_minmax; somente essas duas entradas Python do mapa são exclusivas da working tree e estão prefixadas python-working ou identificadas aqui. As demais modificações não introduziram APIs mapeadas.",
      "Não houve evidência de segment cache no HEAD nem na working tree pesquisada. Em particular, nenhum conteúdo de PR foi presumido: tupi_data_map armazena apenas contagens para posicionamento e não dados de segment. A pesquisa lexical por segment.?cache, batch e lote em Fontes e Includes retornou zero ocorrências; esse check é uma limitação de cobertura lexical, não prova sobre branches ou PRs.",
      "Nenhuma batch API para traces está declarada nas public APIs mapeadas nem implementada nos módulos de I/O lidos. Loops de agregação minmax e mapas de posição não foram reclassificados como batch.",
      "OPEN — intenção versus exportação: tupi_cleanup.h declara-se privado e tupi_has_metadata/tupi_check_metadata/tupi_get_metadata_path são comentados internal, mas o build instala os headers e C exporta os símbolos. Foram incluídos na superfície pública efetiva; os três metadata helpers são omitidos pelo binding Fortran.",
      "O arquivo estático existente associado ao HEAD contém símbolos globais sem declaração em public headers: tupi_{init,calculate,update,clear}_data_map, tupi_data_map_{start_of,end,first,last}, tupi_exec_metadata, tupi_validate_err_code, tupi_partition_read_direct_kind, tupi_read_direct_kind, tupi_segment_read_direct, tupi_segment_read_direct_header, tupi_segment_read_direct_samples e tupi_segment_read_direct_kind; foram tratados como internal/link-visible, não como public API declarada. Esse binário não foi reconstruído nesta tarefa.",
      "OPEN — word_ids de tupi_get_sorting_ids é malloc-owned pelo caller C e o wrapper Fortran expõe o mesmo ponteiro via c_f_pointer; nenhuma operação pública específica de liberação foi encontrada no adaptador lido.",
      "OPEN — tupi_err_msg declara const char* na public API, mas a implementação lida imprime e não tem return; não se atribui válida referência/lifetime de string a esse símbolo.",
      "Paralelismo foi mapeado apenas quanto ao desenho producer/partition visível no código e no teste com fork. O teste lido define num_parts=1; nenhuma conclusão de escalabilidade, atomicidade multiwriter ou thread-safety foi medida.",
      "Não foram executados build, testes, SWIG ou benchmarks e não se inspecionou PR/rede. A enumeração binária usou somente artefato local já existente e tags curtas do HEAD; build scripts, fontes e headers são as evidências primárias do mapa.",
      "A cobertura arquitetural limita-se a fontes mantidos, headers, bindings, build e teste específico de parallel write; exemplos, documentação, datasets, binários gerados e caches de ferramentas não foram promovidos a evidência de comportamento adicional."
    ],
    "first_coupling_record_in_persisted_order": {
      "coupling_id": "itp-link-include",
      "topic": "build",
      "claim": "tupi depends on internal provider itp by public includes, find_package(itp REQUIRED) and public link of both tupi and tupi_fortran to itp::itp.",
      "evidence_refs": [
        "evidence:tupi:itp-public-includes",
        "evidence:tupi:itp-find-package",
        "evidence:tupi:itp-link-target"
      ]
    }
  },
  "uitp_indexer": {
    "limitations_integral": [
      "O catálogo global de evidências ainda não existe nesta etapa; as references do mapa são determinísticas e o relatório auxiliar do mapper preserva citation, symbol, source_kind e root_commit para resolução posterior.",
      "A validação executada nesta produção foi local e estática: schema, integridade estrutural, existência dos source_files e resolução de cada citation na linha citada. Nenhum binário foi reconstruído e nenhum teste foi executado; o build_xtp3 existente é anterior às fontes inspecionadas e não foi usado como evidência de execução.",
      "A superfície Fortran é mais estreita que a C: não declara feed, provenance, variantes custom nem uitp_indexed_iterator_get_trace_index; uitp_indexer_finish_status também não tem wrapper nos dois módulos inspecionados.",
      "A âncora Processamentos compara soma de bytes e mtime, não conteúdo; coincidência dessas medidas não distingue datasets diferentes, e reanchor depende da garantia externa de equivalência e quiescência.",
      "Não foi encontrado um contrato público uniforme para desempate entre traces com todas as palavras iguais: os caminhos qsort e counting sort têm propriedades diferentes e o mapeamento não eleva uma ordem incidental a especificação.",
      "A thread-safety fora dos contratos explícitos não foi generalizada: o iterador tem estado global temporário em init, o serial compartilha structs mutáveis e a tupi exige handles por thread; comportamento de inserções concorrentes na mesma partition de XTP não foi estabelecido pelo código deste checkout."
    ],
    "first_coupling_record_in_persisted_order": {
      "coupling_id": "public-tupi-xtp-types",
      "topic": "public-type",
      "claim": "Os headers públicos incorporam tupi_data, tupi_header_word, tupi_trace, XTP_Part e XTP_Parallel_For; as structs públicas uitp_indexer e uitp_indexed_iterator expõem layout e handles de tupi/xtplib_c, enquanto feed e words são opacos.",
      "evidence_refs": [
        "evidence:uitp_indexer:indexer-type",
        "evidence:uitp_indexer:feed-type",
        "evidence:uitp_indexer:iterator-type",
        "evidence:uitp_indexer:iterator-next",
        "evidence:uitp_indexer:feed-set-parallel-for",
        "evidence:uitp_indexer:build-links"
      ]
    }
  },
  "xtplib_c": {
    "limitations_integral": [
      "Evidência de checkout: branch master; HEAD 8be9a2b1b959f5a1857d015f1e84fed976d425c3; dirty status clean (git status --porcelain=v1 vazio). root_commit é a project identity 80a00b0b99671d69c99a6fe25c9c08e3b3ba7bad, não o HEAD.",
      "Cobertura: leitura focalizada dos oito public headers, 18 fontes C e utilitários internos, regras CMake/Make e testes de build; nenhum teste executado, benchmark reproduzido ou consumer census realizado nesta tarefa.",
      "Inferência de modelagem: layers e module_ids são agrupamentos arquiteturais do mapper sobre unidades reais de compilação; não representam targets separados nem namespaces formais do projeto.",
      "Questão aberta: os IDs evidence:xtplib_c:* serão resolvidos no catálogo global pelo evidence-verifier; este artefato não cria esse catálogo nem altera resultados compartilhados de outras fases.",
      "Questão aberta: não houve validação dinâmica de concorrência; em particular, a interação entre handles paralelos e a memoização global do cache foi estabelecida apenas por leitura do código.",
      "Questão aberta: a pesquisa de dependências está restrita às fontes/public headers/build de xtplib_c; não mede consumidores externos nem arestas na direção inversa.",
      "Questão aberta: inclusão de macros públicas limita-se ao formato/limites/enum; include guards e a macro de deprecation não foram promovidos a itens independentes de public API.",
      "Evidência de escopo Fortran: o único arquivo Fortran localizado é probe de compiler-id em build-review e não entra nos source lists; não havia bindings Fortran a mapear."
    ],
    "first_coupling_record_in_persisted_order": {
      "coupling_id": "format-layout",
      "topic": "format",
      "claim": "Evidência: dataset XTP usa Indice.NNNNNN/Descritor, <WORD>.valores com pares (double value, long long offset) e <WORD>.indices com long longs contíguos; bucket length vem da diferença de offsets e o último fecha em totalTracos * 8.",
      "evidence_refs": [
        "evidence:xtplib_c:format-constants",
        "evidence:xtplib_c:format-descriptor",
        "evidence:xtplib_c:read-merge",
        "evidence:xtplib_c:legacy-part"
      ]
    }
  }
}
````

## Public API catalog — SUMÁRIO DERIVADO + AMOSTRAS

**SUMÁRIO DERIVADO — 1.755 registros distribuídos por biblioteca, kind, export_surface e bindings.**

````json
{
  "source": "/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/baseline-v1/map/apis/public-apis.json",
  "sha256": "5d3cc4f62a368e3d8dc3456a1ee6a60d33fabf0984b01d0b57822ee9265bee14",
  "total": 1755,
  "global_kinds": {
    "binding": 109,
    "constant": 491,
    "function": 994,
    "type": 161
  },
  "by_library": [
    {
      "library_id": "ent_geovation_sai_geovation",
      "count": 2,
      "kinds": {
        "function": 2
      },
      "export_surfaces": {
        "installed-header": 2
      },
      "bindings": {
        "C": 2
      }
    },
    {
      "library_id": "ent_itp",
      "count": 35,
      "kinds": {
        "binding": 1,
        "constant": 6,
        "function": 22,
        "type": 6
      },
      "export_surfaces": {
        "binding-interface": 1,
        "installed-header": 34
      },
      "bindings": {
        "C": 35
      }
    },
    {
      "library_id": "itp",
      "count": 419,
      "kinds": {
        "binding": 36,
        "constant": 179,
        "function": 179,
        "type": 25
      },
      "export_surfaces": {
        "generated-binding": 36,
        "installed-header": 383
      },
      "bindings": {
        "C": 383,
        "Fortran": 36
      }
    },
    {
      "library_id": "itp-external",
      "count": 505,
      "kinds": {
        "constant": 181,
        "function": 276,
        "type": 48
      },
      "export_surfaces": {
        "build-export": 505
      },
      "bindings": {
        "C": 505
      }
    },
    {
      "library_id": "pyitp",
      "count": 70,
      "kinds": {
        "function": 66,
        "type": 4
      },
      "export_surfaces": {
        "binding-interface": 70
      },
      "bindings": {
        "Python": 70
      }
    },
    {
      "library_id": "sai_itp",
      "count": 11,
      "kinds": {
        "binding": 2,
        "constant": 1,
        "function": 7,
        "type": 1
      },
      "export_surfaces": {
        "binding-interface": 2,
        "installed-header": 9
      },
      "bindings": {
        "C": 11
      }
    },
    {
      "library_id": "templates",
      "count": 211,
      "kinds": {
        "constant": 12,
        "function": 175,
        "type": 24
      },
      "export_surfaces": {
        "installed-header": 211
      },
      "bindings": {
        "C++": 211
      }
    },
    {
      "library_id": "tupi",
      "count": 260,
      "kinds": {
        "binding": 56,
        "constant": 58,
        "function": 122,
        "type": 24
      },
      "export_surfaces": {
        "binding-interface": 28,
        "generated-binding": 34,
        "installed-header": 198
      },
      "bindings": {
        "C": 198,
        "C++": 1,
        "Fortran": 34,
        "Python": 27
      }
    },
    {
      "library_id": "uitp_indexer",
      "count": 79,
      "kinds": {
        "binding": 14,
        "constant": 19,
        "function": 35,
        "type": 11
      },
      "export_surfaces": {
        "binding-interface": 14,
        "installed-header": 65
      },
      "bindings": {
        "C": 65,
        "Fortran": 14
      }
    },
    {
      "library_id": "xtplib_c",
      "count": 163,
      "kinds": {
        "constant": 35,
        "function": 110,
        "type": 18
      },
      "export_surfaces": {
        "installed-header": 163
      },
      "bindings": {
        "C": 163
      }
    }
  ]
}
````

**AMOSTRAS — primeiro registro integral de cada biblioteca na ordem persistida; não são as APIs mais importantes.**

````json
{
  "ent_geovation_sai_geovation": {
    "api_key": "ent_geovation_sai_geovation:ent-geovation-entry",
    "library_id": "ent_geovation_sai_geovation",
    "module_id": "ent-lifecycle",
    "symbol": "FUNCAO_WS",
    "kind": "function",
    "signature": "void FUNCAO_WS(void)",
    "export_surface": "installed-header",
    "bindings": [
      "C"
    ],
    "evidence_refs": [
      "evidence:geovation:ent:entry",
      "evidence:geovation:ent:build-exe"
    ]
  },
  "ent_itp": {
    "api_key": "ent_itp:type-parm-defgrid",
    "library_id": "ent_itp",
    "module_id": "grid-contract",
    "symbol": "PARM_DEFGRID",
    "kind": "type",
    "signature": "typedef struct PARM_DEFGRID { 15 scalar fields } PARM_DEFGRID;",
    "export_surface": "installed-header",
    "bindings": [
      "C"
    ],
    "evidence_refs": [
      "evidence:ent_itp:api:type-parm-defgrid"
    ]
  },
  "itp": {
    "api_key": "itp:constant-aaxfilt-word",
    "library_id": "itp",
    "module_id": "default-words",
    "symbol": "AAXFILT_WORD",
    "kind": "constant",
    "signature": "extern const itp_word_t AAXFILT_WORD;",
    "export_surface": "installed-header",
    "bindings": [
      "C"
    ],
    "evidence_refs": [
      "evidence:itp:api:constant-aaxfilt-word"
    ]
  },
  "itp-external": {
    "api_key": "itp-external:libitp:c-const-access-random",
    "library_id": "itp-external",
    "module_id": "libitp-configuration",
    "symbol": "ACCESS_RANDOM",
    "kind": "constant",
    "signature": "ACCESS_RANDOM",
    "export_surface": "build-export",
    "bindings": [
      "C"
    ],
    "evidence_refs": [
      "evidence:itp-external:libitp:api:libitp-itp-configuration-h:const-access-random"
    ]
  },
  "pyitp": {
    "api_key": "pyitp:type-itp-error",
    "library_id": "pyitp",
    "module_id": "functional-utils",
    "symbol": "ItpError",
    "kind": "type",
    "signature": "class ItpError(RuntimeError)",
    "export_surface": "binding-interface",
    "bindings": [
      "Python"
    ],
    "evidence_refs": [
      "evidence:pyitp:api:type-itp-error"
    ]
  },
  "sai_itp": {
    "api_key": "sai_itp:constant-max-str-len",
    "library_id": "sai_itp",
    "module_id": "filesystem-output",
    "symbol": "MAX_STR_LEN",
    "kind": "constant",
    "signature": "#define MAX_STR_LEN 1024",
    "export_surface": "installed-header",
    "bindings": [
      "C"
    ],
    "evidence_refs": [
      "evidence:sai_itp:api:constant-max-str-len"
    ]
  },
  "templates": {
    "api_key": "templates:type-base-environment",
    "library_id": "templates",
    "module_id": "base-contracts",
    "symbol": "BaseEnvironment",
    "kind": "type",
    "signature": "class BaseEnvironment; installed public C++ header",
    "export_surface": "installed-header",
    "bindings": [
      "C++"
    ],
    "evidence_refs": [
      "evidence:templates:api:type-base-environment"
    ]
  },
  "tupi": {
    "api_key": "tupi:c-const-data_closed",
    "library_id": "tupi",
    "module_id": "types",
    "symbol": "DATA_CLOSED",
    "kind": "constant",
    "signature": "DATA_CLOSED //!< DATA_CLOSED",
    "export_surface": "installed-header",
    "bindings": [
      "C"
    ],
    "evidence_refs": [
      "evidence:tupi:api-c-data_closed"
    ]
  },
  "uitp_indexer": {
    "api_key": "uitp_indexer:indexer-status-type",
    "library_id": "uitp_indexer",
    "module_id": "error-status",
    "symbol": "uitp_indexer_status",
    "kind": "type",
    "signature": "typedef enum uitp_indexer_status { ... } uitp_indexer_status;",
    "export_surface": "installed-header",
    "bindings": [
      "C"
    ],
    "evidence_refs": [
      "evidence:uitp_indexer:indexer-status-type"
    ]
  },
  "xtplib_c": {
    "api_key": "xtplib_c:api-xtp-open",
    "library_id": "xtplib_c",
    "module_id": "public-core",
    "symbol": "xtp_open",
    "kind": "function",
    "signature": "XTP_RET_CODE xtp_open(const char *itp_path, size_t num_parts, XTP_Data *xtp_data);",
    "export_surface": "installed-header",
    "bindings": [
      "C"
    ],
    "evidence_refs": [
      "evidence:xtplib_c:api-xtp-open"
    ]
  }
}
````

## State/ownership catalog — SUMÁRIO DERIVADO + AMOSTRAS

**SUMÁRIO DERIVADO — 101 objetos por biblioteca, opacity e thread_safety.**

````json
{
  "source": "/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/baseline-v1/map/estado/state-ownership.json",
  "sha256": "60de2d3130632f0c0943a9ef8bc464cb73607adf9fe9081c2e9070b96875937b",
  "total": 101,
  "global_thread_safety": {
    "not-established": 101
  },
  "by_library": [
    {
      "library_id": "ent_geovation_sai_geovation",
      "count": 9,
      "opaque_counts": {
        "False": 9
      },
      "thread_safety_counts": {
        "not-established": 9
      }
    },
    {
      "library_id": "ent_itp",
      "count": 9,
      "opaque_counts": {
        "False": 9
      },
      "thread_safety_counts": {
        "not-established": 9
      }
    },
    {
      "library_id": "itp",
      "count": 17,
      "opaque_counts": {
        "False": 4,
        "True": 13
      },
      "thread_safety_counts": {
        "not-established": 17
      }
    },
    {
      "library_id": "itp-external",
      "count": 12,
      "opaque_counts": {
        "False": 8,
        "True": 4
      },
      "thread_safety_counts": {
        "not-established": 12
      }
    },
    {
      "library_id": "pyitp",
      "count": 8,
      "opaque_counts": {
        "False": 8
      },
      "thread_safety_counts": {
        "not-established": 8
      }
    },
    {
      "library_id": "sai_itp",
      "count": 6,
      "opaque_counts": {
        "False": 5,
        "True": 1
      },
      "thread_safety_counts": {
        "not-established": 6
      }
    },
    {
      "library_id": "templates",
      "count": 10,
      "opaque_counts": {
        "False": 10
      },
      "thread_safety_counts": {
        "not-established": 10
      }
    },
    {
      "library_id": "tupi",
      "count": 10,
      "opaque_counts": {
        "False": 10
      },
      "thread_safety_counts": {
        "not-established": 10
      }
    },
    {
      "library_id": "uitp_indexer",
      "count": 8,
      "opaque_counts": {
        "False": 6,
        "True": 2
      },
      "thread_safety_counts": {
        "not-established": 8
      }
    },
    {
      "library_id": "xtplib_c",
      "count": 12,
      "opaque_counts": {
        "False": 8,
        "True": 4
      },
      "thread_safety_counts": {
        "not-established": 12
      }
    }
  ]
}
````

**AMOSTRAS — primeiro objeto integral de cada biblioteca na ordem persistida; não são os objetos mais importantes.**

````json
{
  "ent_geovation_sai_geovation": {
    "object_key": "ent_geovation_sai_geovation:ent_geovation:tupi_data",
    "library_id": "ent_geovation_sai_geovation",
    "object_name": "ent_geovation:tupi_data",
    "opaque": false,
    "mutable_fields": [
      "samples_size",
      "grid_path",
      "layout.num_traces",
      "descriptor e estado de escrita gerenciados por tupi"
    ],
    "owner": "[fato observado] O frame de FUNCAO_WS possui o objeto stack-allocated; as operações tupi gerenciam os recursos associados.",
    "create_operation": "tupi_new_data",
    "destroy_operation": "tupi_delete_data",
    "borrowed_references": [],
    "thread_safety": "not-established",
    "evidence_refs": [
      "evidence:geovation:ent:data-init",
      "evidence:geovation:ent:header-only",
      "evidence:geovation:ent:grid-write",
      "evidence:geovation:ent:data-cleanup"
    ]
  },
  "ent_itp": {
    "object_key": "ent_itp:parm_defgrid",
    "library_id": "ent_itp",
    "object_name": "PARM_DEFGRID",
    "opaque": false,
    "mutable_fields": [
      "nrVertices",
      "linha1",
      "linhaN",
      "xlinha1",
      "xlinhaN",
      "incLin",
      "incXlin",
      "cmp1",
      "x1..x3",
      "y1..y3",
      "distLin"
    ],
    "owner": "caller, por valor; embutido em itp_entrada_params",
    "create_operation": null,
    "destroy_operation": null,
    "borrowed_references": [],
    "thread_safety": "not-established",
    "evidence_refs": [
      "evidence:ent_itp:grid:types",
      "evidence:ent_itp:params:type"
    ]
  },
  "itp": {
    "object_key": "itp:itp_configuration_t",
    "library_id": "itp",
    "object_name": "itp_configuration_t",
    "opaque": true,
    "mutable_fields": [
      "open",
      "access",
      "tolerancy",
      "offline"
    ],
    "owner": "caller; valor por cópia",
    "create_operation": "itp_config_build",
    "destroy_operation": null,
    "borrowed_references": [],
    "thread_safety": "not-established",
    "evidence_refs": [
      "evidence:itp:configuration:types",
      "evidence:itp:data:config-copy"
    ]
  },
  "itp-external": {
    "object_key": "itp-external:libitp:itp-descriptor-t",
    "library_id": "itp-external",
    "object_name": "itp_descriptor_t",
    "opaque": true,
    "mutable_fields": [
      "version",
      "revision",
      "global",
      "values",
      "header",
      "sort",
      "lengths and ids"
    ],
    "owner": "caller allocates through library and owns the returned handle",
    "create_operation": "itp_descriptor_new/load/copy",
    "destroy_operation": "itp_descriptor_free",
    "borrowed_references": [],
    "thread_safety": "not-established",
    "evidence_refs": [
      "evidence:itp-external:libitp:descriptor:new",
      "evidence:itp-external:libitp:descriptor:fields"
    ]
  },
  "pyitp": {
    "object_key": "pyitp:itpdata",
    "library_id": "pyitp",
    "object_name": "ItpData",
    "opaque": false,
    "mutable_fields": [
      "_data",
      "_descriptor",
      "_path",
      "_mode",
      "_reader_iter",
      "_writer_iter",
      "_header_size",
      "_samples_size",
      "_is_pipe",
      "_partition_num",
      "_max_tps",
      "_max_spp",
      "_closed"
    ],
    "owner": "A instância Python possui o state; o handle C é fechado por ela.",
    "create_operation": "open_read/open_read_partition/create_from/create_new + itp_data_open",
    "destroy_operation": "close + itp_data_close; __del__ como fallback",
    "borrowed_references": [],
    "thread_safety": "not-established",
    "evidence_refs": [
      "evidence:pyitp:state:data-fields",
      "evidence:pyitp:bindings:descriptor",
      "evidence:pyitp:state:data-close",
      "evidence:pyitp:limits:descriptor-comment"
    ]
  },
  "sai_itp": {
    "object_key": "sai_itp:sai_itp_indexer_ctx",
    "library_id": "sai_itp",
    "object_name": "sai_itp_indexer_ctx",
    "opaque": true,
    "mutable_fields": [
      "indexer",
      "partition",
      "feeding",
      "feed_threads",
      "words_per_trace",
      "traces_per_round",
      "pending_count",
      "pending_reg",
      "pending_header",
      "pending_itp_data_out"
    ],
    "owner": "caller após sai_itp_indexer; o ctx possui indexer e arrays alocados",
    "create_operation": "sai_itp_indexer",
    "destroy_operation": "sai_itp_indexer_finish",
    "borrowed_references": [],
    "thread_safety": "not-established",
    "evidence_refs": [
      "evidence:sai_itp:ctx:fields",
      "evidence:sai_itp:ctx:create",
      "evidence:sai_itp:ctx:destroy"
    ]
  },
  "templates": {
    "object_key": "templates:basereaderwritertupi",
    "library_id": "templates",
    "object_name": "BaseReaderWriterTupi",
    "opaque": false,
    "mutable_fields": [
      "data_read",
      "data_write",
      "traces",
      "part",
      "last_part",
      "pipe_read",
      "pipe_write",
      "num_traces",
      "uniques_per_partition"
    ],
    "owner": "A instância possui os structs tupi_data e todos os tupi_trace* em traces; data_ref e state de configuração são referências/valores externos.",
    "create_operation": "prepare_read/prepare_write + new tupi_data; prepare_traces_* + new tupi_trace",
    "destroy_operation": "close/clean_traces + tupi_delete_data/tupi_delete_trace/delete",
    "borrowed_references": [],
    "thread_safety": "not-established",
    "evidence_refs": [
      "evidence:templates:state:rw-fields",
      "evidence:templates:state:rw-cleanup",
      "evidence:templates:state:trace-cleanup"
    ]
  },
  "tupi": {
    "object_key": "tupi:tupi_data",
    "library_id": "tupi",
    "object_name": "tupi_data",
    "opaque": false,
    "mutable_fields": [
      "descriptor",
      "itp",
      "current_partition",
      "current_segment",
      "itp_path",
      "grid_path",
      "header_size",
      "samples_size",
      "num_partition",
      "num_segment",
      "num_record",
      "segment_count",
      "record_count",
      "last_partition",
      "last_segment",
      "sorting_keys_size",
      "sorting_keys",
      "max_attempts",
      "sleep_time",
      "data_state",
      "data_mode",
      "access_mode",
      "it_part_start",
      "it_seg_start",
      "it_rec_start",
      "map",
      "layout"
    ],
    "owner": "Caller owns the outer struct in C; tupi owns descriptor, ITP handles, paths and embedded map resources until close/delete transitions. The Fortran wrapper additionally owns the outer allocation.",
    "create_operation": "tupi_new_data; tupi_new_data_f in Fortran",
    "destroy_operation": "tupi_delete_data; tupi_delete_data_f in Fortran",
    "borrowed_references": [],
    "thread_safety": "not-established",
    "evidence_refs": [
      "evidence:tupi:types-data",
      "evidence:tupi:io-new-data",
      "evidence:tupi:io-open-impl",
      "evidence:tupi:io-close-impl",
      "evidence:tupi:io-delete-impl",
      "evidence:tupi:fortran-data-lifetime",
      "evidence:tupi:fortran-data-free"
    ]
  },
  "uitp_indexer": {
    "object_key": "uitp_indexer:uitp_indexer",
    "library_id": "uitp_indexer",
    "object_name": "uitp_indexer",
    "opaque": false,
    "mutable_fields": [
      "new_words_size",
      "has_index",
      "xtp_part",
      "new_words"
    ],
    "owner": "A struct pertence ao chamador; a biblioteca possui new_words e os recursos de xtp_part até finish.",
    "create_operation": "uitp_indexer_init, _custom, _partition ou _partition_custom",
    "destroy_operation": "uitp_indexer_finish ou uitp_indexer_finish_status",
    "borrowed_references": [],
    "thread_safety": "not-established",
    "evidence_refs": [
      "evidence:uitp_indexer:indexer-type",
      "evidence:uitp_indexer:serial-partition-switch",
      "evidence:uitp_indexer:serial-finish-impl"
    ]
  },
  "xtplib_c": {
    "object_key": "xtplib_c:xtp_data-legacy",
    "library_id": "xtplib_c",
    "object_name": "XTP_Data (legacy)",
    "opaque": false,
    "mutable_fields": [
      "itp_path",
      "num_parts",
      "part_traces_acc",
      "traces_len",
      "word_list"
    ],
    "owner": "O chamador possui o struct externo; a biblioteca possui part_traces_acc e o grafo de words/buckets/indexes até xtp_destroy.",
    "create_operation": "xtp_open",
    "destroy_operation": "xtp_destroy",
    "borrowed_references": [],
    "thread_safety": "not-established",
    "evidence_refs": [
      "evidence:xtplib_c:api-core",
      "evidence:xtplib_c:legacy-open",
      "evidence:xtplib_c:word-lifecycle"
    ]
  }
}
````

## Evidence report e source snapshots — SUMÁRIO DERIVADO + AMOSTRAS

**SUMÁRIO DERIVADO — resolução de evidências/claims e distribuição dos paths lidos.**

````json
{
  "evidence_report_source": "/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/baseline-v1/map/evidencias/evidence-report.json",
  "evidence_report_sha256": "28b3574e18bafe16019a40244c15834cbbcf61d8985ed96b24814bac654ee96f",
  "summary_original": {
    "evidence_total": 2422,
    "claims_total": 4460,
    "verified": 4460,
    "failed": 0,
    "pending": 0
  },
  "evidence_resolution_counts": {
    "verified": 2422
  },
  "claim_resolution_counts": {
    "verified": 4460
  },
  "claim_artifact_counts": {
    "bibliotecas/ent_geovation_sai_geovation.map.json": 31,
    "bibliotecas/ent_itp.map.json": 67,
    "bibliotecas/itp-external.map.json": 567,
    "bibliotecas/itp.map.json": 471,
    "bibliotecas/pyitp.map.json": 100,
    "bibliotecas/sai_itp.map.json": 39,
    "bibliotecas/templates.map.json": 255,
    "bibliotecas/tupi.map.json": 306,
    "bibliotecas/uitp_indexer.map.json": 128,
    "bibliotecas/xtplib_c.map.json": 225,
    "consolidated-map": 276,
    "dependency-graph": 126,
    "library-inventory": 13,
    "public-api-catalog": 1755,
    "state-ownership-analysis": 101
  },
  "source_snapshots_source": "/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/baseline-v1/map/evidencias/source-snapshots.json",
  "source_snapshots_sha256": "6240b20cc48cef4f005cda137a301195f4a48752b470ade5d5270f0ba90f80e1",
  "source_count": 370,
  "mode_counts": {
    "head": 360,
    "working-tree": 10
  },
  "checkout_counts": {
    "LibEngine": 1,
    "adaptador_itp": 1,
    "cctools-7.4": 1,
    "docs": 1,
    "ent_geovation": 12,
    "ent_itp": 16,
    "grid": 1,
    "itp": 54,
    "itp-cli-tools": 2,
    "itp-external": 88,
    "makeover": 1,
    "pyitp": 5,
    "sai_geovation": 9,
    "sai_itp": 10,
    "templates": 48,
    "tupi": 41,
    "uitp_indexer": 36,
    "xtplib_c": 43
  }
}
````

**AMOSTRAS — um registro HEAD e todos os registros working-tree (estes últimos integrais, não amostra) de source-snapshots.**

````json
{
  "first_head_record": {
    "checkout": "LibEngine",
    "revision": "b8b77cf3071e930c7cde524c0f60de9c089428d2",
    "mode": "head",
    "path": "Fontes/mod_Paralelismo_c.f90",
    "sha256": "444b426135ca4a0dfbd72a08ce97bb490ce8fff1cdb03ac651544985f9a1c318"
  },
  "all_working_tree_records": [
    {
      "checkout": "docs",
      "revision": "working-tree",
      "mode": "working-tree",
      "path": "arquitetura/production-cell-mapeamento/08-validator/validator.py",
      "sha256": "30ec719ed250cd70922f6e99284add165f715e1d106f73410c1ab0f4b46cb32f"
    },
    {
      "checkout": "itp",
      "revision": "working-tree",
      "mode": "working-tree",
      "path": "CMakeLists.txt",
      "sha256": "0891d99a2285ad85c4c65761c6b1c939baf5a1c48362e5f10bd780d7e8414621"
    },
    {
      "checkout": "itp-cli-tools",
      "revision": "working-tree",
      "mode": "working-tree",
      "path": "Makefile",
      "sha256": "be4ad9aff2b5b58b6929ccd4806a20ec5616056d6231c0e2349ebe3bde62dd4a"
    },
    {
      "checkout": "itp-cli-tools",
      "revision": "working-tree",
      "mode": "working-tree",
      "path": "itpdiff/src/CMakeLists.txt",
      "sha256": "371f02d27204284b2155e48b6a109f0853098826ac497252539b38a338dae2de"
    },
    {
      "checkout": "itp-external",
      "revision": "working-tree",
      "mode": "working-tree",
      "path": "libitp/Makefile",
      "sha256": "2ba8fe7a4aaed99800229a61e196a6cc3aa874f81b07bb37dca436fe759905a2"
    },
    {
      "checkout": "itp-external",
      "revision": "working-tree",
      "mode": "working-tree",
      "path": "libtupi/Makefile",
      "sha256": "34ba19649b272f91f362bc48937a2d41a35bc579bb6f0d0e762a0941ecd210cd"
    },
    {
      "checkout": "itp-external",
      "revision": "working-tree",
      "mode": "working-tree",
      "path": "libuitp_indexer/Makefile",
      "sha256": "691374cd6e718eff2129617125e6f5776a286cdce99e6837bab4a194b5652897"
    },
    {
      "checkout": "itp-external",
      "revision": "working-tree",
      "mode": "working-tree",
      "path": "libxtplib_c/Makefile",
      "sha256": "cd67481cc255a66de62ee60b87f5ade7e9849afdf85381199e60aea6cf9f5221"
    },
    {
      "checkout": "makeover",
      "revision": "working-tree",
      "mode": "working-tree",
      "path": "CMakeLists.txt",
      "sha256": "d2e45c05261188e3ce93e5683a6066fd19aaa4052db9332b793af561a16a589b"
    },
    {
      "checkout": "tupi",
      "revision": "working-tree",
      "mode": "working-tree",
      "path": "CMakeLists.txt",
      "sha256": "377182d4c8450cbac3318368304f12a2dfd04f5ed5069db846c790160965ebd3"
    }
  ]
}
````

## Evidence report — guia de leitura

**FONTE INTEGRAL:** `/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/baseline-v1/map/evidencias/README.md`  
**SHA-256:** `37a8931fc26d39ca2a9153f91371aafd25cf8f6e4581ac2659cc4fc0907bf7c4`  
Prefixos `linha:` acrescentados; nenhuma linha da fonte foi omitida.

````markdown
     1: # Resolução de evidências
     2: 
     3: Canon: [02-canon.json](../../../production-cell-mapeamento/02-canon.json)
     4: 
     5: Cada linha cobre todas as entradas do catálogo da library; não houve amostragem.
     6: Fontes congeladas em HEAD foram lidas por `git show`, nunca pela working tree.
     7: 
     8: | Library | Total | Verified | Failed | Failed claims | Unknown refs |
     9: | --- | ---: | ---: | ---: | ---: | ---: |
    10: | `LibEngine` | 1 | 1 | 0 | 0 | 0 |
    11: | `adaptador_itp` | 1 | 1 | 0 | 0 | 0 |
    12: | `cctools-7.4` | 1 | 1 | 0 | 0 | 0 |
    13: | `docs` | 1 | 1 | 0 | 0 | 0 |
    14: | `ent_geovation_sai_geovation` | 62 | 62 | 0 | 0 | 0 |
    15: | `ent_itp` | 94 | 94 | 0 | 0 | 0 |
    16: | `grid` | 3 | 3 | 0 | 0 | 0 |
    17: | `itp` | 505 | 505 | 0 | 0 | 0 |
    18: | `itp-cli-tools` | 2 | 2 | 0 | 0 | 0 |
    19: | `itp-external` | 580 | 580 | 0 | 0 | 0 |
    20: | `makeover` | 1 | 1 | 0 | 0 | 0 |
    21: | `pyitp` | 112 | 112 | 0 | 0 | 0 |
    22: | `sai_itp` | 61 | 61 | 0 | 0 | 0 |
    23: | `templates` | 295 | 295 | 0 | 0 | 0 |
    24: | `tupi` | 331 | 331 | 0 | 0 | 0 |
    25: | `uitp_indexer` | 158 | 158 | 0 | 0 | 0 |
    26: | `xtplib_c` | 214 | 214 | 0 | 0 | 0 |
    27: 
    28: ## Resultado
    29: 
    30: 100.00% of 2422 citations resolved (2422 verified, 0 failed); 0 unknown evidence references; 0 unreferenced structural claims; 0 failed claims; 0 missing guides
    31: 
    32: O registro integral de ids, claims e resoluções está em `evidence-report.json`.
    33: Hashes das fontes efetivamente lidas estão em `source-snapshots.json`.
    34: Falhas foram roteadas para `open-notes.json`, sem alteração dos mapas ou checkouts.
````

## Limites materiais deste dossiê, não do mapa

Para manter o pacote próximo de 850 KB, foram reproduzidos integralmente os 10 guias, inventário, consolidados, grafo, manifest, cinco resultados de domínio e último validator. Não foram incorporados: os dez `*.map.json`, `apis/public-apis.json`, `estado/state-ownership.json`, `evidencias/evidence-report.json`, `evidencias/source-snapshots.json`, as duas fontes Mermaid e os SVG. Os catálogos massivos são representados acima por sumários derivados, contagens e amostras rotuladas. Essa limitação impede concluir fatos sobre registros não amostrados apenas pelo dossiê; não deve ser confundida com lacuna comprovada do baseline.
