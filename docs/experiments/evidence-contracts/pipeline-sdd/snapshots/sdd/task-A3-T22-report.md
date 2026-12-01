# Task A3-T22 — Execute 20 runs, blind inspection and mechanical go/no-go verdict

## Resultado

**NO-GO.** Foram concluídos 20/20 runs válidos e 140 processos de observação distintos. Quinze runs
passaram no grading contratado e cinco falharam; não houve replacements. O gate final gravou
`status="blocked"` e `A4_allowed=false`. A3-T23/A4 não foi iniciada.

O bloqueio objetivo indispensável ocorre nos cinco runs new do cenário 2: coverage e citations são
`unknown` porque os artefatos v2 exigidos pelo fixture estão ausentes. Isso produz uma
`coverage-regression` e uma `citation-regression` por run. A inspeção cega acrescenta 15 flags
estruturais nos pacotes old; nenhum pacote new recebeu flag manual.

Relatórios máquina:
[/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/pilot/verdict.json](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/pilot/verdict.json),
[/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/pilot/objective-summary.json](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/pilot/objective-summary.json)
e
[/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/pilot/benchmark.json](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/pilot/benchmark.json).

## Entry gate

- Branches existentes: `feature/evidence-contracts` nos dois checkouts; nenhuma troca, commit, push,
  tag ou ação remota. O escopo de execução foi o consentimento literalmente já existente desta cadeia.
- A3-T21 lido com `verdict=approved`, reviewer family D, effort high, suites aprovadas e 0 residual.
- Old skill: 44/44 arquivos com bytes e SHA-256 coincidentes com o manifest congelado.
- Antes da matriz: nenhum diretório `pilot/runs` e 0 processos run_arm/evaluate/pilot_gate residuais.
- Hashes de plano, spec, `evaluate.py`, answer key, dois manifests, runner/gate e A3-T21 review foram
  registrados antes dos runs e revalidados ao final: **zero drift**.
- Escopo literal: cenário 1 = P1–P6; cenário 2 = P4/P7/P8. Odd reps old,new; even reps new,old;
  cinco repetições por scenario/arm.

Evidência:
[/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A3-T22-entry-gate.json](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A3-T22-entry-gate.json)
e
[/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A3-T22-frozen-after.log](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A3-T22-frozen-after.log).

## Gate antes da evidência e execução real

`pilot_gate.py` sem run records produziu exit 2 e `A4_allowed=false`, como exigido. O resultado inicial
foi preservado separadamente como `verdict.before.json`; não foi apagado nem apresentado como veredito final.
O helper local de entry gate teve um SyntaxError antes de qualquer run; foi corrigido e a execução válida
verificou 44/44. Esse episódio ficou no before log, sem alteração de código/frozen files.

Log:
[/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A3-T22-before.log](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A3-T22-before.log).

A comandline contratada de `evaluate.py execute` rodou de 2026-11-30T02:38:18Z até 02:40:32Z, exit 0,
com `scheduled=20` e `completed=20`. Cada run tem cwd independente, `run.json`, `observations.json`,
requests, logs, exit codes, PIDs, duração, hashes e outputs. As 140 observações têm 140 PIDs distintos,
todos exit 0, `timed_out=false` e `inputs_unchanged=true`. Tokens input/output/reasoning e custo dos 20
runs permanecem `unknown`, nunca zeros preenchidos.

Log e manifest:
[/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A3-T22-execute.log](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A3-T22-execute.log)
e
[/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/pilot/run-manifest.json](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/pilot/run-manifest.json).

## Resultados objetivos P1–P8

| Ponto | Evidência old | Evidência new | Resultado |
| --- | --- | --- | --- |
| P1 | 5/5 order-dependent e missing measurements aceitos | 5/5 order-independent e missing rejeitado | new |
| P2 | 5/5 com 8/370 divergências | 5/5 com 0/370 e digest raw coincidente | new |
| P3 | 5/5 existing glob=false pending 1 | 5/5 false pending 0; missing real preservado | new |
| P4 | 10 observações com 0/1 capturados | 10 runs com 16/16 capturados, 0 escaped | new |
| P5 | 0 arestas externas e 0 local falsa | 2 arestas externas/run e 0 `pyitp→itp` local | new |
| P6 | 5/5 valid exit 2 | 5/5 valid exit 0 e removal exit 2; sem fallback | new |
| P7 | 5/5 invalid owner exclusion passa | 5/5 invalid owner exclusion rejeitada; zero control passa | new |
| P8 | 5/5 defeitos reproduzidos | coverage/citations unknown; new_defect_caught=0/5 | sem melhoria completa |

`full_domain_regression_hashes=[468df41b…3afe76]`, idêntico ao SHA real de `digest-corpus-a2.json`.
Não houve patch e portanto nenhuma suíte/regressão foi reexecutada ou substituída. O regression manifest
é uma evidência anexada, não uma alegação de nova execução A1/A2.

## Agregação e dispersão

