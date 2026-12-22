# Evidence Contracts — preservação do best current candidate

## Atualização corrente P8 — 2026-12-04

O manifesto raiz agora registra `PRESERVED_CURRENT_P8_MEASURED_TECHNICAL_GO_OWNER_PENDING`, com coverage
**10/10**, citation resolution **183/183** e revisão independente D/high **approved/GO** já existente.
A recomputação corrente é **5/5**, distinta do piloto histórico **0/5** e da observação anterior **1/1**.
O sidecar factual é
[/tgdesenv/src/proj0/u4w7/src/cooperatio/docs/experiments/evidence-contracts/verification/current-p8-evidence.json](/tgdesenv/src/proj0/u4w7/src/cooperatio/docs/experiments/evidence-contracts/verification/current-p8-evidence.json).

Esse GO é técnico, não aceite: **owner acceptance permanece pendente** e `A4_allowed` corrente é
**unknown**, pois não existe acceptance record. A finalização completa continua convergida com **exit 1**;
portanto, `complete_consistent=false`. A comparação registra paridade nas taxas comuns e acréscimos v2
limitados, mas `improvement_proven=false`: melhoria global não foi provada. A cópia production-v2 também
não é declarada igual à fonte corrente; seu registro de cópia descreve o evento original de preservação e o
diff corrente permanece exit 1.

As seções seguintes preservam o estado da documentação inicial. Seus valores **0/10** e
**unmeasured/pending** são históricos, não a leitura corrente de P8. Nenhuma produção, replay ou revisão
D/high foi repetida para esta reconciliação de schema e pacote.

## Estado histórico da preservação inicial

Esta raiz é exclusivamente documental. O estado é
`PRESERVED_INCOMPLETE_P8_UNMEASURED`, com `best_current_candidate=true` e
`complete_consistent=false`. Não houve commit, push, tag, remote, produção de mapas, execução de
nova equipe ou validação de aceite.

**Best current candidate** identifica a versão mais recente da célula que já existia no fechamento
A4-T24. O rótulo não prova que a equipe seja melhor, completa ou aceita: os resultados anteriores
de P1–P7 continuam sendo evidência de um piloto real, mas a produção atual terminou com **0/10
mapas, 0/10 guias e 0/10 catálogos**. No fechamento A4-T24 o mapper gate registrava **31 aprovados
e 3 falhos**; o hotfix posterior aprovado pela família D elevou a suíte a **34/34**, sem produzir
mapas. O preflight registra 6 testes aprovados, sem criação de `production/preflight.json`.

No piloto real, P1–P3 e P5–P7 tiveram `new_defect_caught=5`; P4 capturou 16/16 defeitos. P8 teve
`new_defect_caught=0/5`, com coverage e citations desconhecidos nos cinco runs new do cenário 2.
O veredito antecedente permanece `status=blocked`, `A4_allowed=false`. **P8 segue unmeasured /
pending**, e `improvement_proven=false`.

O fechamento de referência é
[/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A4-T24-closure.json](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/evaluation/task-reviews/A4-T24-closure.json).
Os pré-requisitos e as três falhas estão em
[/tgdesenv/src/proj0/u4w7/src/cooperatio/docs/experiments/evidence-contracts/PENDING.md](/tgdesenv/src/proj0/u4w7/src/cooperatio/docs/experiments/evidence-contracts/PENDING.md).

## Índice e verificação das cópias

O inventário máquina-legível é
[/tgdesenv/src/proj0/u4w7/src/cooperatio/docs/experiments/evidence-contracts/manifest.json](/tgdesenv/src/proj0/u4w7/src/cooperatio/docs/experiments/evidence-contracts/manifest.json).
O total das sete cópias é **7.147 arquivos regulares, 78.588.483 bytes e 0 symlinks**.
Cada arquivo foi relido na origem e no destino; caminho, tipo, bytes e SHA-256 coincidem. O digest
global de cada raiz usa somente caminho relativo ordenado, tipo, bytes, SHA-256 e target de
symlink, sem mtime, uid, gid ou inode. Não houve normalização de symlink nem symlink externo.

