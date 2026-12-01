# Contrato — cooperatio-redteam-melhoria / onda 5

- Objetivo: Fechar A3 por calibração autorizada pelo owner: regenerar artefatos da célula v2, registrar reprodução autorizada estritamente para medir P8 e só então produzir como CANDIDATO experimental os dez mapas v2. Não há declaração de melhoria ou aceite antes do new verdict e revisão D.
- Missão: /tgdesenv/src/proj0/u4w7/.orquestra/pipeline/cooperatio-redteam-melhoria
- ALVO: calibração v2 P8 para prosseguimento condicionado @ /tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/production-cell-mapeamento-v2  (um projeto por onda)
- Worktree: /tgdesenv/src/proj0/u4w7/src/cooperatio @ branch feature/evidence-contracts @ base main @ integration owner autorizou produção v2 apenas para calibração (question response); paths novos, baseline v1/old-skill intocados, p1-p7 green, sem alterar runner/grader/predição/answer-key @ nó gr15sdes01 (motivo, se escolhido por stack)
- Entradas: 02_contexto/in/
- Restrições: nenhuma adicional · O checkout principal do usuário NUNCA é tocado
- Ambiente: venv padrão do projeto
- Esforço/modelo: medium
- Portão: autorização em owner-decisions hash-chain correta, produção real P8 não falsificada, todos checks atualizados e comparados contra NO-GO antecedente, revisão independente D/high antes de qualquer claim de aceite
- Ao falhar: materializar erro em out/erro.md e abortar — a correção vira onda encadeada
- Entrega: owner decision de calibração rastreada, célula v2 finalizada e entrada de produção opcional pronta para geração candidata
- Saída: /tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/onda-a3-calibracao-relatorio.md
- Args: objetivo=Fechar A3 por calibração autorizada pelo owner: regenerar artefatos da célula v2, registrar reprodução autorizada estritamente para medir P8 e só então produzir como CANDIDATO experimental os dez mapas v2. Não há declaração de melhoria ou aceite antes do new verdict e revisão D. · alvo=calibração v2 P8 para prosseguimento condicionado · alvo_path=/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/production-cell-mapeamento-v2 · worktree=/tgdesenv/src/proj0/u4w7/src/cooperatio · branch=feature/evidence-contracts · base=main · integration=owner autorizou produção v2 apenas para calibração (question response); paths novos, baseline v1/old-skill intocados, p1-p7 green, sem alterar runner/grader/predição/answer-key · node=gr15sdes01 · entradas=02_contexto/in/ · restricoes=nenhuma adicional · ambiente=venv padrão do projeto · esforco=medium · portao=autorização em owner-decisions hash-chain correta, produção real P8 não falsificada, todos checks atualizados e comparados contra NO-GO antecedente, revisão independente D/high antes de qualquer claim de aceite · entrega=owner decision de calibração rastreada, célula v2 finalizada e entrada de produção opcional pronta para geração candidata · saida=/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/onda-a3-calibracao-relatorio.md
