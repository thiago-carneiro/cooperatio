# Contrato — cooperatio-redteam-melhoria / onda 4

- Objetivo: Executar A3 dos pilotos: real old/new runners, grader agregado objetivo, 20 runs alternados com inspeção blind, avaliação de variância/custos e regeneração dos artefatos da célula v2. A4 será bloqueada automaticamente se não houver melhora objetiva sem regressões.
- Missão: /tgdesenv/src/proj0/u4w7/.orquestra/pipeline/cooperatio-redteam-melhoria
- ALVO: piloto old/new Cooperatio @ /tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation  (um projeto por onda)
- Worktree: /tgdesenv/src/proj0/u4w7/src/cooperatio @ branch feature/evidence-contracts @ base main @ integration 20 runs em 2 cenários, 5 por braço, old-skill imutável e nova skill no caminho real corrente; testes fixtures antes da produção; revisões D/high por task @ nó gr15sdes01 (motivo, se escolhido por stack)
- Entradas: 02_contexto/in/
- Restrições: nenhuma adicional · O checkout principal do usuário NUNCA é tocado
- Ambiente: venv padrão do projeto
- Esforço/modelo: medium
- Portão: 20/20 run records válidos, predição frozen aplicada, todos hooks old/new executados, rubric independente não circular, benchmark estatístico+manual flags, go/no-go objetivo conforme bloco, nenhum A4 em falha de piloto
- Ao falhar: materializar erro em out/erro.md e abortar — a correção vira onda encadeada
- Entrega: benchmark old/new estático+dados piloto+veredito objetivo para liberar produção completa
- Saída: /tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/onda-a3-relatorio.md
- Args: objetivo=Executar A3 dos pilotos: real old/new runners, grader agregado objetivo, 20 runs alternados com inspeção blind, avaliação de variância/custos e regeneração dos artefatos da célula v2. A4 será bloqueada automaticamente se não houver melhora objetiva sem regressões. · alvo=piloto old/new Cooperatio · alvo_path=/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation · worktree=/tgdesenv/src/proj0/u4w7/src/cooperatio · branch=feature/evidence-contracts · base=main · integration=20 runs em 2 cenários, 5 por braço, old-skill imutável e nova skill no caminho real corrente; testes fixtures antes da produção; revisões D/high por task · node=gr15sdes01 · entradas=02_contexto/in/ · restricoes=nenhuma adicional · ambiente=venv padrão do projeto · esforco=medium · portao=20/20 run records válidos, predição frozen aplicada, todos hooks old/new executados, rubric independente não circular, benchmark estatístico+manual flags, go/no-go objetivo conforme bloco, nenhum A4 em falha de piloto · entrega=benchmark old/new estático+dados piloto+veredito objetivo para liberar produção completa · saida=/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/onda-a3-relatorio.md
