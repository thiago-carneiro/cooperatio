# Relatório — A2-T11

Status: DONE

## Escopo entregue

- `check_mapping.source_digest` em [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/production-cell-mapeamento-v2/08-validator/check_mapping.py](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/production-cell-mapeamento-v2/08-validator/check_mapping.py) agora delega diretamente a `content_digest_bytes`.
- `assembly.file_sha256` em [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/production-cell-mapeamento-v2/09-engine/assembly.py](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/production-cell-mapeamento-v2/09-engine/assembly.py) agora delega diretamente a `content_digest`; o algoritmo local e o import `hashlib` foram removidos.
- `validator.content_digest` em [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/production-cell-mapeamento-v2/08-validator/validator.py](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/production-cell-mapeamento-v2/08-validator/validator.py) continua no adaptador canônico de A1, inclusive com `OSError` convertido a `InputError`.
- Cada source snapshot ganha `digest_policy`; o manifesto e somente seu schema/exemplo v2 ganham `digest_policy` e `contract_version: "2"`. `normalized_text` permanece apenas para decodificação, nunca como política de digest.
- O probe A2 lê os 370 snapshots antes de escrever o resultado, importa os três módulos reais da célula e registra module paths, contagens old/new e política. A1 e a política antiga congelada continuam intactos.
- O hash local de `check_diagrams.file_sha256` pertence ao gate de diagramas UTF-8, não está entre as três interfaces A2-T11 do corpus de fontes e permaneceu fora do escopo, sem novo algoritmo ou caminho paralelo.

## Evidência RED/GREEN e corpus

- RED principal: [A2-T11-before.log](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A2-T11-before.log) registra `three_way_divergences=8/370`, `mapping_shared_imports=False`, exit 1. O RED dos metadados está em [A2-T11-focused-before.log](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A2-T11-focused-before.log).
- GREEN principal: [A2-T11-after.log](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A2-T11-after.log), 1 passed; [A2-T11-focused-after.log](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A2-T11-focused-after.log), 3 passed; todos exit 0.
- Corpus real: [A2-T11-corpus.log](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A2-T11-corpus.log) e resultado completo [digest-corpus-a2.json](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/baseline/digest-corpus-a2.json): recorded/read=370, non-UTF-8=8, old=8, new=0, historical_snapshot_changes=8, read_errors=0, validation_errors=0.
- As oito identidades antigas permanecem documentadas na ordem histórica; os 370 `sha256` e `old_policy_digest` são idênticos aos de A1; unexpected/missing changes são zero.

## Suítes e verificações

- Core+avaliação: [A2-T11-current.log](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A2-T11-current.log), 438 passed, exit 0 (419 testes do core atual + 19 de avaliação).
- Célula v2: [A2-T11-cell.log](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A2-T11-cell.log), 88 validator + 12 engine = 100 passed, exit 0.
- Avaliação isolada: [A2-T11-evaluation.log](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A2-T11-evaluation.log), 19 passed, exit 0.
- Scaffold/install: [A2-T11-scaffold.log](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A2-T11-scaffold.log), 58 passed, exit 0 (inclui os 44 testes de scaffold).
- Legada: [A2-T11-legacy.log](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A2-T11-legacy.log), 279 passed, 1 deselected, exit 0. As tentativas de invocação fora do protocolo foram preservadas separadamente e não contadas como verdes.
- Self-tests: [A2-T11-self-test.log](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A2-T11-self-test.log), 185 checks no core e 185 na célula v2, ambos exit 0.
- Enforcer completo, incluindo TEST-01: [A2-T11-enforcer.json](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A2-T11-enforcer.json), seis arquivos Python, zero violações.
- Checks estruturais e probe `OSError`→`InputError`: [A2-T11-checks.log](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A2-T11-checks.log). v1=118 e old-skill=44 arquivos inalterados; célula v2 continua com 62 arquivos; `mapeamento/v2` contém somente `evaluation/`.
- Diff limitado a oito arquivos: [A2-T11.diff](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A2-T11.diff); reverse-apply check em [A2-T11-diff-checks.log](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A2-T11-diff-checks.log), exit 0.
- SHA-256 dos congelados antes/depois são iguais: [A2-T11-frozen-before.txt](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A2-T11-frozen-before.txt) e [A2-T11-frozen-after.txt](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A2-T11-frozen-after.txt).

Nenhum A2-T11B/posterior foi executado; nenhum commit, push, tag ou acesso remoto ocorreu. Revisão independente não foi produzida, conforme instruído.
