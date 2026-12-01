# Investigação P8 — FASES 1–3

## Resultado

**BLOCKED para produzir green truthful sem A4.** A causa imediata dos `unknown` está totalmente reproduzida: o braço new seleciona dois arquivos v2 que não existem. A comparação usa o mesmo fixture combinado `coverage-summary` em old/new; não falta registrar um hook `citation` separado. A reprodução isolada e o veredito recalculado confirmam `P8.new_defect_caught=0`, exit `2` de `pilot_gate.py` e grade NO-GO.

O probe com baseline válida real mostrou que inputs existentes eliminam os `unknown`. Como essa fixture contém apenas um target, ela não comprova 10/10: resta coverage regression. Portanto, não é legítimo corrigir o harness com contagens sintéticas, trocar o denominador ou reutilizar v1. A única evidência que pode virar P8 é a produção v2 real nos dez targets, fora do escopo permitido.

## Fronteiras verificadas

1. Fixture congelado → caminhos new ausentes / caminhos old presentes.
2. Subprocesso new → três `unknown`, processo válido, sem instrument errors.
3. Projeção `run.json` → mesmos três valores preservados.
4. `evaluate.py` → coverage-regression + citation-regression.
5. `pilot_gate.py` → run reprovado, P8 new count zero e matriz original NO-GO.
6. Probe v2 real N=1 → `1,1,0`; somente coverage-regression; ainda NO-GO.

## Correção à formulação preliminar

A revisão D identifica corretamente a inexistência dos resultados canônicos e o NO-GO mecânico, mas a explicação “citation fixture ausente no new” não descreve a interface real. Old/new têm as mesmas chaves; a diferença é a existência dos arquivos selecionados. Os probes menores de scenario 2 não executam o emissor completo de produção, então a ausência atual não basta para condenar o código da célula.

## Integridade congelada

Os hashes recalculados continuam idênticos aos hashes de entrada de A3-T22:

- [answer-key.json](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/answer-key.json): `842fdeb37aa9beacebeb1193d1bebaf251f0f8237ebc086806f5c8543bb68122`
- [scenario-1.fixtures.json](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/scenario-1.fixtures.json): `5ceb423318b3c7a5f9921667e01947f15590cd90558bcc73bcf14038530cff0f`
- [scenario-2.fixtures.json](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/scenario-2.fixtures.json): `82780dcfbff4c120722ce9d67d8d118e785caf88223dddcf13f94d83ec299363`
- [evaluate.py](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/evaluate.py): `53663ea1c93748d48564f4ff3331c9301d881f54e3ddae3e3598085aa94ce566`
- [run_arm.py](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/run_arm.py): `f87b581d51c8426bbfaf2edaab2876bea649ff96224885a7e6cea4a41d7cd632`
- [pilot_gate.py](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/pilot_gate.py): `19deac7114f7c9d2dffa9764a790e08f48b2b8193f5bd0d18278423026d0224c`

Nenhum arquivo de implementação, predição, answer-key, run record original, cell ou baseline foi alterado. Toda escrita ficou restrita ao diretório de diagnóstico autorizado.

## Artefatos principais

- Trace: [/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/p8-diagnostico/trace.json](/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/p8-diagnostico/trace.json)
- Run isolado: [/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/p8-diagnostico/fase1/scenario2-new/run.json](/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/p8-diagnostico/fase1/scenario2-new/run.json)
- Piloto isolado: [/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/p8-diagnostico/fase1/isolated-pilot-evaluation.json](/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/p8-diagnostico/fase1/isolated-pilot-evaluation.json)
- Veredito recalculado: [/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/p8-diagnostico/fase1/pilot-verdict-recomputed.json](/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/p8-diagnostico/fase1/pilot-verdict-recomputed.json)
- Comparação old/new e scenario 1: [/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/p8-diagnostico/fase2-comparison.json](/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/p8-diagnostico/fase2-comparison.json)
- Probe mínimo: [/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/p8-diagnostico/minimal-probe.json](/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/p8-diagnostico/minimal-probe.json)
- Hipótese: [/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/p8-diagnostico/hypothesis.md](/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/p8-diagnostico/hypothesis.md)
- Proposta/bloqueio: [/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/p8-diagnostico/minimal-change-proposal.md](/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/p8-diagnostico/minimal-change-proposal.md)
