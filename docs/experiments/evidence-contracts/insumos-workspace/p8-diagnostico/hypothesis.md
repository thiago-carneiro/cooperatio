# Hipótese falsificável de P8

## Hipótese

Os três valores `unknown` no `scenario2-new` são produzidos exclusivamente porque os arquivos selecionados de coverage e citations do braço v2 não existem. Não existe um fixture `citation` separado ausente do loader, nem um campo `citation_result_path` lido incorretamente.

## Condição de falsificação

Fornecer ao `run_arm.probe_coverage_summary` resultados v2 válidos, produzidos pelo próprio checker sobre uma cópia diagnóstica da baseline válida, deveria eliminar os três `unknown` sem qualquer alteração no runner, grader ou answer-key. Se os valores permanecessem `unknown`, a hipótese estaria falsada.

## Resultado do probe

- Antes: `eligible_covered="unknown"`, `eligible_total="unknown"`, `unresolved_citations="unknown"`; flags `P8 coverage regression` e `P8 citation regression`.
- Depois da injeção de resultados reais da fixture pequena: `eligible_covered=1`, `eligible_total=1`, `unresolved_citations=0`.
- Flags depois: somente `P8 coverage regression`; `new_defect_caught` permaneceu `0`.
- Origem dos números: baseline válida executada com exit `0`, `result="pass"` e `defect="none"`; um mapa elegível real e sete citações reais resolvidas. Nenhum contador foi atribuído manualmente.

**Veredito da hipótese: CONFIRMADA para a origem dos `unknown`.**

## Cadeia causal até o NO-GO

1. O manifesto único de scenario 2 registra `coverage`, `citations`, `coverage_old`, `citations_old` e `eligible_total=10`; não registra `coverage_new`, `citations_new` nem um fixture separado chamado `citation`.
2. O loader combina old/new no mesmo `kind="coverage-summary"` e escolhe os caminhos por braço.
3. Old seleciona os arquivos v1 existentes e mede `10,10,0`.
4. New seleciona os arquivos v2 canônicos inexistentes e segue o ramo explícito de [run_arm.py:520-522](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/run_arm.py), que devolve três `unknown`.
5. A projeção preserva os valores sem convertê-los em zero.
6. `_p8_coverage_flags` em [evaluate.py](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/evaluate.py) exige `10/10` e zero citações não resolvidas; `unknown` gera coverage e citation regressions.
7. `aggregate_prediction_flags` em [pilot_gate.py](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/pilot_gate.py) pula o incremento quando encontra flags, mantendo `P8.new_defect_caught=0`.
8. O run novo tem failures; o veredito mecânico fica `status="blocked"`, `A4_allowed=false`.

## Limite da conclusão da revisão D

A descrição “citation fixture ausente do new” é imprecisa: old e new compartilham exatamente as mesmas chaves de fixture e a mesma observação combinada. A diferença comprovada é a existência dos arquivos de resultado selecionados por braço. O experimento não executa o emissor completo v2 nessa fronteira; o hook de finalização usa fingerprints sintéticos A/B. Portanto, o NO-GO por evidência mínima ausente é mecanicamente reproduzível, mas não prova por si só um defeito no código de produção da célula nem demonstra que o green seria obtido em produção.

Evidências: [/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/p8-diagnostico/trace.json](/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/p8-diagnostico/trace.json) e [/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/p8-diagnostico/minimal-probe.json](/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/p8-diagnostico/minimal-probe.json).
