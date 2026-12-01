# Task A0-T03 Report

Status: DONE — escopo de produção concluído; revisão independente D/high pendente e não produzida nesta sessão, conforme o despacho.

## Escopo e branch

- Objetivo literal: “Implement independent run execution with complete run.json records”.
- Branch preservada em [/tgdesenv/src/proj0/u4w7/src/cooperatio](/tgdesenv/src/proj0/u4w7/src/cooperatio): `feature/evidence-contracts`; nenhum commit, push, tag ou operação remota.
- Foram modificados somente os dois arquivos de harness nomeados por A0-T03. Nenhum arquivo do core, old-skill, baseline-v1 ou v1 foi alterado; A0-T04/A1 não foi executado.
- `run_one` cria um diretório novo por run, recusa reutilização, grava `run.json`, preserva observações do runner e converte tokens/custo ausentes para `unknown`.
- `validate_run_record` reporta todos os campos obrigatórios ausentes. O teste de integração executa dois fake runners em subprocessos distintos, com cwd no diretório do run e `LC_ALL=C`, e verifica PIDs diferentes.
- As checagens de 20 runs são fixtures mecânicas do harness, não execução do piloto ou da produção v2.

## Arquivos modificados

- [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/evaluate.py](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/evaluate.py): `RunError`, `REQUIRED_RUN_FIELDS`, `run_one` e `validate_run_record`.
- [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/test_evaluate.py](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/test_evaluate.py): testes de isolamento/telemetria, campos obrigatórios e independência de processos.

## Verificações

| Verificação | Exit | Resultado | Evidência |
| --- | ---: | --- | --- |
| Pytest RED | 1 | 2 failed, 4 deselected; ambos por `AttributeError` nos métodos ainda ausentes | [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A0-T03-before.log](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A0-T03-before.log) |
| Pytest GREEN — suite A0 | 0 | 12 passed (`test_evaluate.py` + `test_capture_baseline.py`) | [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A0-T03-after.log](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A0-T03-after.log) |
| Self-test | 0 | `schedule=20; prediction=integrity-pack-v2-2026-11-28; grader=frozen` | [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A0-T03-self-test.log](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A0-T03-self-test.log) |
| Contrato de registros | 0 | 20 paths/`run.json` únicos; registros completos; reuso não altera o SHA-256 anterior; `replacement_of` preservado | [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A0-T03-checks.log](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A0-T03-checks.log) |
| Enforcer completo | 0 | Dois arquivos `checked`, incluindo TEST-01; zero violações | [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A0-T03-enforcer.json](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A0-T03-enforcer.json) |
| Diff/no-index | 0; 1 por arquivo | Diff restrito aos dois arquivos; cada no-index retornou 1 esperado e acrescentou conteúdo; total 10933 bytes | [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A0-T03.diff](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A0-T03.diff) e [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A0-T03-diff-checks.log](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A0-T03-diff-checks.log) |
| Git status | 0 | Estado registrado sem operações de escrita no Git | [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A0-T03-status.log](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A0-T03-status.log) |

Todos os pytest usaram `LC_ALL=C`, `/u/u4w7/.venv/bin/python -B -m pytest -p no:cacheprovider` e basetemp sob `/tgdesenv/src/proj0/u4w7/home2/tmp/`. O Python usado foi 3.12.1; o código mantém a sintaxe e os imports compatíveis com o piso 3.9 exigido pelo plano.

## Revisão

Nenhum veredito de revisão foi emitido e nenhum registro de revisão independente foi criado. O revisor D/high designado deve ler os artefatos brutos, incluindo process independence, non-reuse, locale/provenance, telemetria `unknown`, rastreabilidade de substituição e preservação dos outputs; este relatório não substitui essa revisão.