### 1. Insumos integrais do workspace

- Origem: `/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/`.
- Destino: `/tgdesenv/src/proj0/u4w7/src/cooperatio/docs/experiments/evidence-contracts/insumos-workspace/`.
- Preserva 495 arquivos, 13.763.983 bytes, 0 symlinks, incluindo old-skill, baseline-v1, red team,
  controles, diagnósticos P8, package validation, fixtures e estados/falhas já existentes.
- Global SHA-256: `09316c1b0483d0c2c25f68cd81d279099b1ea2077b50b080019fd4be27810761`.
- Manifesto por arquivo:
  [/tgdesenv/src/proj0/u4w7/src/cooperatio/docs/experiments/evidence-contracts/checksums/insumos-workspace.jsonl](/tgdesenv/src/proj0/u4w7/src/cooperatio/docs/experiments/evidence-contracts/checksums/insumos-workspace.jsonl).

### 2. Célula best current completa

- Origem: `/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/production-cell-mapeamento-v2/`.
- Destino: `/tgdesenv/src/proj0/u4w7/src/cooperatio/docs/experiments/evidence-contracts/team-current/`.
- Entrada da cópia:
  [/tgdesenv/src/proj0/u4w7/src/cooperatio/docs/experiments/evidence-contracts/team-current/00-brief.md](/tgdesenv/src/proj0/u4w7/src/cooperatio/docs/experiments/evidence-contracts/team-current/00-brief.md).
- Preserva 251 arquivos, 3.635.337 bytes, 0 symlinks, inclusive os caches existentes.
- Global SHA-256: `a9d85a69c98f5119ff6009601f19aa0051335ac999039870059670a4fbab3477`.
- Manifesto por arquivo:
  [/tgdesenv/src/proj0/u4w7/src/cooperatio/docs/experiments/evidence-contracts/checksums/team-current.jsonl](/tgdesenv/src/proj0/u4w7/src/cooperatio/docs/experiments/evidence-contracts/checksums/team-current.jsonl).

O snapshot anterior de 197 arquivos tinha sido conferido integralmente, sem divergência, antes do
hotfix; seu digest histórico continua registrado como
`fef732070952c15a02894ed9ff3fdeff16a85637314aa3274484510a8885d61a`. Agora **196/197 entradas
permanecem idênticas** e somente a fixture aprovada mudou; o digest corrente dessas 197 entradas é
`b7af9a1338277dab77ebd274e1567fcc6619d4b6a700dadd01eb4bc148fd2516`. A diferença para 251 segue
sendo 54 arquivos de cache, totalizando 1.649.308 bytes. A conferência e o delta explícito estão em
[/tgdesenv/src/proj0/u4w7/src/cooperatio/docs/experiments/evidence-contracts/verification/original-197-snapshot.json](/tgdesenv/src/proj0/u4w7/src/cooperatio/docs/experiments/evidence-contracts/verification/original-197-snapshot.json).

### 3. Produção e avaliação v2 efetivamente existente

- Origem: `/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/`.
- Destino: `/tgdesenv/src/proj0/u4w7/src/cooperatio/docs/experiments/evidence-contracts/production-v2/`.
- Entrada da cópia:
  [/tgdesenv/src/proj0/u4w7/src/cooperatio/docs/experiments/evidence-contracts/production-v2/README.md](/tgdesenv/src/proj0/u4w7/src/cooperatio/docs/experiments/evidence-contracts/production-v2/README.md).
- Preserva 6.109 arquivos, 55.792.646 bytes, 0 symlinks: documentação, evaluation, task reviews,
  replay, audit bundle e demais evidências reais, sem reinterpretar incompletude como produção.
- Global SHA-256: `33741c8ef3b5084738ea94e5ba1715e8a5d1bb5f020a419e268eb2c2d9b33cd1`.
- Manifesto por arquivo:
  [/tgdesenv/src/proj0/u4w7/src/cooperatio/docs/experiments/evidence-contracts/checksums/production-v2.jsonl](/tgdesenv/src/proj0/u4w7/src/cooperatio/docs/experiments/evidence-contracts/checksums/production-v2.jsonl).

