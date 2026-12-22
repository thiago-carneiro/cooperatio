# Pendências para retomada de P8

## Atualização corrente — medição e revisão técnica concluídas

Coverage **10/10**, citation resolution **183/183**, recomputação corrente **5/5** e revisão independente
D/high **approved/GO** já estão medidos e ligados ao manifesto atual. Eles permanecem separados do piloto
histórico **0/5** e da observação anterior **1/1**. A revisão técnica não é aceite de owner.

## Pendências correntes

- [ ] Resolver as inconsistências residuais do grafo estendido, do contrato emitter/validador, do subset de
      schemas e dos artefatos ausentes; a finalização completa permanece convergida com exit 1 e
      `complete_consistent=false`.
- [ ] Reconciliar ou reemitir a cópia production-v2 frente à fonte corrente; o diff atual permanece exit 1.
- [ ] Obter aceite explícito do owner. Até lá, owner acceptance é `pending` e `A4_allowed` corrente é
      `unknown`, sem acceptance record.
- [ ] Autorizar separadamente qualquer integração, commit ou push.
- [ ] Não promover comparação a melhoria global: há paridade nas taxas comuns e acréscimos v2 limitados,
      portanto `improvement_proven=false`.

A ordem e os estados abaixo pertencem à retomada histórica e são preservados como registro; os itens de
medição, recomputação e revisão técnica já realizados não foram desfeitos nem reexecutados nesta onda.

## Estado histórico que não podia ser promovido

- `best_current_candidate=true`; `complete_consistent=false`; `acceptance_allowed=false`.
- Produção A4-T24: 0/10 mapas, 0/10 guias e 0/10 catálogos; os dez alvos permanecem inacabados.
- P8, coverage e citation resolution: **unmeasured**.
- Não existe produção completa v2, revisão independente D/high **dessa produção** ou prova final de
  melhoria. A revisão D aprovou somente o hotfix da fixture. Esta preservação não inicia uma nova
  produção e não altera o NO-GO anterior.

Fonte primária dos fatos:
[/tgdesenv/src/proj0/u4w7/src/cooperatio/docs/experiments/evidence-contracts/production-v2/evaluation/task-reviews/A4-T24-closure.json](/tgdesenv/src/proj0/u4w7/src/cooperatio/docs/experiments/evidence-contracts/production-v2/evaluation/task-reviews/A4-T24-closure.json).

## Falhas do mapper gate no A4-T24 (histórico)

O log registra literalmente **“3 failed, 31 passed in 1.11s”**. Os três casos nomeados são:

1. `test_valid_trio_is_done_and_assembly_imports_the_same_guide_canon`
2. `test_allowlisted_working_mode_keeps_head_revision_separate_from_project_root`
3. `test_completion_is_local_canonical_idempotent_and_owner_bounded`

O texto preservado informa `31 passed/3 failed`; não são atribuídas aqui causas novas às falhas.
Evidência integral:
[/tgdesenv/src/proj0/u4w7/src/cooperatio/docs/experiments/evidence-contracts/production-v2/evaluation/task-reviews/A4-T24-mapper-provenance-tests.log](/tgdesenv/src/proj0/u4w7/src/cooperatio/docs/experiments/evidence-contracts/production-v2/evaluation/task-reviews/A4-T24-mapper-provenance-tests.log).

## Ordem obrigatória da retomada histórica

- [ ] Autorizar explicitamente escopo e orçamento futuro; o consumo anterior adicional é `unknown`.
- [x] Resolver as três falhas acima e comprovar regression: hotfix aprovado, 3/3 focused e 34/34.
- [ ] Executar o gate de produção e validar `complete_consistent`; não aceitar produção antes disso.
- [ ] Completar os dez trios reais e todos os estágios upstream exigidos pela autorização de
      calibração: inventory, library-maps-guides-catalogs, dependency-analysis, integration,
      domain-results e finalization.
- [ ] Gerar com a equipe atual o coverage atualizado em
      `/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/checks/coverage.json`.
- [ ] Gerar com a equipe atual a citation resolution atualizada em
      `/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v2/checks/citation-resolution.json`.
- [ ] Medir P8 atual com esses dois artefatos; não substituir por resultados v1 e não inferir zero,
      PASS ou melhoria enquanto permanecerem ausentes.
- [ ] Submeter a produção medida a revisão independente D/high ou de outra família.
- [ ] Obter aceite de owner separado depois da medição e da revisão, sem alterar retroativamente o
      piloto bloqueado.

O orçamento deve ser generoso, finito e definido numericamente na nova autorização. O antigo teto
adicional de 60.000 tokens não representa um saldo disponível: o closure declara consumo `unknown`.
P1–P7 não devem ser repetidos por rotina; somente uma nova pergunta que exija evidência justifica
nova execução.

## Estado do piloto preservado

