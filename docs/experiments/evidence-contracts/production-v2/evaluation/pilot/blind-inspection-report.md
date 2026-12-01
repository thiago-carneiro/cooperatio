# A3-T22 — Relatório de inspeção cega

## Resultado usado no gate

A inspeção válida cobriu 20 blind ids e 140 raw observations. O revisor independente, em sessão fresh
`ses_dd59f27f6ffeC3PTTICHPkiAOe`, leu o manifest neutro, o dossier manifest e os quatro dossiês de 35
registros cada. Seis chamadas `read` cobriram todos esses inputs; não houve leitura de runs, answer key,
predição, código ou documentos do plano.

- 20 registros manuais válidos, um por blind id.
- 10 flags `scope-misclassification`, 5 `false-citation-match`, 0 `false-import-match`.
- 10 blind ids com flags, todos mapeados ao braço old após o unblind; 10 sem flags, todos new.
- Nos new do cenário 2, coverage/citations `unknown` permaneceu limitação explícita, sem flag inventada.
- Toda finding declara quantos fixtures foram inspecionados e separa campos copiados de inferência.

Fontes:
[/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/pilot/blind-manifest.json](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/pilot/blind-manifest.json),
[/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/pilot/manual-inspection.json](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/pilot/manual-inspection.json)
e
[/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/pilot/blind-review-metadata.json](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/pilot/blind-review-metadata.json).

## Preservação e correção do processo cego

1. A chamada 1 não chamou modelo: o CLI rejeitou `--variant` (`Unrecognized flag`; exit 1). A mesma rota
   default foi mantida após consultar `--help`; não houve substituição de modelo.
2. A chamada 2 terminou exit 0, mas foi rejeitada para o veredito por duas razões medidas:
   136/140 outputs lidos e cinco campos `isolated_root` contendo o path run/arm original.
3. Esses cinco valores foram substituídos somente nas cópias cegas por `[REDACTED_RUN_PATH]`. Nenhum valor
   de checker foi alterado. Originais, destinos e hashes ficaram em
   [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/pilot/blind-redactions.json](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/pilot/blind-redactions.json).
4. A chamada 3 usou uma sessão fresh com o mesmo agente/modelo default e quatro dossiês neutros. O scan
   final encontrou zero vazamentos dos padrões de run/arm nos JSON/JSONL fornecidos ao revisor.
5. O resultado da chamada 2 foi preservado como
   [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/pilot/manual-inspection.attempt2-compromised.json](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/pilot/manual-inspection.attempt2-compromised.json),
   mas não alimenta o gate. O histórico das chamadas está em
   [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A3-T22-blind-delegation.log](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A3-T22-blind-delegation.log).

## Unblind e falsos positivos/negativos

O unblind mecânico por path de run, não por sufixo usado como critério de correção, está em
[/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/pilot/unblind-comparison.json](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/pilot/unblind-comparison.json).

- Nos old, as flags manuais confirmam os defeitos esperados de glob/owner/mapper/handoff/non-HEAD.
- Nos new do cenário 1, checker e leitura concordam em pacote válido e ausência de falso match.
- Nos new do cenário 2, checker marca coverage/citation regression; a leitura não transforma `unknown`
  em acusação numérica adicional. A divergência fica registrada e o gate permanece bloqueado.
- O checker marcou 30 fixture results, todos classificados `false_negative`; houve 0 `false_positive`.
  Isso equivale a 6 fixtures P8 em cada um dos 5 runs new do cenário 2.

## Telemetria da revisão independente

A revisão final reportou 298292 input tokens, 6922 output tokens e 20502 reasoning tokens, somados dos
eventos `step_finish`. O último campo `cost` emitido pelo harness foi 0; isso é apenas o valor reportado,
não uma afirmação de custo monetário real zero. Esses valores não entram nos tokens/cost dos 20 runs,
que permanecem `unknown`; nem tokens nem custo foram critério de aprovação.
