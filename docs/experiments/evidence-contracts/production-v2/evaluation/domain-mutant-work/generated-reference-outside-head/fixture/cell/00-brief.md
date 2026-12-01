# Brief: mapeamento profundo de arquitetura das bibliotecas ITP

Canon: [02-canon.json](02-canon.json)

Target: produzir, na versão `v1`, um mapeamento profundo, navegável e verificável da arquitetura das bibliotecas presentes no tree, com inventário deduplicado, camadas, APIs públicas, módulos internos, dependências, ownership, estado e pontos de acoplamento.
Audience: mantenedores, grupo de arquitetura e agentes futuros que precisem localizar evidências antes de alterar ou consumir essas bibliotecas.
Languages: pt

## Escopo desta etapa

Esta etapa cria e valida somente o desenho da production cell. Não produz inventário final, mapas, catálogos, diagramas, resultados de domínio nem revisão do mapeamento. A saída futura ficará sob `../mapeamento/{version}/`, resolvida pela engine a partir desta célula; a pasta não precisa existir agora.

### Universo inicial de candidatos

A inspeção local de marcadores de repositório encontrou os seguintes candidatos, que o `inventory-cartographer` deverá confirmar, classificar e medir antes da produção dos mapas:

| Identidade canônica provisória | Checkouts presentes | Tratamento no desenho |
| --- | --- | --- |
| `ent_geovation` / `sai_geovation` | `ent_geovation`, `sai_geovation` | mesma identidade de projeto, dois checkouts sem sufixo de worktree; mapear perfis de checkout quando necessário, sem contar duas bibliotecas |
| `ent_itp` | `ent_itp` | candidato elegível |
| `itp` | `itp` | candidato elegível |
| `itp-cli-tools` | `itp-cli-tools` | candidato elegível, cuja classe biblioteca/ferramenta será evidenciada |
| `itp-external` | `itp-external` | candidato elegível, cuja fronteira de código externo será evidenciada |
| `makeover` | `makeover` | candidato a classificar, sem elegibilidade presumida |
| `pyitp` | `pyitp` | candidato elegível |
| `sai_itp` | `sai_itp` | candidato elegível |
| `templates` | `templates` | candidato a classificar, sem elegibilidade presumida |
| `tupi` | `tupi` | candidato elegível |
| `uitp_indexer` | `uitp_indexer` | candidato elegível |
| `xtplib_c` | `xtplib_c` | candidato elegível |

O repositório de documentação `docs` é fonte documental, não alvo de biblioteca. Estão excluídos por regra como duplicatas de checkout, e não por esquecimento nem por decisão de escopo do owner: toda entrada cujo nome termina em `_worktree`, o contêiner `worktrees/` e seus descendentes. No snapshot usado para o desenho, isso alcança explicitamente:

- `ent_itp__ent_itp-opaque-feed_worktree`;
- `itp__itp_base_wt_worktree`, `itp__itp_fix_worktree_worktree` e `itp__itp-pr77-preserve-assert_worktree`;
- `sai_itp__sai_itp-opaque-feed_worktree`;
- `tupi__tupi-pr28-lote_worktree`;
- `uitp_indexer__uitp_indexer-bench_worktree`, `uitp_indexer__uitp_indexer-dev_worktree`, `uitp_indexer__uitp_indexer-master-medicao_worktree` e `uitp_indexer__uitp_indexer-pr28_worktree`;
- `xtplib_c__xtplib_c-bench-ef1dc33_worktree` e `xtplib_c__xtplib_c-pr11_worktree`.

A classificação “biblioteca elegível”, “ferramenta”, “template”, “somente documentação” ou “excluído” será derivada pelo inventário, com evidência. Eventuais exclusões de alvos elegíveis por escopo de produção dependem do owner.

## Non-negotiables

- `nn-evidence`: toda alegação estrutural deve citar evidência verificável de código ou artefato de build no contrato `path:line` e, quando pertinente, símbolo; prosa de agente, memória e documentação sem rechecagem não sustentam fato.
- `nn-coverage`: o inventário deve medir cobertura e exclusões sobre identidades de projeto; worktrees e checkouts repetidos não contam como bibliotecas novas, e desconhecidos não contam como cobertos.
- `nn-dependencies`: dependências internas e externas devem ser distinguidas por include, link ou uso de símbolo, na direção consumidor → provedor; nome de pasta não é evidência de aresta.
- `nn-jargon`: a prosa será em pt-BR com jargão técnico em inglês e vocabulário canônico; traduções caseiras de `segment cache` e demais jargões são proibidas.
- `nn-review`: um revisor que não produziu artefato aplicará a rubrica congelada; execução com modelos Sabia de raciocínio profundo não é evidência de qualidade, e revisor da mesma família é separação fraca.
- `nn-stop`: a parada depende de gates verdes, cobertura medida e pendências formalmente aceitas pelo owner, nunca de uma avaliação de que o material “parece completo”.

## Owner decisions

| Decision | Status | Blocks |
| --- | --- | --- |
| `final-round-budget` | open | orçamento definitivo e encerramento da produção |
| `reviewer-family` | open | seleção do `independent-reviewer` e registro de `reviewer_relation`; manter família externa como opção sem alterar a equipe Sabia solicitada |
| `production-exclusions` | open | exclusões de bibliotecas elegíveis em`library-inventory`, `d-coverage` e `d-review-findings` |

## Budget and stopping criterion

- `[hypothesis]` orçamento de desenho: uma rodada de produção, uma revisão independente e uma revisão de correção; o orçamento final permanece com o owner.
- Máximo provisório por artefato: uma produção, uma revisão e uma correção; excesso escala ao owner sob `final-round-budget`.
- Stop when: todos os artefatos exigidos existem e satisfazem seus contratos; todas as gates documentais e de domínio estão verdes; `d-coverage` fecha o denominador; não há nota `high` ou `blocking` aberta sem cobertura por decisão explícita do owner; o owner aceita o veredito e as pendências remanescentes.
- Não parar quando faltar resultado de domínio, houver resíduo desconhecido não quantificado, dependência sem evidência, citação não resolvida ou pendência recusada pelo validador.
- A validade do método neste alvo só será avaliada pela primeira rodada de revisão; o desenho, por si só, não a valida.
