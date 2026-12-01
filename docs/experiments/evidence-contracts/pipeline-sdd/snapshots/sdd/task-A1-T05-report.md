# Task A1-T05 — canonical content identity

Status: DONE. Escopo limitado a A1-T05; A1-T06 não foi iniciada e nenhuma revisão D foi produzida. Nenhum commit, push, tag ou operação remota ocorreu.

## Interface e arquivos

- Criado [/tgdesenv/src/proj0/u4w7/src/cooperatio/02-reflexive-application/80-validator/content_identity.py](/tgdesenv/src/proj0/u4w7/src/cooperatio/02-reflexive-application/80-validator/content_identity.py): `CONTENT_IDENTITY_POLICY`, `content_digest_bytes(data: bytes) -> str` e `content_digest(path: Path) -> str`.
- Criado [/tgdesenv/src/proj0/u4w7/src/cooperatio/02-reflexive-application/80-validator/test_content_identity.py](/tgdesenv/src/proj0/u4w7/src/cooperatio/02-reflexive-application/80-validator/test_content_identity.py): cinco variantes UTF-8/BOM/LF, non-UTF-8 cru, wrapper de `Path` e id exato da política.
- Modificado [/tgdesenv/src/proj0/u4w7/src/cooperatio/02-reflexive-application/80-validator/validator.py](/tgdesenv/src/proj0/u4w7/src/cooperatio/02-reflexive-application/80-validator/validator.py): a implementação antiga foi substituída pela delegação à política canônica, mantendo o wrapper legado e a conversão de `OSError` em `InputError`.
- A política preservada é `cooperatio-sha256-utf8-sig-lf-or-raw-v1`: UTF-8 válido usa `utf-8-sig` e LF; non-UTF-8 usa os bytes crus, sem roundtrip Latin-1. Código mantém Python 3.9.

## Evidência RED/GREEN

- RED esperado: `ModuleNotFoundError: No module named 'content_identity'`, 0 testes coletados, saída 2. [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A1-T05-before.log](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A1-T05-before.log)
- GREEN focado: 13 passed — oito novos, CRLF, stale, isolamento do validador e dois fluxos de sensitivity/scaffold. [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A1-T05-focused.log](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A1-T05-focused.log)
- GREEN corrente: 335 passed em content identity, domain results, validator e scaffold. [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A1-T05-after.log](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A1-T05-after.log)
- GREEN legado congelado: 279 passed, 1 deselected pela fixture externa já contratada. [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A1-T05-old-skill.log](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A1-T05-old-skill.log)
- Self-test: 185 checks. [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A1-T05-self-test.log](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A1-T05-self-test.log)

## Verificações finais

- Enforcer: três arquivos Python `checked`, zero violações. [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A1-T05-enforcer.json](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A1-T05-enforcer.json)
- Diff isolado de 4.414 bytes, três arquivos, com `--no-index` para os dois novos. [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A1-T05.diff](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A1-T05.diff)
- Checks independentes do adapter, política, logs, enforcer, diff e ausência de A1-T06: [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A1-T05-checks.log](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A1-T05-checks.log)
- Status do workspace preserva as mudanças preexistentes da A1-T04: [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A1-T05-status.log](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A1-T05-status.log)

Nota de execução: os testes correntes usaram `PYTHONPATH=/tgdesenv/src/proj0/u4w7/home2/tmp/a1-t05-pythonpath`, contendo somente uma cópia idêntica de `content_identity.py`. Isso disponibiliza a nova dependência aos scaffolds temporários sem permitir que o teste de isolamento enxergue `perturbation_set.py`; nenhuma dependência ou caminho temporário foi incorporado ao código.

## Fix 1 — bundle real e contrato de sensibilidade

Status: correção implementada e verificada, **aguardando reavaliação independente D**. O GREEN anterior obtido com staging foi invalidado pelo review e não é usado como evidência de fechamento. A1-T06 continua intocada.

### Causas e correções

- Bundle incompleto: `scaffold.CORPUS_COPIES` não incluía `content_identity.py`; `domain_results.py`, importado lazy pelo tratamento v2, também ficava fora das células geradas. [/tgdesenv/src/proj0/u4w7/src/cooperatio/skills/cooperatio-teamwork/scripts/scaffold.py](/tgdesenv/src/proj0/u4w7/src/cooperatio/skills/cooperatio-teamwork/scripts/scaffold.py) agora copia os dois módulos. Um teste RED novo exigiu ambos: [/tgdesenv/src/proj0/u4w7/src/cooperatio/skills/cooperatio-teamwork/scripts/test_scaffold.py](/tgdesenv/src/proj0/u4w7/src/cooperatio/skills/cooperatio-teamwork/scripts/test_scaffold.py).
- Sensibilidade: com `content_identity` importado no top-level, o `validator.py` copiado sozinho falhava antes do guard de `perturbation_set.py`, com saída 1 em vez da saída 2 contratada. A importação canônica foi movida para dentro de `content_digest`; o tratamento v2 de `domain_results` não foi alterado. O fixture manual de bytecode recebeu a dependência de execução necessária sem relaxar asserções: [/tgdesenv/src/proj0/u4w7/src/cooperatio/02-reflexive-application/80-validator/test_validator.py](/tgdesenv/src/proj0/u4w7/src/cooperatio/02-reflexive-application/80-validator/test_validator.py).

### Evidência RED/GREEN sem contaminação

- RED unstaged: 12 failed, 323 passed, incluindo o bundle real e `test_a_missing_sensitivity_script_is_a_tool_failure`. [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A1-T05-fix1-before.log](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A1-T05-fix1-before.log)
- RED/GREEN comparativo de sensibilidade: current RED, old frozen GREEN, ambos sem `PYTHONPATH`. [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A1-T05-fix1-before-sensitivity.log](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A1-T05-fix1-before-sensitivity.log)
- RED do bundle v2 e de identidade: 2 failed antes de adicionar as cópias. [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A1-T05-fix1-domain-before.log](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A1-T05-fix1-domain-before.log)
- GREEN focado sem staging: 53 passed. [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A1-T05-fix1-focused.log](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A1-T05-focused.log)
- GREEN current unstaged: 337 passed. [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A1-T05-fix1-after.log](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A1-T05-fix1-after.log)
- GREEN old frozen: 279 passed, 1 deselected; self-test current: 185 checks. [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A1-T05-fix1-old-skill.log](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A1-T05-fix1-old-skill.log)
- Enforcer: quatro Python alterados, `checked` e zero violações. [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A1-T05-fix1-enforcer.json](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A1-T05-fix1-enforcer.json)
- Bundle gerado importa todos os cinco módulos Python sem `PYTHONPATH`; hashes dos 44 arquivos frozen não mudaram. [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A1-T05-fix1-checks.log](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A1-T05-fix1-checks.log) e [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A1-T05-fix1-frozen-hashes.log](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A1-T05-fix1-frozen-hashes.log)
- Diff isolado do fix e status final: [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A1-T05-fix1.diff](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A1-T05-fix1.diff) e [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A1-T05-fix1-status.log](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A1-T05-fix1-status.log)
