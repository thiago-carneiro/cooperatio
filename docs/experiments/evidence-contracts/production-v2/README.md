# Mapeamento v2 — registro de produção parcial da equipe atual

Estado: **calibration-candidate, not accepted**. Este diretório registra o trabalho real da equipe v2 atual no ITP; não representa produção A4 aceita, revisão independente concluída nem melhoria comprovada.

## Equipe v2 atual

A célula preservada em [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/production-cell-mapeamento-v2/00-brief.md](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/production-cell-mapeamento-v2/00-brief.md) define os papéis inventory-cartographer, dez library-mappers, dependency-analyst, integrator e evidence-verifier, designados como family S/high. O independent-reviewer previsto é D/high e **não foi executado**. Não houve nova equipe, replay ou revisão adicional neste fechamento.

## Produção real registrada no close

- Foram criados [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/production_preflight.py](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/production_preflight.py) e [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/test_production_preflight.py](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/test_production_preflight.py). A suíte do preflight registra **6 testes aprovados** em [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A4-T24-before.log](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A4-T24-before.log). O preflight executável não chegou a gerar seu JSON.
- Foram alterados o allowlist working/HEAD e o gate local map+guide+catalog da célula. A suíte registra **31 testes aprovados e 3 falhos** em [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A4-T24-mapper-provenance-tests.log](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A4-T24-mapper-provenance-tests.log); essa alteração não é declarada válida ou concluída.
- Não existem mapas, guias ou catálogos produzidos nesta rodada: **0/10 mapas, 0/10 guias e 0/10 catálogos**. Não foi criado o produtor integral e não começou a análise dos dez alvos.
- O estado atual da célula preserva 197 arquivos em [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/calibration-candidate.json](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/calibration-candidate.json), com manifest hash `fef732070952c15a02894ed9ff3fdeff16a85637314aa3274484510a8885d61a`. A equipe não está completa e consistente para cópia como candidato concluído: faltam todos os trios e o gate mapper tem três falhas. O manifesto preserva apenas o **best current candidate**, sem afirmar superioridade.
- Os registros de fechamento ficam em [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A4-T24.diff](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A4-T24.diff), [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A4-T24-status.log](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A4-T24-status.log) e [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A4-T24-closure.json](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A4-T24-closure.json).

## Alvos e P8 pendentes

Permanecem pendentes os dez alvos elegíveis: `itp`, `tupi`, `uitp_indexer`, `xtplib_c`, `ent_itp`, `sai_itp`, `ent_geovation_sai_geovation`, `pyitp`, `itp-external` e `templates`. Os projetos `docs`, `itp-cli-tools` e `makeover` continuam fora do denominador como `not-library`, sem aceite adicional do owner.

Como nenhum trio foi produzido e validado, não existe base para medir coverage/citation do mapa v2. Os dois resultados autorizados **não foram criados**; P8 permanece **unmeasured/pending**. Não há claim de dez alvos cobertos, citações resolvidas ou contagem real de public APIs.

O antigo [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/pilot/verdict.json](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/pilot/verdict.json) continua com `status=blocked` e `A4_allowed=false`, com sha256 preservado `fb92ba088da7434efa62b33e0cf79485cbceaba5141fe2dc4d0a103a07b2cd76`. Permanece `acceptance_allowed=false` e **sem prova final de melhoria**.

## Limite de encerramento

O teto adicional foi `60000` tokens. `consumed_additional_tokens` é `unknown`, pois não foi disponibilizada telemetria por fonte de entrada+saída para esta sessão; não se presume zero. O close ocorreu por instrução explícita do owner, não por exaustão medida do teto: `stopped_by_token_budget=false`. Não houve processos residuais dos produtores nem kills necessários.