### 4. Source atual do Cooperatio Integrity Pack

- Origem: worktree `/tgdesenv/src/proj0/u4w7/src/cooperatio/`.
- Destino: `/tgdesenv/src/proj0/u4w7/src/cooperatio/docs/experiments/evidence-contracts/source-current/`.
- Branch: `feature/evidence-contracts`; HEAD:
  `6353e5d3d27862dd8a1f297e849f5d7b836fcb94`.
- Preserva 255 arquivos, 5.183.286 bytes, 0 symlinks. Exclui `.git`, esta saída, `__pycache__`,
  `.pytest_cache`, `.mypy_cache`, `.ruff_cache`, `.venv` e `node_modules`.
- Global SHA-256: `a51c512386d48160c8f02e649166c9858eedebffa828d4d045525c55155ff979`.
- Manifesto por arquivo:
  [/tgdesenv/src/proj0/u4w7/src/cooperatio/docs/experiments/evidence-contracts/checksums/source-current.jsonl](/tgdesenv/src/proj0/u4w7/src/cooperatio/docs/experiments/evidence-contracts/checksums/source-current.jsonl).
- Status e diff integral de tracked e untracked relevantes, sem commit:
  [/tgdesenv/src/proj0/u4w7/src/cooperatio/docs/experiments/evidence-contracts/source-current-provenance/status-full.txt](/tgdesenv/src/proj0/u4w7/src/cooperatio/docs/experiments/evidence-contracts/source-current-provenance/status-full.txt)
  e
  [/tgdesenv/src/proj0/u4w7/src/cooperatio/docs/experiments/evidence-contracts/source-current-provenance/worktree.diff](/tgdesenv/src/proj0/u4w7/src/cooperatio/docs/experiments/evidence-contracts/source-current-provenance/worktree.diff).
- Spec preservada:
  [/tgdesenv/src/proj0/u4w7/src/cooperatio/docs/experiments/evidence-contracts/source-current/docs/specs/2026-11-28-evidence-contracts-design.md](/tgdesenv/src/proj0/u4w7/src/cooperatio/docs/experiments/evidence-contracts/source-current/docs/specs/2026-11-28-evidence-contracts-design.md).
- Plano preservado:
  [/tgdesenv/src/proj0/u4w7/src/cooperatio/docs/experiments/evidence-contracts/source-current/docs/plans/2026-11-29-evidence-contracts.md](/tgdesenv/src/proj0/u4w7/src/cooperatio/docs/experiments/evidence-contracts/source-current/docs/plans/2026-11-29-evidence-contracts.md).

### 5. Relatórios SDD, missão e contratos

- Origem SDD: `/tgdesenv/src/proj0/u4w7/.orquestra/pipeline/sdd/`, seleção restrita a
  `task-A*-report.md` e `task-mapper-hotfix-report.md`.
- Destino SDD: `/tgdesenv/src/proj0/u4w7/src/cooperatio/docs/experiments/evidence-contracts/pipeline-sdd/snapshots/sdd/`.
- SDD: 26 arquivos, 153.044 bytes; global SHA-256
  `b7e0fdb422d95c3dd35de313638f0d635dbecae2ad5d205f7d2ec93dba2a6e8d`.
- Manifesto SDD:
  [/tgdesenv/src/proj0/u4w7/src/cooperatio/docs/experiments/evidence-contracts/checksums/pipeline-sdd-sdd.jsonl](/tgdesenv/src/proj0/u4w7/src/cooperatio/docs/experiments/evidence-contracts/checksums/pipeline-sdd-sdd.jsonl).
- Origem da missão: `/tgdesenv/src/proj0/u4w7/.orquestra/pipeline/cooperatio-redteam-melhoria/`.
- Destino da missão:
  `/tgdesenv/src/proj0/u4w7/src/cooperatio/docs/experiments/evidence-contracts/pipeline-sdd/snapshots/cooperatio-redteam-melhoria/`.
