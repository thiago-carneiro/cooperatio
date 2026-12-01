# Rubric: mapeamento profundo de arquitetura

Canon: [02-canon.json](02-canon.json)

Congelada antes da primeira revisão; seu sha256 fica em `07-rubric.sha256`. O `independent-reviewer` usa somente os artefatos publicados, sem acesso ao raciocínio dos produtores. A rubrica foi escrita pelo lado produtor do desenho e isso deve ser registrado como `rubric_author: producer`; não se apresenta como validação independente do método neste alvo.

## Dimensions

Cada dimensão recebe score inteiro de 1 a 5 com evidência `path:line` ou resultado de gate; scores 2 e 4 usam os limites intermediários entre as âncoras escritas.

| Dimension | What is measured | 1 | 3 | 5 |
| --- | --- | --- | --- | --- |
| D1 Evidência e verificabilidade | Alegações estruturais com referências válidas e símbolos corretos, distinguidos de intenções e hipóteses | fatos de código apoiados principalmente em prosa, memória ou citações não resolvidas | maioria citada, com lacunas localizadas e resíduo declarado | 100 % das alegações estruturais resolvem path e linha; símbolos conferidos; intenções separadas |
| D2 Cobertura e deduplicação | Universo de bibliotecas, classes de alvo, exclusões e cobertura medida por project identity | bibliotecas ausentes sem nota ou worktrees contados como novos alvos | denominador explícito com lacunas ou classificação parcialmente justificada | 100 % dos elegíveis mapeados ou excluídos por regra/owner; checkouts e desconhecidos quantificados |
| D3 Dependências e direção | Arestas consumer → provider por include/link/symbol, escopo internal/external, fan-in/fan-out e ciclos | arestas inferidas por pasta ou prosa, sem evidência ou direção | arestas centrais evidenciadas, com cobertura ou contagens incompletas | toda aresta tem evidência compatível; contagens recalculadas; camadas e ciclos coerentes com o grafo |
| D4 Clareza e canon | Navegação, prosa pt-BR, jargão inglês, posição dos artefatos e distinção record/trace/partition/segment | traduções caseiras ou vocabulário que impede localizar entidades | navegação utilizável, com inconsistências locais de termo ou posição | posição única por artefato; links funcionais; nenhum termo proibido; glossário aplicado consistentemente |
| D5 Consistência interna | Correspondência entre inventário, mapas, catálogo, estado, grafo e resultados medidos | identidades, APIs ou contagens contraditórias entre artefatos | inconsistências locais sem mudar a arquitetura principal | schemas válidos; referências cruzadas e hashes coerentes; nenhuma contradição conhecida sem nota |
| D6 Acoplamento e diagramas | Ownership, state, pontos de acoplamento e diagramas reproduzíveis que representam o grafo | ownership presumido e diagramas decorativos, incompletos ou divergentes | ownership e acoplamento principais evidenciados, com alguma ambiguidade residual | lifetimes e estados rastreáveis; acoplamento comprovado; Mermaid e imagens contêm exatamente os ids estruturados |
| D7 Revisão e reprodução | Separação do revisor, rubrica aplicada, instrumentos executados e resultado determinístico | produtor revisa o próprio texto ou resultados são redigidos sem execução | revisão separada por sessão da mesma família, com instrumentos e limites declarados | revisor não produtor aplica rubrica intacta; resultados reproduzíveis, pendências honestas e relação de família explicitada |

## Finding severity

| Severity | When |
| --- | --- |
| `blocking` | fato estrutural inventado; citação sistematicamente inválida; biblioteca ausente do denominador; dependência central sem evidência; resultado simulado; diagrama contraditório com o grafo; rubrica alterada |
| `high` | lacuna que impede navegação ou revisão; cobertura incompleta; schema violado; dependência sem comprovação localizada; ownership central ambíguo; nota alta aberta sem owner acceptance |
| `medium` | imprecisão de escopo ou evidência que não muda a arquitetura principal; diagrama pouco legível; inconsistência de referência cruzada local |
| `low` | estilo, redundância ou legibilidade local sem alterar fatos, contratos ou navegação |

## Verdict rule

Mecânica, aplicada aos scores e às notas após todas as gates disponíveis:

```text
if any blocking finding exists or any dimension scores <= 2:
    verdict = rejected
else if no high finding exists and every dimension scores >= 4:
    verdict = accepted
else:
    verdict = accepted with conditions
```

`accepted with conditions` exige lista de notas e decisão explícita do owner antes do stop. Score ou confiança do modelo não substitui gate sem resultado; `d-*` pendente impede o aceite final mesmo quando a prosa parecer adequada.

## Report format

1. Veredito com regra aplicada e fatores determinantes.
2. Tabela de scores por dimensão, cada uma com evidência.
3. Findings por severidade, com artefato alvo, texto, evidência e round.
4. Verified and correct: medições e leituras confirmadas.
5. Not verified: gates ausentes, código não lido, limites da cobertura e por quê.
6. Out of scope: observações que não pertencem ao mapeamento arquitetural.
7. Notes as JSON conforme `05-contracts/notes.schema.json`, mais `reviewer_relation`, family/effort e rubric hash para o round record.