O piloto anterior teve P1–P7 favoráveis à nova equipe e P8 sem melhoria completa: coverage e
citations ficaram `unknown`, com `new_defect_caught=0/5`. O veredito continua `status=blocked` e
`A4_allowed=false`, com SHA-256
`fb92ba088da7434efa62b33e0cf79485cbceaba5141fe2dc4d0a103a07b2cd76`.

Veredito preservado:
[/tgdesenv/src/proj0/u4w7/src/cooperatio/docs/experiments/evidence-contracts/production-v2/evaluation/pilot/verdict.json](/tgdesenv/src/proj0/u4w7/src/cooperatio/docs/experiments/evidence-contracts/production-v2/evaluation/pilot/verdict.json).

Autorização limitada anterior, que não autoriza aceite:
[/tgdesenv/src/proj0/u4w7/src/cooperatio/docs/experiments/evidence-contracts/production-v2/evaluation/calibration-authorization.json](/tgdesenv/src/proj0/u4w7/src/cooperatio/docs/experiments/evidence-contracts/production-v2/evaluation/calibration-authorization.json).

## Atualização do hotfix (2026-11-30)

O estado **31/3 era anterior ao fix**; o before reproduziu 0/3 e o after mediu 3/3 mais 34/34,
ENFORCER=0 e D approved. A raiz foi a fixture frente à nova regra: declaração local dos ids
root/revision do checkout sintético e reconciliação de `map.evidence_refs` working, sem tocar
checkers ou `DECLARED_HEADS` de produção. Guards de checkout desconhecido, head incorreto e handoff
falho seguem rejeitando. Evidência:
[/tgdesenv/src/proj0/u4w7/src/cooperatio/docs/experiments/evidence-contracts/production-v2/evaluation/task-reviews/hotfix-mapper-provenance/review.json](/tgdesenv/src/proj0/u4w7/src/cooperatio/docs/experiments/evidence-contracts/production-v2/evaluation/task-reviews/hotfix-mapper-provenance/review.json).

Isso fecha somente o item de regression. Não houve produção de mapas: 0/10 permanece, P8 continua
futuro/unmeasured e `complete_consistent=false`; NO-GO e medições P1–P7 não foram alterados.


## Atualização incremental (2026-12-07 UTC) — reconciliação production-v2 executada

O item "Reconciliar ou reemitir a cópia production-v2" foi **executado** nesta data: 65 arquivos
adicionados, 0 modificados, 0 removidos, pins de digest íntegros (11/11) e diff pós-sinc com
apenas a exceção declarada. Seguem **abertos**: o espelho `audit-bundle/` pré-RC4 (adiado por
adjudicação — OQ1), a adjudicação do relatório corrente RC4 (`a3558a1d…`) frente ao pin GO
(`ba2f471d…`), a sensibilidade genérica vermelha (27/30, 30/188 pares), RC1 (não iniciado), o
aceite do owner (pendente), A4 corrente (`unknown`) e a integração/commit da cópia atualizada
(nenhum commit/push nesta onda). Evidência:
[/tgdesenv/src/proj0/u4w7/src/cooperatio/docs/experiments/evidence-contracts/verification/production-v2-sync-increment.json](/tgdesenv/src/proj0/u4w7/src/cooperatio/docs/experiments/evidence-contracts/verification/production-v2-sync-increment.json).


## Incremento incompleto team-current (Onda 29 — 2026-12-22 UTC)

Pendências explícitas deste incremento (sem GO e sem aceite): ciclo
manifesto/resultados **aberto** (OQ1=B), pins históricos preservados (OQ2=B),
D1 adiado sem linha, D4 apenas metadado `selected_covers: []` não aplicado,
aceite do owner pendente, A4 corrente `unknown`, `complete_consistent=false`,
`improvement_proven=false`, `finalizer_converged=false`,
`technical_go=false`. O relatório armazenado do validador e a sensibilidade
armazenada permanecem byte-idênticos; a sensibilidade segue vermelha esperada
(bloqueio único `p-sensitivity`, sem fingir aprovação). O novo verificador
reporta somente integridade incremental, não as 37 verificações históricas.

Artefatos: [manifest.json](/tgdesenv/src/proj0/u4w7/src/cooperatio/docs/experiments/evidence-contracts/manifest.json),
[registro incremental](/tgdesenv/src/proj0/u4w7/src/cooperatio/docs/experiments/evidence-contracts/verification/team-current-sync-increment.json),
[validação incremental](/tgdesenv/src/proj0/u4w7/src/cooperatio/docs/experiments/evidence-contracts/verification/team-current-incremental-validation.json),
[mapa JSONL](/tgdesenv/src/proj0/u4w7/src/cooperatio/docs/experiments/evidence-contracts/checksums/team-current-sync-20261222T131207Z.jsonl).
Integração/commit dependem de verificação independente; push permanece sem
autorização nova.