- Missão: 9 arquivos, 22.202 bytes; global SHA-256
  `667c8f2a57e7cb30edc834eff09041259ab81d2bf7d0d7769f3adee3f6ae940d`.
- Entrada da missão:
  [/tgdesenv/src/proj0/u4w7/src/cooperatio/docs/experiments/evidence-contracts/pipeline-sdd/snapshots/cooperatio-redteam-melhoria/MISSION.md](/tgdesenv/src/proj0/u4w7/src/cooperatio/docs/experiments/evidence-contracts/pipeline-sdd/snapshots/cooperatio-redteam-melhoria/MISSION.md).
- Manifesto da missão:
  [/tgdesenv/src/proj0/u4w7/src/cooperatio/docs/experiments/evidence-contracts/checksums/pipeline-sdd-redteam.jsonl](/tgdesenv/src/proj0/u4w7/src/cooperatio/docs/experiments/evidence-contracts/checksums/pipeline-sdd-redteam.jsonl).
- `activeContext.md`, contratos das ondas e `onda-2/out/erro.md` foram mantidos; nenhum failure path
  foi apagado.

### 6. Referências arquiteturais

- Origem dos dois arquivos: `/tgdesenv/src/proj0/u4w7/src/itp/docs/`.
- Destino: `/tgdesenv/src/proj0/u4w7/src/cooperatio/docs/experiments/evidence-contracts/architecture-reference/`.
- Dois arquivos, 37.985 bytes; global SHA-256
  `74d2d07a60871ba2af89866b8a49d4c3aed6a7e538f21ad5d487660b01c6eb99`.
- Referência:
  [/tgdesenv/src/proj0/u4w7/src/cooperatio/docs/experiments/evidence-contracts/architecture-reference/referencia-arquitetura-itp-tupi.md](/tgdesenv/src/proj0/u4w7/src/cooperatio/docs/experiments/evidence-contracts/architecture-reference/referencia-arquitetura-itp-tupi.md).
- Planejamento:
  [/tgdesenv/src/proj0/u4w7/src/cooperatio/docs/experiments/evidence-contracts/architecture-reference/planejamento-proximos-passos-itp-tupi.md](/tgdesenv/src/proj0/u4w7/src/cooperatio/docs/experiments/evidence-contracts/architecture-reference/planejamento-proximos-passos-itp-tupi.md).
- Manifesto por arquivo:
  [/tgdesenv/src/proj0/u4w7/src/cooperatio/docs/experiments/evidence-contracts/checksums/architecture-reference.jsonl](/tgdesenv/src/proj0/u4w7/src/cooperatio/docs/experiments/evidence-contracts/checksums/architecture-reference.jsonl).

## Uso imediato da equipe atual

A equipe operacional original permanece no ITP, na branch `feature/evidence-contracts`, sem ter
sido modificada por esta preservação. Comece por
[/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/production-cell-mapeamento-v2/00-brief.md](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/production-cell-mapeamento-v2/00-brief.md),
[/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/README.md](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/README.md)
e o closure A4-T24 citado acima.

A cópia no Cooperatio é **referência documental**, não um setup automático nem um novo pacote
instalado. Não há bootstrap, import, install, execução de rede ou lançamento de producer associado
a esta entrega. Uma retomada deve usar a origem no ITP e uma autorização explícita do owner; não
deve assumir que copiar a célula a torna executável ou aceita.

## P8 como alvo futuro no fechamento original (histórico)

1. Validar primeiro `complete_consistent` na produção candidata, mantendo a regressão 34/34 do
   hotfix. Não interpretar uma produção que ainda não passou no gate.
2. Produzir e validar com a equipe atual os dez trios reais e os estágios upstream exigidos:
   inventory, library-maps-guides-catalogs, dependency-analysis, integration, domain-results e
   finalization.
3. Medir somente os dois resultados atualizados dessa produção:
   `/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/checks/coverage.json` e
   `/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/checks/citation-resolution.json`.
   Não apontar P8 para artefatos v1 nem preencher ausências com valores antigos.
