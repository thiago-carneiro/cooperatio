# Contrato — cooperatio-redteam-melhoria / onda 3

- Objetivo: Executar A2 do plano aprovado: gerar somente a célula v2 sem overwrite, migrar consumidores ao core Integrity Pack, aplicar contratos da equipe (complete handoff, external packages, owner coverage, headings proof, separate HEAD/working) e produzir audit bundle com replay isolado, tudo por TDD/revisão D/high por task.
- Missão: /tgdesenv/src/proj0/u4w7/.orquestra/pipeline/cooperatio-redteam-melhoria
- ALVO: production-cell-mapeamento-v2 e audit replay @ /tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/production-cell-mapeamento-v2  (um projeto por onda)
- Worktree: /tgdesenv/src/proj0/u4w7/src/cooperatio @ branch feature/evidence-contracts @ base main @ integration scaffold novo no-overwrite; saída map v2 preserva evaluation existente; não alterar baseline old-skill cell v1 map v1; sem commit/push @ nó gr15sdes01 (motivo, se escolhido por stack)
- Entradas: 02_contexto/in/
- Restrições: nenhuma adicional · O checkout principal do usuário NUNCA é tocado
- Ambiente: venv padrão do projeto
- Esforço/modelo: medium
- Portão: célula nova autocontida nos helpers, paths/globs seguros, structured results head/working, arestas pyitp para packages honestos, owner coverage arms verdes, handoffs reconciliados, domain mutants por d-gate medidos, replay isolado exit 0 e negative fallback fail
- Ao falhar: materializar erro em out/erro.md e abortar — a correção vira onda encadeada
- Entrega: célula v2 validada + audit bundle reproduzível pronta para pilotos A3
- Saída: /tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/onda-a2-relatorio.md
- Args: objetivo=Executar A2 do plano aprovado: gerar somente a célula v2 sem overwrite, migrar consumidores ao core Integrity Pack, aplicar contratos da equipe (complete handoff, external packages, owner coverage, headings proof, separate HEAD/working) e produzir audit bundle com replay isolado, tudo por TDD/revisão D/high por task. · alvo=production-cell-mapeamento-v2 e audit replay · alvo_path=/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/production-cell-mapeamento-v2 · worktree=/tgdesenv/src/proj0/u4w7/src/cooperatio · branch=feature/evidence-contracts · base=main · integration=scaffold novo no-overwrite; saída map v2 preserva evaluation existente; não alterar baseline old-skill cell v1 map v1; sem commit/push · node=gr15sdes01 · entradas=02_contexto/in/ · restricoes=nenhuma adicional · ambiente=venv padrão do projeto · esforco=medium · portao=célula nova autocontida nos helpers, paths/globs seguros, structured results head/working, arestas pyitp para packages honestos, owner coverage arms verdes, handoffs reconciliados, domain mutants por d-gate medidos, replay isolado exit 0 e negative fallback fail · entrega=célula v2 validada + audit bundle reproduzível pronta para pilotos A3 · saida=/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/onda-a2-relatorio.md
