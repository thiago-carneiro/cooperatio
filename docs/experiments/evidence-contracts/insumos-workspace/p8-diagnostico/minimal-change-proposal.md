# Proposta de mudança mínima para P8

## Status: BLOCKED dentro das FASES 1–3

Não há patch legítimo de fixture, runner ou métrica que transforme o green atual em truthful sem executar a produção A4. O único caminho válido é obter resultados reais da célula v2 para os mesmos dez targets elegíveis do baseline. A spec reserva essa execução à produção v2, fora da autorização desta investigação.

## Prova do bloqueio

- A fixture pequena real produz `1/1` e `0` citações não resolvidas; isso elimina os `unknown`, mas continua reprovando a condição coverage de P8.
- Inflar a representação para dez sem maps, guias e evidências reais fabricaria sucesso.
- Alterar o denominador para N=1 mudaria a predição/contrato congelado e não mediria os mesmos targets.
- Apontar o braço new para resultados v1 confundiria proveniência old/new.
- Acrescentar um fixture chamado `citation` não resolve nada: o canal existente já lê citations no `coverage-summary`.

## Arquivos que a evidência futura teria de produzir

Estes arquivos devem ser **gerados pela produção v2 real**, nunca escritos manualmente para fechar o gate:

- [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/checks/coverage.json](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/checks/coverage.json)
- [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/checks/citation-resolution.json](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/checks/citation-resolution.json)

Não é necessária alteração futura em [run_arm.py](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/run_arm.py), [evaluate.py](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/evaluate.py), [pilot_gate.py](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/pilot_gate.py), [answer-key.json](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/answer-key.json) ou nos manifests apenas para consumir esses caminhos; eles já estão corretamente registrados. A única mudança de teste prevista é substituir a expectativa transitória de `unknown` pela medição real quando a produção estiver autorizada, em:

- [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/test_run_arm.py](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/test_run_arm.py)

## Teste RED que autorizaria a correção futura

O comportamento abaixo está RED hoje porque `observed` contém três `unknown`; ele só deve ficar GREEN quando os arquivos reais demonstrem os dez targets:

```python
observed = record["fixtures"]["coverage"]["observed"]
assert observed == {
    "eligible_covered": 10,
    "eligible_total": 10,
    "unresolved_citations": 0,
}
assert record["prediction_failures"]["P8"] == []
assert record["run_pass"] is True
```

A asserção atual oposta (`eligible_covered == "unknown"` em `test_scenario_two_current_probes_preserve_valid_controls`) também deixará de valer quando essa evidência existir; ela deve ser atualizada no mesmo ciclo, sem mascarar a transição como mudança de métrica.

## Parada

Não executar A4, não alterar a predição/answer-key e não adaptar a métrica. Rerodar os cinco braços new em nova iteração somente após a produção autorizada gerar os resultados reais, preservando todos os runs atuais.