4. Depois do gate e da medição real, obter revisão independente D/high ou de outra família e um
   aceite de owner separado. Revisão, medição e aceite não ocorreram nesta preservação; o antigo
   NO-GO não é convertido retroativamente em PASS.
5. Não repetir P1–P7 já demonstrados, salvo se uma nova pergunta falsificável exigir nova prova.

O orçamento futuro deve ser **generoso, finito e explicitado numericamente na próxima
autorização**. `consumed_additional_tokens=unknown` no A4-T24; logo, não existe saldo automático
dos 60.000 tokens anteriormente reservados e nenhum consumo é autorizado por esta documentação.

## Provas locais de preservação

Os `diff -qr` sem diferenças estão sob
`/tgdesenv/src/proj0/u4w7/src/cooperatio/docs/experiments/evidence-contracts/verification/`.
A checagem final do par original/cópia está em
[/tgdesenv/src/proj0/u4w7/src/cooperatio/docs/experiments/evidence-contracts/verification/final-team-pair-diff.log](/tgdesenv/src/proj0/u4w7/src/cooperatio/docs/experiments/evidence-contracts/verification/final-team-pair-diff.log).
O closure registra zero processos residuais e zero kills; a auditoria desta preservação está em
[/tgdesenv/src/proj0/u4w7/src/cooperatio/docs/experiments/evidence-contracts/verification/process-audit.json](/tgdesenv/src/proj0/u4w7/src/cooperatio/docs/experiments/evidence-contracts/verification/process-audit.json).
Nenhum processo foi encerrado para produzir este pacote.

## Atualização incremental — hotfix aprovado (2026-11-30)

Os **31/3** acima pertencem ao A4-T24 e o **0/3** ao before do hotfix. Depois da correção foram
**3/3 focused e 34/34 na suíte**, com **ENFORCER=0** e revisão independente D **approved** em
[/tgdesenv/src/proj0/u4w7/src/cooperatio/docs/experiments/evidence-contracts/production-v2/evaluation/task-reviews/hotfix-mapper-provenance/review.json](/tgdesenv/src/proj0/u4w7/src/cooperatio/docs/experiments/evidence-contracts/production-v2/evaluation/task-reviews/hotfix-mapper-provenance/review.json).
A causa comum era a fixture sintética frente à nova regra de proveniência: faltava declarar os ids
de root/revision do checkout `lib` apenas no escopo do teste; exposta essa falta, a referência
working de `map.evidence_refs` também foi reconciliada. `check_mapper.py`, `check_mapping.py` e a
tabela `DECLARED_HEADS` de produção não mudaram. Unknown checkout, head incorreto e handoff com
falha genuína continuam rejeitados.

Foram copiados **1 arquivo modificado + 22 adicionados**; os pares team/v2 têm `diff -qr` exit 0.
O registro com SHA-256, contagens e mtimes preservados está em
[/tgdesenv/src/proj0/u4w7/src/cooperatio/docs/experiments/evidence-contracts/verification/hotfix-mapper-provenance-increment.json](/tgdesenv/src/proj0/u4w7/src/cooperatio/docs/experiments/evidence-contracts/verification/hotfix-mapper-provenance-increment.json),
e o relatório em
[/tgdesenv/src/proj0/u4w7/src/cooperatio/docs/experiments/evidence-contracts/pipeline-sdd/snapshots/sdd/task-mapper-hotfix-report.md](/tgdesenv/src/proj0/u4w7/src/cooperatio/docs/experiments/evidence-contracts/pipeline-sdd/snapshots/sdd/task-mapper-hotfix-report.md).
Continuam **0/10 mapas**, P8 futuro e `complete_consistent=false`; nenhum NO-GO ou resultado P1–P7
foi promovido retroativamente.


## Atualização incremental — reconciliação production-v2 (2026-12-07 UTC)

