# Task A0-T01 Report

Status: DONE — escopo de produção concluído; revisão independente D/high pendente e não produzida nesta sessão, conforme o despacho.

## Escopo e branch

- Branch criada em `/tgdesenv/src/proj0/u4w7/src/cooperatio`: `feature/evidence-contracts`.
- A predição foi copiada verbatim da §7 de [/tgdesenv/src/proj0/u4w7/src/cooperatio/docs/specs/2026-11-28-evidence-contracts-design.md](/tgdesenv/src/proj0/u4w7/src/cooperatio/docs/specs/2026-11-28-evidence-contracts-design.md), com P1–P8, `REJECT` e `DURATION/TOKENS`.
- Foram implementados somente o header, os metadados, o grader mínimo, o schedule alternado de 20 runs, a answer key e os quatro testes de A0-T01.
- Não houve commit, push, tag, operação remota, alteração de core, execução de piloto/produção v2 ou escrita em baseline/old-skill/v1.
- Os arquivos não rastreados da spec/plano foram preservados.

## Arquivos implementados

- [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/evaluate.py](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/evaluate.py): `PREDICTION`, `EVAL_METADATA`, `GRADER`, `RunRequest`, `build_schedule`, `grade_observation` e `--self-test`.
- [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/test_evaluate.py](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/test_evaluate.py): quatro testes de header, schedule, grading e custo.
- [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/answer-key.json](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/answer-key.json): expectativas P1–P8 para old/new e `valid_control: "must-pass"`.

## Verificações

| Verificação | Exit | Resultado | Evidência |
| --- | ---: | --- | --- |
| Pytest RED | 2 | Falha pretendida na coleta: `ModuleNotFoundError: No module named 'evaluate'`; nenhum teste coletado | [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A0-T01-before.log](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A0-T01-before.log) |
| Pytest GREEN | 0 | 4 passed | [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A0-T01-after.log](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A0-T01-after.log) |
| Self-test | 0 | `schedule=20; prediction=integrity-pack-v2-2026-11-28; grader=frozen` | [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A0-T01-self-test.log](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A0-T01-self-test.log) |
| Answer key | 0 | P1–P8 presentes; old=`defect-present`; new=`defect-caught` + `valid-control-preserved` | [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A0-T01-answer-key-check.log](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A0-T01-answer-key-check.log) |
| Enforcer | 0 | Dois arquivos `checked`; zero violações em cada | [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A0-T01-enforcer.json](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A0-T01-enforcer.json) |
| Diff | 0 | Não vazio; três blocos `new file`, um por arquivo implementado | [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A0-T01.diff](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A0-T01.diff) |

Os comandos pytest usaram `LC_ALL=C`, `/u/u4w7/.venv/bin/python -B -m pytest -p no:cacheprovider` e basetemp sob `/tgdesenv/src/proj0/u4w7/home2/tmp/`. Os `git diff --no-index` retornaram 1, esperado para conteúdo diferente; a geração e validação do diff retornaram 0.

Uma tentativa operacional anterior ao RED válido não executou pytest porque o redirecionamento apontava para o diretório ainda inexistente de `task-reviews`; ela não gerou nem foi usada como evidência. O diretório foi criado e o RED registrado acima foi executado integralmente.

## Revisão

Nenhum veredito de revisão foi emitido. O revisor D/high designado pelo orquestrador deve ler os artefatos brutos acima e a predição na spec, sem usar este relatório como substituto da revisão independente.