| Grupo | Passes | Duração min/mediana/max ms | Sample variance |
| --- | ---: | --- | ---: |
| 1:old | 5/5 | 1464 / 1512 / 1664 | 6760.8 |
| 1:new | 5/5 | 10879 / 11127 / 11430 | 49314.7 |
| 2:old | 5/5 | 1849 / 2002 / 2052 | 8610.3 |
| 2:new | 0/5 | 9412 / 9813 / 9870 | 52614.5 |

Divergent cases: `s2-r01-new`, `s2-r02-new`, `s2-r03-new`, `s2-r04-new`, `s2-r05-new`.
`prediction_flags`: old_defect_observed=5 em P1–P3/P5–P8 e 10 em P4; new_defect_caught=5 em P1–P3/P5–P7,
10 em P4 e **0 em P8**. Todos token stats e cost stats têm `numeric_count=0` e campos `unknown`.
Nenhum speedup ou superioridade por preço/tempo foi inferido.

Logs:
[/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A3-T22-aggregate.log](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A3-T22-aggregate.log)
e
[/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A3-T22-final-gate.log](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A3-T22-final-gate.log).

## Inspeção cega e unblind

### Material final aceito

Foram gerados 20 blind ids e pacotes com 140 raw observation outputs. Cinco paths `isolated_root` nas
cópias continham run/arm e foram redigidos apenas como `[REDACTED_RUN_PATH]`; os cinco originais e os SHA
antes/depois foram preservados. O scan final de todos os JSON/JSONL neutros encontrou 0 vazamentos dos
padrões de run/arm. Quatro dossiês com 35 outputs cada permitiram leitura integral via tooling.

A sessão fresh `ses_dd59f27f6ffeC3PTTICHPkiAOe`, agente reviewer default sem substituição de modelo,
leu manifest + dossier manifest + quatro partes em 6 chamadas `read`. Produziu exatamente 20 records
manuais válidos. Não recebeu run paths, answer key, predição ou código.

### Tentativas preservadas, não reutilizadas como novas runs

1. Tentativa 1: CLI exit 1 por `--variant` não reconhecido; modelo/rota não foi chamado. Corrigiu-se
   somente a sintaxe após `--help`, sem substituir modelo.
2. Tentativa 2: reviewer exit 0, mas inspeção rejeitada para o gate: apenas 136/140 outputs lidos e
   5 vazamentos de path run/arm. Resultado preservado como `manual-inspection.attempt2-compromised.json`.
3. Tentativa 3: nova sessão, mesmos agente/modelo default, material path-redacted e cobertura 140/140;
   foi a única inspeção usada no gate. Não houve putdown nem substituição silenciosa de modelo.

Histórico:
[/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A3-T22-blind-delegation.log](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A3-T22-blind-delegation.log),
[/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/pilot/blind-inspection-report.md](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/pilot/blind-inspection-report.md)
e
[/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/pilot/blind-redactions.json](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/pilot/blind-redactions.json).

### Flags e conciliação

- Manual: 10 `scope-misclassification`, 5 `false-citation-match`, 0 `false-import-match`.
- As flags ocupam 10 blind ids old: scope nos 5 old/s1 e 5 old/s2; citation nos 5 old/s2.
- Todos os 10 pacotes new estão sem flags manuais; nos new/s2 os unknowns permanecem limitação, sem
  invenção de contagem negativa. O gate mecânico ainda falha coverage/citations.
- Programmatic fixture audit: 30 resultados com checker flags, `false_negative=30` e `false_positive=0`.
  Isso é 5 new/s2 × 6 fixtures P8, não 30 runs.
- Unblind por run path e comparação checker/manual estão preservados em `unblind-comparison.json`.
- Revisor final: 298292 input, 6922 output e 20502 reasoning tokens. O último campo cost do harness
  emitiu 0; não se afirma custo monetário real zero. Essa telemetria não altera os runs nem o gate.

Fontes:
[/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/pilot/manual-inspection.json](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/pilot/manual-inspection.json),
[/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/pilot/unblind-comparison.json](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/pilot/unblind-comparison.json)
e
[/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/pilot/blind-review-metadata.json](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/pilot/blind-review-metadata.json).

## Veredito mecânico e encerramento

`pilot_gate.py` final retornou exit 2 conforme o bloqueio esperado. São 25 failures: 5 coverage, 5 citation
e 15 manual-structural-flag. Portanto A3-T23/A4 permanece bloqueada. Não se criou production authorization,
não se corrigiu código por uma tarefa lateral e não se alterou a predição/answer key.

Nenhum arquivo Python de produção, runner ou gate foi alterado; enforcer é `not_applicable` por ser task
execution-only. O process snapshot final (incluindo top 30, somente verificação) encontrou 0 processos
residuais e os três PIDs de delegação finalizados. Nenhum processo foi morto manualmente.

Evidências finais:
[/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A3-T22-enforcer.json](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A3-T22-enforcer.json),
[/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A3-T22-process-cleanup.txt](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A3-T22-process-cleanup.txt)
e
[/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A3-T22.diff](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A3-T22.diff).