A cópia `production-v2` foi reconciliada com a árvore corrente
`src/itp/docs/arquitetura/mapeamento/v2` por cópia 1:1 incremental: **65
arquivos adicionados, 0 modificados, 0 removidos**, com mtimes preservados e os nove diretórios
de artefatos ausentes (apis, bibliotecas, consolidado, dependencias, diagramas, estado,
evidencias, handoffs, inventario) mais `evaluation/pilot/log-manifest.json` incorporados. Nada
foi apagado; a exceção somente-destino `evaluation/pilot/comparison-v1-v2.md` permanece com seu
digest pinado e o espelho `audit-bundle/` segue congelado pré-RC4 (OQ1 resolvido: **adiar**).

Os **11 pins de digest** de `current-p8-evidence.json` (assembly-manifest, final-summary, seis
checks de domínio, comparison e revisão independente) batem byte a byte entre fonte, pin GO e
destino — nenhum GO foi carregado para além do escopo registrado. O drift de digest do relatório
do validador (`ba2f471d…` armazenado na célula, que segue batendo com o pin; `a3558a1d…` no
relatório da execução corrente RC4) está documentado como mudança de escopo RC4 validada, com
adjudicação pendente e **sem** promoção de GO. A sensibilidade genérica **continua vermelha**
(27 caught / 3 MISSED / 2 não medidas, 30/188 pares, abaixo do piso) — não re-rotulada nem
re-executada. `complete_consistent=false`, `improvement_proven=false`, aceite do owner pendente e
A4 corrente `unknown` permanecem; RC1 não iniciado.

Evidência: a saída do diff RED pré-sincronização **não foi preservada** — a mesma captura `diff -qr` foi
re-executada depois da cópia e sobrescreveu o log original, e a saída perdida não foi reconstruída. O log de
comparação de pares que ficou no pacote registra apenas o estado pós-sincronização (idêntico ao diff GREEN abaixo)
e **não é** a captura original. A evidência pré-sincronização verdadeira que sobreviveu é o registro de varredura
medido em 2026-12-07 (cópia verbatim no pacote:
[production-v2-sync-drift-before.scan.json](/tgdesenv/src/proj0/u4w7/src/cooperatio/docs/experiments/evidence-contracts/verification/production-v2-sync-drift-before.scan.json)),
preservado nos logs da onda de integração e referenciado pelo registro incremental abaixo,
e as 65 linhas `event:"added"` do JSONL incremental
[production-v2-sync-20261207T033805Z.jsonl](/tgdesenv/src/proj0/u4w7/src/cooperatio/docs/experiments/evidence-contracts/checksums/production-v2-sync-20261207T033805Z.jsonl):
65 somente-fonte, 0 modificados, 1 somente-destino (a exceção declarada). Completam o registro: diff GREEN
[production-v2-sync.diff.log](/tgdesenv/src/proj0/u4w7/src/cooperatio/docs/experiments/evidence-contracts/verification/production-v2-sync.diff.log),
registro incremental
[production-v2-sync-increment.json](/tgdesenv/src/proj0/u4w7/src/cooperatio/docs/experiments/evidence-contracts/verification/production-v2-sync-increment.json),
verificação de pins
[production-v2-digest-pin-check.json](/tgdesenv/src/proj0/u4w7/src/cooperatio/docs/experiments/evidence-contracts/verification/production-v2-digest-pin-check.json)
e índice auxiliar RC4/RC20
[rc4-rc20-current-evidence.json](/tgdesenv/src/proj0/u4w7/src/cooperatio/docs/experiments/evidence-contracts/verification/rc4-rc20-current-evidence.json).
Nenhum commit ou push foi feito; a integração segue pendente de autorização separada.


## Incremento incompleto team-current (Onda 29 — 2026-12-22 UTC)

Este pacote espelha o commit literal `8c87a0d307f6d98992817cccf065c0ec10211e70` de
`/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/production-cell-mapeamento-v2`
em `team-current/**`: 206 arquivos regulares não-cache na fonte,
9 adicionados, 30 modificados, 167 inalterados, 0
removidos e 0 somente-destino; caches de destino preservados. O status atual é
`PRESERVED_INCOMPLETE_P8_CURRENT_INCREMENT_OWNER_PENDING` e o perfil P8 é `incomplete_increment_non_go_owner_pending`.

