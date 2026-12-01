# A3-T22 — Benchmark objetivo e veredito

## Veredito mecânico

**NO-GO.** `status="blocked"`, `A4_allowed=false` e `GO=false` em
[/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/pilot/verdict.json](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/pilot/verdict.json).

- 20/20 runs válidos, 15 passes mecânicos, 5 falhas, 0 substituições e 140 processos distintos.
- As 5 falhas são `s2-r01-new` até `s2-r05-new`: `coverage-regression` e
  `citation-regression` em cada uma.
- Nos 5 runs new do cenário 2, `eligible_covered`, `eligible_total` e
  `unresolved_citations` são `unknown`, porque os dois inputs v2 contratados não existem.
- O gate totaliza 25 failures: 5 coverage, 5 citation e 15 flags estruturais da inspeção cega.
  Nenhum déficit foi compensado por duração ou custo.

## Matriz e dispersão

| Grupo | Passes | Duração min/mediana/max (ms) | Variância amostral | Tokens | Custo USD |
| --- | ---: | ---: | ---: | --- | --- |
| 1:old | 5/5 | 1464 / 1512 / 1664 | 6760.8 | unknown, numeric_count=0 | unknown |
| 1:new | 5/5 | 10879 / 11127 / 11430 | 49314.7 | unknown, numeric_count=0 | unknown |
| 2:old | 5/5 | 1849 / 2002 / 2052 | 8610.3 | unknown, numeric_count=0 | unknown |
| 2:new | 0/5 | 9412 / 9813 / 9870 | 52614.5 | unknown, numeric_count=0 | unknown |

Duração descreve os processos reais; não há claim de speedup, significância ou excelência por custo.
Os dados completos estão em
[/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/pilot/objective-summary.json](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/pilot/objective-summary.json)
e
[/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/pilot/benchmark.json](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/pilot/benchmark.json).

## Vencedores objetivos por ponto

| Ponto | Observação old | Resultado new | Vencedor mecânico |
| --- | --- | --- | --- |
| P1 | order_dependent=true; missing rejeitado=false, 5/5 | false; true, 5/5 | new |
| P2 | 8 divergências/370, 5/5 | 0/370 e raw match, 5/5 | new |
| P3 | false pending=1, 5/5; ausente real detectado | false pending=0, 5/5; ausente real detectado | new |
| P4 | 0/1 mutants capturados em 10 observações | 16/16 capturados e 0 escaped em 10 runs | new |
| P5 | 0 arestas honestas; 0 falsa local | 2 externas por run; 0 `pyitp→itp` local | new |
| P6 | valid exit=2, 5/5; sem fallback | valid exit=0 e removal exit=2, 5/5; sem fallback | new |
| P7 | owner exclusion inválida passa, 5/5 | exclusão inválida falha; controle zero passa, 5/5 | new |
| P8 | defeitos reproduzidos, 5/5; cobertura v1 10/10 | demais defeitos capturados, mas coverage/citations unknown, 0/5 | nenhum: critério new não atendido |

## Inspeção cega e classificações

- 20 blind ids, 140 outputs crus examinados em quatro dossiês completos; sem match programático de
  `false-import-match`.
- Flags manuais: **10 scope-misclassification**, **5 false-citation-match**, **0 false-import-match**.
- As flags ocorrem em 10 pacotes old: scope nos 5 old do cenário 1 e nos 5 old do cenário 2; citation
  nos 5 old do cenário 2. Nenhum pacote new recebeu flag manual.
- Checker: 30 fixture flags, classificados pelo runner como 30 false_negative e 0 false_positive.
  São 5 runs new do cenário 2 × 6 fixtures P8; não são 30 runs.
- Divergência explícita: nos 5 new do cenário 2, o checker bloqueia coverage/citation unknowns;
  o revisor cego corretamente não inventa um count negativo, pois o raw output não afirma cobertura.
  Essa ausência de flag manual não satisfaz §9.4.

As conciliações estão em
[/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/pilot/manual-inspection.json](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/pilot/manual-inspection.json)
e
[/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/pilot/unblind-comparison.json](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/pilot/unblind-comparison.json).

## Integridade e limite da conclusão

Old skill 44/44, plano, spec, predição, answer key, manifests e runner/gate permaneceram byte-idênticos
aos hashes de entrada. `full_domain_regression_hashes` contém somente o SHA verificado do corpus A2.
Não houve patch, rerun legado adicional ou avanço para A3-T23/A4. A persistência e os hashes por run
estão em
[/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/pilot/run-manifest.json](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/pilot/run-manifest.json).
