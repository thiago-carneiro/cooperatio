# Task A1-T06 — old divergence and canonical corpus convergence

Status: DONE, aguardando revisão independente D. Escopo limitado a A1-T06; A1-T07 não foi iniciada e nenhuma revisão D foi produzida. Nenhum commit, push, tag ou operação remota ocorreu.

## Arquivos e interface

- Criado [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/digest_corpus_probe.py](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/digest_corpus_probe.py): `corpus_summary(records, old_digest, new_digest)`, leitura real por `git show` para HEAD e leitura de working bytes apenas no modo gravado; CLI recebe raízes explícitas e valida o adaptador real `validator.content_digest` sobre os mesmos bytes.
- Criado [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/test_digest_corpus_probe.py](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/test_digest_corpus_probe.py): braço antigo independente, contrato do resultado real, erros de leitura e separação HEAD/working.
- Resultado integral: [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/baseline/digest-corpus-a1.json](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/baseline/digest-corpus-a1.json), com cópia byte-idêntica em [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A1-T06-digest-corpus-a1.json](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A1-T06-digest-corpus-a1.json).

## Medição real das 370 fontes

- `recorded_total=370`, `read_total=370`, `non_utf8_total=8`, `read_errors=[]` e `stored_source_digest_mismatches=[]`.
- Política antiga: **8 divergências e 362 concordâncias**. Caminhos literais: `LibEngine:Fontes/mod_Paralelismo_c.f90`; `ent_itp:Comum/Makefile`; `ent_itp:Comum/tgmake_usr_fs_set_ambiente.sh`; `ent_itp:Comum/tgmake_usr_gera.sh`; `ent_itp:Websintesi/Fontes/Makefile`; `itp-external:libuitp_indexer/uitp_indexer.c`; `sai_itp:Comum/Makefile`; `sai_itp:Comum/tgmake_usr_gera.sh`.
- Política canônica + adaptador do validator: **0 divergências e 370 concordâncias**. Mudanças de identidade limitadas às oito históricas permitidas; nenhuma nona mudança e nenhuma mudança esperada ausente.
- O JSON preserva `sha256` prévio, `old_policy_digest`, `canonical_digest` e `validator_digest` para cada uma das 370 fontes; hashes históricos não foram reescritos.
- 360 fontes HEAD foram lidas exclusivamente com `git show <revision>:<path>`; dez fontes gravadas como working-tree foram lidas por caminho. As fontes congeladas e os checkouts não foram editados. A política antiga veio do `check_mapping.py` congelado usado pelo probe histórico, cuja integridade foi verificada no baseline de 118 arquivos; os 44 arquivos do old-skill também permanecem inalterados.
- Evidência literal do corpus: [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A1-T06-corpus.log](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A1-T06-corpus.log).

## RED/GREEN e regressões

- RED Python 3.9.18: braço antigo confirmou `old_policy_divergences=8/370`; 5 failed, 1 passed por resultado/probe ainda ausentes. [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A1-T06-before.log](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A1-T06-before.log)
- GREEN Python 3.9.18: 6 passed no probe; 18 passed na suíte evaluation; 256 passed em content identity + validator. Logs: [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A1-T06-after.log](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A1-T06-after.log), [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A1-T06-evaluation.log](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A1-T06-evaluation.log), [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A1-T06-core.log](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A1-T06-core.log).
- Confirmação adicional com o comando do venv solicitado (`/u/u4w7/.venv/bin/python`, atualmente Python 3.12.1): 6 passed. [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A1-T06-venv.log](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A1-T06-venv.log)
- Self-test: schedule=20, exit 0. [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A1-T06-self-test.log](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A1-T06-self-test.log)

## Fechamento

- Enforcer completo nos dois arquivos Python: `checked`, `TEST-01` ativo, zero violações. [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A1-T06-enforcer.json](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A1-T06-enforcer.json)
- Checks independentes confirmam as oito identidades, digests pré/pós, ausência de mudança extra, suítes e integridade dos congelados. [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A1-T06-checks.log](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A1-T06-checks.log). Uma falha inicial de `PYTHONPATH` do script auxiliar foi preservada em `A1-T06-checks-environment-red.log`; a correção foi somente ambiental e o rerun passou sem alterar código.
- Diff isolado dos dois novos arquivos Python: [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A1-T06.diff](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A1-T06.diff). Status e versões: [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A1-T06-status.log](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A1-T06-status.log).
- Esta evidência prova somente a política A1 e seu adaptador; não reivindica a prova dos três consumidores, reservada a A2-T11.