Escopo histórico: o GO técnico e os registros de `copies` de nível superior
valem somente para o snapshot pinado anterior; `current-p8-evidence.json`,
pins, checksums antigos e verificações congeladas permanecem byte-idênticos.
OQ1=B mantém o ciclo manifesto/resultados aberto e não declara convergência do
finalizador; OQ2=B preserva os pins históricos. D1 permanece adiado sem linha
em `owner-decisions`; D4 registra apenas `selected_covers: []` no metadado,
sem linha aplicada. Permanecem: `complete_consistent=false`,
`improvement_proven=false`, aceite do owner `pending`, A4 corrente `unknown`,
`finalizer_converged=false` e `technical_go=false`. O verificador incremental
é somente de integridade deste incremento, não um GO técnico nem uma
reabertura das 37 verificações históricas.

Evidências: [manifest.json](/tgdesenv/src/proj0/u4w7/src/cooperatio/docs/experiments/evidence-contracts/manifest.json),
[manifest.schema.json](/tgdesenv/src/proj0/u4w7/src/cooperatio/docs/experiments/evidence-contracts/manifest.schema.json),
[mapa JSONL](/tgdesenv/src/proj0/u4w7/src/cooperatio/docs/experiments/evidence-contracts/checksums/team-current-sync-20261222T131207Z.jsonl),
[registro incremental](/tgdesenv/src/proj0/u4w7/src/cooperatio/docs/experiments/evidence-contracts/verification/team-current-sync-increment.json),
[validação incremental](/tgdesenv/src/proj0/u4w7/src/cooperatio/docs/experiments/evidence-contracts/verification/team-current-incremental-validation.json).
Nenhum commit, merge, push ou operação de rede foi feito nesta onda.


## Escopo do snapshot anterior e do incremento corrente (Onda 30 — 2026-12-22 UTC)

O `GO` técnico de nível superior, os registros de `copies`, os `totals`, os
valores `p8.coverage` (`10/10 measured`), `p8.citation_resolution`
(`183/183 measured`) e `best_current_candidate=true` pertencem ao snapshot
anterior do pacote no commit `6530b909a514147f052e6cb38d6927d3699b8147`, não
ao incremento `team-current` corrente nem à nova validação incremental. O
`totals.file_count=7147` histórico inclui os 251 arquivos antigos de
`team-current` (197 não-cache + 54 caches); o destino corrente tem 206
arquivos regulares não-cache (`9` adicionados + `30` modificados + `167`
inalterados, `206=9+30+167`) e 54 caches preservados e excluídos do scan
determinístico, totalizando 260 arquivos correntes nessa árvore. Não se deve
ler `7147` como soma atual do pacote nem reinterpretar `copies`/`totals`
históricos.

O status corrente continua `PRESERVED_INCOMPLETE_P8_CURRENT_INCREMENT_OWNER_PENDING`
com `p8.state=incomplete_increment_non_go_owner_pending`: o ciclo
manifesto/resultados permanece aberto (OQ1=B), os pins históricos são
preservados (OQ2=B), `complete_consistent=false`,
`improvement_proven=false`, `finalizer_converged=false`,
`technical_go=false`, aceite do owner `pending` e A4 corrente `unknown`. D1
segue adiado sem linha em `owner-decisions`; D4 permanece somente metadado com
`selected_covers: []` não aplicado, sem linha aplicada. A validação
incremental cobre apenas integridade deste incremento (incluindo bytes e
mtimes dos 54 caches e identidade byte a byte dos dois registros derivados),
não constitui GO técnico nem reabre as 37 verificações históricas. Evidência
do escopo: [manifest.json](/tgdesenv/src/proj0/u4w7/src/cooperatio/docs/experiments/evidence-contracts/manifest.json),
[validação incremental](/tgdesenv/src/proj0/u4w7/src/cooperatio/docs/experiments/evidence-contracts/verification/team-current-incremental-validation.json)
e [registro incremental](/tgdesenv/src/proj0/u4w7/src/cooperatio/docs/experiments/evidence-contracts/verification/team-current-sync-increment.json).
