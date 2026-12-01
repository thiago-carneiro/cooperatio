# Pendências para retomada de P8

## Estado que não pode ser promovido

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

## Ordem obrigatória de retomada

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
