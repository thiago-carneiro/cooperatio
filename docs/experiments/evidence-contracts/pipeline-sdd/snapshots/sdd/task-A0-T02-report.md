# Task A0-T02 Report

Status: DONE — escopo de produção concluído; revisão independente D/high pendente e não produzida nesta sessão, conforme o despacho.

## Escopo e identidade

- Branch preservada em `/tgdesenv/src/proj0/u4w7/src/cooperatio`: `feature/evidence-contracts`; nenhum commit, push, tag ou operação remota.
- Nenhum arquivo da implementação do core foi alterado; o diff dos cinco arquivos congelados para pré-change retornou 0 e vazio.
- O repositório mais interno das evidências foi resolvido para `/tgdesenv/src/proj0/u4w7/src/itp/docs`; seus diffs e status usam esse checkout, não o repositório externo do workspace.
- Baseline v1, old-skill e artefatos v1 permaneceram somente leitura. O manifest do old-skill registra 44 arquivos regulares, identidade independente das 118 linhas do baseline, e nenhum symlink.
- A answer key e a revisão aprovada de A0-T01 estão vinculadas por caminho e SHA-256 no preflight.

## Arquivos implementados e gerados

- [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/capture_baseline.py](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/capture_baseline.py): parse estrito, verificação de missing/changed/extra, snapshots sem symlinks, cópias pré-change, identidades Git, old controls e CLI com falha 2.
- [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/test_capture_baseline.py](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/test_capture_baseline.py): cinco testes de manifest, mudança/ausência/extra, duplicidade, binário e rejeição de symlink.
- [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/baseline/old-skill-manifest.json](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/baseline/old-skill-manifest.json): 44 arquivos com bytes e SHA-256.
- [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/baseline/new-core-manifest.json](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/baseline/new-core-manifest.json): cinco fontes/cópias com bytes e SHA-256.
- `/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/baseline/new-core-prechange/`: cópias byte-idênticas de `validator.py`, `test_validator.py`, `scaffold.py`, `test_scaffold.py` e `domain-result.schema.json`.
- [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/baseline/preflight.json](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/baseline/preflight.json): entrada de A1, totais, manifests, HEAD/root commits/dirty deltas, Python 3.12.1, `LC_ALL=C`, exclusão documentada e hashes de A0-T01.
- [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/baseline/old-controls.json](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/baseline/old-controls.json): seções CR2, IM1, IM4 e IM2, idênticas aos resultados congelados.

## Verificações

| Verificação | Exit | Resultado | Evidência |
| --- | ---: | --- | --- |
| Pytest RED | 2 | Falha pretendida: `ModuleNotFoundError: No module named 'capture_baseline'`; nenhum teste coletado | [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A0-T02-before.log](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A0-T02-before.log) |
| Capture inicial válido | 0 | `baseline=118; cell=78; map=40; old_skill_independent=true` | [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A0-T02-capture.log](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A0-T02-capture.log) |
| Old controls | 0 | Duas passagens inválidas de owner exclusion, zero-open válido, falso pending com 10 maps, zero perturbações `d-*`, contradições textuais reproduzidas | [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A0-T02-old-controls.log](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A0-T02-old-controls.log) |
| Old suites | 0 | 279 passed, 1 deselected; única exclusão `external-fixture-not-in-old-skill` | [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A0-T02-old-suite.log](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A0-T02-old-suite.log) |
| Recapture pós-suite + hashes | 0 / 0 | Baseline 118/78/40; old/new manifests e arquivos congelados byte-idênticos aos hashes anteriores | [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A0-T02-recapture.log](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A0-T02-recapture.log) e [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A0-T02-hashes-after-check.log](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A0-T02-hashes-after-check.log) |
| Pytest GREEN | 0 | 5 passed | [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A0-T02-after.log](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A0-T02-after.log) |
| Suites A0 vizinhas | 0 | 9 passed | [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A0-T02-neighbor.log](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A0-T02-neighbor.log) |
| Enforcer | 0 | Dois arquivos `checked`; zero violações em cada, incluindo TEST-01 | [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A0-T02-enforcer.json](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A0-T02-enforcer.json) |
| Verificação integrada | 0 / 0 | Campos do preflight, cinco cópias e old controls válidos; diff do core vazio | [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A0-T02-verification.log](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A0-T02-verification.log) |
| Diff/no-index | 1 por arquivo | 11 arquivos novos, todos com diff não vazio; saída 1 esperada | [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A0-T02.diff](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A0-T02.diff) e [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A0-T02-diff-checks.log](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A0-T02-diff-checks.log) |

Hashes finais: old-skill manifest `0db3ddd8ff004ba994d7bc44e3dd2d7f0e92efcfbea481eaf9d8974c9a6ee983`; new-core manifest `dfe64dbd6905c6f4e5e7ef8cb2fc8ce2d6c51fba95a8fd86733478148948d2e5`; answer key `b1f60dc426ebba42280295c8ec7792ec449d64e8f61a95ead01a96cfd0c36d8e`. Evidências completas em [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A0-T02-hashes-after.txt](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A0-T02-hashes-after.txt).

Uma tentativa de captura anterior retornou 2 porque o diretório real contém os metadados `metrics.json` e `snapshot-sha256.txt`, além das 118 entradas de `cell/` e `map/`. O verificador passou a excluir somente esses metadados e o manifest apontado do cálculo de extras; hashes de ambos foram medidos antes/depois, e arquivos extras continuam rejeitados por teste. Nenhum baseline foi alterado para acomodar o harness.

## Revisão

Nenhum veredito de revisão foi emitido e A0-T03/A1 não foram executados. O revisor D/high deve ler os artefatos brutos acima; este relatório não substitui a revisão independente. O preflight está pronto como entry gate de A1, condicionado à aprovação dessa revisão.
