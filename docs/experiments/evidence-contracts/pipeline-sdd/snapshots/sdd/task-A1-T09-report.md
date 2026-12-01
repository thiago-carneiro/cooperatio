# Task A1-T09 — baseline-first live domain sensitivity

Status: DONE no escopo A1-T09. Nenhuma célula de produção A2 foi executada, e a revisão independente D não foi criada. Não houve commit, push, tag ou operação remota.

## Arquivos e contrato

- Criado [/tgdesenv/src/proj0/u4w7/src/cooperatio/02-reflexive-application/80-validator/domain_sensitivity.py](/tgdesenv/src/proj0/u4w7/src/cooperatio/02-reflexive-application/80-validator/domain_sensitivity.py): manifesto fechado, cópia imutável por mutante, baseline imediatamente anterior, argv explícito, evidências SHA-256 e exits 0/1/2.
- Criado [/tgdesenv/src/proj0/u4w7/src/cooperatio/02-reflexive-application/80-validator/test_domain_sensitivity.py](/tgdesenv/src/proj0/u4w7/src/cooperatio/02-reflexive-application/80-validator/test_domain_sensitivity.py): 20 comportamentos de captura, falso aceite, pending, cobertura, instrumento, hashes e schema.
- Criado [/tgdesenv/src/proj0/u4w7/src/cooperatio/02-reflexive-application/05-contracts/domain-sensitivity.schema.json](/tgdesenv/src/proj0/u4w7/src/cooperatio/02-reflexive-application/05-contracts/domain-sensitivity.schema.json): relatório Draft-07 fechado e compatível com o subset do validator.
- Relatório vivo sintético: [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/sensitivity/A1-T09-domain-sensitivity.json](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/sensitivity/A1-T09-domain-sensitivity.json), com manifesto e evidências preservados no mesmo diretório.

Cada registro contém gate, fixture/hash, alteração, argv, defeito/resultado/exit esperados e observados, baseline, logs e outputs com hashes. `gate_coverage` separa mutantes declarados, capturados, escaped, falhas de instrumento e cobertura por gate. Só coincidem como `caught` o exit, o resultado e o defeito específico esperados.

## RED e GREEN

- RED contratado: `ModuleNotFoundError: No module named 'domain_sensitivity'`, falha de coleta, exit 2. Evidência: [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A1-T09-before.log](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A1-T09-before.log).
- RED adicional de completude: 2 falhas — output malformado perdia seu hash e `./result.json` contornava duplicidade. Evidência: [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A1-T09-evidence-before.log](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A1-T09-evidence-before.log).
- GREEN focado: **20 passed**, exit 0. [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A1-T09-focused.log](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A1-T09-focused.log).
- GREEN current/core: **361 passed**, exit 0. [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A1-T09-after.log](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A1-T09-after.log).
- GREEN scaffold **42**, evaluation **18**, old-skill **279 passed, 1 deselected**, self-test **185**; todos exit 0. Os logs homônimos `A1-T09-*` estão no diretório `task-reviews` absoluto acima.

O smoke em Python 3.9.18 executou **2 gates sintéticas / 2 mutantes**, ambos `caught`, com baseline failures, escapes e instrument failures iguais a zero. O schema passou em Draft-07 e no subset, e todas as evidências tiveram hashes recomputados.

## Limites explícitos

- Falso aceite é `escaped` e bloqueia com exit 1; `pending`/quiet não é captura; defeito específico errado também não conta.
- Baseline inválido, mutação que falha, output ausente/malformado ou crash é `instrument-failure` e bloqueia com exit 2. Gates declaradas sem captura bloqueiam com exit 1.
- Os 32 mutantes documentais permanecem separados; resultados históricos de red team serviram apenas como referência de sensibilidade, não como green automático.
- A matriz de produção de **6 gates / 16 mutantes mandatórios** permanece pendente em A2-T18. Nenhum gate de produção sem código foi marcado como medido ou aprovado nesta task.

## Verificação final

- Enforcer completo nos dois Python, com `TEST-01`: `checked`, **zero violações**. [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A1-T09-enforcer.json](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A1-T09-enforcer.json).
- Baseline congelado **118/118** e old-skill **44/44** inalterados. [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A1-T09-frozen.log](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A1-T09-frozen.log).
- Diff isolado com seis arquivos não vazios: [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A1-T09.diff](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A1-T09.diff). Checks consolidados: [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A1-T09-checks.log](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A1-T09-checks.log).
