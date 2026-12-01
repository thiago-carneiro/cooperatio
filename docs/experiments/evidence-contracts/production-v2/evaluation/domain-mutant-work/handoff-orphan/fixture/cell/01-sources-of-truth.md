# Sources of truth: mapeamento profundo de arquitetura

Canon: [02-canon.json](02-canon.json)

Cada tipo de conteúdo tem uma fonte primária e um consumidor declarado. A hierarquia não transforma um documento em fato: documentação existente orienta a busca, mas qualquer fato sobre o estado atual precisa ser reancorado no código ou no build. O writer e qualquer LLM nunca são fonte de verdade; seus textos são artefatos a verificar.

| Content type | Source that errs least | Who consults it | Forbidden as a source |
| --- | --- | --- | --- |
| identidade de projeto e checkout | marcador `.git`, commit-raiz, common directory e checkout real, confrontados sem elegê-los por nome | `inventory-cartographer`, `evidence-verifier` | nome do diretório, memória, deduplicação apenas por string |
| fatos de código e módulos | fontes e headers do checkout, com `path:line` e símbolo | `library-mapper`, `evidence-verifier` | prosa de agente, resumo anterior sem código, memória |
| superfície de API pública | headers exportados, declarações de binding e regras de instalação/exportação do build | `library-mapper`, `integrator`, `evidence-verifier` | lista lembrada, documentação isolada, prefixo de símbolo sem declaração |
| fatos de dependência por include | diretivas de include resolvidas até o arquivo provedor | `dependency-analyst`, `evidence-verifier` | nome de pasta, proximidade de diretórios, menção em prosa |
| fatos de dependência por link | Makefile, CMake, tgmake e demais artefatos de build que ligam consumidor e provedor | `dependency-analyst`, `evidence-verifier` | configuração presumida, documento que apenas recomenda flags |
| fatos de dependência por símbolo | definição e referência/cadeia de chamada localizadas em código | `dependency-analyst`, `evidence-verifier` | coincidência lexical sem contexto de definição e uso |
| classificação interno/externo | proveniência do checkout e evidência de link/include/símbolo, registradas na aresta | `dependency-analyst` | estar ou não sob o mesmo diretório, convenção de nome |
| ownership e estado | definições de structs/objects e implementações de create/open/init/close/finalize/free, campos mutáveis e acessos | `library-mapper`, `evidence-verifier` | convenção esperada, intuição sobre ciclo de vida, documento isolado |
| decisões humanas vigentes | `state/owner-decisions.jsonl`, em sua última linha por decisão | owner, `integrator`, `independent-reviewer` | conversa, inferência de aprovação, decisão escrita por um papel |
| intenções e direções discutidas | registro da conversa em `../../../../../.orquestra/pipeline/conversa-rodrigo-itp-tupi-20261127.txt` | `inventory-cartographer`, `library-mapper` | tratá-las como fatos de código, decisão formal ou roadmap aprovado |
| referências arquiteturais anteriores | `../../referencia-arquitetura-itp-tupi.md`, `../../planejamento-proximos-passos-itp-tupi.md`, `../../itp-low-level.md`, `../../tupi-high-level.md`, `../../io-tupi-libitp-oportunidades.md` e `../../../itp/Docs/Design.md` | todos os produtores, como índices de busca | aceitar seus fatos atuais sem reabrir a evidência primária |
| nomenclatura canônica | `02-canon.json`, seguido pelo glossário técnico do repositório quando a fonte primária usa outro termo | todos os papéis | tradução caseira, memória lexical, preferência estilística de um agente |
| números de cobertura, fan-in, fan-out e pendências | resultados computados pelos checkers a partir dos artefatos estruturados, com inputs e sha256 | `dependency-analyst`, `evidence-verifier`, `integrator` | número copiado de prosa, estimativa, contagem manual sem resultado reproduzível |
| resultados de domínio | arquivos `domain-result.schema.json` emitidos pelos checkers da própria célula | `evidence-verifier`, validator, `independent-reviewer` | marcação manual de aprovação, confiança do modelo, resultado sem hashes |
| veredito e severidades | relatório do `independent-reviewer` segundo `07-rubric.md`, mais notas estruturadas | owner, `integrator` | recomendação informal do produtor, rubrica alterada depois da revisão |

## Regras de leitura

1. Uma fonte documental responde “onde procurar”; só código, build ou resultado medido responde “o que existe agora”.
2. Uma aresta pode ter mais de uma evidência, mas precisa de pelo menos uma válida e tipada; evidência divergente vira nota, não é apagada.
3. A conversa alimenta perguntas sobre camadas, composibilidade e estado mutável; não cria APIs, contagens ou dependências.
4. O writer não arbitra conflitos entre fontes: registra incerteza e emite nota ao artefato de origem.
5. Uma ferramenta generativa nunca fornece texto canônico nem número; a engine produz montagens e o checker produz medidas.
6. Fontes externas ao tree não são necessárias nesta rodada de desenho; se uma rodada futura as usar, respeita as permissões e registra os limites da cobertura.
