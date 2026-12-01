# Contrato — cooperatio-redteam-melhoria / onda 1

- Objetivo: Executar red team sequencial da equipe v1 e do mapa arquitetural produzido, separando defeitos de conteúdo, falhas do desenho da equipe e causas no método Cooperatio; estabelecer baseline e hipóteses falsificáveis antes de alterar o método.
- Missão: /tgdesenv/src/proj0/u4w7/.orquestra/pipeline/cooperatio-redteam-melhoria
- ALVO: equipe v1 e resultados arquiteturais v1 @ /tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura  (um projeto por onda)
- Worktree: /tgdesenv/src/proj0/u4w7/src/itp @ branch main @ base main @ integration red team externa GPT/DeepSeek + rodada inline, sem modificação do cooperatio ou baseline durante a análise @ nó gr15sdes01 (motivo, se escolhido por stack)
- Entradas: 02_contexto/in/
- Restrições: nenhuma adicional · O checkout principal do usuário NUNCA é tocado
- Ambiente: venv padrão do projeto
- Esforço/modelo: medium
- Portão: achados com evidência, triagem explícita, baseline de métricas congelado, owner decisions preservadas, nenhuma hipótese de melhoria adotada sem causa verificada
- Ao falhar: materializar erro em out/erro.md e abortar — a correção vira onda encadeada
- Entrega: relatório red team e plano experimental para melhorar equipe/cooperatio
- Saída: /tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/redteam-v1-relatorio.md
- Args: objetivo=Executar red team sequencial da equipe v1 e do mapa arquitetural produzido, separando defeitos de conteúdo, falhas do desenho da equipe e causas no método Cooperatio; estabelecer baseline e hipóteses falsificáveis antes de alterar o método. · alvo=equipe v1 e resultados arquiteturais v1 · alvo_path=/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura · worktree=/tgdesenv/src/proj0/u4w7/src/itp · branch=main · base=main · integration=red team externa GPT/DeepSeek + rodada inline, sem modificação do cooperatio ou baseline durante a análise · node=gr15sdes01 · entradas=02_contexto/in/ · restricoes=nenhuma adicional · ambiente=venv padrão do projeto · esforco=medium · portao=achados com evidência, triagem explícita, baseline de métricas congelado, owner decisions preservadas, nenhuma hipótese de melhoria adotada sem causa verificada · entrega=relatório red team e plano experimental para melhorar equipe/cooperatio · saida=/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/redteam-v1-relatorio.md
