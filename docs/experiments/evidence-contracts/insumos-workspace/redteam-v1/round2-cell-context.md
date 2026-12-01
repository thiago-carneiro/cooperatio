# Dossiê-base da rodada 2 — equipe v1, instrumentos e execução (edição compactada)

Ataque ao desenho da production cell e ao método. Edição compactada para caber no payload do APIM. As fontes vêm das cópias congeladas da célula/mapa e dos relatórios auxiliares já usados na versão anterior.

**Convenções de evidência:** `FONTE INTEGRAL` conserva todas as linhas, com prefixos numéricos acrescentados. `EXCERTOS LITERAIS` conserva somente os intervalos declarados, sem alterar seu conteúdo. `SUMÁRIO DERIVADO` e o índice abaixo são metadados calculados para navegação, não interpretação dos achados. O manifest conserva todos os dados JSON e compacta apenas whitespace.

**Ordem temporal obrigatória:** relatórios de produção preservam falhas e estados intermediários. Não devem ser lidos como estado final quando o próprio relatório ou uma correção posterior os supera. O estado final disponível está nos resultados do snapshot e em `validator-round3-final.md`. Não houve revisão independente nem aceite no material fornecido. A análise revista da rodada 1 será anexada posteriormente pelo orquestrador.

## Índice de origem e tratamento por seção

Cada seção listada abaixo tem origem e SHA-256 também no próprio cabeçalho. As origens são absolutas e reais.

| Seção | Origem | Tratamento |
| --- | --- | --- |
| Célula/contrato/papel — 00-brief.md | `/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/baseline-v1/cell/00-brief.md` | fonte integral, linhas numeradas |
| Célula/contrato/papel — 01-sources-of-truth.md | `/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/baseline-v1/cell/01-sources-of-truth.md` | fonte integral, linhas numeradas |
| Célula/contrato/papel — 02-canon.json | `/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/baseline-v1/cell/02-canon.json` | fonte integral, linhas numeradas |
| Célula/contrato/papel — 03-artifacts.json | `/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/baseline-v1/cell/03-artifacts.json` | fonte integral, linhas numeradas |
| Célula/contrato/papel — 06-gates.md | `/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/baseline-v1/cell/06-gates.md` | fonte integral, linhas numeradas |
| Célula/contrato/papel — 07-rubric.md | `/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/baseline-v1/cell/07-rubric.md` | fonte integral, linhas numeradas |
| Célula/contrato/papel — 07-rubric.sha256 | `/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/baseline-v1/cell/07-rubric.sha256` | fonte integral, linhas numeradas |
| Célula/contrato/papel — layout.json | `/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/baseline-v1/cell/layout.json` | fonte integral, linhas numeradas |
| Célula/contrato/papel — lessons.md | `/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/baseline-v1/cell/lessons.md` | fonte integral, linhas numeradas |
| Célula/contrato/papel — priors.json | `/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/baseline-v1/cell/priors.json` | fonte integral, linhas numeradas |
| Célula/contrato/papel — 04-roles/dependency-analyst.md | `/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/baseline-v1/cell/04-roles/dependency-analyst.md` | fonte integral, linhas numeradas |
| Célula/contrato/papel — 04-roles/evidence-verifier.md | `/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/baseline-v1/cell/04-roles/evidence-verifier.md` | fonte integral, linhas numeradas |
| Célula/contrato/papel — 04-roles/independent-reviewer.md | `/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/baseline-v1/cell/04-roles/independent-reviewer.md` | fonte integral, linhas numeradas |
| Célula/contrato/papel — 04-roles/integrator.md | `/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/baseline-v1/cell/04-roles/integrator.md` | fonte integral, linhas numeradas |
| Célula/contrato/papel — 04-roles/inventory-cartographer.md | `/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/baseline-v1/cell/04-roles/inventory-cartographer.md` | fonte integral, linhas numeradas |
| Célula/contrato/papel — 04-roles/library-mapper.md | `/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/baseline-v1/cell/04-roles/library-mapper.md` | fonte integral, linhas numeradas |
| Célula/contrato/papel — 05-contracts/acceptance-record.schema.json | `/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/baseline-v1/cell/05-contracts/acceptance-record.schema.json` | fonte integral, linhas numeradas |
| Célula/contrato/papel — 05-contracts/assembly-manifest.schema.json | `/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/baseline-v1/cell/05-contracts/assembly-manifest.schema.json` | fonte integral, linhas numeradas |
| Célula/contrato/papel — 05-contracts/domain-result.schema.json | `/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/baseline-v1/cell/05-contracts/domain-result.schema.json` | fonte integral, linhas numeradas |
| Célula/contrato/papel — 05-contracts/evidence-report.schema.json | `/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/baseline-v1/cell/05-contracts/evidence-report.schema.json` | fonte integral, linhas numeradas |
| Célula/contrato/papel — 05-contracts/evidence.schema.json | `/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/baseline-v1/cell/05-contracts/evidence.schema.json` | fonte integral, linhas numeradas |
| Célula/contrato/papel — 05-contracts/notes-status.schema.json | `/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/baseline-v1/cell/05-contracts/notes-status.schema.json` | fonte integral, linhas numeradas |
| Célula/contrato/papel — 05-contracts/notes.schema.json | `/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/baseline-v1/cell/05-contracts/notes.schema.json` | fonte integral, linhas numeradas |
| Célula/contrato/papel — 05-contracts/owner-decisions.schema.json | `/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/baseline-v1/cell/05-contracts/owner-decisions.schema.json` | fonte integral, linhas numeradas |
| Célula/contrato/papel — 05-contracts/round-record.schema.json | `/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/baseline-v1/cell/05-contracts/round-record.schema.json` | fonte integral, linhas numeradas |
| Instrumento — 08-validator/report.md | `/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/baseline-v1/cell/08-validator/report.md` | fonte integral, linhas numeradas |
| Instrumento — 08-validator/sensitivity.md | `/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/baseline-v1/cell/08-validator/sensitivity.md` | fonte integral, linhas numeradas |
| Instrumento — 08-validator/perturbations.json | `/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/baseline-v1/cell/08-validator/perturbations.json` | fonte integral, linhas numeradas |
| Instrumento — 08-validator/check_inventory.py | `/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/baseline-v1/cell/08-validator/check_inventory.py` | fonte integral, linhas numeradas |
| Instrumento — 08-validator/check_mapping.py | `/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/baseline-v1/cell/08-validator/check_mapping.py` | fonte integral, linhas numeradas |
| Instrumento compactado — 08-validator/validator.py | `/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/baseline-v1/cell/08-validator/validator.py` | excertos literais: 190–280, 2284–2336, 2620–2860, 3727–3787, 3999–4025, 4645–4710 |
| Instrumento — 08-validator/sensitivity.py | `/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/baseline-v1/cell/08-validator/sensitivity.py` | fonte integral, linhas numeradas |
| Instrumento compactado — 08-validator/perturbation_set.py | `/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/baseline-v1/cell/08-validator/perturbation_set.py` | excerto literal: 285–336; dados do corpus removidos |
| Instrumento — 09-engine/README.md | `/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/baseline-v1/cell/09-engine/README.md` | fonte integral, linhas numeradas |
| Instrumento — 09-engine/assembly.py | `/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/baseline-v1/cell/09-engine/assembly.py` | fonte integral, linhas numeradas |
| Instrumento — 09-engine/check_diagrams.py | `/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/baseline-v1/cell/09-engine/check_diagrams.py` | fonte integral, linhas numeradas |
| Ledger/notas — open-notes.json | `/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/baseline-v1/cell/open-notes.json` | fonte integral, linhas numeradas |
| Ledger/notas — state/notes-status.jsonl | `/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/baseline-v1/cell/state/notes-status.jsonl` | fonte integral, linhas numeradas |
| Ledger/notas — state/owner-decisions.jsonl | `/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/baseline-v1/cell/state/owner-decisions.jsonl` | fonte integral, linhas numeradas |
| Ledger/notas — state/round-record.jsonl | `/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/baseline-v1/cell/state/round-record.jsonl` | fonte integral, linhas numeradas |
| Assembly manifest da execução — integral | `/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/baseline-v1/map/assembly-manifest.json` | JSON integral, whitespace compactado |
| Resultado final congelado — citation-resolution.json | `/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/baseline-v1/map/checks/citation-resolution.json` | fonte integral, linhas numeradas |
| Resultado final congelado — coverage.json | `/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/baseline-v1/map/checks/coverage.json` | fonte integral, linhas numeradas |
| Resultado final congelado — dependency-evidence.json | `/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/baseline-v1/map/checks/dependency-evidence.json` | fonte integral, linhas numeradas |
| Resultado final congelado — diagram-consistency.json | `/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/baseline-v1/map/checks/diagram-consistency.json` | fonte integral, linhas numeradas |
| Resultado final congelado — schema-validation.json | `/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/baseline-v1/map/checks/schema-validation.json` | fonte integral, linhas numeradas |
| Relatório de produção/correção — onda-1-relatorio.md | `/tgdesenv/src/proj0/u4w7/home2/tmp/mapeamento-arquitetural/onda-1-relatorio.md` | fonte integral, linhas numeradas |
| Relatório de produção/correção — onda-3-relatorio.md | `/tgdesenv/src/proj0/u4w7/home2/tmp/mapeamento-arquitetural/onda-3-relatorio.md` | fonte integral, linhas numeradas |
| Relatório de produção/correção — mapper-ent-sai-itp.md | `/tgdesenv/src/proj0/u4w7/home2/tmp/mapeamento-arquitetural/mapper-ent-sai-itp.md` | fonte integral, linhas numeradas |
| Relatório de produção/correção — mapper-geovation-fix-1.md | `/tgdesenv/src/proj0/u4w7/home2/tmp/mapeamento-arquitetural/mapper-geovation-fix-1.md` | fonte integral, linhas numeradas |
| Relatório de produção/correção — mapper-geovation.md | `/tgdesenv/src/proj0/u4w7/home2/tmp/mapeamento-arquitetural/mapper-geovation.md` | fonte integral, linhas numeradas |
| Relatório de produção/correção — mapper-itp-external.md | `/tgdesenv/src/proj0/u4w7/home2/tmp/mapeamento-arquitetural/mapper-itp-external.md` | fonte integral, linhas numeradas |
| Relatório de produção/correção — mapper-itp-fix-1.md | `/tgdesenv/src/proj0/u4w7/home2/tmp/mapeamento-arquitetural/mapper-itp-fix-1.md` | fonte integral, linhas numeradas |
| Relatório de produção/correção — mapper-itp.md | `/tgdesenv/src/proj0/u4w7/home2/tmp/mapeamento-arquitetural/mapper-itp.md` | fonte integral, linhas numeradas |
| Relatório de produção/correção — mapper-pyitp-templates.md | `/tgdesenv/src/proj0/u4w7/home2/tmp/mapeamento-arquitetural/mapper-pyitp-templates.md` | fonte integral, linhas numeradas |
| Relatório de produção/correção — mapper-tupi-fix-1.md | `/tgdesenv/src/proj0/u4w7/home2/tmp/mapeamento-arquitetural/mapper-tupi-fix-1.md` | fonte integral, linhas numeradas |
| Relatório de produção/correção — mapper-tupi.md | `/tgdesenv/src/proj0/u4w7/home2/tmp/mapeamento-arquitetural/mapper-tupi.md` | fonte integral, linhas numeradas |
| Relatório de produção/correção — mapper-uitp-indexer-fix-1.md | `/tgdesenv/src/proj0/u4w7/home2/tmp/mapeamento-arquitetural/mapper-uitp-indexer-fix-1.md` | fonte integral, linhas numeradas |
| Relatório de produção/correção — mapper-uitp-indexer.md | `/tgdesenv/src/proj0/u4w7/home2/tmp/mapeamento-arquitetural/mapper-uitp-indexer.md` | fonte integral, linhas numeradas |
| Relatório de produção/correção — mapper-xtplib-c-fix-1.md | `/tgdesenv/src/proj0/u4w7/home2/tmp/mapeamento-arquitetural/mapper-xtplib-c-fix-1.md` | fonte integral, linhas numeradas |
| Relatório de produção/correção — mapper-xtplib-c.md | `/tgdesenv/src/proj0/u4w7/home2/tmp/mapeamento-arquitetural/mapper-xtplib-c.md` | fonte integral, linhas numeradas |
| Relatório de produção/correção — evidence-verifier.md | `/tgdesenv/src/proj0/u4w7/home2/tmp/mapeamento-arquitetural/evidence-verifier.md` | fonte integral, linhas numeradas |
| Relatório de produção/correção — integrator.md | `/tgdesenv/src/proj0/u4w7/home2/tmp/mapeamento-arquitetural/integrator.md` | fonte integral, linhas numeradas |
| Relatório de produção/correção — dependency-analyst.md | `/tgdesenv/src/proj0/u4w7/home2/tmp/mapeamento-arquitetural/dependency-analyst.md` | fonte integral, linhas numeradas |
| Validação/correção final — final-validation.txt | `/tgdesenv/src/proj0/u4w7/home2/tmp/mapeamento-arquitetural/final-validation.txt` | fonte integral, linhas numeradas |
| Validação/correção final — check-mapping-local-final.log | `/tgdesenv/src/proj0/u4w7/home2/tmp/mapeamento-arquitetural/check-mapping-local-final.log` | fonte integral, linhas numeradas |
| Validação/correção final — check-diagrams-local-final.log | `/tgdesenv/src/proj0/u4w7/home2/tmp/mapeamento-arquitetural/check-diagrams-local-final.log` | fonte integral, linhas numeradas |
| Validação/correção final — dependency-freshness-final.log | `/tgdesenv/src/proj0/u4w7/home2/tmp/mapeamento-arquitetural/dependency-freshness-final.log` | fonte integral, linhas numeradas |
| Validação/correção final — form-correction.log | `/tgdesenv/src/proj0/u4w7/home2/tmp/mapeamento-arquitetural/form-correction.log` | fonte integral, linhas numeradas |
| Validação/correção final — integrator-correction-final-noop.log | `/tgdesenv/src/proj0/u4w7/home2/tmp/mapeamento-arquitetural/integrator-correction-final-noop.log` | fonte integral, linhas numeradas |
| Validação/correção final — test-evidence-verifier-round3.txt | `/tgdesenv/src/proj0/u4w7/home2/tmp/mapeamento-arquitetural/test-evidence-verifier-round3.txt` | fonte integral, linhas numeradas |
| Validação/correção final — sensitivity-evidence-round3-final.txt | `/tgdesenv/src/proj0/u4w7/home2/tmp/mapeamento-arquitetural/sensitivity-evidence-round3-final.txt` | fonte integral, linhas numeradas |
| Validação/correção final — local-validation.json | `/tgdesenv/src/proj0/u4w7/home2/tmp/mapeamento-arquitetural/local-validation.json` | fonte integral, linhas numeradas |
| Validação/correção final — mapping-correction-summary.json | `/tgdesenv/src/proj0/u4w7/home2/tmp/mapeamento-arquitetural/mapping-correction-summary.json` | fonte integral, linhas numeradas |
| Validação/correção final — validator-round3-final.txt | `/tgdesenv/src/proj0/u4w7/home2/tmp/mapeamento-arquitetural/validator-round3-final.txt` | fonte integral, linhas numeradas |
| Validação/correção final — validator-round3-final.md | `/tgdesenv/src/proj0/u4w7/home2/tmp/mapeamento-arquitetural/validator-round3-final.md` | fonte integral, linhas numeradas |

### Exclusões e compactações efetuadas

| Seção anterior | Origem | Destino nesta edição |
| --- | --- | --- |
| Célula/contrato/papel — 05-contracts/02-canon.schema.json | `/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/baseline-v1/cell/05-contracts/02-canon.schema.json` | schema excluded; canon artifact integral and priority contracts retained |
| Célula/contrato/papel — 05-contracts/contract-examples.json | `/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/baseline-v1/cell/05-contracts/contract-examples.json` | contract examples excluded as redundant with priority schemas and real ledgers/results |
| Célula/contrato/papel — 05-contracts/dependency-edge.schema.json | `/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/baseline-v1/cell/05-contracts/dependency-edge.schema.json` | redundant edge schema excluded; dependency domain result and analyst report remain integral |
| Célula/contrato/papel — 05-contracts/dependency-graph.schema.json | `/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/baseline-v1/cell/05-contracts/dependency-graph.schema.json` | redundant graph schema excluded; graph domain result and analyst report remain integral |
| Célula/contrato/papel — 05-contracts/library-inventory.schema.json | `/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/baseline-v1/cell/05-contracts/library-inventory.schema.json` | schema excluded; real inventory semantics in integral checker and reports |
| Célula/contrato/papel — 05-contracts/library-map.schema.json | `/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/baseline-v1/cell/05-contracts/library-map.schema.json` | schema excluded; map is already covered in round 1 and relations are in integral checkers/results |
| Célula/contrato/papel — 05-contracts/public-api-catalog.schema.json | `/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/baseline-v1/cell/05-contracts/public-api-catalog.schema.json` | redundant catalog schema excluded; no catalog rows removed from round 1 |
| Célula/contrato/papel — 05-contracts/registry.schema.json | `/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/baseline-v1/cell/05-contracts/registry.schema.json` | empty priors registry schema excluded; priors.json and layout remain integral |
| Célula/contrato/papel — 05-contracts/state-ownership.schema.json | `/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/baseline-v1/cell/05-contracts/state-ownership.schema.json` | redundant catalog schema excluded; no state rows removed from round 1 |
| Instrumento — 08-validator/validator.py | `/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/baseline-v1/cell/08-validator/validator.py` | implementation compacted into literal excerpts covering gate/layout semantics, provenance, ledgers, freshness, domain results, pending and exit policy |
| Instrumento — 08-validator/perturbation_set.py | `/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/baseline-v1/cell/08-validator/perturbation_set.py` | generic corpus perturbation data removed; literal cell-data selection and closed-input validation preserved |
| Instrumento — 08-validator/test_check_inventory.py | `/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/baseline-v1/cell/08-validator/test_check_inventory.py` | test implementation excluded; production checker and measured test report retained |
| Instrumento — 08-validator/test_check_mapping.py | `/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/baseline-v1/cell/08-validator/test_check_mapping.py` | test implementation excluded; production checker and measured test report retained |
| Instrumento — 08-validator/test_contracts.py | `/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/baseline-v1/cell/08-validator/test_contracts.py` | test implementation excluded; priority contracts retained |
| Instrumento — 08-validator/test_sensitivity_notes.py | `/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/baseline-v1/cell/08-validator/test_sensitivity_notes.py` | test implementation excluded; sensitivity implementation, data and measured report retained |
| Instrumento — 09-engine/test_assembly.py | `/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/baseline-v1/cell/09-engine/test_assembly.py` | test implementation excluded; full engine implementation and measured test report retained |
| Instrumento — 09-engine/test_check_diagrams.py | `/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/baseline-v1/cell/09-engine/test_check_diagrams.py` | test implementation excluded; full checker and measured test report retained |
| Lacunas de fonte deste dossiê-base | `editorial section from previous dossier` | obsolete gap statement replaced by the compacted edition gap statement |

## Célula/contrato/papel — 00-brief.md

**FONTE INTEGRAL:** `/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/baseline-v1/cell/00-brief.md`  
**SHA-256:** `be8dd7b247820ce332f7b890e52c6d67d1ac1f95cfdf75307a2b294995a788d6`  
Prefixos `linha:` acrescentados; nenhuma linha da fonte foi omitida.

````markdown
     1: # Brief: mapeamento profundo de arquitetura das bibliotecas ITP
     2: 
     3: Canon: [02-canon.json](02-canon.json)
     4: 
     5: Target: produzir, na versão `v1`, um mapeamento profundo, navegável e verificável da arquitetura das bibliotecas presentes no tree, com inventário deduplicado, camadas, APIs públicas, módulos internos, dependências, ownership, estado e pontos de acoplamento.
     6: Audience: mantenedores, grupo de arquitetura e agentes futuros que precisem localizar evidências antes de alterar ou consumir essas bibliotecas.
     7: Languages: pt
     8: 
     9: ## Escopo desta etapa
    10: 
    11: Esta etapa cria e valida somente o desenho da production cell. Não produz inventário final, mapas, catálogos, diagramas, resultados de domínio nem revisão do mapeamento. A saída futura ficará sob `../mapeamento/{version}/`, resolvida pela engine a partir desta célula; a pasta não precisa existir agora.
    12: 
    13: ### Universo inicial de candidatos
    14: 
    15: A inspeção local de marcadores de repositório encontrou os seguintes candidatos, que o `inventory-cartographer` deverá confirmar, classificar e medir antes da produção dos mapas:
    16: 
    17: | Identidade canônica provisória | Checkouts presentes | Tratamento no desenho |
    18: | --- | --- | --- |
    19: | `ent_geovation` / `sai_geovation` | `ent_geovation`, `sai_geovation` | mesma identidade de projeto, dois checkouts sem sufixo de worktree; mapear perfis de checkout quando necessário, sem contar duas bibliotecas |
    20: | `ent_itp` | `ent_itp` | candidato elegível |
    21: | `itp` | `itp` | candidato elegível |
    22: | `itp-cli-tools` | `itp-cli-tools` | candidato elegível, cuja classe biblioteca/ferramenta será evidenciada |
    23: | `itp-external` | `itp-external` | candidato elegível, cuja fronteira de código externo será evidenciada |
    24: | `makeover` | `makeover` | candidato a classificar, sem elegibilidade presumida |
    25: | `pyitp` | `pyitp` | candidato elegível |
    26: | `sai_itp` | `sai_itp` | candidato elegível |
    27: | `templates` | `templates` | candidato a classificar, sem elegibilidade presumida |
    28: | `tupi` | `tupi` | candidato elegível |
    29: | `uitp_indexer` | `uitp_indexer` | candidato elegível |
    30: | `xtplib_c` | `xtplib_c` | candidato elegível |
    31: 
    32: O repositório de documentação `docs` é fonte documental, não alvo de biblioteca. Estão excluídos por regra como duplicatas de checkout, e não por esquecimento nem por decisão de escopo do owner: toda entrada cujo nome termina em `_worktree`, o contêiner `worktrees/` e seus descendentes. No snapshot usado para o desenho, isso alcança explicitamente:
    33: 
    34: - `ent_itp__ent_itp-opaque-feed_worktree`;
    35: - `itp__itp_base_wt_worktree`, `itp__itp_fix_worktree_worktree` e `itp__itp-pr77-preserve-assert_worktree`;
    36: - `sai_itp__sai_itp-opaque-feed_worktree`;
    37: - `tupi__tupi-pr28-lote_worktree`;
    38: - `uitp_indexer__uitp_indexer-bench_worktree`, `uitp_indexer__uitp_indexer-dev_worktree`, `uitp_indexer__uitp_indexer-master-medicao_worktree` e `uitp_indexer__uitp_indexer-pr28_worktree`;
    39: - `xtplib_c__xtplib_c-bench-ef1dc33_worktree` e `xtplib_c__xtplib_c-pr11_worktree`.
    40: 
    41: A classificação “biblioteca elegível”, “ferramenta”, “template”, “somente documentação” ou “excluído” será derivada pelo inventário, com evidência. Eventuais exclusões de alvos elegíveis por escopo de produção dependem do owner.
    42: 
    43: ## Non-negotiables
    44: 
    45: - `nn-evidence`: toda alegação estrutural deve citar evidência verificável de código ou artefato de build no contrato `path:line` e, quando pertinente, símbolo; prosa de agente, memória e documentação sem rechecagem não sustentam fato.
    46: - `nn-coverage`: o inventário deve medir cobertura e exclusões sobre identidades de projeto; worktrees e checkouts repetidos não contam como bibliotecas novas, e desconhecidos não contam como cobertos.
    47: - `nn-dependencies`: dependências internas e externas devem ser distinguidas por include, link ou uso de símbolo, na direção consumidor → provedor; nome de pasta não é evidência de aresta.
    48: - `nn-jargon`: a prosa será em pt-BR com jargão técnico em inglês e vocabulário canônico; traduções caseiras de `segment cache` e demais jargões são proibidas.
    49: - `nn-review`: um revisor que não produziu artefato aplicará a rubrica congelada; execução com modelos Sabia de raciocínio profundo não é evidência de qualidade, e revisor da mesma família é separação fraca.
    50: - `nn-stop`: a parada depende de gates verdes, cobertura medida e pendências formalmente aceitas pelo owner, nunca de uma avaliação de que o material “parece completo”.
    51: 
    52: ## Owner decisions
    53: 
    54: | Decision | Status | Blocks |
    55: | --- | --- | --- |
    56: | `final-round-budget` | open | orçamento definitivo e encerramento da produção |
    57: | `reviewer-family` | open | seleção do `independent-reviewer` e registro de `reviewer_relation`; manter família externa como opção sem alterar a equipe Sabia solicitada |
    58: | `production-exclusions` | open | exclusões de bibliotecas elegíveis em`library-inventory`, `d-coverage` e `d-review-findings` |
    59: 
    60: ## Budget and stopping criterion
    61: 
    62: - `[hypothesis]` orçamento de desenho: uma rodada de produção, uma revisão independente e uma revisão de correção; o orçamento final permanece com o owner.
    63: - Máximo provisório por artefato: uma produção, uma revisão e uma correção; excesso escala ao owner sob `final-round-budget`.
    64: - Stop when: todos os artefatos exigidos existem e satisfazem seus contratos; todas as gates documentais e de domínio estão verdes; `d-coverage` fecha o denominador; não há nota `high` ou `blocking` aberta sem cobertura por decisão explícita do owner; o owner aceita o veredito e as pendências remanescentes.
    65: - Não parar quando faltar resultado de domínio, houver resíduo desconhecido não quantificado, dependência sem evidência, citação não resolvida ou pendência recusada pelo validador.
    66: - A validade do método neste alvo só será avaliada pela primeira rodada de revisão; o desenho, por si só, não a valida.
````


## Célula/contrato/papel — 01-sources-of-truth.md

**FONTE INTEGRAL:** `/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/baseline-v1/cell/01-sources-of-truth.md`  
**SHA-256:** `dece75526d66758b76be92b6c03878d77ba93b54ce6bba6dce74bcf69ec115c8`  
Prefixos `linha:` acrescentados; nenhuma linha da fonte foi omitida.

````markdown
     1: # Sources of truth: mapeamento profundo de arquitetura
     2: 
     3: Canon: [02-canon.json](02-canon.json)
     4: 
     5: Cada tipo de conteúdo tem uma fonte primária e um consumidor declarado. A hierarquia não transforma um documento em fato: documentação existente orienta a busca, mas qualquer fato sobre o estado atual precisa ser reancorado no código ou no build. O writer e qualquer LLM nunca são fonte de verdade; seus textos são artefatos a verificar.
     6: 
     7: | Content type | Source that errs least | Who consults it | Forbidden as a source |
     8: | --- | --- | --- | --- |
     9: | identidade de projeto e checkout | marcador `.git`, commit-raiz, common directory e checkout real, confrontados sem elegê-los por nome | `inventory-cartographer`, `evidence-verifier` | nome do diretório, memória, deduplicação apenas por string |
    10: | fatos de código e módulos | fontes e headers do checkout, com `path:line` e símbolo | `library-mapper`, `evidence-verifier` | prosa de agente, resumo anterior sem código, memória |
    11: | superfície de API pública | headers exportados, declarações de binding e regras de instalação/exportação do build | `library-mapper`, `integrator`, `evidence-verifier` | lista lembrada, documentação isolada, prefixo de símbolo sem declaração |
    12: | fatos de dependência por include | diretivas de include resolvidas até o arquivo provedor | `dependency-analyst`, `evidence-verifier` | nome de pasta, proximidade de diretórios, menção em prosa |
    13: | fatos de dependência por link | Makefile, CMake, tgmake e demais artefatos de build que ligam consumidor e provedor | `dependency-analyst`, `evidence-verifier` | configuração presumida, documento que apenas recomenda flags |
    14: | fatos de dependência por símbolo | definição e referência/cadeia de chamada localizadas em código | `dependency-analyst`, `evidence-verifier` | coincidência lexical sem contexto de definição e uso |
    15: | classificação interno/externo | proveniência do checkout e evidência de link/include/símbolo, registradas na aresta | `dependency-analyst` | estar ou não sob o mesmo diretório, convenção de nome |
    16: | ownership e estado | definições de structs/objects e implementações de create/open/init/close/finalize/free, campos mutáveis e acessos | `library-mapper`, `evidence-verifier` | convenção esperada, intuição sobre ciclo de vida, documento isolado |
    17: | decisões humanas vigentes | `state/owner-decisions.jsonl`, em sua última linha por decisão | owner, `integrator`, `independent-reviewer` | conversa, inferência de aprovação, decisão escrita por um papel |
    18: | intenções e direções discutidas | registro da conversa em `../../../../../.orquestra/pipeline/conversa-rodrigo-itp-tupi-20261127.txt` | `inventory-cartographer`, `library-mapper` | tratá-las como fatos de código, decisão formal ou roadmap aprovado |
    19: | referências arquiteturais anteriores | `../../referencia-arquitetura-itp-tupi.md`, `../../planejamento-proximos-passos-itp-tupi.md`, `../../itp-low-level.md`, `../../tupi-high-level.md`, `../../io-tupi-libitp-oportunidades.md` e `../../../itp/Docs/Design.md` | todos os produtores, como índices de busca | aceitar seus fatos atuais sem reabrir a evidência primária |
    20: | nomenclatura canônica | `02-canon.json`, seguido pelo glossário técnico do repositório quando a fonte primária usa outro termo | todos os papéis | tradução caseira, memória lexical, preferência estilística de um agente |
    21: | números de cobertura, fan-in, fan-out e pendências | resultados computados pelos checkers a partir dos artefatos estruturados, com inputs e sha256 | `dependency-analyst`, `evidence-verifier`, `integrator` | número copiado de prosa, estimativa, contagem manual sem resultado reproduzível |
    22: | resultados de domínio | arquivos `domain-result.schema.json` emitidos pelos checkers da própria célula | `evidence-verifier`, validator, `independent-reviewer` | marcação manual de aprovação, confiança do modelo, resultado sem hashes |
    23: | veredito e severidades | relatório do `independent-reviewer` segundo `07-rubric.md`, mais notas estruturadas | owner, `integrator` | recomendação informal do produtor, rubrica alterada depois da revisão |
    24: 
    25: ## Regras de leitura
    26: 
    27: 1. Uma fonte documental responde “onde procurar”; só código, build ou resultado medido responde “o que existe agora”.
    28: 2. Uma aresta pode ter mais de uma evidência, mas precisa de pelo menos uma válida e tipada; evidência divergente vira nota, não é apagada.
    29: 3. A conversa alimenta perguntas sobre camadas, composibilidade e estado mutável; não cria APIs, contagens ou dependências.
    30: 4. O writer não arbitra conflitos entre fontes: registra incerteza e emite nota ao artefato de origem.
    31: 5. Uma ferramenta generativa nunca fornece texto canônico nem número; a engine produz montagens e o checker produz medidas.
    32: 6. Fontes externas ao tree não são necessárias nesta rodada de desenho; se uma rodada futura as usar, respeita as permissões e registra os limites da cobertura.
````


## Célula/contrato/papel — 02-canon.json

**FONTE INTEGRAL:** `/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/baseline-v1/cell/02-canon.json`  
**SHA-256:** `5f659c20cb085231e6400b15f1ec51a65e03543f4924110fd0a02aeeeb99cead`  
Prefixos `linha:` acrescentados; nenhuma linha da fonte foi omitida.

````json
     1: {
     2:   "target": "Mapeamento profundo de arquitetura das bibliotecas ITP",
     3:   "note": "Fonte canônica de nomes, variantes e regras; não contém fatos arquiteturais presumidos nem números de priors.",
     4:   "version": "v1",
     5:   "sections": [
     6:     {
     7:       "name": "canonical numbers",
     8:       "owner": "evidence-verifier",
     9:       "version": "v1",
    10:       "state": "ready; vazia porque o desenho não introduz fatos numéricos independentes"
    11:     },
    12:     {
    13:       "name": "accepted variants",
    14:       "owner": "integrator",
    15:       "version": "v1",
    16:       "state": "ready"
    17:     },
    18:     {
    19:       "name": "names and terms",
    20:       "owner": "integrator",
    21:       "version": "v1",
    22:       "state": "ready"
    23:     },
    24:     {
    25:       "name": "rules",
    26:       "owner": "evidence-verifier",
    27:       "version": "v1",
    28:       "state": "ready"
    29:     },
    30:     {
    31:       "name": "canonical projects",
    32:       "owner": "inventory-cartographer",
    33:       "version": "v1",
    34:       "state": "initial snapshot for production confirmation"
    35:     }
    36:   ],
    37:   "canonical numbers": [],
    38:   "accepted variants": [
    39:     {
    40:       "variant": "partição",
    41:       "holds where": "somente em citação literal da fonte; a prosa nova usa partition",
    42:       "why": "mantém o jargão técnico em inglês sem alterar citações"
    43:     },
    44:     {
    45:       "variant": "segmento",
    46:       "holds where": "somente em citação literal da fonte; a prosa nova usa segment",
    47:       "why": "evita criar um segundo termo para a mesma entidade"
    48:     },
    49:     {
    50:       "variant": "registro",
    51:       "holds where": "somente em citação literal da fonte; a prosa nova usa record",
    52:       "why": "mantém a distinção entre record e trace explícita"
    53:     },
    54:     {
    55:       "variant": "traço",
    56:       "holds where": "somente em citação literal da fonte; a prosa nova usa trace",
    57:       "why": "preserva a fonte sem transportar a variante para a prosa"
    58:     },
    59:     {
    60:       "variant": "libitp",
    61:       "holds where": "nome da biblioteca produzida pelo projeto canônico itp",
    62:       "why": "distingue a identidade do projeto do artefato de link"
    63:     },
    64:     {
    65:       "variant": "XTP",
    66:       "holds where": "formato de índice associado ao projeto canônico xtplib_c",
    67:       "why": "nome técnico já consagrado, não uma nova biblioteca"
    68:     }
    69:   ],
    70:   "names and terms": [
    71:     {
    72:       "name": "project identity",
    73:       "prefer": "identidade derivada do commit-raiz, separada do caminho do checkout",
    74:       "gloss marker": "unidade de deduplicação do inventário"
    75:     },
    76:     {
    77:       "name": "checkout",
    78:       "prefer": "caminho real de uma instância de trabalho associada a uma project identity",
    79:       "gloss marker": "unidade de leitura de código e build"
    80:     },
    81:     {
    82:       "name": "worktree",
    83:       "prefer": "checkout auxiliar identificado por common directory e pela regra de sufixo _worktree",
    84:       "gloss marker": "nunca incrementa o denominador de bibliotecas"
    85:     },
    86:     {
    87:       "name": "itp",
    88:       "prefer": "itp; libitp somente para o artefato de biblioteca",
    89:       "gloss marker": "projeto low-level, sem excluir outros alvos do inventário"
    90:     },
    91:     {
    92:       "name": "tupi",
    93:       "prefer": "tupi",
    94:       "gloss marker": "projeto high-level, sem tratá-lo como única camada acima de itp"
    95:     },
    96:     {
    97:       "name": "xtplib_c",
    98:       "prefer": "xtplib_c; XTP para o formato de índice",
    99:       "gloss marker": "projeto e formato são chaves diferentes"
   100:     },
   101:     {
   102:       "name": "partition",
   103:       "prefer": "partition",
   104:       "gloss marker": "entidade canônica; partição apenas em citação literal"
   105:     },
   106:     {
   107:       "name": "segment",
   108:       "prefer": "segment",
   109:       "gloss marker": "entidade canônica; segmento apenas em citação literal"
   110:     },
   111:     {
   112:       "name": "record",
   113:       "prefer": "record",
   114:       "gloss marker": "unidade física de I/O; não confundir com trace"
   115:     },
   116:     {
   117:       "name": "trace",
   118:       "prefer": "trace",
   119:       "gloss marker": "unidade sísmica; não confundir com record"
   120:     },
   121:     {
   122:       "name": "public API",
   123:       "prefer": "public API",
   124:       "gloss marker": "superfície declarada e exportada, provada por header/binding/build"
   125:     },
   126:     {
   127:       "name": "internal module",
   128:       "prefer": "internal module",
   129:       "gloss marker": "unidade de implementação distinta da public API"
   130:     },
   131:     {
   132:       "name": "dependency edge",
   133:       "prefer": "dependency edge de consumer para provider",
   134:       "gloss marker": "aresta dirigida consumer → provider com evidência tipada"
   135:     },
   136:     {
   137:       "name": "ownership",
   138:       "prefer": "ownership",
   139:       "gloss marker": "responsabilidade por criar, reter, liberar e delimitar lifetime"
   140:     },
   141:     {
   142:       "name": "state",
   143:       "prefer": "state",
   144:       "gloss marker": "campos e invariantes que alteram comportamento ou lifetime"
   145:     },
   146:     {
   147:       "name": "segment cache",
   148:       "prefer": "segment cache",
   149:       "gloss marker": "jargão técnico em inglês; nunca traduzir de forma caseira"
   150:     },
   151:     {
   152:       "name": "evidence",
   153:       "prefer": "evidence",
   154:       "gloss marker": "citação path:line, símbolo ou fato de build resolvível"
   155:     },
   156:     {
   157:       "name": "position key",
   158:       "prefer": "library_id + artifact_kind + version para posição final; edge_id único para arestas",
   159:       "gloss marker": "chave determinística de montagem, sem nomes ambíguos"
   160:     },
   161:     {
   162:       "name": "executor",
   163:       "prefer": "família S com effort high, escrito como S/high",
   164:       "gloss marker": "modelos Sabia de raciocínio profundo; nunca registrar identificador de modelo"
   165:     }
   166:   ],
   167:   "rules": [
   168:     "A prosa é pt-BR e o jargão técnico permanece em inglês; identificadores de código são transcritos sem tradução.",
   169:     "Toda alegação estrutural usa evidence com path relativo ao root canônico do checkout, line inteira positiva e symbol quando a afirmação depende de símbolo.",
   170:     "Uma dependência aponta do consumer para o provider e declara kind include, link ou symbol, mais scope internal ou external.",
   171:     "Inventário e cobertura contam project identity; checkouts ficam registrados separadamente e worktrees são excluídos por regra.",
   172:     "Desconhecido não é coberto; exclusão automática por duplicata é distinta de exclusão de escopo aceita pelo owner.",
   173:     "A prosa de conversa registra intenção, nunca fato atual de código nem aprovação formal.",
   174:     "Nenhum documento durável contém caminho absoluto, hostname, nome de usuário ou data de autoria.",
   175:     "Cada resultado medido traz magnitude, limite, resultado e sha256 dos inputs; ausência de execução fica pendente.",
   176:     "Papéis usam S/high no desenho; o round record registra apenas family/effort e reviewer_relation, nunca identificador de modelo.",
   177:     "Revisor de outra família permanece opção aberta do owner; revisor S/high de sessão separada é separação fraca, não independência forte.",
   178:     "Diagramas mantêm fontes Mermaid .mmd e imagens geradas separadas da prosa, com ids que correspondem ao grafo estruturado.",
   179:     "Notas apontam para o artefato em que o defeito nasceu; uma regressão escapada recebe gate antes da correção definitiva."
   180:   ],
   181:   "canonical projects": [
   182:     {
   183:       "canonical_identity": "ent_geovation / sai_geovation",
   184:       "checkouts": ["ent_geovation", "sai_geovation"],
   185:       "treatment": "uma identidade compartilhada com dois perfis de checkout"
   186:     },
   187:     {"canonical_identity": "ent_itp", "checkouts": ["ent_itp"], "treatment": "candidato"},
   188:     {"canonical_identity": "itp", "checkouts": ["itp"], "treatment": "candidato"},
   189:     {"canonical_identity": "itp-cli-tools", "checkouts": ["itp-cli-tools"], "treatment": "candidato a classificar"},
   190:     {"canonical_identity": "itp-external", "checkouts": ["itp-external"], "treatment": "candidato com proveniência a explicitar"},
   191:     {"canonical_identity": "makeover", "checkouts": ["makeover"], "treatment": "candidato a classificar"},
   192:     {"canonical_identity": "pyitp", "checkouts": ["pyitp"], "treatment": "candidato"},
   193:     {"canonical_identity": "sai_itp", "checkouts": ["sai_itp"], "treatment": "candidato"},
   194:     {"canonical_identity": "templates", "checkouts": ["templates"], "treatment": "candidato a classificar"},
   195:     {"canonical_identity": "tupi", "checkouts": ["tupi"], "treatment": "candidato"},
   196:     {"canonical_identity": "uitp_indexer", "checkouts": ["uitp_indexer"], "treatment": "candidato"},
   197:     {"canonical_identity": "xtplib_c", "checkouts": ["xtplib_c"], "treatment": "candidato"}
   198:   ],
   199:   "excluded checkout rules": [
   200:     "Qualquer entrada com sufixo _worktree é duplicata auxiliar e não incrementa o denominador.",
   201:     "O contêiner worktrees/ e todos os seus descendentes são auxiliares e não incrementam o denominador.",
   202:     "A coincidência de project identity entre checkouts não cria uma nova biblioteca, mesmo sem sufixo _worktree."
   203:   ],
   204:   "terms to avoid": [
   205:     "pátio",
   206:     "pátio de segmentos",
   207:     "pipeline",
   208:     "quality gate",
   209:     "checkpoint",
   210:     "feedback",
   211:     "iteration",
   212:     "bible"
   213:   ],
   214:   "instantiation table rows": [
   215:     "Library identity",
   216:     "Project root commit",
   217:     "Checkout profile",
   218:     "Eligibility",
   219:     "Exclusion reason",
   220:     "Source paths",
   221:     "Public headers",
   222:     "Build artifacts",
   223:     "Internal modules",
   224:     "External dependencies",
   225:     "Ownership model",
   226:     "State model"
   227:   ],
   228:   "mandatory sections": [
   229:     "Identity and coverage",
   230:     "Layers and responsibilities",
   231:     "Public API",
   232:     "Internal modules",
   233:     "Dependencies",
   234:     "Ownership and lifetime",
   235:     "State and concurrency",
   236:     "Coupling and invariants",
   237:     "Evidence and limitations"
   238:   ],
   239:   "role card fields": [
   240:     "Decides",
   241:     "Does not decide",
   242:     "Inputs",
   243:     "Outputs",
   244:     "Exit gate",
   245:     "Notes it emits",
   246:     "Code-conversion degree"
   247:   ],
   248:   "origin labels": ["[method]", "[brief]", "[hypothesis]"],
   249:   "method components": [
   250:     "artifact graph",
   251:     "role card",
   252:     "contract",
   253:     "gate",
   254:     "note",
   255:     "canon",
   256:     "validator",
   257:     "independent review",
   258:     "instrument",
   259:     "stopping criterion",
   260:     "gate sensitivity test"
   261:   ],
   262:   "prior-statement triggers": [
   263:     "reference case",
   264:     "reference-case",
   265:     "prior instance",
   266:     "of the case",
   267:     "the executed instance"
   268:   ],
   269:   "efficacy triggers": [
   270:     "pays off",
   271:     "pays for itself",
   272:     "the method found",
   273:     "the method caught",
   274:     "the method prevented",
   275:     "would have caught",
   276:     "would have been caught",
   277:     "found the blocker",
   278:     "found the error",
   279:     "the method prevents",
   280:     "the method finds",
   281:     "the method catches",
   282:     "the gates caught",
   283:     "the gate caught",
   284:     "the validator found",
   285:     "the review found",
   286:     "err less",
   287:     "the only way",
   288:     "observed in practice",
   289:     "every rule below was born",
   290:     "none was"
   291:   ],
   292:   "documents outside the artifact list": [
   293:     "01-sources-of-truth.md",
   294:     "07-rubric.md",
   295:     "lessons.md",
   296:     "08-validator/*.md"
   297:   ],
   298:   "recorded facts": []
   299: }
````


## Célula/contrato/papel — 03-artifacts.json

**FONTE INTEGRAL:** `/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/baseline-v1/cell/03-artifacts.json`  
**SHA-256:** `082d1d4dca5e8acd90b7cbe303d9356f446496ddca3a59319fb06c8da7d2b7b7`  
Prefixos `linha:` acrescentados; nenhuma linha da fonte foi omitida.

````json
     1: [
     2:   {
     3:     "name": "cell-brief",
     4:     "owner": "integrator",
     5:     "paths": ["00-brief.md"],
     6:     "depends_on": [],
     7:     "schema": null,
     8:     "command": null,
     9:     "gates": ["p-terms", "p-canon-link", "p-anonymity", "p-form", "p-efficacy-mark"],
    10:     "resource": "agent",
    11:     "proposed": false
    12:   },
    13:   {
    14:     "name": "cell-canon",
    15:     "owner": "integrator",
    16:     "paths": ["02-canon.json"],
    17:     "depends_on": ["cell-brief"],
    18:     "schema": "05-contracts/02-canon.schema.json",
    19:     "command": null,
    20:     "gates": ["p-contract-shape"],
    21:     "resource": "agent",
    22:     "proposed": false
    23:   },
    24:   {
    25:     "name": "cell-artifacts",
    26:     "owner": "integrator",
    27:     "paths": ["03-artifacts.json"],
    28:     "depends_on": ["cell-canon"],
    29:     "schema": null,
    30:     "command": null,
    31:     "gates": ["p-references", "p-contract-shape", "p-declared"],
    32:     "resource": "agent",
    33:     "proposed": false
    34:   },
    35:   {
    36:     "name": "cell-cards",
    37:     "owner": "integrator",
    38:     "paths": ["04-roles/*.md"],
    39:     "depends_on": ["cell-artifacts", "cell-canon"],
    40:     "schema": null,
    41:     "command": null,
    42:     "gates": ["p-card", "p-references", "p-canon-link", "p-terms", "p-form"],
    43:     "resource": "agent",
    44:     "proposed": false
    45:   },
    46:   {
    47:     "name": "cell-gates",
    48:     "owner": "evidence-verifier",
    49:     "paths": ["06-gates.md"],
    50:     "depends_on": ["cell-artifacts", "cell-canon", "cell-cards"],
    51:     "schema": null,
    52:     "command": null,
    53:     "gates": ["p-limit", "p-references", "p-canon-link", "p-terms", "p-form", "p-frozen-rubric"],
    54:     "resource": "agent",
    55:     "proposed": false
    56:   },
    57:   {
    58:     "name": "cell-contracts",
    59:     "owner": "evidence-verifier",
    60:     "paths": ["05-contracts/*.schema.json"],
    61:     "depends_on": ["cell-artifacts", "cell-canon"],
    62:     "schema": null,
    63:     "command": null,
    64:     "gates": ["p-contract-shape"],
    65:     "resource": "agent",
    66:     "proposed": false
    67:   },
    68:   {
    69:     "name": "cell-engine",
    70:     "owner": "integrator",
    71:     "paths": ["09-engine/*.md"],
    72:     "depends_on": ["cell-artifacts", "cell-contracts", "cell-gates"],
    73:     "schema": null,
    74:     "command": null,
    75:     "gates": ["p-canon-link", "p-terms", "p-form"],
    76:     "resource": "agent",
    77:     "proposed": false
    78:   },
    79:   {
    80:     "name": "instrument-validator",
    81:     "owner": "evidence-verifier",
    82:     "paths": ["08-validator/validator.py", "08-validator/sensitivity.py", "08-validator/perturbation_set.py"],
    83:     "depends_on": ["cell-canon", "cell-gates", "cell-engine"],
    84:     "schema": null,
    85:     "command": null,
    86:     "gates": ["p-sensitivity"],
    87:     "resource": "code",
    88:     "proposed": false
    89:   },
    90:   {
    91:     "name": "owner-decisions",
    92:     "owner": "owner",
    93:     "paths": ["state/owner-decisions.jsonl"],
    94:     "depends_on": ["cell-brief"],
    95:     "schema": "05-contracts/owner-decisions.schema.json",
    96:     "command": null,
    97:     "gates": ["p-contract-shape"],
    98:     "resource": "human",
    99:     "proposed": false
   100:   },
   101:   {
   102:     "name": "round-record",
   103:     "owner": "evidence-verifier",
   104:     "paths": ["state/round-record.jsonl"],
   105:     "depends_on": ["cell-gates", "owner-decisions"],
   106:     "schema": "05-contracts/round-record.schema.json",
   107:     "command": null,
   108:     "gates": ["p-contract-shape"],
   109:     "resource": "agent",
   110:     "proposed": false
   111:   },
   112:   {
   113:     "name": "registry",
   114:     "owner": "evidence-verifier",
   115:     "paths": ["priors.json"],
   116:     "depends_on": ["cell-canon"],
   117:     "schema": "05-contracts/registry.schema.json",
   118:     "command": null,
   119:     "gates": ["p-contract-shape"],
   120:     "resource": "agent",
   121:     "proposed": false
   122:   },
   123:   {
   124:     "name": "library-inventory",
   125:     "owner": "inventory-cartographer",
   126:     "paths": ["../mapeamento/{version}/inventario/bibliotecas.json"],
   127:     "depends_on": ["owner-decisions"],
   128:     "schema": "05-contracts/library-inventory.schema.json",
   129:     "command": null,
   130:     "gates": ["d-coverage", "d-citation-resolution", "d-schema-validation"],
   131:     "resource": "agent",
   132:     "proposed": true
   133:   },
   134:   {
   135:     "name": "inventory-report",
   136:     "owner": "inventory-cartographer",
   137:     "paths": ["../mapeamento/{version}/inventario/README.md"],
   138:     "depends_on": ["library-inventory"],
   139:     "schema": null,
   140:     "command": null,
   141:     "gates": ["d-citation-resolution", "p-terms", "p-canon-link", "p-form"],
   142:     "resource": "agent",
   143:     "proposed": true
   144:   },
   145:   {
   146:     "name": "library-maps",
   147:     "owner": "library-mapper",
   148:     "paths": ["../mapeamento/{version}/bibliotecas/*.map.json"],
   149:     "depends_on": ["library-inventory"],
   150:     "schema": "05-contracts/library-map.schema.json",
   151:     "command": null,
   152:     "gates": ["d-coverage", "d-citation-resolution", "d-schema-validation"],
   153:     "resource": "agent",
   154:     "proposed": true
   155:   },
   156:   {
   157:     "name": "library-map-guides",
   158:     "owner": "library-mapper",
   159:     "paths": ["../mapeamento/{version}/bibliotecas/*.md"],
   160:     "depends_on": ["library-maps"],
   161:     "schema": null,
   162:     "command": null,
   163:     "gates": ["d-citation-resolution", "p-terms", "p-canon-link", "p-form"],
   164:     "resource": "agent",
   165:     "proposed": true
   166:   },
   167:   {
   168:     "name": "public-api-catalog",
   169:     "owner": "library-mapper",
   170:     "paths": ["../mapeamento/{version}/apis/public-apis.json"],
   171:     "depends_on": ["library-maps"],
   172:     "schema": "05-contracts/public-api-catalog.schema.json",
   173:     "command": null,
   174:     "gates": ["d-citation-resolution", "d-schema-validation"],
   175:     "resource": "agent",
   176:     "proposed": true
   177:   },
   178:   {
   179:     "name": "state-ownership-analysis",
   180:     "owner": "library-mapper",
   181:     "paths": ["../mapeamento/{version}/estado/state-ownership.json"],
   182:     "depends_on": ["library-maps"],
   183:     "schema": "05-contracts/state-ownership.schema.json",
   184:     "command": null,
   185:     "gates": ["d-citation-resolution", "d-schema-validation"],
   186:     "resource": "agent",
   187:     "proposed": true
   188:   },
   189:   {
   190:     "name": "dependency-graph",
   191:     "owner": "dependency-analyst",
   192:     "paths": ["../mapeamento/{version}/dependencias/dependency-graph.json"],
   193:     "depends_on": ["library-inventory", "library-maps", "public-api-catalog"],
   194:     "schema": "05-contracts/dependency-graph.schema.json",
   195:     "command": null,
   196:     "gates": ["d-dependency-evidence", "d-citation-resolution", "d-schema-validation"],
   197:     "resource": "agent",
   198:     "proposed": true
   199:   },
   200:   {
   201:     "name": "architecture-diagrams",
   202:     "owner": "integrator",
   203:     "paths": ["../mapeamento/{version}/diagramas/camadas.mmd", "../mapeamento/{version}/diagramas/dependencias.mmd", "../mapeamento/{version}/diagramas/camadas.svg", "../mapeamento/{version}/diagramas/dependencias.svg"],
   204:     "depends_on": ["dependency-graph", "library-maps"],
   205:     "schema": null,
   206:     "command": null,
   207:     "gates": ["d-diagram-consistency"],
   208:     "resource": "agent",
   209:     "proposed": true
   210:   },
   211:   {
   212:     "name": "consolidated-map",
   213:     "owner": "integrator",
   214:     "paths": ["../mapeamento/{version}/consolidado/index.md", "../mapeamento/{version}/consolidado/acoplamento.md"],
   215:     "depends_on": ["library-inventory", "library-map-guides", "public-api-catalog", "state-ownership-analysis", "dependency-graph", "architecture-diagrams"],
   216:     "schema": null,
   217:     "command": null,
   218:     "gates": ["d-citation-resolution", "p-terms", "p-canon-link", "p-form"],
   219:     "resource": "agent",
   220:     "proposed": true
   221:   },
   222:   {
   223:     "name": "evidence-report",
   224:     "owner": "evidence-verifier",
   225:     "paths": ["../mapeamento/{version}/evidencias/evidence-report.json"],
   226:     "depends_on": ["library-inventory", "library-maps", "public-api-catalog", "state-ownership-analysis", "dependency-graph", "consolidated-map"],
   227:     "schema": "05-contracts/evidence-report.schema.json",
   228:     "command": null,
   229:     "gates": ["d-citation-resolution", "d-schema-validation"],
   230:     "resource": "agent",
   231:     "proposed": true
   232:   },
   233:   {
   234:     "name": "evidence-guide",
   235:     "owner": "evidence-verifier",
   236:     "paths": ["../mapeamento/{version}/evidencias/README.md"],
   237:     "depends_on": ["evidence-report"],
   238:     "schema": null,
   239:     "command": null,
   240:     "gates": ["d-citation-resolution", "p-terms", "p-canon-link", "p-form"],
   241:     "resource": "agent",
   242:     "proposed": true
   243:   },
   244:   {
   245:     "name": "evidence-results",
   246:     "owner": "evidence-verifier",
   247:     "paths": ["../mapeamento/{version}/checks/citation-resolution.json", "../mapeamento/{version}/checks/coverage.json", "../mapeamento/{version}/checks/dependency-evidence.json", "../mapeamento/{version}/checks/schema-validation.json", "../mapeamento/{version}/checks/diagram-consistency.json"],
   248:     "depends_on": ["evidence-report", "evidence-guide", "architecture-diagrams", "consolidated-map"],
   249:     "schema": "05-contracts/domain-result.schema.json",
   250:     "command": null,
   251:     "gates": ["p-contract-shape"],
   252:     "resource": "code",
   253:     "proposed": true
   254:   },
   255:   {
   256:     "name": "independent-review",
   257:     "owner": "independent-reviewer",
   258:     "paths": ["../mapeamento/{version}/revisao/independente.md"],
   259:     "depends_on": ["consolidated-map", "evidence-report", "evidence-results", "owner-decisions"],
   260:     "schema": null,
   261:     "command": null,
   262:     "gates": ["d-review-findings", "p-terms", "p-canon-link", "p-form", "p-frozen-rubric"],
   263:     "resource": "agent",
   264:     "proposed": true
   265:   },
   266:   {
   267:     "name": "open-notes",
   268:     "owner": "independent-reviewer",
   269:     "paths": ["open-notes.json"],
   270:     "depends_on": ["independent-review"],
   271:     "schema": "05-contracts/notes.schema.json",
   272:     "command": null,
   273:     "gates": ["p-notes", "p-contract-shape", "d-review-findings"],
   274:     "resource": "agent",
   275:     "proposed": false
   276:   },
   277:   {
   278:     "name": "notes-status",
   279:     "owner": "evidence-verifier",
   280:     "paths": ["state/notes-status.jsonl"],
   281:     "depends_on": ["open-notes"],
   282:     "schema": "05-contracts/notes-status.schema.json",
   283:     "command": null,
   284:     "gates": ["p-notes", "p-contract-shape"],
   285:     "resource": "agent",
   286:     "proposed": false
   287:   },
   288:   {
   289:     "name": "review-result",
   290:     "owner": "evidence-verifier",
   291:     "paths": ["../mapeamento/{version}/checks/review-findings.json"],
   292:     "depends_on": ["independent-review", "open-notes", "notes-status", "owner-decisions"],
   293:     "schema": "05-contracts/domain-result.schema.json",
   294:     "command": null,
   295:     "gates": ["p-contract-shape"],
   296:     "resource": "code",
   297:     "proposed": true
   298:   },
   299:   {
   300:     "name": "assembly-manifest",
   301:     "owner": "integrator",
   302:     "paths": ["../mapeamento/{version}/assembly-manifest.json"],
   303:     "depends_on": ["consolidated-map", "evidence-results"],
   304:     "schema": "05-contracts/assembly-manifest.schema.json",
   305:     "command": null,
   306:     "gates": ["d-schema-validation", "p-contract-shape"],
   307:     "resource": "agent",
   308:     "proposed": true
   309:   },
   310:   {
   311:     "name": "acceptance-record",
   312:     "owner": "owner",
   313:     "paths": ["../mapeamento/{version}/owner/acceptance.json"],
   314:     "depends_on": ["owner-decisions", "library-inventory", "consolidated-map", "evidence-results", "assembly-manifest", "independent-review", "review-result"],
   315:     "schema": "05-contracts/acceptance-record.schema.json",
   316:     "command": null,
   317:     "gates": ["d-schema-validation"],
   318:     "resource": "human",
   319:     "proposed": true
   320:   }
   321: ]
````


## Célula/contrato/papel — 06-gates.md

**FONTE INTEGRAL:** `/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/baseline-v1/cell/06-gates.md`  
**SHA-256:** `018b8ddbb1d2d415c19a563260cc07aa347e90bc249b272f31783ee0748e2c6a`  
Prefixos `linha:` acrescentados; nenhuma linha da fonte foi omitida.

````markdown
     1: # Gates: mapeamento profundo de arquitetura
     2: 
     3: Canon: [02-canon.json](02-canon.json)
     4: 
     5: A tabela atribui cada gate aos mesmos artefatos de `03-artifacts.json`. Resultados `d-*` são emitidos pelos checkers da célula sob `../mapeamento/{version}/checks/`, convertidos pelo `version-label` atual. Sem resultado, o validador mantém a gate pendente; isso não é aprovação.
     6: 
     7: | Gate | Artifact | Magnitude | Limit | Justification |
     8: | --- | --- | --- | --- | --- |
     9: | `p-terms` | `cell-brief`, `cell-cards`, `cell-gates`, `cell-engine`, `inventory-report`, `library-map-guides`, `consolidated-map`, `evidence-guide`, `independent-review` | ocorrências de termos proibidos fora de código e links | 0 | [brief] jargão canônico evita traduções caseiras e deriva entre todos os papéis participantes |
    10: | `p-canon-link` | `cell-brief`, `cell-cards`, `cell-gates`, `cell-engine`, `inventory-report`, `library-map-guides`, `consolidated-map`, `evidence-guide`, `independent-review` | links canônicos resolvidos e não resolvidos | ≥ 1 resolved, 0 unresolved | [method] cada documento deve localizar suas definições sem transportar caminhos absolutos ou referências quebradas |
    11: | `p-anonymity` | `cell-brief` | caminhos absolutos, datas, máquinas e identificadores proibidos | 0 | [method] documentos reproduzíveis não devem prender o desenho a uma máquina ou autoria específica |
    12: | `p-form` | `cell-brief`, `cell-cards`, `cell-gates`, `cell-engine`, `inventory-report`, `library-map-guides`, `consolidated-map`, `evidence-guide`, `independent-review` | tags HTML e blocos fenced sem indicação text | 0 | [method] Markdown simples reduz ambiguidades estruturais e mantém a leitura uniforme entre artefatos |
    13: | `p-efficacy-mark` | `cell-brief` | alegações de eficácia sem evidência ou hipótese marcada | 0 | [method] uma promessa sobre o método exige evidência verificável ou hipótese explícita antes da produção |
    14: | `p-card` | `cell-cards` | campos ausentes e placeholders nos sete campos | 0 | [method] os sete campos tornam decisões, fronteiras e responsabilidades de cada papel verificáveis |
    15: | `p-references` | `cell-artifacts`, `cell-cards`, `cell-gates` | owners inválidos, dependências ausentes, ciclos e divergências do mapa | 0 | [method] referências soltas e ciclos impedem a montagem reproduzível e roteamento correto das notas |
    16: | `p-limit` | `cell-gates` | linhas com campo vazio, label ausente ou fewer than 6 words | 0 | [method] toda magnitude precisa de limite explicado por pelo menos seis palavras com origem |
    17: | `p-contract-shape` | `cell-canon`, `cell-artifacts`, `cell-contracts`, `owner-decisions`, `round-record`, `registry`, `evidence-results`, `open-notes`, `notes-status`, `review-result`, `assembly-manifest` | violações de schema, keywords não suportadas e ledgers inválidos | 0 | [method] contratos devem aceitar somente dados não ambíguos antes que trabalho especializado seja consumido |
    18: | `p-declared` | `cell-artifacts` | paths ausentes, documentos não mapeados e arquivos compartilhados | 0 | [method] artefatos não declarados escapam das gates e documentos compartilhados perdem um único owner |
    19: | `p-frozen-rubric` | `cell-gates`, `independent-review` | igualdade do sha256 da rubrica atual e congelada | equal | [method] mudanças posteriores na rubrica impediriam comparação mecânica entre revisões e rodadas |
    20: | `p-sensitivity` | `instrument-validator` | cobertura por gate e pares, perturbagens perdidas e ruidosas | every gate covered, ≥ 25 % of pairs, 0 missed, 0 noisy | [method] uma gate deve rejeitar defeito conhecido sem alterar resultados não relacionados antes de sustentar qualquer aceite |
    21: | `p-notes` | `open-notes`, `notes-status` | notas inválidas, não rastreadas e high/blocking desprotegidas | 0 invalid | [method] toda pendência precisa de destino, evidência, estado e decisão humana quando afeta requisitos não negociáveis |
    22: | `d-citation-resolution` | `library-inventory`, `inventory-report`, `library-maps`, `library-map-guides`, `public-api-catalog`, `state-ownership-analysis`, `dependency-graph`, `consolidated-map`, `evidence-report`, `evidence-guide` | percentual de citações resolvidas e claims sem evidência | 100 % resolved; 0 unreferenced structural claims | [brief] toda alegação arquitetural deve ser reaberta no arquivo e símbolo correto pelo verificador independente |
    23: | `d-coverage` | `library-inventory`, `library-maps` | percentual de alvos elegíveis mapeados ou legitimamente excluídos | 100 % accounted; 0 unexplained eligible target | [brief] cobertura completa exige denominador deduplicado e exclusões explícitas aceitas pelo owner |
    24: | `d-schema-validation` | `library-inventory`, `library-maps`, `public-api-catalog`, `state-ownership-analysis`, `dependency-graph`, `evidence-report`, `assembly-manifest`, `acceptance-record` | documentos e campos desconhecidos inválidos por schema | 0 invalid documents; 0 unknown fields | [method] schemas fechados impedem que ambiguidades ou campos acidentais atravessem as fronteiras entre papéis |
    25: | `d-dependency-evidence` | `dependency-graph` | arestas sem evidência ou com direção inválida | 0 unsupported edges; 0 reversed edges | [brief] uma dependência só existe com evidência include/link/symbol e direção consumer para provider |
    26: | `d-diagram-consistency` | `architecture-diagrams` | ids divergentes e imagens stale frente ao grafo | 0 divergent ids; 0 stale images | [hypothesis] diagramas reproduzíveis devem representar exatamente os mesmos nós e arestas estruturados |
    27: | `d-review-findings` | `independent-review`, `open-notes` | notas altas ou bloqueantes abertas sem cobertura humana | 0 uncovered open high/blocking notes | [brief] notas graves só podem permanecer abertas com aceite explícito e rastreável do owner |
    28: 
    29: ## Leitura operacional das gates de domínio
    30: 
    31: ### `d-citation-resolution`
    32: 
    33: O checker percorre `evidence_refs`, recusa claim estrutural sem pelo menos uma referência, resolve cada `citation` no checkout e commit declarados, exige path relativo existente e linha inteira dentro do arquivo. Quando `symbol` não é null, procura sua declaração ou ocorrência contextual na região indicada; não aceita simples coincidência em comentário de outro módulo. O relatório conserva falhas e pendentes e grava sha256 de todos os inputs exigidos pela linha da gate. Mutante de sensibilidade planejado: alterar somente o número de uma linha existente para fora do arquivo e exigir `fail`.
    34: 
    35: ### `d-coverage`
    36: 
    37: O denominador usa project identity elegível e descarta duplicatas conforme `02-canon.json`, sem contar checkouts como bibliotecas. Um alvo é accounted somente com mapa válido ou exclusão automática documentada de worktree/não-biblioteca; exclusão de biblioteca elegível exige `production-exclusions` decidida e referência correspondente. O checker confronta `map_path` com arquivos reais e publica denominador, mapeados, cada classe de exclusão e desconhecidos. Mutante planejado: remover o mapa de um alvo elegível sem decisão e exigir `fail`.
    38: 
    39: ### `d-schema-validation`
    40: 
    41: O checker valida cada JSON contra o contrato da sua `schema` no artefact graph, sem atualizar o conteúdo para fazê-lo passar. Também verifica campos desconhecidos recursivamente, enums, padrões e campos obrigatórios; relações entre artefatos ficam nas gates especializadas. A suíte de contratos prova um exemplo válido, um exemplo ambíguo inválido e um campo desconhecido por schema. Mutante de domínio planejado: acrescentar um campo desconhecido e exigir `fail`.
    42: 
    43: ### `d-dependency-evidence`
    44: 
    45: Cada aresta precisa de `edge_id` único, consumer e provider declarados, direção consumer → provider, `kind` coerente com a evidência e pelo menos uma referência resolvida pela `d-citation-resolution`. O checker recalcula fan-in/fan-out, compara-os aos números publicados e reporta ciclos sem apagá-los; um ciclo não vira dependência sem evidência. Nome de pasta, similaridade de texto ou documento de intenção não geram aresta. Mutantes planejados: retirar `evidence_refs` e inverter consumer/provider mantendo a citação original; ambos devem falhar.
    46: 
    47: ### `d-diagram-consistency`
    48: 
    49: O integrador emite `.mmd` e `.svg` a partir da mesma ordenação topológica do grafo estruturado. O checker compara ids de nós e arestas das fontes Mermaid com os ids do grafo, rejeita posição duplicada e confirma que cada imagem foi reconstruída depois da fonte e registrada no manifest hash. A comparação não julga estética; a rubrica trata legibilidade. Mutante planejado: retirar um nó do `.mmd` sem mudar o grafo e exigir `fail`.
    50: 
    51: ### `d-review-findings`
    52: 
    53: O checker lê `open-notes`, o último estado por referência e as últimas decisões do owner. Toda nota `high` ou `blocking` aberta precisa de cobertura explícita por decisão `decided`, com referência `notes:<n>` exata, independentemente de afetar um id `nn-*`. Resultado sem nota, ledger ou decisão necessária fica `tool-failure`; correções fecham notas apenas por novas linhas append-only. Mutante planejado: manter uma nota `high` aberta sem cobertura e exigir `fail`.
    54: 
    55: ## Sensibilidade de produção
    56: 
    57: As perturbagens documentais em `08-validator/perturbations.json` cobrem toda gate builtin atribuída exceto a própria `p-sensitivity`. Cada gate `d-*` terá seu mutante executado pelo respectivo checker depois que esse checker existir e houver artefatos reais de mapeamento. Nesta etapa não existem esses resultados nem se afirma cobertura dos mutantes de domínio; sua ausência permanece bloqueio para a parada da produção, sem alterar o significado da sensibilidade documental medida agora.
    58: 
    59: ## Aceites e pendências desta etapa
    60: 
    61: Os paths `proposed` e todos os resultados `d-*` devem ficar pendentes porque a produção não começou. A ausência de forbidden list torna `p-anonymity` parcialmente pendente na metade de identificadores; somente esse id pode receber aceite de chamada. Qualquer outro pendente impede exit 0 e será reportado literalmente. O critério de parada final não aceita pendência `d-*` nem um alvo `proposed` simplesmente como condição permanente: o owner decide exceções no `acceptance-record`, e o validator continua mostrando o que não foi medido.
    62: 
    63: ### Size ranges
    64: 
    65: | Document | Minimum | Maximum |
    66: | --- | --- | --- |
````


## Célula/contrato/papel — 07-rubric.md

**FONTE INTEGRAL:** `/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/baseline-v1/cell/07-rubric.md`  
**SHA-256:** `f5b50d2dcce5bbf2a25c6fae43a166778da0f68f97f6ee860342c91142119c5f`  
Prefixos `linha:` acrescentados; nenhuma linha da fonte foi omitida.

````markdown
     1: # Rubric: mapeamento profundo de arquitetura
     2: 
     3: Canon: [02-canon.json](02-canon.json)
     4: 
     5: Congelada antes da primeira revisão; seu sha256 fica em `07-rubric.sha256`. O `independent-reviewer` usa somente os artefatos publicados, sem acesso ao raciocínio dos produtores. A rubrica foi escrita pelo lado produtor do desenho e isso deve ser registrado como `rubric_author: producer`; não se apresenta como validação independente do método neste alvo.
     6: 
     7: ## Dimensions
     8: 
     9: Cada dimensão recebe score inteiro de 1 a 5 com evidência `path:line` ou resultado de gate; scores 2 e 4 usam os limites intermediários entre as âncoras escritas.
    10: 
    11: | Dimension | What is measured | 1 | 3 | 5 |
    12: | --- | --- | --- | --- | --- |
    13: | D1 Evidência e verificabilidade | Alegações estruturais com referências válidas e símbolos corretos, distinguidos de intenções e hipóteses | fatos de código apoiados principalmente em prosa, memória ou citações não resolvidas | maioria citada, com lacunas localizadas e resíduo declarado | 100 % das alegações estruturais resolvem path e linha; símbolos conferidos; intenções separadas |
    14: | D2 Cobertura e deduplicação | Universo de bibliotecas, classes de alvo, exclusões e cobertura medida por project identity | bibliotecas ausentes sem nota ou worktrees contados como novos alvos | denominador explícito com lacunas ou classificação parcialmente justificada | 100 % dos elegíveis mapeados ou excluídos por regra/owner; checkouts e desconhecidos quantificados |
    15: | D3 Dependências e direção | Arestas consumer → provider por include/link/symbol, escopo internal/external, fan-in/fan-out e ciclos | arestas inferidas por pasta ou prosa, sem evidência ou direção | arestas centrais evidenciadas, com cobertura ou contagens incompletas | toda aresta tem evidência compatível; contagens recalculadas; camadas e ciclos coerentes com o grafo |
    16: | D4 Clareza e canon | Navegação, prosa pt-BR, jargão inglês, posição dos artefatos e distinção record/trace/partition/segment | traduções caseiras ou vocabulário que impede localizar entidades | navegação utilizável, com inconsistências locais de termo ou posição | posição única por artefato; links funcionais; nenhum termo proibido; glossário aplicado consistentemente |
    17: | D5 Consistência interna | Correspondência entre inventário, mapas, catálogo, estado, grafo e resultados medidos | identidades, APIs ou contagens contraditórias entre artefatos | inconsistências locais sem mudar a arquitetura principal | schemas válidos; referências cruzadas e hashes coerentes; nenhuma contradição conhecida sem nota |
    18: | D6 Acoplamento e diagramas | Ownership, state, pontos de acoplamento e diagramas reproduzíveis que representam o grafo | ownership presumido e diagramas decorativos, incompletos ou divergentes | ownership e acoplamento principais evidenciados, com alguma ambiguidade residual | lifetimes e estados rastreáveis; acoplamento comprovado; Mermaid e imagens contêm exatamente os ids estruturados |
    19: | D7 Revisão e reprodução | Separação do revisor, rubrica aplicada, instrumentos executados e resultado determinístico | produtor revisa o próprio texto ou resultados são redigidos sem execução | revisão separada por sessão da mesma família, com instrumentos e limites declarados | revisor não produtor aplica rubrica intacta; resultados reproduzíveis, pendências honestas e relação de família explicitada |
    20: 
    21: ## Finding severity
    22: 
    23: | Severity | When |
    24: | --- | --- |
    25: | `blocking` | fato estrutural inventado; citação sistematicamente inválida; biblioteca ausente do denominador; dependência central sem evidência; resultado simulado; diagrama contraditório com o grafo; rubrica alterada |
    26: | `high` | lacuna que impede navegação ou revisão; cobertura incompleta; schema violado; dependência sem comprovação localizada; ownership central ambíguo; nota alta aberta sem owner acceptance |
    27: | `medium` | imprecisão de escopo ou evidência que não muda a arquitetura principal; diagrama pouco legível; inconsistência de referência cruzada local |
    28: | `low` | estilo, redundância ou legibilidade local sem alterar fatos, contratos ou navegação |
    29: 
    30: ## Verdict rule
    31: 
    32: Mecânica, aplicada aos scores e às notas após todas as gates disponíveis:
    33: 
    34: ```text
    35: if any blocking finding exists or any dimension scores <= 2:
    36:     verdict = rejected
    37: else if no high finding exists and every dimension scores >= 4:
    38:     verdict = accepted
    39: else:
    40:     verdict = accepted with conditions
    41: ```
    42: 
    43: `accepted with conditions` exige lista de notas e decisão explícita do owner antes do stop. Score ou confiança do modelo não substitui gate sem resultado; `d-*` pendente impede o aceite final mesmo quando a prosa parecer adequada.
    44: 
    45: ## Report format
    46: 
    47: 1. Veredito com regra aplicada e fatores determinantes.
    48: 2. Tabela de scores por dimensão, cada uma com evidência.
    49: 3. Findings por severidade, com artefato alvo, texto, evidência e round.
    50: 4. Verified and correct: medições e leituras confirmadas.
    51: 5. Not verified: gates ausentes, código não lido, limites da cobertura e por quê.
    52: 6. Out of scope: observações que não pertencem ao mapeamento arquitetural.
    53: 7. Notes as JSON conforme `05-contracts/notes.schema.json`, mais `reviewer_relation`, family/effort e rubric hash para o round record.
````


## Célula/contrato/papel — 07-rubric.sha256

**FONTE INTEGRAL:** `/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/baseline-v1/cell/07-rubric.sha256`  
**SHA-256:** `735267b9d271cc4daae1988a36066d1b41cd2d892c50df71a7705da5490351b4`  
Prefixos `linha:` acrescentados; nenhuma linha da fonte foi omitida.

````text
     1: f5b50d2dcce5bbf2a25c6fae43a166778da0f68f97f6ee860342c91142119c5f
````


## Célula/contrato/papel — layout.json

**FONTE INTEGRAL:** `/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/baseline-v1/cell/layout.json`  
**SHA-256:** `7144c9ad08a6b6fa5e425f4202a70c356a9ecb4530f979a7602adf6b482c73dc`  
Prefixos `linha:` acrescentados; nenhuma linha da fonte foi omitida.

````json
     1: {
     2:   "version": 1,
     3:   "artifacts": {
     4:     "canon": "02-canon.json",
     5:     "artifacts": "03-artifacts.json",
     6:     "gates-and-rubric": "06-gates.md",
     7:     "roles-dir": "04-roles",
     8:     "rubric": "07-rubric.md",
     9:     "sensitivity": "08-validator/sensitivity.md",
    10:     "perturbations": "08-validator/perturbations.json",
    11:     "report": "08-validator/report.md",
    12:     "lessons": "lessons.md"
    13:   },
    14:   "gates": {
    15:     "p-terms": "builtin-json-canon",
    16:     "p-canon-link": "builtin-json-canon",
    17:     "p-anonymity": "builtin-json-canon",
    18:     "p-form": "builtin-json-canon",
    19:     "p-size": "builtin-json-canon",
    20:     "p-table": "builtin-json-canon",
    21:     "p-sections": "builtin-json-canon",
    22:     "p-card": "builtin-json-canon",
    23:     "p-limit": "builtin-json-canon",
    24:     "p-references": "builtin-json-canon",
    25:     "p-prior": "builtin-json-canon",
    26:     "p-prior-mark": "builtin-json-canon",
    27:     "p-prior-pin": "builtin-json-canon",
    28:     "p-contract-shape": "builtin-json-canon",
    29:     "p-recipe": "builtin-json-canon",
    30:     "p-components": "builtin-json-canon",
    31:     "p-efficacy-mark": "builtin-json-canon"
    32:   },
    33:   "registry": "priors.json",
    34:   "version-label": "v1",
    35:   "domain-results": [
    36:     "../mapeamento/v1/checks/citation-resolution.json",
    37:     "../mapeamento/v1/checks/coverage.json",
    38:     "../mapeamento/v1/checks/dependency-evidence.json",
    39:     "../mapeamento/v1/checks/schema-validation.json",
    40:     "../mapeamento/v1/checks/diagram-consistency.json",
    41:     "../mapeamento/v1/checks/review-findings.json"
    42:   ]
    43: }
````


## Célula/contrato/papel — lessons.md

**FONTE INTEGRAL:** `/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/baseline-v1/cell/lessons.md`  
**SHA-256:** `dcd989f45f5168226edf42e87df148a2b7c4cb94532d972f901b5155211f72f3`  
Prefixos `linha:` acrescentados; nenhuma linha da fonte foi omitida.

````markdown
     1: # Lessons: mapeamento profundo de arquitetura
     2: 
     3: Canon: [02-canon.json](02-canon.json)
     4: 
     5: Nenhuma rodada de produção ou revisão foi executada. Novas ocorrências entram aqui somente appended, com o defeito observado, a causa e a regra de código, contrato ou gate que o passa a impedir.
     6: 
     7: ## Design notes
     8: 
     9: - A deduplicação usa project identity e não apenas o sufixo do diretório, porque checkouts distintos podem compartilhar o commit-raiz sem serem nomeados como worktree.
    10: - Resultados `d-*` não são simulados: enquanto o mapeamento não existe, seus resultados permanecem pendentes.
    11: - Revisor S/high em sessão separada é descrito como separação fraca; a família externa permanece uma decisão do owner.
````


## Célula/contrato/papel — priors.json

**FONTE INTEGRAL:** `/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/baseline-v1/cell/priors.json`  
**SHA-256:** `844c28124889f360fd781efd2a2d950a8c1780c687521da2a68994dd4628ca96`  
Prefixos `linha:` acrescentados; nenhuma linha da fonte foi omitida.

````json
     1: {
     2:   "instances": []
     3: }
````


## Célula/contrato/papel — 04-roles/dependency-analyst.md

**FONTE INTEGRAL:** `/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/baseline-v1/cell/04-roles/dependency-analyst.md`  
**SHA-256:** `e4649657dbc9b4425410da6ab3721e79f53e949d3a027d7596264c8128354b7a`  
Prefixos `linha:` acrescentados; nenhuma linha da fonte foi omitida.

````markdown
     1: # Role card: dependency-analyst
     2: 
     3: Canon: [02-canon.json](../02-canon.json)
     4: 
     5: **Decides:**
     6: 
     7: - Classifica cada dependency edge por kind include/link/symbol e scope internal/external, sempre consumer → provider.
     8: - Calcula fan-in/fan-out, propõe camadas derivadas do grafo e reporta ciclos sem apagá-los da análise.
     9: 
    10: **Does not decide:**
    11: 
    12: - Não cria aresta por nome de diretório ou semelhança de nome.
    13: - Não reinterpreta dependência de build como frequência de execução ou caso de uso medido.
    14: 
    15: **Inputs:**
    16: 
    17: - `library-inventory`, `library-maps`, `public-api-catalog`, includes, definições/referências e regras de link.
    18: - Checkouts canônicos e manifests resolvidos pela evidência.
    19: 
    20: **Outputs:**
    21: 
    22: - `dependency-graph`: nós, arestas evidenciadas, camadas, fan-in/fan-out e ciclos.
    23: - Notas de incerteza when include ou símbolo não resolve um provider inequívoco.
    24: 
    25: **Exit gate:**
    26: 
    27: - `d-dependency-evidence`, `d-citation-resolution` e `d-schema-validation`.
    28: 
    29: **Notes it emits:**
    30: 
    31: - Nota `high` to `dependency-graph` para aresta ambígua, incompleta ou ciclo sem explicação.
    32: - Nota `high` to `library-maps` quando um nó declarado no mapa não puder ser identificado no inventário.
    33: 
    34: **Code-conversion degree:**
    35: 
    36: - Partial under gate: parsers e contagens são mecânicos; resolução de camadas e ciclos exige leitura contextual. Executor: S/high, família S com effort high.
````


## Célula/contrato/papel — 04-roles/evidence-verifier.md

**FONTE INTEGRAL:** `/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/baseline-v1/cell/04-roles/evidence-verifier.md`  
**SHA-256:** `554b1effed9d33d095451ff62ab72eeac2cb063bbf0023a0000bc24bdafe5484`  
Prefixos `linha:` acrescentados; nenhuma linha da fonte foi omitida.

````markdown
     1: # Role card: evidence-verifier
     2: 
     3: Canon: [02-canon.json](../02-canon.json)
     4: 
     5: **Decides:**
     6: 
     7: - Confere mecanicamente sintaxe e resolução de citações, existência do path, linha no arquivo e presença do símbolo na região citada.
     8: - Executa checkers de schema, cobertura, arestas, diagramas e notas; recusa resultado sem sha256 ou com input stale.
     9: - Distingue defect no artefato de falha do instrumento e encaminha falso positivo para correção com fixture mínima.
    10: 
    11: **Does not decide:**
    12: 
    13: - Não reescreve o mapa para fazê-lo passar nem aceita explicação do produtor como prova.
    14: - Não relaxa limite, declara owner acceptance ou substitui a revisão independente.
    15: 
    16: **Inputs:**
    17: 
    18: - Todos os artefatos estruturados e prosa de `consolidated-map`, contratos, gates, fontes e builds referenciados.
    19: - `open-notes`, `notes-status`, `owner-decisions`, rubrica e resultados de domínio.
    20: 
    21: **Outputs:**
    22: 
    23: - `evidence-report`, `evidence-guide`, `evidence-results` e `review-result`, todos com inputs e hashes.
    24: - Notas roteadas ao artefato onde o defeito nasceu e estado mecânico das gates.
    25: 
    26: **Exit gate:**
    27: 
    28: - `d-citation-resolution`, `d-schema-validation`, `d-dependency-evidence`, `d-diagram-consistency`, `d-review-findings`, `p-notes` e `p-contract-shape`.
    29: 
    30: **Notes it emits:**
    31: 
    32: - Nota `blocking` to `evidence-results` para checker quebrado ou resultado sem proveniência.
    33: - Nota `high` to `library-maps`, to `dependency-graph`, to `consolidated-map` ou to `evidence-report` quando a respectiva evidência falha.
    34: 
    35: **Code-conversion degree:**
    36: 
    37: - Converted: este papel tem a maior code-conversion; checkers determinísticos medem e emitem resultados, e S/high só examina exceções e falsos positivos. Executor: S/high mais código da célula, família S com effort high.
````


## Célula/contrato/papel — 04-roles/independent-reviewer.md

**FONTE INTEGRAL:** `/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/baseline-v1/cell/04-roles/independent-reviewer.md`  
**SHA-256:** `72016591f0e80f63e084128cd3128eb70d5961996999fae7e2a32e249bfe3700`  
Prefixos `linha:` acrescentados; nenhuma linha da fonte foi omitida.

````markdown
     1: # Role card: independent-reviewer
     2: 
     3: Canon: [02-canon.json](../02-canon.json)
     4: 
     5: **Decides:**
     6: 
     7: - Aplica somente `07-rubric.md` congelada, atribui scores ancorados, severidades e o veredito mecânico.
     8: - Emite notas ao artefato de origem e separa o verificado, o não verificado e o fora de escopo.
     9: 
    10: **Does not decide:**
    11: 
    12: - Não produz nem corrige mapas, inventário, arestas, diagramas ou resultados de evidência.
    13: - Não consulta raciocínio dos produtores, altera a rubrica, aceita pendências pelo owner ou declara independência forte quando a família é a mesma.
    14: 
    15: **Inputs:**
    16: 
    17: - `consolidated-map`, `evidence-report`, `evidence-results`, `owner-decisions` e `07-rubric.md`.
    18: - Somente os artefatos publicados e sua evidência; nenhuma cadeia de pensamento dos produtores.
    19: 
    20: **Outputs:**
    21: 
    22: - `independent-review` com scores, evidências e veredito mecânico.
    23: - `open-notes`, com alvo, severidade, origem, evidência e round por finding.
    24: 
    25: **Exit gate:**
    26: 
    27: - `d-review-findings`, `p-frozen-rubric`, `p-terms`, `p-canon-link` e `p-form`.
    28: 
    29: **Notes it emits:**
    30: 
    31: - Nota `high` to `library-maps`, to `dependency-graph`, to `consolidated-map` ou to `evidence-report` para qualquer dimensão abaixo de quatro.
    32: - Nota `blocking` to `independent-review` para fato inventado, rubrica quebrada ou defeito que inviabilize o uso do mapa.
    33: 
    34: **Code-conversion degree:**
    35: 
    36: - Contract and gate only: o julgamento fica inteiro sob rubrica congelada. Executor: S/high em sessão separada, família S com effort high; revisor da mesma família é separação fraca, e reviewer de outra família permanece decisão aberta do owner sem mudar a equipe Sabia solicitada.
````


## Célula/contrato/papel — 04-roles/integrator.md

**FONTE INTEGRAL:** `/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/baseline-v1/cell/04-roles/integrator.md`  
**SHA-256:** `6568482d6ab6eaaf982bbb6fcbcc5702e4f51a23eea739b61f4c50b7cb9db477`  
Prefixos `linha:` acrescentados; nenhuma linha da fonte foi omitida.

````markdown
     1: # Role card: integrator
     2: 
     3: Canon: [02-canon.json](../02-canon.json)
     4: 
     5: **Decides:**
     6: 
     7: - Monta o mapa consolidado por position key, resolve links entre artefatos e publica índices navegáveis na versão declarada.
     8: - Gera fontes Mermaid reproduzíveis e imagens derivadas, preservando ids do grafo estruturado.
     9: - Define a execução incremental por hashes e reconstrói somente artefatos stale.
    10: 
    11: **Does not decide:**
    12: 
    13: - Não altera evidência, denominador, arestas ou vereditos para melhorar apresentação.
    14: - Não aceita duas position keys equivalentes nem substitui o owner no aceite final.
    15: 
    16: **Inputs:**
    17: 
    18: - `library-inventory`, `library-map-guides`, `public-api-catalog`, `state-ownership-analysis`, `dependency-graph` e contratos.
    19: - Gates, canon, resultados de evidência e notas roteadas durante a correção.
    20: 
    21: **Outputs:**
    22: 
    23: - `architecture-diagrams`, `consolidated-map` e a especificação viva de `cell-engine`.
    24: - Manifest hash dos inputs, ordenação topológica e posição de cada artefato em `../mapeamento/{version}/`.
    25: 
    26: **Exit gate:**
    27: 
    28: - `d-diagram-consistency`, `d-citation-resolution`, `p-terms`, `p-canon-link` e `p-form`.
    29: 
    30: **Notes it emits:**
    31: 
    32: - Nota `high` to `consolidated-map` para posição ambígua, link incompatível ou montagem incompleta.
    33: - Nota `high` to `architecture-diagrams` para divergência entre Mermaid, imagem e grafo estruturado.
    34: 
    35: **Code-conversion degree:**
    36: 
    37: - Partial under gate: engine, montagem e ids são determinísticos; clareza de apresentação exige julgamento. Executor: S/high, família S com effort high.
````


## Célula/contrato/papel — 04-roles/inventory-cartographer.md

**FONTE INTEGRAL:** `/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/baseline-v1/cell/04-roles/inventory-cartographer.md`  
**SHA-256:** `70c335f4b867f7eaa6d2e082788a2abb971ced4fdf9c3422a427ebe2ef095be7`  
Prefixos `linha:` acrescentados; nenhuma linha da fonte foi omitida.

````markdown
     1: # Role card: inventory-cartographer
     2: 
     3: Canon: [02-canon.json](../02-canon.json)
     4: 
     5: **Decides:**
     6: 
     7: - Enumera entradas, resolve project identity por commit-raiz, registra checkouts e aplica as regras de exclusão de worktrees.
     8: - Classifica cada candidato com evidência de repositório, build e conteúdo, sem assumir que apenas itp/tupi existam.
     9: 
    10: **Does not decide:**
    11: 
    12: - Não exclui biblioteca elegível por preferência de escopo; encaminha a decisão ao owner.
    13: - Não declara camadas, dependências ou APIs sem entregar a evidência aos papéis especializados.
    14: 
    15: **Inputs:**
    16: 
    17: - `owner-decisions`, marcadores `.git`, manifests de build, headers e documentação usada apenas como índice de busca.
    18: - Regras de deduplicação e targets provisórios de `02-canon.json`.
    19: 
    20: **Outputs:**
    21: 
    22: - `library-inventory`: universo medido, identidades, checkouts, elegibilidade e exclusões.
    23: - `inventory-report`: navegação e justificativas do inventário.
    24: 
    25: **Exit gate:**
    26: 
    27: - `d-coverage`, `d-citation-resolution`, `d-schema-validation`, `p-terms`, `p-canon-link` e `p-form`.
    28: 
    29: **Notes it emits:**
    30: 
    31: - Nota `high` to `library-inventory` quando identidade, elegibilidade ou deduplicação não puder ser evidenciada.
    32: - Nota `blocking` to `owner-decisions` quando uma exclusão exigir decisão ainda aberta do owner.
    33: 
    34: **Code-conversion degree:**
    35: 
    36: - Partial under gate: discovery e comparação de identidades são mecânicos; a classificação exige leitura. Executor: S/high, família S com effort high, sem identificador de modelo.
````


## Célula/contrato/papel — 04-roles/library-mapper.md

**FONTE INTEGRAL:** `/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/baseline-v1/cell/04-roles/library-mapper.md`  
**SHA-256:** `ce6b7263a640a523b2b1e5a4ee4cc5b0bdec6f0518757b1ac91caffaaf1dab58`  
Prefixos `linha:` acrescentados; nenhuma linha da fonte foi omitida.

````markdown
     1: # Role card: library-mapper
     2: 
     3: Canon: [02-canon.json](../02-canon.json)
     4: 
     5: **Decides:**
     6: 
     7: - Descreve camadas, módulos internos, public APIs, ownership, state, invariantes e pontos de acoplamento de cada biblioteca atribuída.
     8: - Separa declaração pública, implementação e interpretação; marca limites de cobertura em vez de completar lacunas por inferência.
     9: 
    10: **Does not decide:**
    11: 
    12: - Não altera o denominador do inventário nem aceita exclusões do owner.
    13: - Não resolve divergências de dependência global, citações inválidas ou veredito independente.
    14: 
    15: **Inputs:**
    16: 
    17: - `library-inventory` e o checkout canônico de cada alvo.
    18: - Headers, fontes, bindings, artefatos de build e documentação usada como índice, sempre reancorada em código.
    19: 
    20: **Outputs:**
    21: 
    22: - `library-maps` e `library-map-guides`, replicáveis por biblioteca sem compartilhar rascunho entre workers.
    23: - `public-api-catalog` e `state-ownership-analysis`, com posição e evidências estruturadas.
    24: 
    25: **Exit gate:**
    26: 
    27: - `d-coverage`, `d-citation-resolution`, `d-schema-validation`, `p-terms`, `p-canon-link` e `p-form`.
    28: 
    29: **Notes it emits:**
    30: 
    31: - Nota `high` to `library-maps` quando um módulo ou superfície não puder ser coberto com evidência.
    32: - Nota `high` to `public-api-catalog` ou to `state-ownership-analysis` quando exportação ou lifetime permanecer ambíguo.
    33: 
    34: **Code-conversion degree:**
    35: 
    36: - Contract and gate only: o mapa exige julgamento sustentado pelos contratos; extrações e contagens podem usar ferramentas mecânicas. Executor: S/high, família S com effort high; cópias independentes por biblioteca na produção.
````


## Célula/contrato/papel — 05-contracts/acceptance-record.schema.json

**FONTE INTEGRAL:** `/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/baseline-v1/cell/05-contracts/acceptance-record.schema.json`  
**SHA-256:** `b88fbd6010db2c1331ff39895585bc368ed70b3593132ee6e331777897317ec7`  
Prefixos `linha:` acrescentados; nenhuma linha da fonte foi omitida.

````json
     1: {
     2:   "$schema": "http://json-schema.org/draft-07/schema#",
     3:   "$id": "acceptance-record.schema.json",
     4:   "contract_version": "1",
     5:   "title": "Owner acceptance record",
     6:   "description": "Aceite humano final de uma versão, incluindo pendências expressamente cobertas; não pode ser preenchido por um papel produtor.",
     7:   "type": "object",
     8:   "additionalProperties": false,
     9:   "required": ["contract_version", "version", "decision", "accepted_pending_notes", "accepted_pending_gates", "decision_ledger"],
    10:   "properties": {
    11:     "contract_version": {"type": "string", "enum": ["1"]},
    12:     "version": {"type": "string", "pattern": "^v[0-9]+$"},
    13:     "decision": {"type": "string", "enum": ["accepted", "accepted with conditions", "rejected"]},
    14:     "accepted_pending_notes": {"type": "array", "items": {"type": "string", "pattern": "^notes:[1-9][0-9]*$"}},
    15:     "accepted_pending_gates": {"type": "array", "items": {"type": "string", "pattern": "^[a-z][a-z0-9-]*$"}},
    16:     "decision_ledger": {"type": "string", "pattern": "^state/owner-decisions\\.jsonl$" }
    17:   }
    18: }
````


## Célula/contrato/papel — 05-contracts/assembly-manifest.schema.json

**FONTE INTEGRAL:** `/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/baseline-v1/cell/05-contracts/assembly-manifest.schema.json`  
**SHA-256:** `4986bce04a4f76db195787799e2d7ce1807410e3b8d2525878d7ad33c719ce4e`  
Prefixos `linha:` acrescentados; nenhuma linha da fonte foi omitida.

````json
     1: {
     2:   "$schema": "http://json-schema.org/draft-07/schema#",
     3:   "$id": "assembly-manifest.schema.json",
     4:   "contract_version": "1",
     5:   "title": "Incremental assembly manifest",
     6:   "description": "Manifest hash da montagem; position_key é única por artefato e status stale/pending nunca pode ser apresentado como current.",
     7:   "type": "object",
     8:   "additionalProperties": false,
     9:   "required": ["contract_version", "version", "topological_order", "entries"],
    10:   "properties": {
    11:     "contract_version": {"type": "string", "enum": ["1"]},
    12:     "version": {"type": "string", "pattern": "^v[0-9]+$"},
    13:     "topological_order": {"type": "array", "items": {"type": "string", "pattern": "^[a-z][a-z0-9-]*$"}},
    14:     "entries": {
    15:       "type": "array",
    16:       "items": {
    17:         "type": "object",
    18:         "additionalProperties": false,
    19:         "required": ["artifact", "path", "position_key", "inputs", "output_sha256", "status"],
    20:         "properties": {
    21:           "artifact": {"type": "string", "pattern": "^[a-z][a-z0-9-]*$"},
    22:           "path": {"type": "string", "pattern": "^(?!/)(?!.*(?:^|/)\\.\\./)\\S+$"},
    23:           "position_key": {"type": "string", "pattern": "\\S"},
    24:           "inputs": {
    25:             "type": "array",
    26:             "items": {
    27:               "type": "object",
    28:               "additionalProperties": false,
    29:               "required": ["path", "sha256"],
    30:               "properties": {
    31:                 "path": {"type": "string", "pattern": "^(?!/)\\S+$"},
    32:                 "sha256": {"type": "string", "pattern": "^[0-9a-f]{64}$"}
    33:               }
    34:             }
    35:           },
    36:           "output_sha256": {"type": ["string", "null"], "pattern": "^[0-9a-f]{64}$"},
    37:           "status": {"type": "string", "enum": ["current", "stale", "pending"]}
    38:         }
    39:       }
    40:     }
    41:   }
    42: }
````


## Célula/contrato/papel — 05-contracts/domain-result.schema.json

**FONTE INTEGRAL:** `/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/baseline-v1/cell/05-contracts/domain-result.schema.json`  
**SHA-256:** `a0a6866a9a5e60c9a80b7ed735ef6e80c3b4bcae62a1444b3cbcf732e3aae42f`  
Prefixos `linha:` acrescentados; nenhuma linha da fonte foi omitida.

````json
     1: {
     2:   "$schema": "http://json-schema.org/draft-07/schema#",
     3:   "$id": "domain-result.schema.json",
     4:   "contract_version": "1",
     5:   "title": "Domain result contract",
     6:   "description": "The result of one gate of the target's domain, written by the cell's own code and read by the validator: the gate id (d-<name>), the magnitude it measured, the limit it applied, the result, and the sha256 of every input it measured (path relative to the production folder, sha256 under the material's hash policy). The validator recomputes each sha256; a divergence makes the result stale (blocking), 'fail' is a note of the gate, 'tool-failure' ends the run with exit 2.",
     7:   "type": "object",
     8:   "additionalProperties": false,
     9:   "required": [
    10:     "contract_version",
    11:     "gate",
    12:     "magnitude",
    13:     "limit",
    14:     "result",
    15:     "inputs"
    16:   ],
    17:   "properties": {
    18:     "contract_version": {
    19:       "type": "string",
    20:       "enum": [
    21:         "1"
    22:       ]
    23:     },
    24:     "gate": {
    25:       "type": "string",
    26:       "pattern": "^d-[a-z0-9][a-z0-9-]*$"
    27:     },
    28:     "magnitude": {
    29:       "type": "string"
    30:     },
    31:     "limit": {
    32:       "type": "string"
    33:     },
    34:     "result": {
    35:       "type": "string",
    36:       "enum": [
    37:         "pass",
    38:         "fail",
    39:         "tool-failure"
    40:       ]
    41:     },
    42:     "inputs": {
    43:       "type": "array",
    44:       "items": {
    45:         "type": "object",
    46:         "additionalProperties": false,
    47:         "required": [
    48:           "path",
    49:           "sha256"
    50:         ],
    51:         "properties": {
    52:           "path": {
    53:             "type": "string"
    54:           },
    55:           "sha256": {
    56:             "type": "string",
    57:             "pattern": "^[0-9a-f]{64}$"
    58:           }
    59:         }
    60:       }
    61:     }
    62:   }
    63: }
````


## Célula/contrato/papel — 05-contracts/evidence-report.schema.json

**FONTE INTEGRAL:** `/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/baseline-v1/cell/05-contracts/evidence-report.schema.json`  
**SHA-256:** `8358371086e1792b51cac07e600ce42e4ab0918352cb18bd9d2319e7bf602347`  
Prefixos `linha:` acrescentados; nenhuma linha da fonte foi omitida.

````json
     1: {
     2:   "$schema": "http://json-schema.org/draft-07/schema#",
     3:   "$id": "evidence-report.schema.json",
     4:   "contract_version": "1",
     5:   "title": "Evidence registry and claim resolution report",
     6:   "description": "Catálogo global de citações e alegações estruturais. IDs são determinísticos; o checker resolve path, linha e símbolo e compara os totais, sem aceitar texto de agente como evidência.",
     7:   "type": "object",
     8:   "additionalProperties": false,
     9:   "required": ["contract_version", "version", "evidence", "claims", "summary"],
    10:   "properties": {
    11:     "contract_version": {"type": "string", "enum": ["1"]},
    12:     "version": {"type": "string", "pattern": "^v[0-9]+$"},
    13:     "evidence": {
    14:       "type": "array",
    15:       "items": {
    16:         "type": "object",
    17:         "additionalProperties": false,
    18:         "required": ["evidence_id", "checkout", "root_commit", "citation", "symbol", "source_kind", "resolution"],
    19:         "properties": {
    20:           "evidence_id": {"type": "string", "pattern": "^[a-z0-9][a-z0-9_.:-]*$"},
    21:           "checkout": {"type": "string", "pattern": "^(?!/)(?!.*(?:^|/)\\.\\./)\\S+$"},
    22:           "root_commit": {"type": "string", "pattern": "^[0-9a-f]{40}$"},
    23:           "citation": {"type": "string", "pattern": "^(?!/)(?!.*(?:^|/)\\.\\./)[^\\s:]+:[1-9][0-9]*$"},
    24:           "symbol": {"type": ["string", "null"]},
    25:           "source_kind": {"type": "string", "enum": ["code-header", "code-source", "build", "binding"]},
    26:           "resolution": {"type": "string", "enum": ["verified", "failed", "pending"]}
    27:         }
    28:       }
    29:     },
    30:     "claims": {
    31:       "type": "array",
    32:       "items": {
    33:         "type": "object",
    34:         "additionalProperties": false,
    35:         "required": ["claim_id", "artifact", "evidence_refs", "resolution"],
    36:         "properties": {
    37:           "claim_id": {"type": "string", "pattern": "^[a-z0-9][a-z0-9_.:-]*$"},
    38:           "artifact": {"type": "string", "pattern": "\\S"},
    39:           "evidence_refs": {"type": "array", "items": {"type": "string", "pattern": "^[a-z0-9][a-z0-9_.:-]*$"}},
    40:           "resolution": {"type": "string", "enum": ["verified", "failed", "pending"]}
    41:         }
    42:       }
    43:     },
    44:     "summary": {
    45:       "type": "object",
    46:       "additionalProperties": false,
    47:       "required": ["evidence_total", "claims_total", "verified", "failed", "pending"],
    48:       "properties": {
    49:         "evidence_total": {"type": "integer", "minimum": 0},
    50:         "claims_total": {"type": "integer", "minimum": 0},
    51:         "verified": {"type": "integer", "minimum": 0},
    52:         "failed": {"type": "integer", "minimum": 0},
    53:         "pending": {"type": "integer", "minimum": 0}
    54:       }
    55:     }
    56:   }
    57: }
````


## Célula/contrato/papel — 05-contracts/evidence.schema.json

**FONTE INTEGRAL:** `/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/baseline-v1/cell/05-contracts/evidence.schema.json`  
**SHA-256:** `68441e942779eda9469e7d553eb970e58cc2340374d6df12b1ef09b6320d269e`  
Prefixos `linha:` acrescentados; nenhuma linha da fonte foi omitida.

````json
     1: {
     2:   "$schema": "http://json-schema.org/draft-07/schema#",
     3:   "$id": "evidence.schema.json",
     4:   "contract_version": "1",
     5:   "title": "Structural evidence citation",
     6:   "description": "Uma evidência resolvível relativa ao checkout canônico. citation usa path:line; symbol é obrigatório quando a alegação depende de um símbolo e null quando a evidência é estrutural ou de build.",
     7:   "type": "object",
     8:   "additionalProperties": false,
     9:   "required": ["citation", "symbol", "source_kind", "root_commit"],
    10:   "properties": {
    11:     "citation": {
    12:       "type": "string",
    13:       "pattern": "^(?!/)(?!.*(?:^|/)\\.\\./)[^\\s:]+:[1-9][0-9]*$"
    14:     },
    15:     "symbol": {"type": ["string", "null"]},
    16:     "source_kind": {
    17:       "type": "string",
    18:       "enum": ["code-header", "code-source", "build", "binding"]
    19:     },
    20:     "root_commit": {
    21:       "type": "string",
    22:       "pattern": "^[0-9a-f]{40}$"
    23:     }
    24:   }
    25: }
````


## Célula/contrato/papel — 05-contracts/notes-status.schema.json

**FONTE INTEGRAL:** `/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/baseline-v1/cell/05-contracts/notes-status.schema.json`  
**SHA-256:** `8ccdfcd864b7fea3893c1a13cc7684a6d918fe9f52b68b63bd942e422a5b9edd`  
Prefixos `linha:` acrescentados; nenhuma linha da fonte foi omitida.

````json
     1: {
     2:   "$schema": "http://json-schema.org/draft-07/schema#",
     3:   "$id": "notes-status.schema.json",
     4:   "contract_version": "1",
     5:   "title": "State ledger of the notes",
     6:   "description": "One JSON line per tracked note in state/notes-status.jsonl: the state of a note of a frozen ledger, which is never edited, or of a finding of a critical panel that became a correction. The validator (p-notes) requires exactly one line per note of the ledger passed with --notes, and a version in closed_in for a closing status. Since v0.6.0 it is append-only: a change of status is a new line carrying prev (the hash chain), the last line of a ref is its state, and the lines written before v0.6.0 are never edited (until then a change of status edited the line).",
     7:   "type": "object",
     8:   "additionalProperties": false,
     9:   "required": [
    10:     "ref",
    11:     "status",
    12:     "summary"
    13:   ],
    14:   "properties": {
    15:     "ref": {
    16:       "type": "string",
    17:       "pattern": "^(notes:[1-9][0-9]*|panel:[0-9]+\\.[0-9]+\\.[0-9]+:[A-Z]+[0-9]+)$",
    18:       "description": "'notes:<n>', the n-th note (1-based, in file order) of the ledger passed with --notes, or 'panel:<version>:<id>', a finding of the critical panel that reviewed that version."
    19:     },
    20:     "status": {
    21:       "type": "string",
    22:       "enum": [
    23:         "open",
    24:         "fixed",
    25:         "disputed",
    26:         "out of scope"
    27:       ]
    28:     },
    29:     "closed_in": {
    30:       "type": "string",
    31:       "pattern": "^([0-9]+\\.[0-9]+\\.[0-9]+|v[0-9][A-Za-z0-9.-]*)$",
    32:       "description": "The method version that closed it, or, in a cell, the cell's version label (e.g. v2, since v0.6.0); required for fixed and out of scope."
    33:     },
    34:     "summary": {
    35:       "type": "string",
    36:       "description": "What the note asked and where it was closed, or why it stays open; one line."
    37:     },
    38:     "prev": {
    39:       "type": "string",
    40:       "pattern": "^[0-9a-f]{64}$",
    41:       "description": "Since v0.6.0: the sha256 of every line above this one, each followed by LF; the validator recomputes the chain. A chained line may restate a ref already listed: the last line of a ref is its state."
    42:     },
    43:     "escaped": {
    44:       "type": "boolean",
    45:       "description": "Since v0.6.0: the note is a regression that escaped every gate (golden rule 4). Closed, it names the gate it became ('gate') or the recorded reason not to make one ('no_gate')."
    46:     },
    47:     "gate": {
    48:       "type": "string",
    49:       "description": "The gate an escaped regression became."
    50:     },
    51:     "no_gate": {
    52:       "type": "string",
    53:       "description": "Why an escaped regression did not become a gate (a rule moved into a contract, a defect no code can read): at least 8 words, a measure of its form and not of its content, unless 'decision' names a decided owner decision."
    54:     },
    55:     "decision": {
    56:       "type": "string",
    57:       "pattern": "\\S",
    58:       "description": "Since the closing pass of v0.6.0: the exact name of a decided entry of the owner's decisions that stands for the reason not to make a gate; a substring of a name no longer counts."
    59:     },
    60:     "opened_in": {
    61:       "type": "string",
    62:       "description": "The version the note was opened in, when the ref does not say it (a panel ref carries it; a note of the frozen ledger was opened in 0.1.0)."
    63:     },
    64:     "due": {
    65:       "type": "string",
    66:       "pattern": "^[0-9]+\\.[0-9]+\\.[0-9]+$",
    67:       "description": "Since v0.6.0: the version an open note is scheduled for; an open note older than the declared limit of rounds and not scheduled is a low note."
    68:     },
    69:     "severity": {
    70:       "type": "string",
    71:       "enum": [
    72:         "low",
    73:         "medium",
    74:         "high",
    75:         "blocking"
    76:       ],
    77:       "description": "The severity of a tracked finding that is not a note of the ledger (whose severity is read there)."
    78:     },
    79:     "affects": {
    80:       "type": "array",
    81:       "items": {
    82:         "type": "string",
    83:         "pattern": "^nn-[a-z0-9][a-z0-9-]*$"
    84:       },
    85:       "description": "Since v0.6.0: the ids of the brief's non-negotiables the note affects; an open high or blocking note that affects one is blocking unless an owner decision that is decided covers it."
    86:     }
    87:   }
    88: }
````


## Célula/contrato/papel — 05-contracts/notes.schema.json

**FONTE INTEGRAL:** `/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/baseline-v1/cell/05-contracts/notes.schema.json`  
**SHA-256:** `6bfac9aedd7de23a3557c88f8ab948667d83f85e7ca2c8d0e860c965afd60f18`  
Prefixos `linha:` acrescentados; nenhuma linha da fonte foi omitida.

````json
     1: {
     2:   "$schema": "http://json-schema.org/draft-07/schema#",
     3:   "$id": "notes.schema.json",
     4:   "contract_version": "1",
     5:   "title": "Note contract",
     6:   "description": "The only change request between roles. A note is a JSON list of objects with these six fields, all required, and two optional ones that carry its state (status, closed_in). The legacy target name 'bible' is accepted as an alias of 'canon' by the validator. The state of a note in a frozen ledger, which is never edited, lives in the state ledger of the notes (notes-status.schema.json).",
     7:   "type": "array",
     8:   "items": {
     9:     "type": "object",
    10:     "required": ["target_artifact", "severity", "text", "origin", "evidence", "round"],
    11:     "additionalProperties": false,
    12:     "properties": {
    13:       "target_artifact": {
    14:         "type": "string",
    15:         "description": "Artifact name as declared in the artifact table, or 'corpus'."
    16:       },
    17:       "severity": {
    18:         "type": "string",
    19:         "enum": ["low", "medium", "high", "blocking"]
    20:       },
    21:       "text": {
    22:         "type": "string",
    23:         "description": "What is wrong and what is expected."
    24:       },
    25:       "origin": {
    26:         "type": "string",
    27:         "description": "Role or instrument that emitted the note."
    28:       },
    29:       "evidence": {
    30:         "type": "string",
    31:         "description": "File, excerpt or measured magnitude."
    32:       },
    33:       "round": {
    34:         "type": ["string", "integer"],
    35:         "minimum": 1,
    36:         "description": "The round that emitted the note, a string such as 'v0.5.0', the same type as the round of the round record. A positive integer is the legacy form the frozen ledger of round 1 keeps (round 1 is the review of the first version); a frozen ledger is never rewritten to the new type."
    37:       },
    38:       "status": {
    39:         "type": "string",
    40:         "enum": ["open", "fixed", "disputed", "out of scope"],
    41:         "description": "Optional: the state of the note. Absent means open."
    42:       },
    43:       "closed_in": {
    44:         "type": "string",
    45:         "description": "Optional: the method version that closed the note (fixed or out of scope)."
    46:       }
    47:     }
    48:   }
    49: }
````


## Célula/contrato/papel — 05-contracts/owner-decisions.schema.json

**FONTE INTEGRAL:** `/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/baseline-v1/cell/05-contracts/owner-decisions.schema.json`  
**SHA-256:** `d3749774abdcb5babac7ed1f0db3ba02ceebfbedf00ce890360667e6b7a84065`  
Prefixos `linha:` acrescentados; nenhuma linha da fonte foi omitida.

````json
     1: {
     2:   "$schema": "http://json-schema.org/draft-07/schema#",
     3:   "$id": "owner-decisions.schema.json",
     4:   "contract_version": "1",
     5:   "title": "Owner decisions",
     6:   "description": "One JSON line per decision only the owner can take, in state/owner-decisions.jsonl (v0.6.0): its name, its status, the artifacts or steps it blocks, the version it was raised in, and, once decided, the notes it covers (an open high or blocking note that affects a non-negotiable is blocking unless a decided decision covers it). Append-only: a change of status is a new line carrying prev.",
     7:   "type": "object",
     8:   "additionalProperties": false,
     9:   "required": [
    10:     "name",
    11:     "status",
    12:     "blocks",
    13:     "version",
    14:     "summary"
    15:   ],
    16:   "properties": {
    17:     "name": {
    18:       "type": "string",
    19:       "pattern": "\\S",
    20:       "description": "The name of the decision, at least one character that is not a space (since the closing pass of v0.6.0: an empty name matched every reason). A note names it, exactly, in its 'decision' field. The stdlib mini-validator applies no minLength; this pattern is the same rule."
    21:     },
    22:     "status": {
    23:       "type": "string",
    24:       "enum": [
    25:         "open",
    26:         "decided"
    27:       ]
    28:     },
    29:     "blocks": {
    30:       "type": "array",
    31:       "items": {
    32:         "type": "string"
    33:       }
    34:     },
    35:     "version": {
    36:       "type": "string",
    37:       "pattern": "^[0-9]+\\.[0-9]+\\.[0-9]+$"
    38:     },
    39:     "summary": {
    40:       "type": "string"
    41:     },
    42:     "covers": {
    43:       "type": "array",
    44:       "items": {
    45:         "type": "string"
    46:       }
    47:     },
    48:     "prev": {
    49:       "type": "string",
    50:       "pattern": "^[0-9a-f]{64}$"
    51:     }
    52:   }
    53: }
````


## Célula/contrato/papel — 05-contracts/round-record.schema.json

**FONTE INTEGRAL:** `/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/baseline-v1/cell/05-contracts/round-record.schema.json`  
**SHA-256:** `7a669e27b1540db2235179c0bc3b8c7df113fe551bb8e72bbda258fa6e4841a8`  
Prefixos `linha:` acrescentados; nenhuma linha da fonte foi omitida.

````json
     1: {
     2:   "$schema": "http://json-schema.org/draft-07/schema#",
     3:   "$id": "round-record.schema.json",
     4:   "contract_version": "1",
     5:   "title": "Round record contract",
     6:   "description": "One JSON line per round of the method, appended to state/round-record.jsonl. The rubric_hash ties the round to the frozen sha256 of the 'Rubric' section the verdict applied to; the verdict enum mirrors the mechanical rule of that section (rejected, accepted, accepted with conditions); rubric_author names who wrote that rubric.",
     7:   "type": "object",
     8:   "additionalProperties": false,
     9:   "required": [
    10:     "method_version",
    11:     "round",
    12:     "models",
    13:     "summary"
    14:   ],
    15:   "properties": {
    16:     "method_version": {
    17:       "type": "string",
    18:       "description": "Semantic version of the method this round ran under."
    19:     },
    20:     "round": {
    21:       "type": "string",
    22:       "description": "Round identifier, e.g. v0.2."
    23:     },
    24:     "models": {
    25:       "type": "array",
    26:       "items": {
    27:         "type": "object",
    28:         "required": [
    29:           "role",
    30:           "model"
    31:         ],
    32:         "additionalProperties": false,
    33:         "properties": {
    34:           "role": {
    35:             "type": "string"
    36:           },
    37:           "model": {
    38:             "type": "string",
    39:             "description": "The executor of the role, by family (a letter kept stable across the material, e.g. 'family A') and effort, never by model identifier: a product identifier changes and leaks the provider, and the family is what the rule of independence uses. The map from letter to identifier stays with the owner, outside the material. A route or alias is not a family: two executors differ when what their names map to differs. Since v0.5.0 a reviewer is described by its relation to the producer ('reviewer, same family as the producer' or 'reviewer, another family'), never as 'independent' when the family is the same; the lines written before are never rewritten."
    40:           },
    41:           "tokens": {
    42:             "type": "object",
    43:             "additionalProperties": false,
    44:             "description": "Since v0.6.0, optional: the tokens the role used in the round, from the usage the endpoint returned.",
    45:             "properties": {
    46:               "input": {
    47:                 "type": "integer",
    48:                 "minimum": 0
    49:               },
    50:               "output": {
    51:                 "type": "integer",
    52:                 "minimum": 0
    53:               },
    54:               "reasoning": {
    55:                 "type": "integer",
    56:                 "minimum": 0
    57:               },
    58:               "cached": {
    59:                 "type": "integer",
    60:                 "minimum": 0
    61:               }
    62:             }
    63:           },
    64:           "calls": {
    65:             "type": "integer",
    66:             "minimum": 0,
    67:             "description": "Since v0.6.0, optional: the calls the role made."
    68:           },
    69:           "finish": {
    70:             "type": "string",
    71:             "description": "Since v0.6.0, optional: how the generation of the role's last call ended (stop, length, error); a length is a tool failure, never a result."
    72:           }
    73:         }
    74:       }
    75:     },
    76:     "summary": {
    77:       "type": "string",
    78:       "description": "What the round did, one line."
    79:     },
    80:     "verdict": {
    81:       "type": "string",
    82:       "enum": [
    83:         "rejected",
    84:         "accepted",
    85:         "accepted with conditions"
    86:       ]
    87:     },
    88:     "rubric_hash": {
    89:       "type": "string",
    90:       "pattern": "^[0-9a-f]{64}$"
    91:     },
    92:     "rubric_author": {
    93:       "type": "string",
    94:       "description": "Who wrote the rubric the round applies: a role name, or 'producer', 'reviewer side' or 'owner'. Step 8 of the recipe gives the rubric to the owner and the reviewing side; a rubric written by the producer is recorded as such, never left implicit. Since the rework of v0.6.0 a chained line with 'rubric_applied' true and 'rubric_author' 'producer' is a low note of the validator ('rubric written by the producer')."
    95:     },
    96:     "family_map_commitment": {
    97:       "type": "string",
    98:       "pattern": "^[0-9a-f]{64}$",
    99:       "description": "Since the rework of v0.6.0, required on a chained line of method_version 0.6.0 or later: a salted commitment to the map from the letters the lines use (family A, B, ...) to the families they stand for. Canonical form: the sha256, over UTF-8, of json.dumps(map, sort_keys=True, separators=(',', ':'), ensure_ascii=False) + '\\n' + salt, where map is the object letter -> description of the family and salt a string of 64 hex characters the owner keeps. The map and the salt stay with the owner, outside the material; the validator checks the form (64 hex) only, and the owner proves the commitment by revealing both. It lets a later reader check that the letters were not reassigned after the fact, without the material naming any family."
   100:     },
   101:     "prev": {
   102:       "type": "string",
   103:       "pattern": "^[0-9a-f]{64}$",
   104:       "description": "Since v0.6.0: the sha256 of every line above this one, each followed by LF (for a file with no blank line, the sha256 of the file before the line was appended). The validator recomputes the chain: an earlier line edited, removed or reordered breaks it. Lines written before the chain carry none; the canon's 'Chained ledgers' table says how many."
   105:     },
   106:     "kind": {
   107:       "type": "string",
   108:       "enum": [
   109:         "production",
   110:         "maintenance"
   111:       ],
   112:       "description": "Since v0.6.0, required on a chained line: a production runs the method on a target (brief, rubric on the reviewing side, stop); a maintenance round corrects the material and emits no verdict of the canon."
   113:     },
   114:     "reviewer_relation": {
   115:       "type": "string",
   116:       "enum": [
   117:         "another family",
   118:         "same family, separate session",
   119:         "same model, separate route",
   120:         "none"
   121:       ],
   122:       "description": "Since v0.6.0, required on a chained line with a reviewer role: the reviewer's relation to the producer."
   123:     },
   124:     "rubric_applied": {
   125:       "type": "boolean",
   126:       "description": "Since v0.6.0: true when the round's review applied the frozen rubric; the validator then compares rubric_hash with the sha256 of the frozen rubric. A rubric_hash on a line without it records the pin in force, not that it was applied."
   127:     },
   128:     "rounds_to_stop": {
   129:       "type": "integer",
   130:       "minimum": 0,
   131:       "description": "Since v0.6.0, optional: the rounds the target took until its stopping criterion (a production)."
   132:     },
   133:     "wall_seconds": {
   134:       "type": "integer",
   135:       "minimum": 0,
   136:       "description": "Since v0.6.0, optional: the wall time of the round, beside the throughput of the same run when it is compared."
   137:     },
   138:     "notes_count": {
   139:       "type": "integer",
   140:       "minimum": 0,
   141:       "description": "Since v0.6.0, optional: the notes the round's review and validator emitted."
   142:     },
   143:     "crew": {
   144:       "type": "integer",
   145:       "minimum": 0,
   146:       "description": "Since v0.6.0, optional: the roles that ran in the round."
   147:     }
   148:   }
   149: }
````


## Instrumento — 08-validator/report.md

**FONTE INTEGRAL:** `/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/baseline-v1/cell/08-validator/report.md`  
**SHA-256:** `4f58d7cc41d88dda544128957847269e0fd1a1ff8452ec6702978188313efadb`  
Prefixos `linha:` acrescentados; nenhuma linha da fonte foi omitida.

````markdown
     1: # Validator report
     2: 
     3: Generated by `08-validator/validator.py`. Deterministic: no date, relative paths,
     4: sorted by document and gate. The prior method document and the list of forbidden
     5: identifiers are passed as arguments and are not quoted here. A pending gate was not
     6: measured, because its input was not provided; it is neither a pass nor a fail.
     7: 
     8: ## Measurements
     9: 
    10: | Document | Gate | Magnitude | Limit | Result |
    11: | --- | --- | --- | --- | --- |
    12: | `../mapeamento/v1/apis/public-apis.json` | `p-declared` | proposed, not yet produced | exists | pending |
    13: | `../mapeamento/v1/assembly-manifest.json` | `p-declared` | proposed, not yet produced | exists | pending |
    14: | `../mapeamento/v1/bibliotecas/*.map.json` | `p-declared` | proposed, not yet produced | exists | pending |
    15: | `../mapeamento/v1/bibliotecas/*.md` | `p-declared` | proposed, not yet produced | exists | pending |
    16: | `../mapeamento/v1/checks/citation-resolution.json, ../mapeamento/v1/checks/coverage.json, ../mapeamento/v1/checks/dependency-evidence.json, ../mapeamento/v1/checks/diagram-consistency.json` | `p-declared` | proposed, not yet produced | exists | pending |
    17: | `../mapeamento/v1/checks/review-findings.json` | `p-declared` | proposed, not yet produced | exists | pending |
    18: | `../mapeamento/v1/checks/schema-validation.json` | `d-schema-validation` | 0 invalid documents; 0 unknown fields | 0 invalid documents; 0 unknown fields | pass |
    19: | `../mapeamento/v1/checks/schema-validation.json` | `p-contract-shape` | 0 violations | 0 | pass |
    20: | `../mapeamento/v1/consolidado/index.md, ../mapeamento/v1/consolidado/acoplamento.md` | `p-declared` | proposed, not yet produced | exists | pending |
    21: | `../mapeamento/v1/dependencias/dependency-graph.json` | `p-declared` | proposed, not yet produced | exists | pending |
    22: | `../mapeamento/v1/diagramas/camadas.mmd, ../mapeamento/v1/diagramas/dependencias.mmd, ../mapeamento/v1/diagramas/camadas.svg, ../mapeamento/v1/diagramas/dependencias.svg` | `p-declared` | proposed, not yet produced | exists | pending |
    23: | `../mapeamento/v1/estado/state-ownership.json` | `p-declared` | proposed, not yet produced | exists | pending |
    24: | `../mapeamento/v1/evidencias/README.md` | `p-declared` | proposed, not yet produced | exists | pending |
    25: | `../mapeamento/v1/evidencias/evidence-report.json` | `p-declared` | proposed, not yet produced | exists | pending |
    26: | `../mapeamento/v1/inventario/README.md` | `p-canon-link` | 1 resolved, 0 unresolved | ≥ 1 resolved, 0 unresolved | pass |
    27: | `../mapeamento/v1/inventario/README.md` | `p-form` | 0 | 0 | pass |
    28: | `../mapeamento/v1/inventario/README.md` | `p-terms` | 0 | 0 | pass |
    29: | `../mapeamento/v1/owner/acceptance.json` | `p-declared` | proposed, not yet produced | exists | pending |
    30: | `../mapeamento/v1/revisao/independente.md` | `p-declared` | proposed, not yet produced | exists | pending |
    31: | `00-brief.md` | `p-anonymity` | 0 paths and dates; identifiers not measured (no list) | 0 | pending |
    32: | `00-brief.md` | `p-canon-link` | 1 resolved, 0 unresolved | ≥ 1 resolved, 0 unresolved | pass |
    33: | `00-brief.md` | `p-efficacy-mark` | 0 | 0 | pass |
    34: | `00-brief.md` | `p-form` | 0 | 0 | pass |
    35: | `00-brief.md` | `p-terms` | 0 | 0 | pass |
    36: | `02-canon.json` | `p-contract-shape` | 0 violations | 0 | pass |
    37: | `03-artifacts.json` | `p-contract-shape` | 16 schema cells, 0 broken | 0 broken | pass |
    38: | `03-artifacts.json` | `p-declared` | 39 files in 29 artifacts, 0 unmapped, shared or unmeasured | 0 | pass |
    39: | `03-artifacts.json` | `p-references` | 0 | 0 | pass |
    40: | `04-roles/dependency-analyst.md` | `p-canon-link` | 1 resolved, 0 unresolved | ≥ 1 resolved, 0 unresolved | pass |
    41: | `04-roles/dependency-analyst.md` | `p-card` | 0 fields missing, 0 placeholders | 0 | pass |
    42: | `04-roles/dependency-analyst.md` | `p-form` | 0 | 0 | pass |
    43: | `04-roles/dependency-analyst.md` | `p-references` | 0 | 0 | pass |
    44: | `04-roles/dependency-analyst.md` | `p-terms` | 0 | 0 | pass |
    45: | `04-roles/evidence-verifier.md` | `p-canon-link` | 1 resolved, 0 unresolved | ≥ 1 resolved, 0 unresolved | pass |
    46: | `04-roles/evidence-verifier.md` | `p-card` | 0 fields missing, 0 placeholders | 0 | pass |
    47: | `04-roles/evidence-verifier.md` | `p-form` | 0 | 0 | pass |
    48: | `04-roles/evidence-verifier.md` | `p-references` | 0 | 0 | pass |
    49: | `04-roles/evidence-verifier.md` | `p-terms` | 0 | 0 | pass |
    50: | `04-roles/independent-reviewer.md` | `p-canon-link` | 1 resolved, 0 unresolved | ≥ 1 resolved, 0 unresolved | pass |
    51: | `04-roles/independent-reviewer.md` | `p-card` | 0 fields missing, 0 placeholders | 0 | pass |
    52: | `04-roles/independent-reviewer.md` | `p-form` | 0 | 0 | pass |
    53: | `04-roles/independent-reviewer.md` | `p-references` | 0 | 0 | pass |
    54: | `04-roles/independent-reviewer.md` | `p-terms` | 0 | 0 | pass |
    55: | `04-roles/integrator.md` | `p-canon-link` | 1 resolved, 0 unresolved | ≥ 1 resolved, 0 unresolved | pass |
    56: | `04-roles/integrator.md` | `p-card` | 0 fields missing, 0 placeholders | 0 | pass |
    57: | `04-roles/integrator.md` | `p-form` | 0 | 0 | pass |
    58: | `04-roles/integrator.md` | `p-references` | 0 | 0 | pass |
    59: | `04-roles/integrator.md` | `p-terms` | 0 | 0 | pass |
    60: | `04-roles/inventory-cartographer.md` | `p-canon-link` | 1 resolved, 0 unresolved | ≥ 1 resolved, 0 unresolved | pass |
    61: | `04-roles/inventory-cartographer.md` | `p-card` | 0 fields missing, 0 placeholders | 0 | pass |
    62: | `04-roles/inventory-cartographer.md` | `p-form` | 0 | 0 | pass |
    63: | `04-roles/inventory-cartographer.md` | `p-references` | 0 | 0 | pass |
    64: | `04-roles/inventory-cartographer.md` | `p-terms` | 0 | 0 | pass |
    65: | `04-roles/library-mapper.md` | `p-canon-link` | 1 resolved, 0 unresolved | ≥ 1 resolved, 0 unresolved | pass |
    66: | `04-roles/library-mapper.md` | `p-card` | 0 fields missing, 0 placeholders | 0 | pass |
    67: | `04-roles/library-mapper.md` | `p-form` | 0 | 0 | pass |
    68: | `04-roles/library-mapper.md` | `p-references` | 0 | 0 | pass |
    69: | `04-roles/library-mapper.md` | `p-terms` | 0 | 0 | pass |
    70: | `05-contracts/02-canon.schema.json` | `p-contract-shape` | 10 keywords, 0 unsupported | 0 unsupported | pass |
    71: | `05-contracts/acceptance-record.schema.json` | `p-contract-shape` | 12 keywords, 0 unsupported | 0 unsupported | pass |
    72: | `05-contracts/assembly-manifest.schema.json` | `p-contract-shape` | 12 keywords, 0 unsupported | 0 unsupported | pass |
    73: | `05-contracts/dependency-edge.schema.json` | `p-contract-shape` | 12 keywords, 0 unsupported | 0 unsupported | pass |
    74: | `05-contracts/dependency-graph.schema.json` | `p-contract-shape` | 13 keywords, 0 unsupported | 0 unsupported | pass |
    75: | `05-contracts/domain-result.schema.json` | `p-contract-shape` | 12 keywords, 0 unsupported | 0 unsupported | pass |
    76: | `05-contracts/evidence-report.schema.json` | `p-contract-shape` | 13 keywords, 0 unsupported | 0 unsupported | pass |
    77: | `05-contracts/evidence.schema.json` | `p-contract-shape` | 11 keywords, 0 unsupported | 0 unsupported | pass |
    78: | `05-contracts/library-inventory.schema.json` | `p-contract-shape` | 12 keywords, 0 unsupported | 0 unsupported | pass |
    79: | `05-contracts/library-map.schema.json` | `p-contract-shape` | 12 keywords, 0 unsupported | 0 unsupported | pass |
    80: | `05-contracts/notes-status.schema.json` | `p-contract-shape` | 12 keywords, 0 unsupported | 0 unsupported | pass |
    81: | `05-contracts/notes.schema.json` | `p-contract-shape` | 12 keywords, 0 unsupported | 0 unsupported | pass |
    82: | `05-contracts/owner-decisions.schema.json` | `p-contract-shape` | 12 keywords, 0 unsupported | 0 unsupported | pass |
    83: | `05-contracts/public-api-catalog.schema.json` | `p-contract-shape` | 12 keywords, 0 unsupported | 0 unsupported | pass |
    84: | `05-contracts/registry.schema.json` | `p-contract-shape` | 12 keywords, 0 unsupported | 0 unsupported | pass |
    85: | `05-contracts/round-record.schema.json` | `p-contract-shape` | 13 keywords, 0 unsupported | 0 unsupported | pass |
    86: | `05-contracts/state-ownership.schema.json` | `p-contract-shape` | 12 keywords, 0 unsupported | 0 unsupported | pass |
    87: | `06-gates.md` | `d-citation-resolution` | not measured (no domain result for this gate under the layout key domain-results) | a result file | pending |
    88: | `06-gates.md` | `d-coverage` | not measured (no domain result for this gate under the layout key domain-results) | a result file | pending |
    89: | `06-gates.md` | `d-dependency-evidence` | not measured (no domain result for this gate under the layout key domain-results) | a result file | pending |
    90: | `06-gates.md` | `d-diagram-consistency` | not measured (no domain result for this gate under the layout key domain-results) | a result file | pending |
    91: | `06-gates.md` | `d-review-findings` | not measured (no domain result for this gate under the layout key domain-results) | a result file | pending |
    92: | `06-gates.md` | `p-canon-link` | 1 resolved, 0 unresolved | ≥ 1 resolved, 0 unresolved | pass |
    93: | `06-gates.md` | `p-form` | 0 | 0 | pass |
    94: | `06-gates.md` | `p-limit` | 0 | 0 | pass |
    95: | `06-gates.md` | `p-references` | 0 | 0 | pass |
    96: | `06-gates.md` | `p-terms` | 0 | 0 | pass |
    97: | `07-rubric.md` | `p-frozen-rubric` | equal | equal | pass |
    98: | `08-validator/sensitivity.md` | `p-sensitivity` | 12 of 12 gates covered, 32 of 96 pairs (33 %), 0 missed of 32, 0 noisy | every gate covered, ≥ 25 % of pairs, 0 missed, 0 noisy | pass |
    99: | `09-engine/README.md` | `p-canon-link` | 1 resolved, 0 unresolved | ≥ 1 resolved, 0 unresolved | pass |
   100: | `09-engine/README.md` | `p-form` | 0 | 0 | pass |
   101: | `09-engine/README.md` | `p-terms` | 0 | 0 | pass |
   102: | `open-notes.json` | `p-contract-shape` | 0 violations | 0 | pass |
   103: | `open-notes.json` | `p-notes` | 0 notes, 0 invalid | 0 invalid | pass |
   104: | `priors.json` | `p-contract-shape` | 0 violations | 0 | pass |
   105: | `state/notes-status.jsonl` | `p-contract-shape` | 0 lines, 0 violations | 0 | pass |
   106: | `state/notes-status.jsonl` | `p-notes` | 0 open, 0 fixed, 0 disputed, 0 out of scope; 0 invalid | every note tracked, 0 invalid | pass |
   107: | `state/owner-decisions.jsonl` | `p-contract-shape` | 3 lines, 0 violations | 0 | pass |
   108: | `state/round-record.jsonl` | `p-contract-shape` | 1 lines, 0 violations | 0 | pass |
   109: 
   110: Pending accepted by the caller (--allow-pending): `p-anonymity` (1 row).
   111: Pending not accepted: `d-citation-resolution` (1 row), `d-coverage` (1 row), `d-dependency-evidence` (1 row), `d-diagram-consistency` (1 row), `d-review-findings` (1 row), `p-declared` (14 rows); the run exits 4 unless a note exits 1.
   112: 
   113: ## Instrument measurement
   114: 
   115: `m-determinism` measures the instrument (this validator: two runs
   116: on the same input produce the same report), not an artifact of the
   117: corpus; it is a measurement, not a gate, and it is not measured
   118: unless --determinism was passed.
   119: 
   120: | Measurement | Artifact | Magnitude | Expected | Result |
   121: | --- | --- | --- | --- | --- |
   122: | `m-determinism` | `08-validator/report.md` | not measured (no --determinism flag) | equal | pending |
   123: 
   124: Self-test: 185 checks passed. Test suite sha256: no test suite next to the validator.
   125: 
   126: ## Notes
   127: 
   128: Count: 0 blocking, 0 high, 0 medium, 0 low.
   129: 
   130: No notes.
````


## Instrumento — 08-validator/sensitivity.md

**FONTE INTEGRAL:** `/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/baseline-v1/cell/08-validator/sensitivity.md`  
**SHA-256:** `f63937ccb632ce974b92db243beeb82626db178d9878243496995183c4bd2e20`  
Prefixos `linha:` acrescentados; nenhuma linha da fonte foi omitida.

````markdown
     1: # Validator sensitivity
     2: 
     3: validator sha256: 30ec719ed250cd70922f6e99284add165f715e1d106f73410c1ab0f4b46cb32f
     4: gates sha256: 018b8ddbb1d2d415c19a563260cc07aa347e90bc249b272f31783ee0748e2c6a
     5: canon sha256: 5f659c20cb085231e6400b15f1ec51a65e03543f4924110fd0a02aeeeb99cead
     6: map sha256: 2ccc5b778154eeb4d754c0c021860c61424e5749faa3e984d701bc0c3c35fa43
     7: perturbations: 32 (forbidden-word inserted, absolute-path inserted, html-comment inserted, unbacked-efficacy inserted, brief-canon-link broken, inventory-decides deleted, mapper-decides deleted, dependency-decides deleted, verifier-decides deleted, integrator-decides deleted, reviewer-decides deleted, inventory-canon broken, mapper-canon broken, dependency-canon broken, verifier-canon broken, integrator-canon broken, reviewer-canon broken, inventory-html inserted, mapper-html inserted, dependency-html inserted, verifier-html inserted, integrator-html inserted, reviewer-html inserted, engine-forbidden-word inserted, engine-html inserted, missing-command-path inserted, gate-map-divergence inserted, unjustified-limit inserted, schema-version broken, artifact-ownership duplicated, rubric-changed after-freeze, untracked-note-state inserted)
     8: case sha256: none
     9: 
    10: Generated by `sensitivity.py`: each row injects one known defect into a copy of
    11: the material and checks that the expected gate fails on the expected document (or,
    12: for a defect that empties what the gate reads, is pending there), and did not
    13: before the injection. A row whose gate needs an input that was not provided is
    14: not measured. A perturbation is noisy when another row of the report changed its
    15: result; the pairs are the (document, gate) rows of the baseline report that at
    16: least one measured perturbation targets.
    17: 
    18: | Perturbation | Document | Expected gate | Result |
    19: | --- | --- | --- | --- |
    20: | forbidden-word inserted | `00-brief.md` | `p-terms` | caught |
    21: | absolute-path inserted | `00-brief.md` | `p-anonymity` | caught |
    22: | html-comment inserted | `00-brief.md` | `p-form` | caught |
    23: | unbacked-efficacy inserted | `00-brief.md` | `p-efficacy-mark` | caught |
    24: | brief-canon-link broken | `00-brief.md` | `p-canon-link` | caught |
    25: | inventory-decides deleted | `04-roles/inventory-cartographer.md` | `p-card` | caught |
    26: | mapper-decides deleted | `04-roles/library-mapper.md` | `p-card` | caught |
    27: | dependency-decides deleted | `04-roles/dependency-analyst.md` | `p-card` | caught |
    28: | verifier-decides deleted | `04-roles/evidence-verifier.md` | `p-card` | caught |
    29: | integrator-decides deleted | `04-roles/integrator.md` | `p-card` | caught |
    30: | reviewer-decides deleted | `04-roles/independent-reviewer.md` | `p-card` | caught |
    31: | inventory-canon broken | `04-roles/inventory-cartographer.md` | `p-canon-link` | caught |
    32: | mapper-canon broken | `04-roles/library-mapper.md` | `p-canon-link` | caught |
    33: | dependency-canon broken | `04-roles/dependency-analyst.md` | `p-canon-link` | caught |
    34: | verifier-canon broken | `04-roles/evidence-verifier.md` | `p-canon-link` | caught |
    35: | integrator-canon broken | `04-roles/integrator.md` | `p-canon-link` | caught |
    36: | reviewer-canon broken | `04-roles/independent-reviewer.md` | `p-canon-link` | caught |
    37: | inventory-html inserted | `04-roles/inventory-cartographer.md` | `p-form` | caught |
    38: | mapper-html inserted | `04-roles/library-mapper.md` | `p-form` | caught |
    39: | dependency-html inserted | `04-roles/dependency-analyst.md` | `p-form` | caught |
    40: | verifier-html inserted | `04-roles/evidence-verifier.md` | `p-form` | caught |
    41: | integrator-html inserted | `04-roles/integrator.md` | `p-form` | caught |
    42: | reviewer-html inserted | `04-roles/independent-reviewer.md` | `p-form` | caught |
    43: | engine-forbidden-word inserted | `09-engine/README.md` | `p-terms` | caught |
    44: | engine-html inserted | `09-engine/README.md` | `p-form` | caught |
    45: | missing-command-path inserted | `03-artifacts.json` | `p-references` | caught |
    46: | gate-map-divergence inserted | `06-gates.md` | `p-references` | caught |
    47: | unjustified-limit inserted | `06-gates.md` | `p-limit` | caught |
    48: | schema-version broken | `05-contracts/acceptance-record.schema.json` | `p-contract-shape` | caught |
    49: | artifact-ownership duplicated | `03-artifacts.json` | `p-declared` | caught |
    50: | rubric-changed after-freeze | `07-rubric.md` | `p-frozen-rubric` | caught |
    51: | untracked-note-state inserted | `state/notes-status.jsonl` | `p-notes` | caught |
    52: 
    53: Caught 32 of 32.
    54: Noisy: 0 of 32.
    55: Pairs covered: 32 of 101.
````


## Instrumento — 08-validator/perturbations.json

**FONTE INTEGRAL:** `/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/baseline-v1/cell/08-validator/perturbations.json`  
**SHA-256:** `8c0d81c5233e0cc1ace4623afe539318e5484c7d97a7d5b765bfad4c603dc6ac`  
Prefixos `linha:` acrescentados; nenhuma linha da fonte foi omitida.

````json
     1: [
     2:   {"name": "forbidden-word inserted", "document": "00-brief.md", "old": "## Non-negotiables", "new": "## Non-negotiables of the pipeline", "gate": "p-terms"},
     3:   {"name": "absolute-path inserted", "document": "00-brief.md", "old": "## Owner decisions", "new": "## Owner decisions (see /etc/brief.txt)", "gate": "p-anonymity"},
     4:   {"name": "html-comment inserted", "document": "00-brief.md", "old": "## Non-negotiables", "new": "## Non-negotiables <!-- hidden -->", "gate": "p-form"},
     5:   {"name": "unbacked-efficacy inserted", "document": "00-brief.md", "old": "- A validade do método neste alvo", "new": "- The method pays off. A validade do método neste alvo", "gate": "p-efficacy-mark"},
     6:   {"name": "brief-canon-link broken", "document": "00-brief.md", "old": "Canon: [02-canon.json](02-canon.json)", "new": "Canon: [02-canon.json](missing-canon.json)", "gate": "p-canon-link"},
     7: 
     8:   {"name": "inventory-decides deleted", "document": "04-roles/inventory-cartographer.md", "old": "**Decides:**", "new": "**Also:**", "gate": "p-card"},
     9:   {"name": "mapper-decides deleted", "document": "04-roles/library-mapper.md", "old": "**Decides:**", "new": "**Also:**", "gate": "p-card"},
    10:   {"name": "dependency-decides deleted", "document": "04-roles/dependency-analyst.md", "old": "**Decides:**", "new": "**Also:**", "gate": "p-card"},
    11:   {"name": "verifier-decides deleted", "document": "04-roles/evidence-verifier.md", "old": "**Decides:**", "new": "**Also:**", "gate": "p-card"},
    12:   {"name": "integrator-decides deleted", "document": "04-roles/integrator.md", "old": "**Decides:**", "new": "**Also:**", "gate": "p-card"},
    13:   {"name": "reviewer-decides deleted", "document": "04-roles/independent-reviewer.md", "old": "**Decides:**", "new": "**Also:**", "gate": "p-card"},
    14: 
    15:   {"name": "inventory-canon broken", "document": "04-roles/inventory-cartographer.md", "old": "Canon: [02-canon.json](../02-canon.json)", "new": "Canon: [02-canon.json](../missing-canon.json)", "gate": "p-canon-link"},
    16:   {"name": "mapper-canon broken", "document": "04-roles/library-mapper.md", "old": "Canon: [02-canon.json](../02-canon.json)", "new": "Canon: [02-canon.json](../missing-canon.json)", "gate": "p-canon-link"},
    17:   {"name": "dependency-canon broken", "document": "04-roles/dependency-analyst.md", "old": "Canon: [02-canon.json](../02-canon.json)", "new": "Canon: [02-canon.json](../missing-canon.json)", "gate": "p-canon-link"},
    18:   {"name": "verifier-canon broken", "document": "04-roles/evidence-verifier.md", "old": "Canon: [02-canon.json](../02-canon.json)", "new": "Canon: [02-canon.json](../missing-canon.json)", "gate": "p-canon-link"},
    19:   {"name": "integrator-canon broken", "document": "04-roles/integrator.md", "old": "Canon: [02-canon.json](../02-canon.json)", "new": "Canon: [02-canon.json](../missing-canon.json)", "gate": "p-canon-link"},
    20:   {"name": "reviewer-canon broken", "document": "04-roles/independent-reviewer.md", "old": "Canon: [02-canon.json](../02-canon.json)", "new": "Canon: [02-canon.json](../missing-canon.json)", "gate": "p-canon-link"},
    21: 
    22:   {"name": "inventory-html inserted", "document": "04-roles/inventory-cartographer.md", "old": "**Notes it emits:**", "new": "**Notes it emits:** <!-- hidden -->", "gate": "p-form"},
    23:   {"name": "mapper-html inserted", "document": "04-roles/library-mapper.md", "old": "**Notes it emits:**", "new": "**Notes it emits:** <!-- hidden -->", "gate": "p-form"},
    24:   {"name": "dependency-html inserted", "document": "04-roles/dependency-analyst.md", "old": "**Notes it emits:**", "new": "**Notes it emits:** <!-- hidden -->", "gate": "p-form"},
    25:   {"name": "verifier-html inserted", "document": "04-roles/evidence-verifier.md", "old": "**Notes it emits:**", "new": "**Notes it emits:** <!-- hidden -->", "gate": "p-form"},
    26:   {"name": "integrator-html inserted", "document": "04-roles/integrator.md", "old": "**Notes it emits:**", "new": "**Notes it emits:** <!-- hidden -->", "gate": "p-form"},
    27:   {"name": "reviewer-html inserted", "document": "04-roles/independent-reviewer.md", "old": "**Notes it emits:**", "new": "**Notes it emits:** <!-- hidden -->", "gate": "p-form"},
    28: 
    29:   {"name": "engine-forbidden-word inserted", "document": "09-engine/README.md", "old": "## Montagem incremental por hashes", "new": "## Montagem incremental por hashes without pipeline", "gate": "p-terms"},
    30:   {"name": "engine-html inserted", "document": "09-engine/README.md", "old": "## Montagem incremental por hashes", "new": "## Montagem incremental por hashes <!-- hidden -->", "gate": "p-form"},
    31:   {"name": "missing-command-path inserted", "document": "03-artifacts.json", "old": "\"command\": null", "new": "\"command\": \"python3 missing-control-script.py\"", "gate": "p-references"},
    32:   {"name": "gate-map-divergence inserted", "document": "06-gates.md", "old": "| `p-terms` | `cell-brief`,", "new": "| `p-terms` | `cell-cards`,", "gate": "p-references"},
    33:   {"name": "unjustified-limit inserted", "document": "06-gates.md", "old": "[brief] jargão canônico evita traduções caseiras e deriva entre todos os papéis participantes", "new": "short", "gate": "p-limit"},
    34:   {"name": "schema-version broken", "document": "05-contracts/acceptance-record.schema.json", "old": "\"contract_version\": \"1\"", "new": "\"contract_version\": \"2\"", "gate": "p-contract-shape"},
    35:   {"name": "artifact-ownership duplicated", "document": "03-artifacts.json", "old": "\"paths\": [\"05-contracts/*.schema.json\"]", "new": "\"paths\": [\"02-canon.json\"]", "gate": "p-declared"},
    36:   {"name": "rubric-changed after-freeze", "document": "07-rubric.md", "old": "Cada dimensão recebe score inteiro de 1 a 5", "new": "Cada dimensão recebe score arbitrário de 1 a 5", "gate": "p-frozen-rubric", "needs_rubric_hash": true},
    37:   {"name": "untracked-note-state inserted", "document": "state/notes-status.jsonl", "old": "", "new": "{\"ref\":\"notes:1\",\"status\":\"open\",\"summary\":\"State without a corresponding note.\"}\n", "gate": "p-notes", "needs_notes": true}
    38: ]
````


## Instrumento — 08-validator/check_inventory.py

**FONTE INTEGRAL:** `/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/baseline-v1/cell/08-validator/check_inventory.py`  
**SHA-256:** `a2b4df58791fba7450db6f86e03e2dc3fb5a53d408a6282afda05fc0bbcedd7e`  
Prefixos `linha:` acrescentados; nenhuma linha da fonte foi omitida.

````python
     1: #!/usr/bin/env python3
     2: """Validate the inventory without inventing results for absent library maps."""
     3: 
     4: from __future__ import annotations
     5: 
     6: import argparse
     7: from dataclasses import dataclass
     8: import importlib.util
     9: import json
    10: import os
    11: from pathlib import Path
    12: import subprocess
    13: import sys
    14: from types import ModuleType
    15: from typing import Callable
    16: 
    17: CELL_ROOT = Path(__file__).resolve().parents[1]
    18: DEFAULT_MAPPING_ROOT = (CELL_ROOT / "../mapeamento/v1").resolve()
    19: DEFAULT_TREE_ROOT = CELL_ROOT.parents[2]
    20: SCHEMA_PATH = CELL_ROOT / "05-contracts" / "library-inventory.schema.json"
    21: VALIDATOR_PATH = CELL_ROOT / "08-validator" / "validator.py"
    22: 
    23: 
    24: class InventoryInputError(ValueError):
    25:     """The inventory cannot be inspected as the declared JSON document."""
    26: 
    27: 
    28: @dataclass(frozen=True)
    29: class InventoryReport:
    30:     """Measurements and findings produced by the inventory-local checks."""
    31: 
    32:     inventory_path: Path
    33:     schema_errors: tuple[str, ...]
    34:     structure_errors: tuple[str, ...]
    35:     citation_errors: tuple[str, ...]
    36:     coverage_errors: tuple[str, ...]
    37:     citations_total: int
    38:     project_total: int
    39:     eligible_total: int
    40:     not_library_total: int
    41:     checkout_total: int
    42:     worktree_total: int
    43:     pending_eligible: tuple[str, ...]
    44:     evidence_paths: tuple[Path, ...]
    45: 
    46:     @property
    47:     def passed(self) -> bool:
    48:         """Whether all checks that can run without map production passed."""
    49:         return not (
    50:             self.schema_errors
    51:             or self.structure_errors
    52:             or self.citation_errors
    53:             or self.coverage_errors
    54:         )
    55: 
    56: 
    57: def load_cell_validator() -> ModuleType:
    58:     """Load the distributed checker to share its schema and hash policies."""
    59:     specification = importlib.util.spec_from_file_location("inventory_cell_validator", VALIDATOR_PATH)
    60:     if specification is None or specification.loader is None:
    61:         raise InventoryInputError(f"Cannot load cell validator from {VALIDATOR_PATH}")
    62:     module = importlib.util.module_from_spec(specification)
    63:     sys.modules[specification.name] = module
    64:     specification.loader.exec_module(module)
    65:     return module
    66: 
    67: 
    68: def resolve_root_commit(checkout: Path) -> str:
    69:     """Resolve one checkout's root commit with a local, read-only git query."""
    70:     completed = subprocess.run(
    71:         ["git", "-C", str(checkout), "rev-list", "--max-parents=0", "HEAD"],
    72:         check=False,
    73:         capture_output=True,
    74:         text=True,
    75:     )
    76:     if completed.returncode != 0:
    77:         raise InventoryInputError(f"Cannot resolve project identity for {checkout}: {completed.stderr.strip()}")
    78:     roots = sorted(line.strip() for line in completed.stdout.splitlines() if line.strip())
    79:     if not roots:
    80:         raise InventoryInputError(f"Checkout has no root commit: {checkout}")
    81:     return roots[0]
    82: 
    83: 
    84: def load_inventory(inventory_path: Path) -> dict:
    85:     """Read the inventory and reject an empty or structurally unusable catalog."""
    86:     try:
    87:         payload = json.loads(inventory_path.read_text(encoding="utf-8"))
    88:     except (OSError, json.JSONDecodeError) as exc:
    89:         raise InventoryInputError(f"Cannot read inventory {inventory_path}: {exc}") from exc
    90:     if not isinstance(payload, dict) or not isinstance(payload.get("projects"), list):
    91:         raise InventoryInputError("Inventory must be an object with a projects array")
    92:     if not payload["projects"]:
    93:         raise InventoryInputError("Discovery requires a non-empty projects array")
    94:     return payload
    95: 
    96: 
    97: def worktree_rule_applies(relative_path: str) -> bool:
    98:     """Apply the canon's mechanical exclusion for auxiliary checkout paths."""
    99:     path = Path(relative_path)
   100:     return path.name.endswith("_worktree") or path.parts[0] == "worktrees"
   101: 
   102: 
   103: def duplicate_values(values: list[str]) -> set[str]:
   104:     """Return every value that occurs more than once."""
   105:     return {value for value in values if values.count(value) > 1}
   106: 
   107: 
   108: def check_discovery(payload: dict, tree_root: Path) -> tuple[list[str], dict[str, Path]]:
   109:     """Check deduplication, checkout selection and complete tree discovery."""
   110:     projects = payload["projects"]
   111:     errors = [f"duplicate library_id '{value}'" for value in duplicate_values(
   112:         [project["library_id"] for project in projects])]
   113:     errors += [f"duplicate project identity '{value}'" for value in duplicate_values(
   114:         [project["root_commit"] for project in projects])]
   115:     checkout_paths = [checkout["path"] for project in projects for checkout in project["checkouts"]]
   116:     errors += [f"duplicate checkout path '{value}'" for value in duplicate_values(checkout_paths)]
   117:     selected: dict[str, Path] = {}
   118:     for project in projects:
   119:         chosen = [item for item in project["checkouts"] if item["selected"]]
   120:         library_id = project["library_id"]
   121:         if len(chosen) != 1:
   122:             errors.append(f"project '{library_id}' must select exactly one checkout")
   123:             continue
   124:         if chosen[0]["worktree"]:
   125:             errors.append(f"project '{library_id}' selects an auxiliary worktree")
   126:             continue
   127:         selected[library_id] = tree_root / chosen[0]["path"]
   128:     errors += check_tree_coverage(projects, checkout_paths, tree_root)
   129:     return errors, selected
   130: 
   131: 
   132: def check_tree_coverage(projects: list[dict], checkout_paths: list[str], tree_root: Path) -> list[str]:
   133:     """Compare the real immediate tree entries with the represented checkouts."""
   134:     errors: list[str] = []
   135:     for project in projects:
   136:         for checkout in project["checkouts"]:
   137:             path = tree_root / checkout["path"]
   138:             if not path.is_dir():
   139:                 errors.append(f"checkout does not exist: {checkout['path']}")
   140:             marked = worktree_rule_applies(checkout["path"])
   141:             if checkout["worktree"] != marked:
   142:                 errors.append(f"worktree flag disagrees with checkout rule: {checkout['path']}")
   143:     actual = {path.name for path in tree_root.iterdir() if path.is_dir() and path.name != "worktrees"}
   144:     represented = {Path(path).parts[0] for path in checkout_paths if Path(path).parts[0] != "worktrees"}
   145:     errors += [f"unrepresented tree entry: {name}" for name in sorted(actual - represented)]
   146:     errors += [f"represented tree entry is absent: {name}" for name in sorted(represented - actual)]
   147:     return errors
   148: 
   149: 
   150: def check_selected_identities(
   151:     payload: dict,
   152:     selected: dict[str, Path],
   153:     root_resolver: Callable[[Path], str],
   154: ) -> list[str]:
   155:     """Confirm selected checkouts against the declared root-commit identity."""
   156:     errors: list[str] = []
   157:     for project in payload["projects"]:
   158:         library_id = project["library_id"]
   159:         if library_id not in selected:
   160:             continue
   161:         try:
   162:             observed = root_resolver(selected[library_id])
   163:         except InventoryInputError as exc:
   164:             errors.append(str(exc))
   165:             continue
   166:         if observed != project["root_commit"]:
   167:             errors.append(
   168:                 f"project '{library_id}' declares {project['root_commit']} but checkout resolves {observed}"
   169:             )
   170:     return errors
   171: 
   172: 
   173: def map_file(mapping_root: Path, project: dict) -> Path | None:
   174:     """Resolve a declared map path without allowing escape from the mapping root."""
   175:     if project["map_path"] is None:
   176:         return None
   177:     candidate = (mapping_root / project["map_path"]).resolve()
   178:     try:
   179:         candidate.relative_to(mapping_root.resolve())
   180:     except ValueError:
   181:         return None
   182:     return candidate
   183: 
   184: 
   185: def check_classifications(payload: dict, mapping_root: Path, require_maps: bool) -> tuple[list[str], list[str], list[str]]:
   186:     """Check eligibility invariants and measure only coverage that currently exists."""
   187:     structure: list[str] = []
   188:     coverage: list[str] = []
   189:     pending: list[str] = []
   190:     for project in payload["projects"]:
   191:         library_id = project["library_id"]
   192:         eligibility = project["eligibility"]
   193:         status = project["coverage_status"]
   194:         exclusion = project["exclusion_kind"]
   195:         if eligibility == "eligible":
   196:             structure += check_eligible_project(project)
   197:             if status == "pending":
   198:                 pending.append(library_id)
   199:                 if require_maps:
   200:                     coverage.append(f"eligible target '{library_id}' has no map")
   201:         elif eligibility == "not-library":
   202:             if (status, exclusion, project["map_path"]) != ("excluded-by-not-library", "not-library", None):
   203:                 structure.append(f"not-library project '{library_id}' has inconsistent exclusion fields")
   204:         elif eligibility == "pending":
   205:             pending.append(library_id)
   206:             coverage.append(f"project '{library_id}' remains unclassified")
   207:         else:
   208:             structure.append(f"duplicate project '{library_id}' must be consolidated by identity")
   209:         candidate = map_file(mapping_root, project)
   210:         if status == "mapped" and (candidate is None or not candidate.is_file()):
   211:             coverage.append(f"mapped target '{library_id}' has no valid map file")
   212:         if status == "pending" and eligibility == "eligible" and candidate is not None and candidate.is_file():
   213:             coverage.append(f"pending target '{library_id}' already has a map file")
   214:     return structure, coverage, sorted(pending)
   215: 
   216: 
   217: def check_eligible_project(project: dict) -> list[str]:
   218:     """Validate fields whose values depend on eligible-project semantics."""
   219:     library_id = project["library_id"]
   220:     errors: list[str] = []
   221:     if project["exclusion_kind"] != "none" and project["coverage_status"] != "excluded-by-owner":
   222:         errors.append(f"eligible project '{library_id}' has an automatic exclusion")
   223:     if project["map_path"] is None:
   224:         errors.append(f"eligible project '{library_id}' has no declared map position")
   225:     if project["coverage_status"] == "excluded-by-owner":
   226:         if project["owner_decision"] != "production-exclusions":
   227:             errors.append(f"owner exclusion of '{library_id}' lacks production-exclusions")
   228:     elif project["owner_decision"] is not None:
   229:         errors.append(f"eligible project '{library_id}' names an owner decision without owner exclusion")
   230:     return errors
   231: 
   232: 
   233: def check_citations(
   234:     payload: dict,
   235:     selected: dict[str, Path],
   236:     mapping_root: Path,
   237: ) -> tuple[list[str], int, tuple[Path, ...]]:
   238:     """Resolve every evidence line and connect each project to report evidence."""
   239:     errors: list[str] = []
   240:     evidence_paths: list[Path] = []
   241:     total = 0
   242:     for project in payload["projects"]:
   243:         library_id = project["library_id"]
   244:         if not project["evidence"]:
   245:             errors.append(f"project '{library_id}' has an unreferenced structural claim")
   246:         if library_id not in selected:
   247:             total += len(project["evidence"])
   248:             continue
   249:         for evidence in project["evidence"]:
   250:             total += 1
   251:             errors += check_one_citation(project, evidence, selected[library_id], evidence_paths)
   252:     guide_path = mapping_root / "inventario" / "README.md"
   253:     errors += check_inventory_guide(payload, guide_path)
   254:     return errors, total, tuple(sorted(set(evidence_paths), key=lambda path: path.as_posix()))
   255: 
   256: 
   257: def check_one_citation(project: dict, evidence: dict, checkout: Path, evidence_paths: list[Path]) -> list[str]:
   258:     """Resolve one citation to a real source line and optional symbol."""
   259:     library_id = project["library_id"]
   260:     if evidence["root_commit"] != project["root_commit"]:
   261:         return [f"citation root commit differs from project '{library_id}'"]
   262:     relative_name, line_text = evidence["citation"].rsplit(":", 1)
   263:     source = (checkout / relative_name).resolve()
   264:     try:
   265:         source.relative_to(checkout.resolve())
   266:     except ValueError:
   267:         return [f"citation escapes checkout '{library_id}': {evidence['citation']}"]
   268:     if not source.is_file():
   269:         return [f"citation source does not exist for '{library_id}': {evidence['citation']}"]
   270:     lines = source.read_text(encoding="utf-8-sig").splitlines()
   271:     line_number = int(line_text)
   272:     if line_number > len(lines):
   273:         return [f"citation line is outside the source file for '{library_id}': {evidence['citation']}"]
   274:     symbol = evidence["symbol"]
   275:     if symbol is not None and symbol not in lines[line_number - 1]:
   276:         return [f"citation symbol is absent from the cited line for '{library_id}': {symbol}"]
   277:     evidence_paths.append(source)
   278:     return []
   279: 
   280: 
   281: def check_inventory_guide(payload: dict, guide_path: Path) -> list[str]:
   282:     """Require every project row and its evidence to appear in the report."""
   283:     if not guide_path.is_file():
   284:         return [f"inventory report is missing: {guide_path}"]
   285:     guide = guide_path.read_text(encoding="utf-8")
   286:     errors: list[str] = []
   287:     for project in payload["projects"]:
   288:         if f"`{project['library_id']}`" not in guide:
   289:             errors.append(f"inventory report has no row for '{project['library_id']}'")
   290:         for evidence in project["evidence"]:
   291:             if evidence["citation"] not in guide:
   292:                 errors.append(
   293:                     f"inventory report omits evidence for '{project['library_id']}': {evidence['citation']}"
   294:                 )
   295:     return errors
   296: 
   297: 
   298: def validate_inventory(
   299:     inventory_path: Path,
   300:     tree_root: Path,
   301:     schema_path: Path,
   302:     mapping_root: Path,
   303:     require_maps: bool = False,
   304:     root_resolver: Callable[[Path], str] | None = None,
   305: ) -> InventoryReport:
   306:     """Run schema, structural, citation and currently possible coverage checks."""
   307:     payload = load_inventory(inventory_path)
   308:     validator = load_cell_validator()
   309:     schema_text = json.dumps(payload, ensure_ascii=False)
   310:     schema = json.loads(schema_path.read_text(encoding="utf-8"))
   311:     schema_errors = tuple(validator.validate_data_text(schema_text, schema, schema_path.name))
   312:     discovery_errors, selected = check_discovery(payload, tree_root)
   313:     resolver = root_resolver or resolve_root_commit
   314:     discovery_errors += check_selected_identities(payload, selected, resolver)
   315:     class_errors, coverage_errors, pending = check_classifications(payload, mapping_root, require_maps)
   316:     citation_errors, total, evidence_paths = check_citations(payload, selected, mapping_root)
   317:     projects = payload["projects"]
   318:     checkouts = [checkout for project in projects for checkout in project["checkouts"]]
   319:     return InventoryReport(
   320:         inventory_path=inventory_path,
   321:         schema_errors=schema_errors,
   322:         structure_errors=tuple(discovery_errors + class_errors),
   323:         citation_errors=tuple(citation_errors),
   324:         coverage_errors=tuple(coverage_errors),
   325:         citations_total=total,
   326:         project_total=len(projects),
   327:         eligible_total=sum(project["eligibility"] == "eligible" for project in projects),
   328:         not_library_total=sum(project["eligibility"] == "not-library" for project in projects),
   329:         checkout_total=len(checkouts),
   330:         worktree_total=sum(checkout["worktree"] for checkout in checkouts),
   331:         pending_eligible=tuple(pending),
   332:         evidence_paths=evidence_paths,
   333:     )
   334: 
   335: 
   336: def input_record(cell_root: Path, path: Path, validator: ModuleType) -> dict[str, str]:
   337:     """Hash one measured input using the validator's portable relative path policy."""
   338:     relative = Path(os.path.relpath(path.resolve(), start=cell_root.resolve())).as_posix()
   339:     return {"path": relative, "sha256": validator.content_digest(path)}
   340: 
   341: 
   342: def domain_result(gate: str, magnitude: str, limit: str, inputs: list[dict[str, str]]) -> dict:
   343:     """Build a passing domain result in the cell's closed result contract."""
   344:     return {
   345:         "contract_version": "1",
   346:         "gate": gate,
   347:         "magnitude": magnitude,
   348:         "limit": limit,
   349:         "result": "pass",
   350:         "inputs": inputs,
   351:     }
   352: 
   353: 
   354: def write_inventory_domain_results(
   355:     report: InventoryReport,
   356:     cell_root: Path,
   357:     schema_path: Path,
   358:     checks_dir: Path,
   359: ) -> None:
   360:     """Emit only the self-contained schema result for this production wave."""
   361:     if not report.passed:
   362:         raise InventoryInputError("Refusing to emit passing results for an invalid inventory")
   363:     validator = load_cell_validator()
   364:     checks_dir.mkdir(parents=True, exist_ok=True)
   365:     schema_inputs = [input_record(cell_root, path, validator) for path in (report.inventory_path, schema_path)]
   366:     result = domain_result(
   367:         "d-schema-validation",
   368:         "0 invalid documents; 0 unknown fields",
   369:         "0 invalid documents; 0 unknown fields",
   370:         schema_inputs,
   371:     )
   372:     output = checks_dir / "schema-validation.json"
   373:     output.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
   374: 
   375: 
   376: def print_report(report: InventoryReport) -> None:
   377:     """Print stable, literal measurements and every finding for capture."""
   378:     for gate, errors in (
   379:         ("d-schema-validation", report.schema_errors),
   380:         ("inventory-structure", report.structure_errors),
   381:         ("d-citation-resolution", report.citation_errors),
   382:     ):
   383:         print(f"{gate}: {'pass' if not errors else 'fail'}")
   384:         for error in errors:
   385:             print(f"  - {error}")
   386:     coverage_state = "fail" if report.coverage_errors else "pending" if report.pending_eligible else "pass"
   387:     print(f"d-coverage: {coverage_state}")
   388:     for error in report.coverage_errors:
   389:         print(f"  - {error}")
   390:     print(
   391:         "inventory-magnitude: "
   392:         f"{report.project_total} project identities; {report.eligible_total} eligible; "
   393:         f"{report.not_library_total} not-library; {report.checkout_total} checkouts; "
   394:         f"{report.worktree_total} worktrees"
   395:     )
   396:     print(f"citation-magnitude: {report.citations_total} citations inspected")
   397:     print(f"coverage-pending: {', '.join(report.pending_eligible) if report.pending_eligible else 'none'}")
   398: 
   399: 
   400: def main(argv: list[str] | None = None) -> int:
   401:     """Run the inventory-local gate set from the production cell."""
   402:     parser = argparse.ArgumentParser(description=__doc__)
   403:     parser.add_argument("--tree-root", type=Path, default=DEFAULT_TREE_ROOT)
   404:     parser.add_argument("--mapping-root", type=Path, default=DEFAULT_MAPPING_ROOT)
   405:     parser.add_argument("--require-maps", action="store_true")
   406:     parser.add_argument("--emit-results", action="store_true")
   407:     args = parser.parse_args(argv)
   408:     mapping_root = args.mapping_root.resolve()
   409:     report = validate_inventory(
   410:         inventory_path=mapping_root / "inventario" / "bibliotecas.json",
   411:         tree_root=args.tree_root.resolve(),
   412:         schema_path=SCHEMA_PATH,
   413:         mapping_root=mapping_root,
   414:         require_maps=args.require_maps,
   415:     )
   416:     print_report(report)
   417:     if args.emit_results and report.passed:
   418:         write_inventory_domain_results(report, CELL_ROOT, SCHEMA_PATH, mapping_root / "checks")
   419:         print("domain-results-emitted: schema-validation.json")
   420:         print("domain-results-not-emitted: citation-resolution.json (external evidence inputs)")
   421:         print("domain-results-pending: coverage.json requires the library maps")
   422:     return 0 if report.passed else 1
   423: 
   424: 
   425: if __name__ == "__main__":
   426:     raise SystemExit(main())
````


## Instrumento — 08-validator/check_mapping.py

**FONTE INTEGRAL:** `/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/baseline-v1/cell/08-validator/check_mapping.py`  
**SHA-256:** `e30cec3dbe47cde733e8ddec4571c7082b207f5ea8e29dcef961047285cc6e3e`  
Prefixos `linha:` acrescentados; nenhuma linha da fonte foi omitida.

````python
     1: #!/usr/bin/env python3
     2: """Verify mapping citations, schemas, cross-references and final coverage."""
     3: 
     4: from __future__ import annotations
     5: 
     6: import argparse
     7: from collections import Counter, defaultdict
     8: from dataclasses import dataclass, field
     9: import hashlib
    10: import importlib.util
    11: import io
    12: import json
    13: import os
    14: from pathlib import Path
    15: import re
    16: import subprocess
    17: import sys
    18: from typing import Callable, Iterable
    19: 
    20: import check_inventory
    21: 
    22: CELL_ROOT = Path(__file__).resolve().parents[1]
    23: DEFAULT_MAPPING_ROOT = (CELL_ROOT / "../mapeamento/v1").resolve()
    24: DEFAULT_TREE_ROOT = CELL_ROOT.parents[2]
    25: DEFAULT_AUXILIARY_ROOT = CELL_ROOT.parents[4] / "home2" / "tmp"
    26: EXTERNAL_CHECKOUT_ROOT = CELL_ROOT.parents[5] / "up21"
    27: EXTERNAL_CHECKOUTS = {"adaptador_itp", "BaseGeof", "grid", "LibEngine", "cctools-7.4"}
    28: DEPENDENCY_DATA = "mapeamento-arquitetural/dependency-analyst/dependency_graph_data.py"
    29: CONTRACTS_ROOT = CELL_ROOT / "05-contracts"
    30: EVIDENCE_ID = re.compile(r"evidence:[a-z0-9][a-z0-9_.:-]*[a-z0-9_.-]")
    31: HEX_COMMIT = re.compile(r"^[0-9a-f]{40}$")
    32: CITATION = re.compile(r"^(?!/)(?!.*(?:^|/)\.\./)[^\s:]+:[1-9][0-9]*$")
    33: SOURCE_KINDS = {"code-header", "code-source", "build", "binding"}
    34: SYMBOL_CONTEXT_LINES = 32
    35: WORKING_EVIDENCE_IDS = frozenset({"evidence:tupi:working-itpheader-minmax"})
    36: 
    37: # HEADs declared by the mapper reports. Evidence never silently moves to a
    38: # different checkout revision. Only the explicit id above is working-tree data.
    39: DECLARED_HEADS = {
    40:     "ent_geovation": "0bfc01128c93ebb49053ce1fe99f2b3b7cc31554",
    41:     "sai_geovation": "1a7c232897d552c26ab3df14c768d69e4f1de682",
    42:     "ent_itp": "39d7a20c239ac1f5d8ec7c1092705655b65ee0ad",
    43:     "itp": "595fc12e0fc5e74ff54b46c66f99906e0be857d4",
    44:     "itp-external": "5cf7f7267c32192e339e10e6deddb4d6d810e2c0",
    45:     "pyitp": "306c1e7bed9851f319a0b9cf348a6791d6e54cc6",
    46:     "sai_itp": "a7c24873ec5182cb400f757c68168ea1a5daaac6",
    47:     "templates": "888a07903ba3a369ef0928036ebb19a4114fd0d2",
    48:     "tupi": "fc30525a444f9dd385e93e9f855d6ae06e85eeff",
    49:     "uitp_indexer": "8c4f34777c5207570ee62c6de9c05991d1b5f2fb",
    50:     "xtplib_c": "8be9a2b1b959f5a1857d015f1e84fed976d425c3",
    51: }
    52: 
    53: AUXILIARY_CATALOGS = {
    54:     "tupi": "mapper-tupi-evidence.json",
    55:     "uitp_indexer": "mapeamento-arquitetural/mapper-uitp-indexer.md",
    56:     "xtplib_c": "mapeamento-arquitetural/mapper-xtplib-c.md",
    57: }
    58: 
    59: SCHEMA_BY_ARTIFACT = {
    60:     "library-inventory": "library-inventory.schema.json",
    61:     "library-maps": "library-map.schema.json",
    62:     "public-api-catalog": "public-api-catalog.schema.json",
    63:     "state-ownership-analysis": "state-ownership.schema.json",
    64:     "dependency-graph": "dependency-graph.schema.json",
    65:     "evidence-report": "evidence-report.schema.json",
    66:     "assembly-manifest": "assembly-manifest.schema.json",
    67:     "acceptance-record": "acceptance-record.schema.json",
    68: }
    69: 
    70: 
    71: class MappingInputError(ValueError):
    72:     """The checker cannot execute because its own invocation is invalid."""
    73: 
    74: 
    75: @dataclass
    76: class EvidenceRecord:
    77:     """One contracted evidence id and its measured resolution."""
    78: 
    79:     evidence_id: str
    80:     library_id: str
    81:     checkout: str
    82:     root_commit: str
    83:     citation: str
    84:     symbol: str | None
    85:     source_kind: str
    86:     resolution: str = "pending"
    87:     origin: str = ""
    88: 
    89:     def as_json(self) -> dict:
    90:         """Return the closed evidence-report representation."""
    91:         return {
    92:             "evidence_id": self.evidence_id,
    93:             "checkout": self.checkout,
    94:             "root_commit": self.root_commit,
    95:             "citation": self.citation,
    96:             "symbol": self.symbol,
    97:             "source_kind": self.source_kind,
    98:             "resolution": self.resolution,
    99:         }
   100: 
   101: 
   102: @dataclass
   103: class Finding:
   104:     """One measured failure routed to its artifact of origin."""
   105: 
   106:     gate: str
   107:     artifact: str
   108:     library_id: str
   109:     message: str
   110: 
   111: 
   112: @dataclass
   113: class SourceText:
   114:     """Source material and its digest under the cell hash policy."""
   115: 
   116:     text: str
   117:     sha256: str
   118:     mode: str
   119:     checkout: str
   120:     revision: str
   121:     relative_path: str
   122: 
   123: 
   124: @dataclass
   125: class MappingReport:
   126:     """Mutable measurements collected by one complete checker run."""
   127: 
   128:     findings: list[Finding] = field(default_factory=list)
   129:     evidence: dict[str, EvidenceRecord] = field(default_factory=dict)
   130:     claims: list[dict] = field(default_factory=list)
   131:     snapshots: dict[str, SourceText] = field(default_factory=dict)
   132:     citation_stats: dict[str, Counter] = field(default_factory=lambda: defaultdict(Counter))
   133:     schema_documents: int = 0
   134:     schema_invalid_documents: int = 0
   135:     schema_unknown_fields: int = 0
   136:     relation_errors: int = 0
   137:     coverage: dict = field(default_factory=dict)
   138:     manifest: dict = field(default_factory=dict)
   139:     input_files: dict[str, set[Path]] = field(default_factory=lambda: defaultdict(set))
   140: 
   141:     def fail(self, gate: str, artifact: str, library_id: str, message: str) -> None:
   142:         """Append a failure without converting it into a map edit."""
   143:         self.findings.append(Finding(gate, artifact, library_id, message))
   144: 
   145: 
   146: @dataclass(frozen=True)
   147: class DocumentSpec:
   148:     """A structured artifact and its contract."""
   149: 
   150:     artifact: str
   151:     path: Path
   152:     schema_path: Path
   153:     library_id: str = ""
   154: 
   155: 
   156: CommandRunner = Callable[..., subprocess.CompletedProcess]
   157: 
   158: 
   159: def run_command(argv: list[str]) -> subprocess.CompletedProcess:
   160:     """Run one read-only command with an explicit argument vector."""
   161:     return subprocess.run(argv, check=False, capture_output=True)
   162: 
   163: 
   164: class SourceReader:
   165:     """Resolve frozen HEAD or explicitly declared working-tree source data."""
   166: 
   167:     def __init__(self, tree_root: Path, runner: CommandRunner = run_command) -> None:
   168:         self.tree_root = tree_root.resolve()
   169:         self.runner = runner
   170:         self.cache: dict[tuple[str, str, str, str], SourceText] = {}
   171:         self.checkout_errors: dict[str, str] = {}
   172:         self.current_heads: dict[str, str] = {}
   173: 
   174:     def checkout_root(self, checkout: str) -> Path:
   175:         """Locate internal and explicitly declared up21 provider checkouts."""
   176:         if checkout in EXTERNAL_CHECKOUTS:
   177:             return EXTERNAL_CHECKOUT_ROOT / checkout
   178:         return self.tree_root / checkout
   179: 
   180:     def checkout_error(self, checkout: str) -> str:
   181:         """Return a cached wrong/stale-checkout diagnosis, if any."""
   182:         if checkout in self.checkout_errors:
   183:             return self.checkout_errors[checkout]
   184:         expected = DECLARED_HEADS.get(checkout)
   185:         if expected is None and checkout not in EXTERNAL_CHECKOUTS:
   186:             error = f"checkout '{checkout}' has no declared evidence provenance"
   187:             self.checkout_errors[checkout] = error
   188:             return error
   189:         checkout_path = self.checkout_root(checkout)
   190:         command = ["git", "-c", f"safe.directory={checkout_path}", "-C", str(checkout_path), "rev-parse", "HEAD"]
   191:         completed = self.runner(command)
   192:         observed = completed.stdout.decode("utf-8").strip() if completed.returncode == 0 else ""
   193:         if not HEX_COMMIT.fullmatch(observed):
   194:             detail = completed.stderr.decode("utf-8", errors="replace").strip()
   195:             error = f"cannot resolve HEAD for '{checkout}': {detail}"
   196:         elif expected is not None and observed != expected:
   197:             error = f"stale/wrong checkout '{checkout}': declared HEAD {expected}, observed {observed}"
   198:         else:
   199:             error = ""
   200:         self.current_heads[checkout] = observed
   201:         self.checkout_errors[checkout] = error
   202:         return error
   203: 
   204:     def read_evidence(self, evidence: EvidenceRecord) -> tuple[SourceText | None, str]:
   205:         """Read one citation without falling back from HEAD to its worktree."""
   206:         relative_path = evidence.citation.rsplit(":", 1)[0]
   207:         mode = "working-tree" if evidence.evidence_id in WORKING_EVIDENCE_IDS else "head"
   208:         error = self.checkout_error(evidence.checkout)
   209:         if error:
   210:             return None, error
   211:         revision = "HEAD" if mode == "working-tree" else self.current_heads[evidence.checkout]
   212:         try:
   213:             source = self.read_path(evidence.checkout, relative_path, mode, revision)
   214:         except (OSError, UnicodeError, MappingInputError) as exc:
   215:             return None, str(exc)
   216:         return source, ""
   217: 
   218:     def read_path(self, checkout: str, relative_path: str, mode: str, revision: str) -> SourceText:
   219:         """Read and cache one source path at its declared provenance."""
   220:         safe_relative_path(relative_path)
   221:         key = (checkout, relative_path, mode, revision)
   222:         if key in self.cache:
   223:             return self.cache[key]
   224:         if mode == "head":
   225:             data = self.read_git_object(checkout, relative_path, revision)
   226:         elif mode == "working-tree":
   227:             data = (self.checkout_root(checkout) / relative_path).read_bytes()
   228:         else:
   229:             raise MappingInputError(f"unknown source mode '{mode}'")
   230:         text = decode_source(data)
   231:         source = SourceText(text, source_digest(data), mode, checkout, revision, relative_path)
   232:         self.cache[key] = source
   233:         return source
   234: 
   235:     def read_git_object(self, checkout: str, relative_path: str, revision: str) -> bytes:
   236:         """Read an immutable source object, never the possibly dirty worktree."""
   237:         checkout_path = self.checkout_root(checkout)
   238:         command = ["git", "-c", f"safe.directory={checkout_path}", "-C", str(checkout_path),
   239:                    "show", f"{revision}:{relative_path}"]
   240:         completed = self.runner(command)
   241:         if completed.returncode != 0:
   242:             detail = completed.stderr.decode("utf-8", errors="replace").strip()
   243:             raise MappingInputError(
   244:                 f"cannot read {revision}:{relative_path} from '{checkout}': {detail}"
   245:             )
   246:         return completed.stdout
   247: 
   248: 
   249: def safe_relative_path(relative_path: str) -> None:
   250:     """Reject absolute, escaping or empty source paths."""
   251:     path = Path(relative_path)
   252:     if not relative_path or path.is_absolute() or ".." in path.parts:
   253:         raise MappingInputError(f"unsafe relative source path '{relative_path}'")
   254: 
   255: 
   256: def decode_source(data: bytes) -> str:
   257:     """Decode source with universal newlines, accepting legacy Latin-1 comments."""
   258:     try:
   259:         return io.TextIOWrapper(io.BytesIO(data), encoding="utf-8-sig").read()
   260:     except UnicodeDecodeError:
   261:         return io.TextIOWrapper(io.BytesIO(data), encoding="latin-1").read()
   262: 
   263: 
   264: def source_digest(data: bytes) -> str:
   265:     """Hash normalized evidence source text, including legacy source comments."""
   266:     return hashlib.sha256(decode_source(data).encode("utf-8")).hexdigest()
   267: 
   268: 
   269: def load_json(path: Path) -> tuple[dict | None, str]:
   270:     """Read one JSON object and preserve malformed input as a failure."""
   271:     try:
   272:         payload = json.loads(path.read_text(encoding="utf-8-sig"))
   273:     except (OSError, UnicodeError, json.JSONDecodeError) as exc:
   274:         return None, f"cannot read JSON '{path.name}': {exc}"
   275:     if not isinstance(payload, dict):
   276:         return None, f"JSON document '{path.name}' is not an object"
   277:     return payload, ""
   278: 
   279: 
   280: def guide_path(mapping_root: Path, map_path: Path) -> Path:
   281:     """Return the contracted guide next to one map."""
   282:     return map_path.with_name(map_path.name.removesuffix(".map.json") + ".md")
   283: 
   284: 
   285: def markdown_cells(line: str) -> list[str]:
   286:     """Split a simple Markdown table row and normalize code spans."""
   287:     return [cell.strip().strip("`").strip() for cell in line.strip().strip("|").split("|")]
   288: 
   289: 
   290: def parse_markdown_catalog(
   291:     text: str,
   292:     library_id: str,
   293:     root_commit: str,
   294:     default_checkout: str,
   295:     origin: str,
   296: ) -> list[EvidenceRecord]:
   297:     """Parse every row of a guide's declared evidence table."""
   298:     lines = text.splitlines()
   299:     records: list[EvidenceRecord] = []
   300:     for index, line in enumerate(lines):
   301:         headings = [heading.lower() for heading in markdown_cells(line)]
   302:         if "citation" not in headings or not any("evidence" in item for item in headings):
   303:             continue
   304:         records += parse_catalog_rows(lines[index + 2 :], headings, library_id, root_commit, default_checkout, origin)
   305:     return records
   306: 
   307: 
   308: def parse_catalog_rows(
   309:     lines: list[str],
   310:     headings: list[str],
   311:     library_id: str,
   312:     root_commit: str,
   313:     default_checkout: str,
   314:     origin: str,
   315: ) -> list[EvidenceRecord]:
   316:     """Parse rows using the actual table's column names."""
   317:     records: list[EvidenceRecord] = []
   318:     for line in lines:
   319:         if not line.lstrip().startswith("|"):
   320:             break
   321:         cells = markdown_cells(line)
   322:         if len(cells) != len(headings):
   323:             continue
   324:         row = dict(zip(headings, cells, strict=True))
   325:         evidence_id = value_by_heading(row, "evidence")
   326:         symbol = normalized_symbol(value_by_heading(row, "symbol"))
   327:         record = EvidenceRecord(
   328:             evidence_id=evidence_id,
   329:             library_id=library_id,
   330:             checkout=value_by_heading(row, "checkout") or default_checkout,
   331:             root_commit=root_commit,
   332:             citation=value_by_heading(row, "citation"),
   333:             symbol=symbol,
   334:             source_kind=value_by_heading(row, "kind"),
   335:             origin=origin,
   336:         )
   337:         records.append(record)
   338:     return records
   339: 
   340: 
   341: def value_by_heading(row: dict[str, str], fragment: str) -> str:
   342:     """Find a table value by a singular heading fragment."""
   343:     matches = [value for heading, value in row.items() if fragment in heading]
   344:     return matches[0] if len(matches) == 1 else ""
   345: 
   346: 
   347: def normalized_symbol(symbol: str) -> str | None:
   348:     """Normalize the three structural/non-symbol spellings used by mappers."""
   349:     return None if symbol in {"", "null", "structural"} else symbol
   350: 
   351: 
   352: def parse_json_catalog(
   353:     payload: dict,
   354:     library_id: str,
   355:     root_commit: str,
   356:     origin: str,
   357: ) -> list[EvidenceRecord]:
   358:     """Read the auxiliary JSON catalog with the same evidence semantics."""
   359:     records: list[EvidenceRecord] = []
   360:     for item in payload.get("evidence", []):
   361:         records.append(EvidenceRecord(
   362:             evidence_id=item["evidence_id"],
   363:             library_id=library_id,
   364:             checkout=item["checkout"],
   365:             root_commit=root_commit,
   366:             citation=item["citation"],
   367:             symbol=normalized_symbol(item.get("symbol") or ""),
   368:             source_kind=item["source_kind"],
   369:             origin=origin,
   370:         ))
   371:     return records
   372: 
   373: 
   374: def add_evidence(report: MappingReport, record: EvidenceRecord) -> None:
   375:     """Register a unique id and reject divergent duplicate declarations."""
   376:     previous = report.evidence.get(record.evidence_id)
   377:     if previous is None:
   378:         report.evidence[record.evidence_id] = record
   379:         return
   380:     fields = ("library_id", "checkout", "root_commit", "citation", "symbol", "source_kind")
   381:     if any(getattr(previous, name) != getattr(record, name) for name in fields):
   382:         report.fail(
   383:             "d-citation-resolution", "library-maps", record.library_id,
   384:             f"divergent duplicate evidence id '{record.evidence_id}'",
   385:         )
   386: 
   387: 
   388: def gather_map_catalogs(
   389:     report: MappingReport,
   390:     maps: dict[str, dict],
   391:     map_paths: dict[str, Path],
   392:     mapping_root: Path,
   393:     auxiliary_root: Path,
   394: ) -> None:
   395:     """Collect guide catalogs and declared auxiliary fallbacks."""
   396:     for library_id, payload in maps.items():
   397:         guide = guide_path(mapping_root, map_paths[library_id])
   398:         if guide.is_file():
   399:             report.input_files["d-citation-resolution"].add(guide)
   400:             records = parse_markdown_catalog(
   401:                 guide.read_text(encoding="utf-8-sig"), library_id, payload["root_commit"],
   402:                 selected_checkout(payload), str(guide),
   403:             )
   404:             for record in records:
   405:                 add_evidence(report, record)
   406:             continue
   407:         report.fail(
   408:             "d-citation-resolution", "library-map-guides", library_id,
   409:             f"missing contracted guide '{guide.name}'",
   410:         )
   411:         gather_auxiliary_catalog(report, library_id, payload, auxiliary_root)
   412: 
   413: 
   414: def selected_checkout(payload: dict) -> str:
   415:     """Read a map's conventional one-checkout guide fallback."""
   416:     checkout = payload.get("checkout")
   417:     if isinstance(checkout, str):
   418:         return checkout
   419:     return payload["library_id"]
   420: 
   421: 
   422: def gather_auxiliary_catalog(
   423:     report: MappingReport,
   424:     library_id: str,
   425:     payload: dict,
   426:     auxiliary_root: Path,
   427: ) -> None:
   428:     """Use only the auxiliary catalog explicitly declared by its mapper."""
   429:     relative = AUXILIARY_CATALOGS.get(library_id)
   430:     if relative is None:
   431:         report.fail(
   432:             "d-citation-resolution", "library-maps", library_id,
   433:             "no guide or declared auxiliary evidence catalog is available",
   434:         )
   435:         return
   436:     path = auxiliary_root / relative
   437:     report.input_files["d-citation-resolution"].add(path)
   438:     if path.suffix == ".json":
   439:         data, error = load_json(path)
   440:         if error:
   441:             report.fail("d-citation-resolution", "library-maps", library_id, error)
   442:             return
   443:         records = parse_json_catalog(data, library_id, payload["root_commit"], str(path))
   444:     else:
   445:         try:
   446:             text = path.read_text(encoding="utf-8-sig")
   447:         except (OSError, UnicodeError) as exc:
   448:             report.fail("d-citation-resolution", "library-maps", library_id, str(exc))
   449:             return
   450:         records = parse_markdown_catalog(
   451:             text, library_id, payload["root_commit"], library_id, str(path),
   452:         )
   453:     if not records:
   454:         report.fail(
   455:             "d-citation-resolution", "library-maps", library_id,
   456:             f"auxiliary catalog '{relative}' is empty or unreadable",
   457:         )
   458:     for record in records:
   459:         add_evidence(report, record)
   460: 
   461: 
   462: def gather_inventory(
   463:     report: MappingReport,
   464:     inventory: dict,
   465:     selected: dict[str, str],
   466: ) -> None:
   467:     """Add inventory citations as claims resolved in the selected worktree."""
   468:     for project in inventory["projects"]:
   469:         library_id = project["library_id"]
   470:         for index, item in enumerate(project["evidence"], start=1):
   471:             record = EvidenceRecord(
   472:                 evidence_id=f"evidence:inventory:{library_id}:{index}",
   473:                 library_id=library_id,
   474:                 checkout=selected.get(library_id, ""),
   475:                 root_commit=item["root_commit"],
   476:                 citation=item["citation"],
   477:                 symbol=item["symbol"],
   478:                 source_kind=item["source_kind"],
   479:                 origin="library-inventory",
   480:             )
   481:             add_evidence(report, record)
   482:         add_claim(report, "library-inventory", library_id, f"claim:inventory:{library_id}",
   483:                   [record.evidence_id for record in report.evidence.values()
   484:                    if record.library_id == library_id and record.origin == "library-inventory"])
   485: 
   486: 
   487: def resolve_citations(report: MappingReport, reader: SourceReader) -> None:
   488:     """Resolve every declared evidence row, never a sample."""
   489:     for record in report.evidence.values():
   490:         if record.origin == "library-inventory":
   491:             source, error = read_inventory_source(report, reader, record)
   492:         else:
   493:             source, error = reader.read_evidence(record)
   494:         if error:
   495:             record.resolution = "failed"
   496:             report.citation_stats[record.library_id]["failed"] += 1
   497:             report.fail("d-citation-resolution", "library-maps", record.library_id,
   498:                         f"{record.evidence_id}: {error}")
   499:             continue
   500:         error = validate_citation(record, source)
   501:         if error:
   502:             record.resolution = "failed"
   503:             report.citation_stats[record.library_id]["failed"] += 1
   504:             report.fail("d-citation-resolution", "library-maps", record.library_id,
   505:                         f"{record.evidence_id}: {error}")
   506:         else:
   507:             record.resolution = "verified"
   508:             report.citation_stats[record.library_id]["verified"] += 1
   509:         remember_snapshot(report, record, source)
   510: 
   511: 
   512: def read_inventory_source(
   513:     report: MappingReport,
   514:     reader: SourceReader,
   515:     record: EvidenceRecord,
   516: ) -> tuple[SourceText | None, str]:
   517:     """Resolve inventory evidence from its selected working checkout."""
   518:     if not record.checkout:
   519:         return None, f"no selected checkout for '{record.library_id}'"
   520:     path = record.citation.rsplit(":", 1)[0]
   521:     try:
   522:         source = reader.read_path(record.checkout, path, "working-tree", "working-tree")
   523:     except (OSError, UnicodeError, MappingInputError) as exc:
   524:         return None, str(exc)
   525:     if record.root_commit != inventory_root_commit(report, record.library_id):
   526:         return None, "evidence root commit differs from the inventory project identity"
   527:     return source, ""
   528: 
   529: 
   530: def inventory_root_commit(report: MappingReport, library_id: str) -> str:
   531:     """The root check was registered on the temporary report by the caller."""
   532:     return getattr(report, "inventory_roots", {}).get(library_id, "")
   533: 
   534: 
   535: def validate_citation(record: EvidenceRecord, source: SourceText) -> str:
   536:     """Validate citation shape, root identity, line range and symbol."""
   537:     if not CITATION.fullmatch(record.citation):
   538:         return f"invalid citation shape '{record.citation}'"
   539:     if not HEX_COMMIT.fullmatch(record.root_commit):
   540:         return f"invalid root commit '{record.root_commit}'"
   541:     if record.source_kind not in SOURCE_KINDS:
   542:         return f"invalid source kind '{record.source_kind}'"
   543:     line_number = int(record.citation.rsplit(":", 1)[1])
   544:     lines = source.text.splitlines()
   545:     if line_number > len(lines):
   546:         return f"line {line_number} is outside '{record.citation}'"
   547:     if record.symbol is not None:
   548:         first = max(0, line_number - 1 - SYMBOL_CONTEXT_LINES)
   549:         context = lines[first:line_number + SYMBOL_CONTEXT_LINES]
   550:         if not any(record.symbol in line for line in context):
   551:             return f"symbol '{record.symbol}' is absent from the cited source region"
   552:     return ""
   553: 
   554: 
   555: def remember_snapshot(report: MappingReport, record: EvidenceRecord, source: SourceText) -> None:
   556:     """Record immutable source identity and digest for result reproducibility."""
   557:     key = f"{source.checkout}:{source.relative_path}"
   558:     report.snapshots[key] = source
   559: 
   560: 
   561: def add_claim(
   562:     report: MappingReport,
   563:     artifact: str,
   564:     library_id: str,
   565:     claim_id: str,
   566:     references: Iterable[str],
   567: ) -> None:
   568:     """Register a structural claim and its initially pending resolution."""
   569:     report.claims.append({
   570:         "claim_id": claim_id,
   571:         "artifact": artifact,
   572:         "evidence_refs": list(references),
   573:         "resolution": "pending",
   574:         "library_id": library_id,
   575:     })
   576: 
   577: 
   578: def evidence_ids_in_text(text: str) -> set[str]:
   579:     """Extract complete ids, excluding namespace prose such as evidence:itp:*."""
   580:     references: set[str] = set()
   581:     for match in EVIDENCE_ID.finditer(text):
   582:         remainder = text[match.end():]
   583:         if not remainder.startswith("*") and not remainder.startswith(":*"):
   584:             references.add(match.group(0))
   585:     return references
   586: 
   587: 
   588: def load_dependency_catalog(path: Path) -> dict[str, dict]:
   589:     """Load the dependency analyst's reviewed evidence additions, not its result."""
   590:     specification = importlib.util.spec_from_file_location("mapping_dependency_data", path)
   591:     if specification is None or specification.loader is None:
   592:         raise MappingInputError(f"cannot load dependency evidence data from {path}")
   593:     module = importlib.util.module_from_spec(specification)
   594:     sys.modules[specification.name] = module
   595:     specification.loader.exec_module(module)
   596:     return {item["evidence_id"]: item for item in module.CUSTOM_EVIDENCE}
   597: 
   598: 
   599: def gather_dependency_inputs(
   600:     report: MappingReport,
   601:     graph_path: Path,
   602:     data_path: Path,
   603: ) -> None:
   604:     """Include graph claims and their extra evidence without emitting its gate."""
   605:     report.input_files["d-citation-resolution"].update({graph_path, data_path})
   606:     graph, error = load_json(graph_path)
   607:     if error or graph is None:
   608:         report.fail("d-citation-resolution", "dependency-graph", "", error)
   609:         return
   610:     custom = load_dependency_catalog(data_path)
   611:     for item in graph["nodes"]:
   612:         add_dependency_claim(report, "node", item["node_id"], item["library_id"], item["evidence_refs"])
   613:         add_custom_evidence(report, item["evidence_refs"], custom)
   614:     for item in graph["edges"]:
   615:         add_dependency_claim(report, "edge", item["edge_id"], item["consumer"], item["evidence_refs"])
   616:         add_custom_evidence(report, item["evidence_refs"], custom)
   617: 
   618: 
   619: def add_dependency_claim(
   620:     report: MappingReport,
   621:     kind: str,
   622:     identity: str,
   623:     library_id: str,
   624:     references: list[str],
   625: ) -> None:
   626:     """Register a graph object as a claim of d-citation-resolution only."""
   627:     claim_id = f"claim:dependency:{kind}:{claim_component(identity)}"
   628:     add_claim(report, "dependency-graph", library_id, claim_id, references)
   629: 
   630: 
   631: def add_custom_evidence(
   632:     report: MappingReport,
   633:     references: list[str],
   634:     custom: dict[str, dict],
   635: ) -> None:
   636:     """Add only dependency evidence actually used by the persisted graph."""
   637:     for reference in references:
   638:         if not reference.startswith("evidence:dependency:"):
   639:             continue
   640:         item = custom.get(reference)
   641:         if item is None:
   642:             continue
   643:         library_id = dependency_library_id(item, report.inventory_roots)
   644:         add_evidence(report, EvidenceRecord(
   645:             evidence_id=reference, library_id=library_id, checkout=item["checkout"],
   646:             root_commit=item["root_commit"], citation=item["citation"], symbol=item["symbol"],
   647:             source_kind=item["source_kind"], origin="dependency-analyst",
   648:         ))
   649: 
   650: 
   651: def dependency_library_id(item: dict, inventory_roots: dict[str, str]) -> str:
   652:     """Attribute added evidence to its internal identity or external checkout."""
   653:     for library_id, root_commit in inventory_roots.items():
   654:         if item["root_commit"] == root_commit:
   655:             return library_id
   656:     return item["checkout"]
   657: 
   658: 
   659: def gather_consolidated_claims(report: MappingReport, mapping_root: Path) -> None:
   660:     """Resolve every evidence id in every consolidated prose claim."""
   661:     for path in sorted((mapping_root / "consolidado").glob("*.md")):
   662:         report.input_files["d-citation-resolution"].add(path)
   663:         for line_number, line in enumerate(path.read_text(encoding="utf-8-sig").splitlines(), start=1):
   664:             references = sorted(evidence_ids_in_text(line))
   665:             if references:
   666:                 add_claim(report, "consolidated-map", "consolidated",
   667:                           f"claim:consolidated:{path.stem}:{line_number}", references)
   668: 
   669: 
   670: def gather_map_claims(
   671:     report: MappingReport,
   672:     maps: dict[str, dict],
   673:     map_paths: dict[str, Path],
   674:     mapping_root: Path,
   675: ) -> None:
   676:     """Collect all structured claims and require complete reference sets."""
   677:     for library_id, payload in maps.items():
   678:         for collection, prefix, id_field in claim_collections():
   679:             for index, item in enumerate(payload.get(collection, [])):
   680:                 identity = item.get(id_field) or item.get("object_name") or str(index)
   681:                 identity = claim_component(str(identity))
   682:                 add_claim(report, f"bibliotecas/{library_id}.map.json", library_id,
   683:                           f"claim:{library_id}:{prefix}:{identity}", item.get("evidence_refs", []))
   684:         referenced = collect_map_references(payload)
   685:         declared = set(payload.get("evidence_refs", []))
   686:         if referenced - declared:
   687:             report.fail("d-citation-resolution", "library-maps", library_id,
   688:                         f"{len(referenced - declared)} references are absent from root evidence_refs")
   689:         guide = guide_path(mapping_root, map_paths[library_id])
   690:         if guide.is_file():
   691:             guide_refs = evidence_ids_in_text(guide.read_text(encoding="utf-8-sig"))
   692:             if guide_refs - declared:
   693:                 report.fail("d-citation-resolution", "library-map-guides", library_id,
   694:                             f"{len(guide_refs - declared)} guide references are absent from root evidence_refs")
   695:         catalog = {key for key, value in report.evidence.items() if value.library_id == library_id
   696:                    and value.origin not in {"library-inventory", "dependency-analyst"}}
   697:         if declared != catalog:
   698:             report.fail("d-citation-resolution", "library-maps", library_id,
   699:                         f"root/catalog mismatch: {len(declared - catalog)} undeclared, "
   700:                         f"{len(catalog - declared)} unreferenced catalog rows")
   701: 
   702: 
   703: def claim_collections() -> tuple[tuple[str, str, str], ...]:
   704:     """Map schema collections to deterministic claim-id components."""
   705:     return (
   706:         ("layers", "layer", "layer_id"),
   707:         ("modules", "module", "module_id"),
   708:         ("public_apis", "api", "api_id"),
   709:         ("states", "state", "object_name"),
   710:         ("coupling", "coupling", "coupling_id"),
   711:     )
   712: 
   713: 
   714: def claim_component(value: str) -> str:
   715:     """Normalize an arbitrary symbol into the closed claim-id alphabet."""
   716:     normalized = re.sub(r"[^a-z0-9_.:-]+", "-", value.lower()).strip("-")
   717:     if not normalized:
   718:         raise MappingInputError(f"claim id component '{value}' is empty after normalization")
   719:     return normalized
   720: 
   721: 
   722: def collect_map_references(payload: dict) -> set[str]:
   723:     """Collect references from every structured claim collection."""
   724:     references: set[str] = set()
   725:     for collection, _, _ in claim_collections():
   726:         for item in payload.get(collection, []):
   727:             if not item.get("evidence_refs"):
   728:                 references.add("")
   729:             references.update(item.get("evidence_refs", []))
   730:     return references
   731: 
   732: 
   733: def gather_projection_claims(report: MappingReport, apis: dict | None, states: dict | None) -> None:
   734:     """Collect claims in the two existing consolidated projections."""
   735:     if apis is not None:
   736:         for item in apis.get("apis", []):
   737:             add_claim(report, "public-api-catalog", item["library_id"],
   738:                       f"claim:public-api:{item['api_key']}", item.get("evidence_refs", []))
   739:     if states is not None:
   740:         for item in states.get("objects", []):
   741:             add_claim(report, "state-ownership-analysis", item["library_id"],
   742:                       f"claim:state:{item['object_key']}", item.get("evidence_refs", []))
   743: 
   744: 
   745: def resolve_claims(report: MappingReport) -> None:
   746:     """Resolve every claim reference and count empty/unknown evidence."""
   747:     for claim in report.claims:
   748:         library_id = claim.pop("library_id")
   749:         references = claim["evidence_refs"]
   750:         if not references or "" in references:
   751:             claim["resolution"] = "failed"
   752:             report.citation_stats[library_id]["unreferenced_claims"] += 1
   753:             report.fail("d-citation-resolution", claim["artifact"], library_id,
   754:                         f"claim '{claim['claim_id']}' has no evidence")
   755:             continue
   756:         unknown = sorted(set(references) - set(report.evidence))
   757:         if unknown:
   758:             claim["resolution"] = "failed"
   759:             report.citation_stats[library_id]["unknown_references"] += len(unknown)
   760:             report.fail("d-citation-resolution", claim["artifact"], library_id,
   761:                         f"claim '{claim['claim_id']}' has {len(unknown)} unknown evidence ids")
   762:             continue
   763:         failed = [key for key in set(references) if report.evidence[key].resolution != "verified"]
   764:         claim["resolution"] = "failed" if failed else "verified"
   765:         if failed:
   766:             report.citation_stats[library_id]["failed_claims"] += 1
   767: 
   768: 
   769: def validate_schema_documents(
   770:     report: MappingReport,
   771:     specs: list[DocumentSpec],
   772:     validator,
   773: ) -> dict[str, dict]:
   774:     """Validate whole JSON documents against their closed schemas."""
   775:     payloads: dict[str, dict] = {}
   776:     for spec in specs:
   777:         report.schema_documents += 1
   778:         report.input_files["d-schema-validation"].update({spec.path, spec.schema_path})
   779:         text = spec.path.read_text(encoding="utf-8-sig")
   780:         schema = json.loads(spec.schema_path.read_text(encoding="utf-8-sig"))
   781:         errors = validator.validate_data_text(text, schema, spec.path.name)
   782:         if errors:
   783:             report.schema_invalid_documents += 1
   784:             report.schema_unknown_fields += sum("unknown field" in error for error in errors)
   785:             for error in errors:
   786:                 report.fail("d-schema-validation", spec.artifact, spec.library_id, error)
   787:             continue
   788:         payloads[spec.artifact] = json.loads(text)
   789:     return payloads
   790: 
   791: 
   792: def check_map_structure(report: MappingReport, maps: dict[str, dict], reader: SourceReader) -> None:
   793:     """Verify module ids, source paths and map-internal uniqueness."""
   794:     for library_id, payload in maps.items():
   795:         module_ids = [item["module_id"] for item in payload["modules"]]
   796:         check_unique_values(report, library_id, "module_id", module_ids)
   797:         check_unique_values(report, library_id, "api_id", [item["api_id"] for item in payload["public_apis"]])
   798:         known = set(module_ids)
   799:         for layer in payload["layers"]:
   800:             missing = sorted(set(layer["module_ids"]) - known)
   801:             if missing:
   802:                 add_relation_error(report, "library-maps", library_id,
   803:                                    f"layer '{layer['layer_id']}' has unknown modules: {missing}")
   804:         check_module_sources(report, library_id, payload, reader)
   805: 
   806: 
   807: def check_unique_values(report: MappingReport, library_id: str, field_name: str, values: list[str]) -> None:
   808:     """Reject duplicate structural identifiers."""
   809:     duplicates = sorted(value for value in set(values) if values.count(value) > 1)
   810:     if duplicates:
   811:         add_relation_error(report, "library-maps", library_id,
   812:                            f"duplicate {field_name} values: {duplicates}")
   813: 
   814: 
   815: def check_module_sources(
   816:     report: MappingReport,
   817:     library_id: str,
   818:     payload: dict,
   819:     reader: SourceReader,
   820: ) -> None:
   821:     """Resolve every declared module source at the map's frozen HEAD."""
   822:     checkouts = {value.checkout for key, value in report.evidence.items()
   823:                  if value.library_id == library_id and value.origin != "library-inventory"}
   824:     for module in payload["modules"]:
   825:         for relative_path in module["source_files"]:
   826:             errors = []
   827:             for checkout in sorted(checkouts):
   828:                 error = reader.checkout_error(checkout)
   829:                 if not error:
   830:                     try:
   831:                         source = reader.read_path(checkout, relative_path, "head", DECLARED_HEADS[checkout])
   832:                         report.snapshots[f"{checkout}:{relative_path}"] = source
   833:                     except (OSError, UnicodeError, MappingInputError) as exc:
   834:                         error = str(exc)
   835:                 errors.append(error)
   836:             if not errors or all(errors):
   837:                 add_relation_error(report, "library-maps", library_id,
   838:                                    f"module '{module['module_id']}' source is unresolved: {relative_path}")
   839: 
   840: 
   841: def add_relation_error(report: MappingReport, artifact: str, library_id: str, message: str) -> None:
   842:     """Count and retain one invalid cross-document relationship."""
   843:     report.relation_errors += 1
   844:     report.fail("d-schema-validation", artifact, library_id, message)
   845: 
   846: 
   847: def check_api_projection(report: MappingReport, maps: dict[str, dict], apis: dict | None) -> None:
   848:     """Compare every consolidated API against its library map and vice versa."""
   849:     if apis is None:
   850:         add_relation_error(report, "public-api-catalog", "", "public API catalog is unreadable or missing")
   851:         return
   852:     entries = apis["apis"]
   853:     check_unique_catalog_keys(report, "api_key", [item["api_key"] for item in entries], "public-api-catalog")
   854:     expected = [item for payload in maps.values() for item in payload["public_apis"]]
   855:     unmatched = unmatched_api_entries(expected, entries, maps, from_map=True)
   856:     extra = unmatched_api_entries(entries, expected, maps, from_map=False)
   857:     if unmatched:
   858:         add_relation_error(report, "public-api-catalog", "",
   859:                            f"{len(unmatched)} map public APIs are absent or divergent in the catalog")
   860:     if extra:
   861:         add_relation_error(report, "public-api-catalog", "",
   862:                            f"{len(extra)} catalog APIs have no matching map entry")
   863:     known_modules = {(library_id, module["module_id"]) for library_id, payload in maps.items()
   864:                      for module in payload["modules"]}
   865:     for item in entries:
   866:         if (item["library_id"], item["module_id"]) not in known_modules:
   867:             add_relation_error(report, "public-api-catalog", item["library_id"],
   868:                                f"API '{item['api_key']}' names unknown module '{item['module_id']}'")
   869: 
   870: 
   871: def unmatched_api_entries(
   872:     left: list[dict],
   873:     right: list[dict],
   874:     maps: dict[str, dict],
   875:     from_map: bool,
   876: ) -> list[dict]:
   877:     """Compare projection identities without assuming an undocumented key format."""
   878:     unmatched: list[dict] = []
   879:     for item in left:
   880:         library_id = item["library_id"] if not from_map else infer_api_library(item, maps)
   881:         if not any(api_entries_match(item, candidate, library_id, from_map) for candidate in right):
   882:             unmatched.append(item)
   883:     return unmatched
   884: 
   885: 
   886: def infer_api_library(item: dict, maps: dict[str, dict]) -> str:
   887:     """Attach a map-local API to the library dictionary that contains it."""
   888:     for library_id, payload in maps.items():
   889:         if any(candidate is item for candidate in payload["public_apis"]):
   890:             return library_id
   891:     return ""
   892: 
   893: 
   894: def api_entries_match(left: dict, right: dict, library_id: str, from_map: bool) -> bool:
   895:     """Compare API identity while accepting the map/catalog schema differences."""
   896:     map_item, catalog_item = (left, right) if from_map else (right, left)
   897:     if infer_catalog_library(catalog_item) != library_id:
   898:         return False
   899:     common = all(map_item[name] == catalog_item[name] for name in ("symbol", "kind", "signature"))
   900:     return common and map_item["binding"] in catalog_item["bindings"]
   901: 
   902: 
   903: def infer_catalog_library(item: dict) -> str:
   904:     """Read a catalog library id, or return empty for a map-local item."""
   905:     return item.get("library_id", "")
   906: 
   907: 
   908: def check_state_projection(report: MappingReport, maps: dict[str, dict], states: dict | None) -> None:
   909:     """Compare all state objects and their ownership fields with their maps."""
   910:     if states is None:
   911:         add_relation_error(report, "state-ownership-analysis", "", "state catalog is unreadable or missing")
   912:         return
   913:     entries = states["objects"]
   914:     check_unique_catalog_keys(report, "object_key", [item["object_key"] for item in entries],
   915:                               "state-ownership-analysis")
   916:     expected = [(library_id, item) for library_id, payload in maps.items() for item in payload["states"]]
   917:     expected_keys = {(library_id, item["object_name"]) for library_id, item in expected}
   918:     actual_keys = {(item["library_id"], item["object_name"]) for item in entries}
   919:     missing = sorted(expected_keys - actual_keys)
   920:     extra = sorted(actual_keys - expected_keys)
   921:     if missing:
   922:         add_relation_error(report, "state-ownership-analysis", "",
   923:                            f"{len(missing)} map state objects are absent from the catalog")
   924:     if extra:
   925:         add_relation_error(report, "state-ownership-analysis", "",
   926:                            f"{len(extra)} catalog state objects have no map counterpart")
   927:     for library_id, item in expected:
   928:         for candidate in entries:
   929:             if (library_id, item["object_name"]) == (candidate["library_id"], candidate["object_name"]):
   930:                 compare_state_fields(report, library_id, item, candidate)
   931: 
   932: 
   933: def check_unique_catalog_keys(report: MappingReport, field_name: str, values: list[str], artifact: str) -> None:
   934:     """Require deterministic unique position keys in consolidated catalogs."""
   935:     duplicate_count = len(values) - len(set(values))
   936:     if duplicate_count:
   937:         add_relation_error(report, artifact, "", f"{duplicate_count} duplicate {field_name} values")
   938: 
   939: 
   940: def compare_state_fields(report: MappingReport, library_id: str, item: dict, candidate: dict) -> None:
   941:     """Check fields shared by map-local and consolidated state contracts."""
   942:     mismatches = [name for name in ("object_name", "mutable_fields", "owner", "create_operation", "destroy_operation")
   943:                   if item[name] != candidate[name]]
   944:     if mismatches:
   945:         add_relation_error(report, "state-ownership-analysis", library_id,
   946:                            f"state '{item['object_name']}' differs in fields {mismatches}")
   947: 
   948: 
   949: def measure_coverage(
   950:     report: MappingReport,
   951:     inventory: dict,
   952:     maps: dict[str, dict],
   953:     mapping_root: Path,
   954: ) -> None:
   955:     """Measure all eligible identities against real maps and accepted exclusions."""
   956:     projects = inventory["projects"]
   957:     eligible = [item for item in projects if item["eligibility"] == "eligible"]
   958:     mapped = {item["library_id"] for item in eligible if item["library_id"] in maps}
   959:     declared_mapped = {item["library_id"] for item in eligible if item["coverage_status"] == "mapped"}
   960:     owner_excluded = {item["library_id"] for item in eligible if item["coverage_status"] == "excluded-by-owner"}
   961:     not_library = {item["library_id"] for item in projects if item["eligibility"] == "not-library"}
   962:     pending = {item["library_id"] for item in eligible if item["coverage_status"] == "pending"}
   963:     account = (mapped & declared_mapped) | owner_excluded
   964:     for project in eligible:
   965:         library_id = project["library_id"]
   966:         if library_id in mapped and project["coverage_status"] != "mapped":
   967:             report.fail("d-coverage", "library-inventory", library_id,
   968:                         f"real map exists but coverage_status is '{project['coverage_status']}'")
   969:         if library_id not in account:
   970:             report.fail("d-coverage", "library-inventory", library_id,
   971:                         "eligible project is not mapped or legitimately excluded")
   972:         if project["root_commit"] != maps.get(library_id, {}).get("root_commit", project["root_commit"]):
   973:             report.fail("d-coverage", "library-maps", library_id, "map root commit differs from inventory")
   974:         if project["coverage_status"] == "mapped" and library_id not in mapped:
   975:             report.fail("d-coverage", "library-inventory", library_id, "declared map is missing")
   976:     report.coverage = {
   977:         "eligible_total": len(eligible), "mapped_total": len(mapped),
   978:         "declared_mapped_total": len(declared_mapped), "owner_excluded_total": len(owner_excluded),
   979:         "not_library_total": len(not_library), "pending_total": len(pending),
   980:         "accounted_total": len(account), "unexplained_total": len(set(item["library_id"] for item in eligible) - account),
   981:         "mapped_ids": sorted(mapped), "pending_ids": sorted(pending),
   982:         "mapping_root": str(mapping_root),
   983:     }
   984: 
   985: 
   986: def make_specs(
   987:     mapping_root: Path,
   988:     inventory_path: Path,
   989:     map_paths: dict[str, Path],
   990:     apis_path: Path,
   991:     states_path: Path,
   992:     evidence_path: Path,
   993: ) -> list[DocumentSpec]:
   994:     """List all currently available artifacts assigned to schema validation."""
   995:     paths = [(artifact, mapping_root / relative, "") for artifact, relative in (
   996:         ("dependency-graph", "dependencias/dependency-graph.json"),
   997:         ("assembly-manifest", "assembly-manifest.json"),
   998:         ("acceptance-record", "owner/acceptance.json"),
   999:     )]
  1000:     specs = [DocumentSpec("library-inventory", inventory_path, CONTRACTS_ROOT / SCHEMA_BY_ARTIFACT["library-inventory"])]
  1001:     specs += [DocumentSpec("library-maps", path, CONTRACTS_ROOT / SCHEMA_BY_ARTIFACT["library-maps"], library_id)
  1002:               for library_id, path in sorted(map_paths.items()) if path.is_file()]
  1003:     specs += [DocumentSpec("public-api-catalog", apis_path, CONTRACTS_ROOT / SCHEMA_BY_ARTIFACT["public-api-catalog"]),
  1004:               DocumentSpec("state-ownership-analysis", states_path,
  1005:                            CONTRACTS_ROOT / SCHEMA_BY_ARTIFACT["state-ownership-analysis"])]
  1006:     specs += [DocumentSpec(artifact, path, CONTRACTS_ROOT / SCHEMA_BY_ARTIFACT[artifact])
  1007:               for artifact, path, _ in paths if path.is_file()]
  1008:     if evidence_path.is_file():
  1009:         specs.append(DocumentSpec("evidence-report", evidence_path, CONTRACTS_ROOT / SCHEMA_BY_ARTIFACT["evidence-report"]))
  1010:     return [spec for spec in specs if spec.path.is_file()]
  1011: 
  1012: 
  1013: def citation_magnitude(report: MappingReport) -> str:
  1014:     """Summarize unique evidence, failed resolutions and structural claims."""
  1015:     total = len(report.evidence)
  1016:     verified = sum(item.resolution == "verified" for item in report.evidence.values())
  1017:     failed = total - verified
  1018:     percent = 100.0 * verified / total if total else 0.0
  1019:     unreferenced = sum(stats["unreferenced_claims"] for stats in report.citation_stats.values())
  1020:     unknown = sum(stats["unknown_references"] for stats in report.citation_stats.values())
  1021:     failed_claims = sum(claim["resolution"] == "failed" for claim in report.claims)
  1022:     missing_guides = sum(finding.artifact == "library-map-guides" and "missing contracted guide" in finding.message
  1023:                          for finding in report.findings)
  1024:     return (f"{percent:.2f}% of {total} citations resolved ({verified} verified, {failed} failed); "
  1025:             f"{unknown} unknown evidence references; {unreferenced} unreferenced structural claims; "
  1026:             f"{failed_claims} failed claims; {missing_guides} missing guides")
  1027: 
  1028: 
  1029: def schema_magnitude(report: MappingReport) -> str:
  1030:     """Combine schema-invalid documents and invalid document relationships."""
  1031:     invalid = report.schema_invalid_documents + report.relation_errors
  1032:     return (f"{invalid} invalid documents/relationships across {report.schema_documents} schema documents; "
  1033:             f"{report.schema_unknown_fields} unknown fields")
  1034: 
  1035: 
  1036: def coverage_magnitude(report: MappingReport) -> str:
  1037:     """Summarize the eligible denominator without counting checkouts as libraries."""
  1038:     data = report.coverage
  1039:     total = data["eligible_total"]
  1040:     percent = 100.0 * data["accounted_total"] / total if total else 0.0
  1041:     return (f"{percent:.2f}% of {total} eligible identities accounted ({data['mapped_total']} real maps, "
  1042:             f"{data['owner_excluded_total']} owner exclusions); {data['unexplained_total']} unexplained; "
  1043:             f"{data['not_library_total']} automatic not-library exclusions; {data['pending_total']} stale pending statuses")
  1044: 
  1045: 
  1046: def domain_result(gate: str, magnitude: str, result: str, inputs: list[dict[str, str]]) -> dict:
  1047:     """Build a closed domain-result object, including honest failures."""
  1048:     return {"contract_version": "1", "gate": gate, "magnitude": magnitude,
  1049:             "limit": domain_limit(gate), "result": result, "inputs": inputs}
  1050: 
  1051: 
  1052: def domain_limit(gate: str) -> str:
  1053:     """Use the frozen gate thresholds."""
  1054:     return {
  1055:         "d-citation-resolution": "100% resolved; 0 unreferenced structural claims",
  1056:         "d-schema-validation": "0 invalid documents; 0 unknown fields",
  1057:         "d-coverage": "100% accounted; 0 unexplained eligible target",
  1058:     }[gate]
  1059: 
  1060: 
  1061: def gate_result(gate: str, report: MappingReport) -> str:
  1062:     """A gate passes only with no finding assigned to it."""
  1063:     return "fail" if any(finding.gate == gate for finding in report.findings) else "pass"
  1064: 
  1065: 
  1066: def input_records(paths: Iterable[Path], validator) -> list[dict[str, str]]:
  1067:     """Hash distinct measured files in stable order."""
  1068:     records = [check_inventory.input_record(CELL_ROOT, path, validator) for path in sorted(set(paths))]
  1069:     return sorted(records, key=lambda item: item["path"])
  1070: 
  1071: 
  1072: def evidence_report_payload(report: MappingReport) -> dict:
  1073:     """Serialize the complete evidence registry and claim outcomes."""
  1074:     claims = [{key: value for key, value in claim.items()} for claim in report.claims]
  1075:     counts = Counter(claim["resolution"] for claim in claims)
  1076:     return {
  1077:         "contract_version": "1", "version": "v1",
  1078:         "evidence": [item.as_json() for item in sorted(report.evidence.values(), key=lambda row: row.evidence_id)],
  1079:         "claims": sorted(claims, key=lambda row: row["claim_id"]),
  1080:         "summary": {
  1081:             "evidence_total": len(report.evidence), "claims_total": len(claims),
  1082:             "verified": counts["verified"], "failed": counts["failed"], "pending": counts["pending"],
  1083:         },
  1084:     }
  1085: 
  1086: 
  1087: def source_snapshot_payload(report: MappingReport) -> dict:
  1088:     """Serialize source-level hashes that working-tree result hashes cannot replace."""
  1089:     entries = [{"checkout": source.checkout, "revision": source.revision, "mode": source.mode,
  1090:                 "path": source.relative_path, "sha256": source.sha256}
  1091:                for source in sorted(report.snapshots.values(), key=lambda row: (row.checkout, row.relative_path))]
  1092:     return {"contract_version": "1", "sources": entries}
  1093: 
  1094: 
  1095: def write_json(path: Path, payload: object) -> None:
  1096:     """Atomically replace one generated JSON artifact."""
  1097:     path.parent.mkdir(parents=True, exist_ok=True)
  1098:     temporary = path.with_name(path.name + ".tmp")
  1099:     temporary.write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
  1100:     os.replace(temporary, path)
  1101: 
  1102: 
  1103: def write_text(path: Path, text: str) -> None:
  1104:     """Atomically replace one generated text artifact."""
  1105:     path.parent.mkdir(parents=True, exist_ok=True)
  1106:     temporary = path.with_name(path.name + ".tmp")
  1107:     temporary.write_text(text, encoding="utf-8")
  1108:     os.replace(temporary, path)
  1109: 
  1110: 
  1111: def evidence_guide_text(report: MappingReport) -> str:
  1112:     """Render per-library evidence totals without dumping thousands of rows."""
  1113:     lines = ["# Resolução de evidências", "", "Canon: [02-canon.json](../../../production-cell-mapeamento/02-canon.json)",
  1114:              "", "Cada linha cobre todas as entradas do catálogo da library; não houve amostragem.",
  1115:              "Fontes congeladas em HEAD foram lidas por `git show`, nunca pela working tree.",
  1116:              "", "| Library | Total | Verified | Failed | Failed claims | Unknown refs |", "| --- | ---: | ---: | ---: | ---: | ---: |"]
  1117:     for library_id in sorted(report.citation_stats):
  1118:         stats = report.citation_stats[library_id]
  1119:         total = stats["verified"] + stats["failed"]
  1120:         failed_claims = sum(claim["resolution"] == "failed" and claim["claim_id"].startswith(f"claim:{library_id}:")
  1121:                             for claim in report.claims)
  1122:         lines.append(f"| `{library_id}` | {total} | {stats['verified']} | {stats['failed']} | "
  1123:                      f"{failed_claims} | {stats['unknown_references']} |")
  1124:     lines += ["", "## Resultado", "", citation_magnitude(report), "",
  1125:               "O registro integral de ids, claims e resoluções está em `evidence-report.json`.",
  1126:               "Hashes das fontes efetivamente lidas estão em `source-snapshots.json`.",
  1127:               "Falhas foram roteadas para `open-notes.json`, sem alteração dos mapas ou checkouts.", ""]
  1128:     return "\n".join(lines)
  1129: 
  1130: 
  1131: def notes_from_findings(report: MappingReport) -> list[dict]:
  1132:     """Aggregate defects by gate/artifact/library instead of duplicating notes."""
  1133:     groups: dict[tuple[str, str, str], int] = Counter(
  1134:         (finding.gate, finding.artifact, finding.library_id) for finding in report.findings
  1135:     )
  1136:     notes = []
  1137:     for (gate, artifact, library_id), count in sorted(groups.items()):
  1138:         subject = f" para `{library_id}`" if library_id else ""
  1139:         notes.append({
  1140:             "target_artifact": artifact, "severity": "high",
  1141:             "text": f"{gate} mediu {count} falha(s){subject}. Reabrir as evidências e corrigir o artefato de origem; não alterar o resultado para obter verde.",
  1142:             "origin": "evidence-verifier/check_mapping.py",
  1143:             "evidence": f"{gate}; {count} occurrence(s); detalhes integrais no evidence-report e no relatório externo da execução",
  1144:             "round": "v1",
  1145:         })
  1146:     return notes
  1147: 
  1148: 
  1149: def merge_notes(notes_path: Path, new_notes: list[dict]) -> None:
  1150:     """Append only not-yet-recorded findings to the open-note list."""
  1151:     try:
  1152:         existing_list = json.loads(notes_path.read_text(encoding="utf-8-sig")) if notes_path.exists() else []
  1153:     except (OSError, UnicodeError, json.JSONDecodeError) as exc:
  1154:         raise MappingInputError(f"cannot read open notes: {exc}") from exc
  1155:     if not isinstance(existing_list, list):
  1156:         raise MappingInputError("open-notes.json is not a list")
  1157:     signatures = {(item.get("target_artifact"), item.get("origin"), item.get("text")) for item in existing_list}
  1158:     merged = existing_list + [note for note in new_notes
  1159:                               if (note["target_artifact"], note["origin"], note["text"]) not in signatures]
  1160:     write_json(notes_path, merged)
  1161: 
  1162: 
  1163: def sync_note_statuses(notes_path: Path, status_path: Path) -> None:
  1164:     """Append one open state for every newly introduced note, with hash chain."""
  1165:     notes = json.loads(notes_path.read_text(encoding="utf-8-sig"))
  1166:     status_path.parent.mkdir(parents=True, exist_ok=True)
  1167:     raw = status_path.read_text(encoding="utf-8-sig") if status_path.exists() else ""
  1168:     lines = [line for line in raw.splitlines() if line.strip()]
  1169:     existing_refs = {json.loads(line).get("ref") for line in lines}
  1170:     added: list[str] = []
  1171:     for index, note in enumerate(notes, start=1):
  1172:         ref = f"notes:{index}"
  1173:         if ref in existing_refs:
  1174:             continue
  1175:         entry = {"ref": ref, "status": "open", "summary": note["text"], "opened_in": "v1"}
  1176:         entry["prev"] = ledger_digest(lines + added)
  1177:         added.append(json.dumps(entry, ensure_ascii=False))
  1178:     if added:
  1179:         status_path.write_text("\n".join(lines + added) + "\n", encoding="utf-8")
  1180: 
  1181: 
  1182: def ledger_digest(lines: list[str]) -> str:
  1183:     """Hash an append-only ledger prefix under the validator chain policy."""
  1184:     return hashlib.sha256("".join(line + "\n" for line in lines).encode("utf-8")).hexdigest()
  1185: 
  1186: 
  1187: def close_first_note_if_resolved(
  1188:     report: MappingReport,
  1189:     guide_path: Path,
  1190:     notes_path: Path,
  1191:     status_path: Path,
  1192: ) -> str:
  1193:     """Close notes:1 only after independently proving the Geovation repair."""
  1194:     lines = [line for line in status_path.read_text(encoding="utf-8-sig").splitlines() if line.strip()]
  1195:     statuses = {json.loads(line)["ref"]: json.loads(line)["status"] for line in lines}
  1196:     if statuses.get("notes:1") == "fixed":
  1197:         return "already-fixed"
  1198:     abbreviated = re.compile(r"evidence:geovation(?=$|[^a-z0-9_.:-])")
  1199:     if abbreviated.search(guide_path.read_text(encoding="utf-8-sig")):
  1200:         return "open: abbreviated evidence:geovation remains in the guide"
  1201:     findings = [finding for finding in report.findings
  1202:                 if finding.library_id == "ent_geovation_sai_geovation" and finding.gate == "d-citation-resolution"]
  1203:     if findings:
  1204:         return f"open: {len(findings)} Geovation citation finding(s) remain"
  1205:     notes = json.loads(notes_path.read_text(encoding="utf-8-sig"))
  1206:     if not notes or "ent_geovation_sai_geovation" not in notes[0].get("text", ""):
  1207:         return "open: notes:1 no longer identifies the expected Geovation defect"
  1208:     entry = {
  1209:         "ref": "notes:1", "status": "fixed", "closed_in": "v1",
  1210:         "summary": "Verificação independente: abreviação evidence:geovation removida; o guia e todas as evidências Geovation resolvem no HEAD declarado.",
  1211:         "prev": ledger_digest(lines),
  1212:     }
  1213:     with status_path.open("a", encoding="utf-8") as stream:
  1214:         stream.write(json.dumps(entry, ensure_ascii=False) + "\n")
  1215:     return "fixed"
  1216: 
  1217: 
  1218: def measure_manifest(report: MappingReport, manifest_path: Path, mapping_root: Path, validator) -> None:
  1219:     """Report stale/pending assembly entries and reject false current hashes."""
  1220:     manifest, error = load_json(manifest_path)
  1221:     if error or manifest is None:
  1222:         report.manifest = {"error": error}
  1223:         add_relation_error(report, "assembly-manifest", "", error)
  1224:         return
  1225:     counts = Counter(entry["status"] for entry in manifest["entries"])
  1226:     mismatches = []
  1227:     for entry in manifest["entries"]:
  1228:         if entry["status"] != "current":
  1229:             continue
  1230:         current_mismatches = manifest_hash_mismatches(entry, validator, mapping_root)
  1231:         mismatches.extend((entry["path"], message) for message in current_mismatches)
  1232:     report.manifest = {
  1233:         "current": counts["current"], "stale": counts["stale"], "pending": counts["pending"],
  1234:         "stale_entries": [entry["path"] for entry in manifest["entries"] if entry["status"] == "stale"],
  1235:         "pending_entries": [entry["path"] for entry in manifest["entries"] if entry["status"] == "pending"],
  1236:         "false_current_mismatches": mismatches,
  1237:     }
  1238:     # Hash drift after assembly is an integration stale condition, not an
  1239:     # unknown field/schema defect. Keep it visible without inventing a gate.
  1240: 
  1241: 
  1242: def manifest_hash_mismatches(entry: dict, validator, mapping_root: Path) -> list[str]:
  1243:     """Recompute a current entry's output and every declared input hash."""
  1244:     mismatches: list[str] = []
  1245:     output = mapping_root / entry["path"]
  1246:     if not output.is_file() or validator.content_digest(output) != entry["output_sha256"]:
  1247:         mismatches.append("output file is absent or its sha256 diverges")
  1248:     for item in entry["inputs"]:
  1249:         source = CELL_ROOT / item["path"]
  1250:         if not source.is_file() or validator.content_digest(source) != item["sha256"]:
  1251:             mismatches.append(f"input hash diverges: {item['path']}")
  1252:     return mismatches
  1253: 
  1254: 
  1255: def report_summary(report: MappingReport) -> dict:
  1256:     """Return aggregate measurements and grouped failure excerpts for CLI output."""
  1257:     grouped = Counter((finding.gate, finding.artifact, finding.library_id) for finding in report.findings)
  1258:     failures = [{"gate": gate, "artifact": artifact, "library_id": library_id, "count": count}
  1259:                 for (gate, artifact, library_id), count in sorted(grouped.items())]
  1260:     return {
  1261:         "citation_magnitude": citation_magnitude(report),
  1262:         "schema_magnitude": schema_magnitude(report),
  1263:         "coverage_magnitude": coverage_magnitude(report),
  1264:         "citation_by_library": {key: dict(value) for key, value in sorted(report.citation_stats.items())},
  1265:         "coverage": report.coverage,
  1266:         "manifest": report.manifest,
  1267:         "finding_groups": failures,
  1268:         "finding_examples": [finding.__dict__ for finding in report.findings[:50]],
  1269:         "findings_total": len(report.findings),
  1270:     }
  1271: 
  1272: 
  1273: def prepare_map_inputs(
  1274:     report: MappingReport,
  1275:     mapping_root: Path,
  1276:     auxiliary_root: Path,
  1277: ) -> tuple[dict, dict[str, Path], dict[str, dict]]:
  1278:     """Load the inventory/maps and gather every evidence catalog."""
  1279:     inventory_path = mapping_root / "inventario" / "bibliotecas.json"
  1280:     inventory, error = load_json(inventory_path)
  1281:     if error or inventory is None:
  1282:         raise MappingInputError(error or "inventory is unavailable")
  1283:     report.inventory_roots = {item["library_id"]: item["root_commit"] for item in inventory["projects"]}
  1284:     selected = {item["library_id"]: next((c["path"] for c in item["checkouts"] if c["selected"]), "")
  1285:                 for item in inventory["projects"]}
  1286:     map_paths = {item["library_id"]: mapping_root / item["map_path"] for item in inventory["projects"]
  1287:                  if item.get("map_path")}
  1288:     maps = load_maps(report, map_paths)
  1289:     report.input_files["d-citation-resolution"].update({inventory_path, mapping_root / "inventario" / "README.md"})
  1290:     report.input_files["d-schema-validation"].add(inventory_path)
  1291:     report.input_files["d-coverage"].add(inventory_path)
  1292:     gather_map_catalogs(report, maps, map_paths, mapping_root, auxiliary_root)
  1293:     gather_inventory(report, inventory, selected)
  1294:     return inventory, map_paths, maps
  1295: 
  1296: 
  1297: def load_projection_inputs(
  1298:     report: MappingReport,
  1299:     mapping_root: Path,
  1300: ) -> tuple[Path, Path, dict | None, dict | None]:
  1301:     """Load the API/state projections without hiding malformed documents."""
  1302:     apis_path = mapping_root / "apis" / "public-apis.json"
  1303:     states_path = mapping_root / "estado" / "state-ownership.json"
  1304:     apis, api_error = load_json(apis_path)
  1305:     states, state_error = load_json(states_path)
  1306:     for artifact, error in (("public-api-catalog", api_error), ("state-ownership-analysis", state_error)):
  1307:         if error:
  1308:             report.fail("d-schema-validation", artifact, "", error)
  1309:     return apis_path, states_path, apis, states
  1310: 
  1311: 
  1312: def validate_mapping(
  1313:     mapping_root: Path,
  1314:     tree_root: Path,
  1315:     auxiliary_root: Path,
  1316:     emit: bool,
  1317: ) -> MappingReport:
  1318:     """Run all three domains and optionally write their contracted artifacts."""
  1319:     report = MappingReport()
  1320:     validator = check_inventory.load_cell_validator()
  1321:     inventory, map_paths, maps = prepare_map_inputs(report, mapping_root, auxiliary_root)
  1322:     gather_dependency_inputs(report, mapping_root / "dependencias" / "dependency-graph.json",
  1323:                              auxiliary_root / DEPENDENCY_DATA)
  1324:     gather_consolidated_claims(report, mapping_root)
  1325:     reader = SourceReader(tree_root)
  1326:     resolve_citations(report, reader)
  1327:     gather_map_claims(report, maps, map_paths, mapping_root)
  1328:     apis_path, states_path, apis, states = load_projection_inputs(report, mapping_root)
  1329:     gather_projection_claims(report, apis, states)
  1330:     resolve_claims(report)
  1331:     check_map_structure(report, maps, reader)
  1332:     check_api_projection(report, maps, apis)
  1333:     check_state_projection(report, maps, states)
  1334:     measure_coverage(report, inventory, maps, mapping_root)
  1335:     emit_production_outputs(report, mapping_root, emit)
  1336:     measure_manifest(report, mapping_root / "assembly-manifest.json", mapping_root, validator)
  1337:     evidence_path = mapping_root / "evidencias" / "evidence-report.json"
  1338:     inventory_path = mapping_root / "inventario" / "bibliotecas.json"
  1339:     specs = make_specs(mapping_root, inventory_path, map_paths, apis_path, states_path, evidence_path)
  1340:     validate_schema_documents(report, specs, validator)
  1341:     write_domain_results(report, mapping_root, emit, validator)
  1342:     return report
  1343: 
  1344: 
  1345: def load_maps(report: MappingReport, map_paths: dict[str, Path]) -> dict[str, dict]:
  1346:     """Load every declared map and preserve unreadable files as failures."""
  1347:     maps: dict[str, dict] = {}
  1348:     for library_id, path in map_paths.items():
  1349:         report.input_files["d-citation-resolution"].add(path)
  1350:         report.input_files["d-coverage"].add(path)
  1351:         if not path.is_file():
  1352:             report.fail("d-citation-resolution", "library-maps", library_id, f"missing map '{path.name}'")
  1353:             continue
  1354:         payload, error = load_json(path)
  1355:         if error or payload is None:
  1356:             report.fail("d-schema-validation", "library-maps", library_id, error)
  1357:             report.fail("d-citation-resolution", "library-maps", library_id, error)
  1358:             continue
  1359:         maps[library_id] = payload
  1360:     return maps
  1361: 
  1362: 
  1363: def emit_production_outputs(report: MappingReport, mapping_root: Path, emit: bool) -> None:
  1364:     """Write the verifier-owned reports before measuring their schemas."""
  1365:     if not emit:
  1366:         return
  1367:     evidence_dir = mapping_root / "evidencias"
  1368:     write_json(evidence_dir / "source-snapshots.json", source_snapshot_payload(report))
  1369:     write_json(evidence_dir / "evidence-report.json", evidence_report_payload(report))
  1370:     write_text(evidence_dir / "README.md", evidence_guide_text(report))
  1371: 
  1372: 
  1373: def write_domain_results(report: MappingReport, mapping_root: Path, emit: bool, validator) -> None:
  1374:     """Emit exactly this role's three declared domain-result files."""
  1375:     if not emit:
  1376:         return
  1377:     magnitudes = {
  1378:         "d-citation-resolution": citation_magnitude(report),
  1379:         "d-schema-validation": schema_magnitude(report),
  1380:         "d-coverage": coverage_magnitude(report),
  1381:     }
  1382:     common = common_inputs(report, mapping_root)
  1383:     for gate, magnitude in magnitudes.items():
  1384:         paths = set(report.input_files[gate]) | common.get(gate, set())
  1385:         result = domain_result(gate, magnitude, gate_result(gate, report), input_records(paths, validator))
  1386:         write_json(mapping_root / "checks" / f"{gate.removeprefix('d-')}.json", result)
  1387: 
  1388: 
  1389: def common_inputs(report: MappingReport, mapping_root: Path) -> dict[str, set[Path]]:
  1390:     """Supply contracts, auxiliary inputs and verifier-owned source snapshots."""
  1391:     evidence_dir = mapping_root / "evidencias"
  1392:     citation = set(report.input_files["d-citation-resolution"])
  1393:     citation.update(report.input_files["d-schema-validation"])
  1394:     citation.update({CONTRACTS_ROOT / "evidence.schema.json", evidence_dir / "evidence-report.json",
  1395:                      evidence_dir / "README.md", evidence_dir / "source-snapshots.json"})
  1396:     coverage = {CELL_ROOT / "02-canon.json", CELL_ROOT / "state" / "owner-decisions.jsonl",
  1397:                 CONTRACTS_ROOT / "library-inventory.schema.json", CONTRACTS_ROOT / "library-map.schema.json"}
  1398:     return {"d-citation-resolution": citation, "d-coverage": coverage, "d-schema-validation": set()}
  1399: 
  1400: 
  1401: def main(argv: list[str] | None = None) -> int:
  1402:     """Run verification and return one when a measured domain gate fails."""
  1403:     parser = argparse.ArgumentParser(description=__doc__)
  1404:     parser.add_argument("--mapping-root", type=Path, default=DEFAULT_MAPPING_ROOT)
  1405:     parser.add_argument("--tree-root", type=Path, default=DEFAULT_TREE_ROOT)
  1406:     parser.add_argument("--auxiliary-root", type=Path, default=DEFAULT_AUXILIARY_ROOT)
  1407:     parser.add_argument("--emit-results", action="store_true")
  1408:     parser.add_argument("--close-note-one", action="store_true")
  1409:     parser.add_argument("--summary-json", type=Path)
  1410:     args = parser.parse_args(argv)
  1411:     try:
  1412:         report = validate_mapping(args.mapping_root.resolve(), args.tree_root.resolve(),
  1413:                                   args.auxiliary_root.resolve(), args.emit_results)
  1414:     except (MappingInputError, OSError, KeyError, TypeError, ValueError) as exc:
  1415:         print(f"tool-failure: {exc}")
  1416:         return 2
  1417:     summary = report_summary(report)
  1418:     if args.summary_json:
  1419:         write_json(args.summary_json, summary)
  1420:     if args.close_note_one:
  1421:         guide = args.mapping_root.resolve() / "bibliotecas" / "ent_geovation_sai_geovation.md"
  1422:         outcome = close_first_note_if_resolved(
  1423:             report, guide, CELL_ROOT / "open-notes.json", CELL_ROOT / "state" / "notes-status.jsonl",
  1424:         )
  1425:         print(f"notes:1={outcome}")
  1426:     for gate in ("d-citation-resolution", "d-schema-validation", "d-coverage"):
  1427:         print(f"{gate}: {gate_result(gate, report)}")
  1428:     print(summary["citation_magnitude"])
  1429:     print(summary["schema_magnitude"])
  1430:     print(summary["coverage_magnitude"])
  1431:     print(f"finding-groups: {len(summary['finding_groups'])}; occurrences: {summary['findings_total']}")
  1432:     return 1 if summary["findings_total"] else 0
  1433: 
  1434: 
  1435: if __name__ == "__main__":
  1436:     raise SystemExit(main())
````


## Instrumento compactado — 08-validator/validator.py

**COMPACTAÇÃO — EXCERTOS LITERAIS, NÃO FONTE INTEGRAL:** `/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/baseline-v1/cell/08-validator/validator.py`  
**SHA-256 da fonte completa:** `30ec719ed250cd70922f6e99284add165f715e1d106f73410c1ab0f4b46cb32f`  
**Escopo preservado:** declaração de gates e gate-semantics; layout; proveniência de gates/mapas; cadeia de ledgers e reviewer relation; sensibilidade; schema/hash/freshness/contradição de domain results; processamento de domain gates; pendências e exit codes. As demais linhas não estão neste dossiê; os prefixos são os números originais e nenhuma linha dentro dos intervalos foi alterada.

### Linhas originais 190–280

````python
   190: # Keywords the stdlib mini-validator applies; a schema that uses a keyword
   191: # outside this set gets a note (the keyword is measured, never silently
   192: # ignored as if fully validated).
   193: SUPPORTED_KEYWORDS = frozenset(
   194:     ("$schema", "$id", "title", "description", "type", "enum", "pattern",
   195:      "required", "properties", "additionalProperties", "items", "minimum",
   196:      "contract_version"))
   197: # Every contract declares the version of its shape at its top level (since
   198: # v0.5.0), and this validator reads one version: a contract without it, or
   199: # of another version, is a note of p-contract-shape, never read as if it
   200: # were the shape the code expects.
   201: CONTRACT_VERSION_KEY = "contract_version"
   202: CONTRACT_VERSION = "1"
   203: BUILTIN_GATES = ("p-terms", "p-canon-link", "p-anonymity", "p-form", "p-size",
   204:                  "p-table", "p-sections", "p-card", "p-limit", "p-references",
   205:                  "p-prior", "p-prior-mark", "p-prior-pin", "p-contract-shape",
   206:                  "p-recipe", "p-components", "p-efficacy-mark")
   207: # The gates measured once per run, not per document (check_global).
   208: GLOBAL_GATES = ("p-notes", "p-frozen-rubric", "p-sensitivity", "p-declared")
   209: # A gate of the target's domain (v0.6.0): never run here, read from the
   210: # result file the cell's code writes (see the module docstring).
   211: DOMAIN_GATE = re.compile(r"d-[a-z0-9][a-z0-9-]*")
   212: DOMAIN_RESULTS = ("pass", "fail", "tool-failure")
   213: DOMAIN_RESULT_KEYS = ("contract_version", "gate", "magnitude", "limit", "result", "inputs")
   214: # The only gates whose pending a caller may accept by name (v0.6.0): the
   215: # halves that need an input the material does not distribute (the
   216: # forbidden list, the owner-held prior document). Every other gate is
   217: # measured or the run is not green; accepting p-sensitivity by name made
   218: # deleting the report cheaper than keeping it current.
   219: ACCEPTABLE_PENDING = ("p-anonymity", "p-prior", "p-prior-pin", "p-sensitivity-synthetic")
   220: OWNER_HELD_NOTICE = "owner-held evidence, not measured here"
   221: # The record of the experiments about the method itself (v0.4.0): the
   222: # [experiment:<id>] label of p-efficacy-mark cites an id registered there.
   223: EXPERIMENTS_FILE = "60-experiments.md"
   224: # The declared semantics of the gates (v0.4.1): the long prose split out of
   225: # the gate table, so the gates file stays under its ceiling. No gate reads a
   226: # table from it; it is measured as a document under the gates of its own
   227: # artifact row. The key is known so that a cell may name its own.
   228: GATE_SEMANTICS_FILE = "06-gate-semantics.md"
   229: # The state of each note (v0.5.0): one JSON line per tracked note or
   230: # panel finding, with its status and the version that closed it. The frozen
   231: # ledger is never edited; its state lives here, and p-notes reads it.
   232: NOTES_STATUS_FILE = "state/notes-status.jsonl"
   233: NOTE_STATUSES = ("open", "fixed", "disputed", "out of scope")
   234: # The round record, the lessons and the validator report, as layout keys
   235: # (v0.6.0): the ledger chain, the [lessons:<title>] label and the
   236: # m-determinism row read them through the layout, never a fixed path.
   237: ROUND_RECORD_FILE = "state/round-record.jsonl"
   238: # v0.6.0: the brief, whose non-negotiables carry ids ('nn-<name>') a note
   239: # names in 'affects', and the ledger of the owner's decisions.
   240: BRIEF_FILE = "00-brief.md"
   241: OWNER_DECISIONS_FILE = "state/owner-decisions.jsonl"
   242: DECIDED = "decided"
   243: LESSONS_FILE = "99-lessons.md"
   244: ROUND_KINDS = ("production", "maintenance")
   245: REVIEWER_RELATIONS = ("another family", "same family, separate session",
   246:                       "same model, separate route", "none")
   247: # A reference to a note of the ledger passed with --notes ('notes:<n>',
   248: # 1-based, the order of the file) or to a finding of a critical panel
   249: # ('panel:<version>:<id>', e.g. 'panel:0.4.2:CR1').
   250: STATUS_REF = re.compile(r"^(?:notes:([1-9]\d*)|panel:\d+\.\d+\.\d+:[A-Z]+\d+)$")
   251: DEFAULT_LAYOUT: dict = {
   252:     "version": 1,
   253:     "artifacts": {
   254:         "canon": CANON_FILE,
   255:         "artifacts": ARTIFACTS_FILE,
   256:         "gates-and-rubric": GATES_FILE,
   257:         "roles-dir": ROLES_DIR,
   258:         "sensitivity": SENSITIVITY_FILE,
   259:         "experiments": EXPERIMENTS_FILE,
   260:         "gate-semantics": GATE_SEMANTICS_FILE,
   261:         "notes-status": NOTES_STATUS_FILE,
   262:         "round-record": ROUND_RECORD_FILE,
   263:         "lessons": LESSONS_FILE,
   264:         "report": REPORT_FILE,
   265:         "brief": BRIEF_FILE,
   266:         "owner-decisions": OWNER_DECISIONS_FILE,
   267:     },
   268:     "gates": {gate: "builtin-markdown" for gate in BUILTIN_GATES},
   269:     "registry": REGISTRY_DEFAULT_REL,
   270:     "domain-results": [],
   271: }
   272: # The closed key sets of a layout file (v0.4.0): a key this
   273: # validator never reads is a typo until proven otherwise, so it is refused
   274: # (exit 2) instead of silently falling back to the default it meant to
   275: # override. 'rubric' and 'perturbations' are the artifact keys with no
   276: # default: a cell names its dedicated rubric file, the corpus falls back to
   277: # the gates file; a cell names the data file of its perturbations (v0.5.0),
   278: # the corpus keeps its set in sensitivity.py.
   279: LAYOUT_TOP_KEYS = ("version", "artifacts", "gates", "registry", "domain-results", "version-label")
   280: LAYOUT_ARTIFACT_KEYS = (*DEFAULT_LAYOUT["artifacts"], "rubric", "perturbations")
````

### Linhas originais 2284–2336

````python
  2284: def sha256_text(text: str) -> str:
  2285:     return hashlib.sha256(text.encode("utf-8")).hexdigest()
  2286: 
  2287: 
  2288: def rubric_hash(gates_text: str, gates_file: str = GATES_FILE) -> str:
  2289:     body = heading_section(gates_text, RUBRIC_HEADING)
  2290:     if body is None:
  2291:         raise InputError("section 'Rubric' missing from " + gates_file)
  2292:     return sha256_text(body)
  2293: 
  2294: 
  2295: def provenance_inputs(folder: Path, layout: dict) -> dict[str, str]:
  2296:     """The sha256 of the inputs that define what the gates measure
  2297:     (v0.5.0): the gate section of the gates file (its '## Gates' section,
  2298:     or the whole file when it has none, as in a cell's gates file) and the
  2299:     canon file. A sensitivity report records both, and p-sensitivity
  2300:     refuses a report made against other ones."""
  2301:     gates_text = read(folder / layout["artifacts"]["gates-and-rubric"])
  2302:     gates_section = heading_section(gates_text, GATES_HEADING)
  2303:     _, artifacts = load_control_documents(folder, layout)
  2304:     return {"gates": sha256_text(gates_text if gates_section is None else gates_section),
  2305:             "canon": sha256_text(read(folder / layout["artifacts"]["canon"])),
  2306:             "map": map_digest(gate_map_pairs(folder, artifacts))}
  2307: 
  2308: 
  2309: def resolve_patterns(folder: Path, patterns: list[str]) -> list[str]:
  2310:     """The files a list of declared paths names, relative to the folder. A
  2311:     pattern with '../' is a literal path out of the folder (no wildcard
  2312:     expansion), so a document above the folder can be measured without
  2313:     sweeping outside it; any other pattern is a glob."""
  2314:     out = []
  2315:     for pattern in patterns:
  2316:         if pattern.startswith("../"):
  2317:             literal = folder / pattern
  2318:             if literal.is_file():
  2319:                 out.append(Path(os.path.relpath(literal, folder)).as_posix())
  2320:             continue
  2321:         out.extend(sorted(p.relative_to(folder).as_posix() for p in folder.glob(pattern)))
  2322:     return out
  2323: 
  2324: 
  2325: def gate_map_pairs(folder: Path, artifacts: dict[str, Artifact]) -> list[tuple[str, str]]:
  2326:     """The resolved map: every (gate, document path) the artifact list
  2327:     assigns, sorted and without repetition."""
  2328:     pairs = {(gate, path) for gate, arts in declared_gate_map(artifacts).items()
  2329:              for art in arts for path in resolve_patterns(folder, artifacts[art].files)}
  2330:     return sorted(pairs)
  2331: 
  2332: 
  2333: def map_digest(pairs: list[tuple[str, str]]) -> str:
  2334:     """The sha256 of the resolved map, one 'gate<TAB>path' line per pair:
  2335:     a reformatted artifact table keeps it, a repointed file changes it."""
  2336:     return sha256_text("".join(f"{gate}\t{path}\n" for gate, path in pairs))
````

### Linhas originais 2620–2860

````python
  2620: def parse_ledger_line(line: str) -> object:
  2621:     """One line of a JSONL ledger, or None when it is not JSON (the schema
  2622:     validation of the same line reports that)."""
  2623:     try:
  2624:         return json.loads(line)
  2625:     except json.JSONDecodeError:
  2626:         return None
  2627: 
  2628: 
  2629: def chain_prev(lines: list[str], k: int) -> str:
  2630:     """The 'prev' the k-th line (0-based) has to carry: the sha256 of every
  2631:     line above it, each followed by LF. For a ledger with no blank line this
  2632:     is the sha256 of the file as it stood before the line was appended."""
  2633:     return sha256_text("".join(line + "\n" for line in lines[:k]))
  2634: 
  2635: 
  2636: def chain_hits(lines: list[str], entries: list[object], legacy: int) -> list[str]:
  2637:     """The hash chain of an append-only ledger (v0.6.0). A line that carries
  2638:     'prev' has to carry the sha256 of everything above it, so an earlier
  2639:     line edited, removed or reordered breaks the first chained line after
  2640:     it; every line after the first 'legacy' ones (the lines written before
  2641:     the chain, a number the canon declares) and every line after a chained
  2642:     one has to carry it. It detects an edit nobody announced; it does not
  2643:     stop whoever controls the whole tree."""
  2644:     hits, chained = [], False
  2645:     for k, entry in enumerate(entries):
  2646:         prev = entry.get("prev") if isinstance(entry, dict) else None
  2647:         if prev is None:
  2648:             if chained or k >= legacy:
  2649:                 hits.append(f"line {k + 1} carries no 'prev': every line after the first "
  2650:                             f"{legacy} of the ledger, and after a chained line, carries the chain")
  2651:             continue
  2652:         chained = True
  2653:         if prev != chain_prev(lines, k):
  2654:             hits.append(f"line {k + 1}: 'prev' is not the sha256 of the ledger above it; an "
  2655:                         "earlier line was edited, removed or reordered")
  2656:     return hits
  2657: 
  2658: 
  2659: # The salted commitment to the map of letters to families (rework of
  2660: # v0.6.0, CR5): sha256 over UTF-8 of json.dumps(map, sort_keys=True,
  2661: # separators=(',', ':'), ensure_ascii=False) + '\n' + salt. The validator
  2662: # reads its form only; the owner holds map and salt and verifies it.
  2663: FAMILY_COMMITMENT_SINCE = (0, 6, 0)
  2664: SHA256_HEX = re.compile(r"[0-9a-f]{64}")
  2665: 
  2666: 
  2667: def round_line_hits(entry: dict, rubric_digest: Callable[[], str]) -> list[str]:
  2668:     """The rules of a chained line of the round record (v0.6.0): its kind; a
  2669:     reviewer's relation to the producer; the verdict vocabulary of the canon
  2670:     only on a production; a rubric declared applied has the frozen hash."""
  2671:     hits = []
  2672:     kind = entry.get("kind")
  2673:     if kind not in ROUND_KINDS:
  2674:         hits.append(f"'kind' is {kind!r}, not one of {', '.join(ROUND_KINDS)}")
  2675:     roles = [m.get("role", "") for m in entry.get("models", []) if isinstance(m, dict)]
  2676:     if any(str(role).startswith("reviewer") for role in roles) \
  2677:             and entry.get("reviewer_relation") not in REVIEWER_RELATIONS:
  2678:         hits.append("a line with a reviewer names its 'reviewer_relation' "
  2679:                     f"({', '.join(REVIEWER_RELATIONS)})")
  2680:     if "verdict" in entry and kind != "production":
  2681:         hits.append("a verdict of the canon belongs to a production round; a maintenance "
  2682:                     "round emits none")
  2683:     if entry.get("rubric_applied") is True and entry.get("rubric_hash") != rubric_digest():
  2684:         hits.append("'rubric_applied' is true and 'rubric_hash' is not the sha256 of the "
  2685:                     "frozen rubric")
  2686:     version = version_key(entry.get("method_version"))
  2687:     if (version is not None and version >= FAMILY_COMMITMENT_SINCE
  2688:             and not SHA256_HEX.fullmatch(str(entry.get("family_map_commitment", "")))):
  2689:         hits.append("a line since 0.6.0 carries 'family_map_commitment', the sha256 of the "
  2690:                     "owner's salted map of letters to families (64 hex characters)")
  2691:     return hits
  2692: 
  2693: 
  2694: def round_line_advisories(entry: dict) -> list[str]:
  2695:     """The low notes of a chained line (rework of v0.6.0): a rubric applied
  2696:     that the producer wrote is a verdict under the producer's own criteria."""
  2697:     if entry.get("rubric_applied") is True and entry.get("rubric_author") == "producer":
  2698:         return [f"round {entry.get('round', '?')}: rubric written by the producer"]
  2699:     return []
  2700: 
  2701: 
  2702: def notes_status_hits(text: str, note_count: int) -> tuple[dict[str, int], list[str]]:
  2703:     """The state ledger of the notes (v0.5.0), one JSON line per note
  2704:     of the frozen ledger ('notes:<n>') or panel finding ('panel:<v>:<id>'):
  2705:     every note has exactly one line, every status is one of the four, and a
  2706:     closing status names the version that closed it. Returns the count per
  2707:     status and the hits; the shape of each line is p-contract-shape's."""
  2708:     hits, seen, latest = [], set(), {}
  2709:     for n, line in enumerate((ln for ln in text.splitlines() if ln.strip()), 1):
  2710:         try:
  2711:             entry = json.loads(line)
  2712:         except json.JSONDecodeError as exc:
  2713:             raise InputError(f"notes status: line {n} is not valid JSON ({exc.msg})") from exc
  2714:         ref, status = (entry.get(key) if isinstance(entry, dict) else None for key in ("ref", "status"))
  2715:         hits += status_line_hits(n, ref, status, entry, note_count, seen)
  2716:         if isinstance(ref, str):
  2717:             latest[ref] = status
  2718:     hits += [f"note {k} of the ledger has no status line" for k in range(1, note_count + 1)
  2719:              if f"notes:{k}" not in seen]
  2720:     # The ledger is append-only since v0.6.0: a change of status is a new,
  2721:     # chained line, and the last line of a ref is its state.
  2722:     counts = {status: sum(1 for s in latest.values() if s == status) for status in NOTE_STATUSES}
  2723:     return counts, hits
  2724: 
  2725: 
  2726: def status_line_hits(n: int, ref: object, status: object, entry: object, note_count: int,
  2727:                      seen: set[str]) -> list[str]:
  2728:     """The hits of one line of the state ledger (see notes_status_hits)."""
  2729:     m = STATUS_REF.match(ref) if isinstance(ref, str) else None
  2730:     if m is None:
  2731:         return [f"line {n}: ref {ref!r} is neither 'notes:<n>' nor 'panel:<version>:<id>'"]
  2732:     restated = isinstance(entry, dict) and "prev" in entry
  2733:     hits = [f"line {n}: ref '{ref}' appears twice"] if ref in seen and not restated else []
  2734:     seen.add(ref)
  2735:     if m.group(1) and int(m.group(1)) > note_count:
  2736:         hits.append(f"line {n}: '{ref}' names no note of the ledger ({note_count} notes)")
  2737:     if status not in NOTE_STATUSES:
  2738:         hits.append(f"line {n}: status {status!r} is not one of {', '.join(NOTE_STATUSES)}")
  2739:     elif status in CLOSING_STATUSES and not (isinstance(entry, dict) and entry.get("closed_in")):
  2740:         hits.append(f"line {n}: status '{status}' names no version in closed_in")
  2741:     return hits
  2742: 
  2743: 
  2744: def sensitivity_row_hits(content: str, count: int) -> list[str]:
  2745:     """The table of a sensitivity report has to add up (v0.5.0): one
  2746:     row per perturbation, all measured, and as many 'caught' rows as its
  2747:     'Caught' line says. A report of a header and one line used to pass."""
  2748:     caught = re.search(r"Caught (\d+) of (\d+)\.", content)
  2749:     if caught is None:
  2750:         return []  # the caller reports the missing line as a tool failure
  2751:     results = SENSITIVITY_ROW_RESULT.findall(content)
  2752:     if int(caught.group(2)) != count or len(results) != count:
  2753:         return [f"the report measures {caught.group(2)} of {count} perturbations in "
  2754:                 f"{len(results)} rows — re-run sensitivity.py with all inputs"]
  2755:     if results.count("caught") != int(caught.group(1)):
  2756:         return [f"the report says 'Caught {caught.group(1)}' and its table has "
  2757:                 f"{results.count('caught')} rows caught — re-run sensitivity.py"]
  2758:     return []
  2759: 
  2760: 
  2761: # The contract of a domain result (v0.6.0), the one source of
  2762: # 05-contracts/domain-result.schema.json (a test keeps the file equal).
  2763: DOMAIN_RESULT_SCHEMA: dict = {
  2764:     "$schema": "http://json-schema.org/draft-07/schema#",
  2765:     "$id": "domain-result.schema.json",
  2766:     "contract_version": CONTRACT_VERSION,
  2767:     "title": "Domain result contract",
  2768:     "description": ("The result of one gate of the target's domain, written by the cell's own "
  2769:                     "code and read by the validator: the gate id (d-<name>), the magnitude it "
  2770:                     "measured, the limit it applied, the result, and the sha256 of every input "
  2771:                     "it measured (path relative to the production folder, sha256 under the "
  2772:                     "material's hash policy). The validator recomputes each sha256; a "
  2773:                     "divergence makes the result stale (blocking), 'fail' is a note of the "
  2774:                     "gate, 'tool-failure' ends the run with exit 2."),
  2775:     "type": "object",
  2776:     "additionalProperties": False,
  2777:     "required": list(DOMAIN_RESULT_KEYS),
  2778:     "properties": {
  2779:         "contract_version": {"type": "string", "enum": [CONTRACT_VERSION]},
  2780:         "gate": {"type": "string", "pattern": "^d-[a-z0-9][a-z0-9-]*$"},
  2781:         "magnitude": {"type": "string"},
  2782:         "limit": {"type": "string"},
  2783:         "result": {"type": "string", "enum": list(DOMAIN_RESULTS)},
  2784:         "inputs": {"type": "array", "items": {
  2785:             "type": "object", "additionalProperties": False, "required": ["path", "sha256"],
  2786:             "properties": {"path": {"type": "string"},
  2787:                            "sha256": {"type": "string", "pattern": "^[0-9a-f]{64}$"}}}},
  2788:     },
  2789: }
  2790: 
  2791: 
  2792: def content_digest(path: Path) -> str:
  2793:     """The sha256 of a file under the material's hash policy: its text as
  2794:     read() reads it (UTF-8, no BOM, LF); a file that is not UTF-8 text is
  2795:     hashed as its bytes."""
  2796:     try:
  2797:         return sha256_text(path.read_text(encoding="utf-8-sig"))
  2798:     except UnicodeDecodeError:
  2799:         return hashlib.sha256(path.read_bytes()).hexdigest()
  2800:     except OSError as exc:
  2801:         raise InputError(f"could not read {path.name}: {exc.strerror}") from exc
  2802: 
  2803: 
  2804: def load_domain_result(path: Path, rel: str) -> dict:
  2805:     """One result file, checked against its contract; anything else is a
  2806:     tool failure of the cell's instrument (exit 2), never a finding."""
  2807:     try:
  2808:         data = json.loads(read(path))
  2809:     except json.JSONDecodeError as exc:
  2810:         raise InputError(f"domain result {rel}: invalid JSON ({exc.msg})") from exc
  2811:     violations = check_against_schema(data, DOMAIN_RESULT_SCHEMA, "$")
  2812:     if violations:
  2813:         raise InputError(f"domain result {rel} breaks domain-result.schema.json: "
  2814:                          + "; ".join(violations))
  2815:     if data["result"] == "tool-failure":
  2816:         raise InputError(f"domain result {rel}: the cell's instrument of {data['gate']} "
  2817:                          f"reports a tool failure ({data['magnitude']})")
  2818:     return data
  2819: 
  2820: 
  2821: # The comparison a domain limit states, and the first number of a magnitude.
  2822: LIMIT_COMPARISON = re.compile(r"^\s*(\u2264|<=|<|\u2265|>=|>|=|at most|at least)?\s*(-?\d+(?:\.\d+)?)\b")
  2823: FIRST_NUMBER = re.compile(r"-?\d+(?:\.\d+)?")
  2824: COMPARISONS: dict[str, Callable[[float, float], bool]] = {
  2825:     "\u2264": lambda v, b: v <= b, "<=": lambda v, b: v <= b, "at most": lambda v, b: v <= b,
  2826:     "<": lambda v, b: v < b, "\u2265": lambda v, b: v >= b, ">=": lambda v, b: v >= b,
  2827:     "at least": lambda v, b: v >= b, ">": lambda v, b: v > b, "=": lambda v, b: v == b}
  2828: 
  2829: 
  2830: def contradiction_hits(result: dict) -> list[str]:
  2831:     """A result its own numbers contradict (rework of v0.6.0): compared only
  2832:     when the limit starts with a comparison and a number, or is a bare zero
  2833:     (a zero-tolerance count), and the magnitude has a number; the first
  2834:     number of the magnitude is the value. Any other limit is not read."""
  2835:     limit, value = LIMIT_COMPARISON.match(result["limit"]), FIRST_NUMBER.search(result["magnitude"])
  2836:     if limit is None or value is None or result["result"] not in ("pass", "fail"):
  2837:         return []
  2838:     op, bound = limit.group(1), float(limit.group(2))
  2839:     if op is None:
  2840:         if bound != 0:
  2841:             return []
  2842:         op = "\u2264"
  2843:     holds = COMPARISONS[op](float(value.group(0)), bound)
  2844:     if holds == (result["result"] == "pass"):
  2845:         return []
  2846:     return [f"the result says {result['result']}, but its magnitude {result['magnitude']} "
  2847:             f"against the limit {result['limit']} says {'pass' if holds else 'fail'}"]
  2848: 
  2849: 
  2850: def stale_input_hits(folder: Path, result: dict) -> list[str]:
  2851:     """The inputs of a result whose file is gone or whose sha256 changed."""
  2852:     hits = []
  2853:     for item in result["inputs"]:
  2854:         path = folder / item["path"]
  2855:         if not path.is_file():
  2856:             hits.append(f"stale domain result: input `{item['path']}` does not exist")
  2857:         elif content_digest(path) != item["sha256"]:
  2858:             hits.append(f"stale domain result: input `{item['path']}` changed since the "
  2859:                         "result was written (sha256 mismatch) — re-run the gate")
  2860:     return hits
````

### Linhas originais 3727–3787

````python
  3727: class DomainGates:
  3728:     """The gates of the target's domain, read from the result files the cell's code writes.
  3729: 
  3730:     Every family records through the interface of CheckerCore: record() and
  3731:     pending() for a row, the layout, the canon, the artifacts and the gate
  3732:     table it loaded. The families share that state and nothing else.
  3733:     """
  3734: 
  3735:     def check_domain_results(self) -> None:
  3736:         """The gates of the target's domain (v0.6.0): each 'd-<name>' row of
  3737:         the gate table is read from the result file the cell's code wrote
  3738:         (layout key 'domain-results'); a declared gate with no result is
  3739:         pending, never a pass, and a result for an undeclared gate is a tool
  3740:         failure."""
  3741:         declared = sorted(g for g in self.gate_rows if DOMAIN_GATE.fullmatch(g))
  3742:         seen: set[str] = set()
  3743:         for rel in resolve_patterns(self.folder, self.layout.get("domain-results", [])):
  3744:             result = load_domain_result(self.folder / rel, rel)
  3745:             gate = result["gate"]
  3746:             if gate not in declared:
  3747:                 raise InputError(f"domain result {rel} is for '{gate}', which the gate table "
  3748:                                  "does not declare")
  3749:             seen.add(gate)
  3750:             hits = self.domain_result_hits(gate, result)
  3751:             severity = "blocking" if hits else self.row_severity(gate)
  3752:             if not hits and result["result"] == "fail":
  3753:                 hits = [f"{result['magnitude']} against the limit {result['limit']}"]
  3754:             self.current_artifact = rel
  3755:             self.record(rel, gate, result["magnitude"], result["limit"], hits, severity=severity)
  3756:         for gate in declared:
  3757:             if gate not in seen:
  3758:                 self.pending(self.gates_file, gate, "not measured (no domain result for this "
  3759:                              "gate under the layout key domain-results)", "a result file")
  3760: 
  3761:     def domain_result_hits(self, gate: str, result: dict) -> list[str]:
  3762:         """What makes a result untrustworthy (blocking): a stale or missing
  3763:         input, no input at all, a file of the gate row's artifacts the result
  3764:         did not measure, and a result its own numbers contradict (rework of
  3765:         v0.6.0: a result over the canon alone passed for the candidate)."""
  3766:         hits = stale_input_hits(self.folder, result) or (
  3767:             [] if result["inputs"] else ["the result names no input it measured"])
  3768:         measured = {posixpath.normpath(item["path"]) for item in result["inputs"]}
  3769:         files = sorted({path for art in self.gate_map.get(gate, []) if art in self.artifacts
  3770:                         for path in resolve_patterns(self.folder, self.artifacts[art].files)})
  3771:         hits += [f"the result does not measure `{path}`, a file of the artifacts of its gate row"
  3772:                  for path in files if posixpath.normpath(path) not in measured]
  3773:         return hits + contradiction_hits(result)
  3774: 
  3775:     def row_severity(self, gate: str) -> str:
  3776:         """The severity a failing domain gate carries: the optional Severity
  3777:         column of its row, else high. Since the rework of v0.6.0 a column
  3778:         below high counts only for a gate a decided owner decision covers: a
  3779:         failed identity of results used to become a low note."""
  3780:         i_sev = column_if_present(self.gate_table, "Severity")
  3781:         row = self.gate_rows.get(gate, [])
  3782:         value = clean_cell(row[i_sev]).lower() if i_sev is not None and i_sev < len(row) else ""
  3783:         if value not in VALID_SEVERITIES:
  3784:             return "high"
  3785:         if SEVERITY_RANK[value] < SEVERITY_RANK["high"] and gate not in self.state_context().covered:
  3786:             return "high"
  3787:         return value
````

### Linhas originais 3999–4025

````python
  3999:     def pending_by_gate(self) -> dict[str, int]:
  4000:         counts: dict[str, int] = {}
  4001:         for m in self.measurements:
  4002:             if m.passed is None:
  4003:                 counts[m.gate] = counts.get(m.gate, 0) + 1
  4004:         return dict(sorted(counts.items()))
  4005: 
  4006:     def unaccepted_pending(self, allowed: frozenset[str]) -> dict[str, int]:
  4007:         """Since v0.5.0: the pending gates the caller did not accept with
  4008:         --allow-pending; any of them makes the exit 4, never 0."""
  4009:         return {gate: n for gate, n in self.pending_by_gate().items() if gate not in allowed}
  4010: 
  4011:     def pending_lines(self, allowed: frozenset[str]) -> list[str]:
  4012:         def listing(counts: dict[str, int]) -> str:
  4013:             return ", ".join(f"`{g}` ({n} {'row' if n == 1 else 'rows'})"
  4014:                              for g, n in counts.items()) or "none"
  4015:         accepted = {g: n for g, n in self.pending_by_gate().items() if g in allowed}
  4016:         unaccepted = self.unaccepted_pending(allowed)
  4017:         lines = ["", f"Pending accepted by the caller (--allow-pending): {listing(accepted)}.",
  4018:                  f"Pending not accepted: {listing(unaccepted)}"
  4019:                  + ("; the run exits 4 unless a note exits 1." if unaccepted else ".")]
  4020:         idle = sorted(allowed - set(accepted))
  4021:         if idle:
  4022:             # v0.6.0: an accepted gate with nothing pending is said, so the
  4023:             # caller sees that the acceptance covered nothing.
  4024:             lines.append("Accepted but not pending: " + ", ".join(f"`{g}`" for g in idle) + ".")
  4025:         return lines
````

### Linhas originais 4645–4710

````python
  4645: def read_forbidden(path: Path | None) -> list[str] | None:
  4646:     if path is None:
  4647:         return None
  4648:     return [line.strip() for line in read(path).splitlines() if line.strip()]
  4649: 
  4650: 
  4651: def load_layout(args: argparse.Namespace) -> dict:
  4652:     """The default layout overlaid with --layout, when it is given."""
  4653:     if args.layout is None:
  4654:         return dict(DEFAULT_LAYOUT)
  4655:     try:
  4656:         return merge_layout(DEFAULT_LAYOUT, json.loads(read(args.layout)))
  4657:     except json.JSONDecodeError as exc:
  4658:         raise InputError(f"layout: invalid JSON ({exc.msg}, line {exc.lineno})") from exc
  4659: 
  4660: 
  4661: def allowed_pending(value: str) -> frozenset[str]:
  4662:     """The gates of --allow-pending; an id this validator does not implement
  4663:     is a typo until proven otherwise, a tool failure (exit 2)."""
  4664:     gates = frozenset(part.strip() for part in value.split(",") if part.strip())
  4665:     unknown = sorted(gates - set(BUILTIN_GATES) - set(GLOBAL_GATES) - {SYNTHETIC_GATE})
  4666:     if unknown:
  4667:         raise InputError(f"--allow-pending names gates this validator does not implement: "
  4668:                          f"{', '.join(unknown)}")
  4669:     refused = sorted(gates - set(ACCEPTABLE_PENDING))
  4670:     if refused:
  4671:         raise InputError(f"--allow-pending accepts only {', '.join(ACCEPTABLE_PENDING)} (the "
  4672:                          "inputs the material does not distribute); "
  4673:                          f"{', '.join(refused)} has to be measured, never accepted by name")
  4674:     return gates
  4675: 
  4676: 
  4677: def exit_code(checker: Checker, allowed: frozenset[str]) -> int:
  4678:     """1 for a high/blocking note, else 4 for a pending the caller did not
  4679:     accept, else 0 (v0.5.0)."""
  4680:     if checker.blocking():
  4681:         return EXIT_BLOCKING
  4682:     return EXIT_PENDING if checker.unaccepted_pending(allowed) else EXIT_OK
  4683: 
  4684: 
  4685: def build_report(args: argparse.Namespace) -> tuple[str, int]:
  4686:     allowed = allowed_pending(args.allow_pending)
  4687:     folder = args.folder.resolve()
  4688:     layout = load_layout(args)
  4689:     registry_path = args.registry
  4690:     if registry_path is None:
  4691:         # The registry path of the layout is relative to the production
  4692:         # folder; the default resolves to the registry next to the folder.
  4693:         candidate = folder / layout["registry"]
  4694:         registry_path = candidate if candidate.exists() else None
  4695:     registry = load_registry(registry_path) if registry_path is not None else None
  4696:     case_texts = [read(path) for path in args.case or []]
  4697:     checker = Checker(folder, case_texts, read_forbidden(args.forbidden), args.rubric_hash,
  4698:                       args.notes, layout, registry)
  4699:     checker.run()
  4700:     return checker.report(allowed), exit_code(checker, allowed)
  4701: 
  4702: 
  4703: def report_summary(report: str, code: int) -> str:
  4704:     """One line for the terminal when the report goes to a file (v0.6.0: a
  4705:     failing run with --output printed nothing)."""
  4706:     count = re.search(r"^Count: (.+)\.$", report, re.M)
  4707:     unaccepted = re.search(r"^Pending not accepted: (.+?)(?:;|\.$)", report, re.M)
  4708:     return (f"validator: exit {code}; notes: {count.group(1) if count else 'none'}; "
  4709:             f"pending not accepted: {unaccepted.group(1) if unaccepted else 'none'}")
  4710: 
````

## Instrumento — 08-validator/sensitivity.py

**FONTE INTEGRAL:** `/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/baseline-v1/cell/08-validator/sensitivity.py`  
**SHA-256:** `975852e2278d1bf29860196f09384fb9426f32458ef19550f9109ada21d0562c`  
Prefixos `linha:` acrescentados; nenhuma linha da fonte foi omitida.

````python
     1: #!/usr/bin/env python3
     2: """Sensitivity test of the validator (a gate on the gates).
     3: 
     4: Copies the production folder to a scratch directory, injects one known defect
     5: at a time, runs the validator, and records whether the expected gate failed on
     6: the expected document. A gate that never fails proves nothing.
     7: 
     8: A perturbation whose gate needs an input that was not provided (the prior
     9: method documents, the frozen rubric hash, the note ledger) is reported as
    10: not measured, never as caught. The registry is copied into the scratch
    11: directory next to the copy of the folder, so a perturbation can edit it
    12: without touching the real one.
    13: 
    14: The set of perturbations is data (v0.5.0): this corpus keeps it in the
    15: PERTURBATIONS tuple below; a cell names a JSON file with the layout key
    16: artifacts.perturbations (a list of objects with the fields of Perturbation:
    17: name, document, old, new, gate, and optionally expect, delete and the
    18: needs_* flags). --layout reads a cell's layout, as in the validator.
    19: 
    20: Since v0.6.0 the copy is the whole material the folder belongs to (the
    21: folder and everything its artifact table and registry reach above it), so a
    22: perturbation reaches the root documents and the baseline and the perturbed
    23: runs read the same object; each perturbed report is compared with the
    24: baseline row by row (specificity: a perturbation that changes the result of
    25: another row is noisy), and the coverage is also reported by (document, gate)
    26: pair. A perturbation whose gate the validator does not implement is a tool
    27: failure, never a miss.
    28: 
    29: Exit codes: 0 every measured perturbation caught and none noisy; 1 at least
    30: one missed or noisy; 2 invalid input or tool failure.
    31: """
    32: 
    33: from __future__ import annotations
    34: 
    35: import argparse
    36: import dataclasses
    37: import json
    38: import os
    39: import re
    40: import shutil
    41: import subprocess
    42: import sys
    43: import tempfile
    44: from dataclasses import dataclass
    45: from pathlib import Path
    46: 
    47: # No bytecode cache in the material (v0.4.2): the switch is set here, and
    48: # every validator run this script starts gets -B explicitly, since a child
    49: # process inherits neither the switch nor the caller's -B.
    50: sys.dont_write_bytecode = True
    51: NO_BYTECODE_FLAG = "-B"
    52: 
    53: # The validator is the one place that reads a layout and computes the
    54: # provenance digests; it sits next to this script (corpus and cell alike)
    55: # and is imported after the switch above, so it leaves no cache.
    56: import validator  # noqa: E402
    57: # The perturbation data (v0.6.0): its own module, read by the validator too.
    58: import perturbation_set as perturbation_set_module  # noqa: E402
    59: from perturbation_set import (  # noqa: E402,F401
    60:     AVOID_TABLE_ROWS, EXPECTED_RESULTS, LESSONS_V050_HEADING, NAMED_DATE_SAMPLE,
    61:     PERTURBATION_FIELDS, PERTURBATIONS, PRIOR_004, RECIPE_GATE_ROW, REQUIRED_FIELDS,
    62:     SIZE_PADDING, SIZE_PADDING_WORDS, Perturbation, PerturbationDataError,
    63:     load_perturbations, perturbation_from,
    64: )
    65: 
    66: VALIDATOR = Path(__file__).with_name("validator.py")
    67: OUTPUT_HEADING = "# Validator sensitivity"
    68: SENSITIVITY_DEFAULT = "80-validator/sensitivity.md"
    69: EXIT_OK, EXIT_MISSED, EXIT_TOOL_FAILURE = 0, 1, 2
    70: EXIT_EMPTY = 4  # an empty set (v0.6.0), the code of a pending in the validator
    71: # A measurement row of a validator report: document, gate, result.
    72: REPORT_ROW = re.compile(r"^\| `([^`]+)` \| `([^`]+)` \| .* \| (pass|fail|pending) \|$")
    73: 
    74: 
    75: class ToolFailure(Exception):
    76:     """Raised when the validator cannot run or a perturbation locator is missing."""
    77: 
    78: 
    79: def perturbation_set(folder: Path, layout: dict) -> tuple[Perturbation, ...]:
    80:     """The perturbations of a production: the cell's data file, or this
    81:     corpus's set (read at call time, so a test may swap PERTURBATIONS)."""
    82:     return perturbation_set_module.select(folder, layout, PERTURBATIONS)
    83: 
    84: 
    85: def check_gates(perts: tuple[Perturbation, ...]) -> None:
    86:     """Every expected gate is one the validator implements (v0.6.0): a gate of
    87:     the domain, or a typo, used to come out MISSED (exit 1) for a gate this
    88:     script never ran; it is a tool failure. A domain gate's sensitivity is the
    89:     cell's own (its mutants), not a perturbation of a document."""
    90:     known = (*validator.BUILTIN_GATES, *validator.GLOBAL_GATES)
    91:     unknown = sorted({pert.gate for pert in perts if pert.gate not in known})
    92:     if unknown:
    93:         raise ToolFailure(f"perturbations name gates the validator does not implement: "
    94:                           f"{', '.join(unknown)}; the sensitivity test perturbs documents, and "
    95:                           "a domain gate's sensitivity is measured by the cell's own code")
    96: 
    97: 
    98: @dataclass(frozen=True)
    99: class Inputs:
   100:     """The validator inputs every run forwards (absolute paths). --case is
   101:     repeatable, as in the validator; --rubric-hash and --notes are optional
   102:     there too, and the perturbation of their gate is not measured without
   103:     them."""
   104:     cases: tuple[Path, ...] = ()
   105:     forbidden: Path | None = None
   106:     registry: Path | None = None
   107:     rubric_hash: Path | None = None
   108:     notes: Path | None = None
   109:     layout: Path | None = None
   110:     # The registered priors the --case documents are identified as (v0.6.0).
   111:     case_priors: tuple[str, ...] = ()
   112:     # Replacements applied to every copy (path relative to the material, old,
   113:     # new): the pin and the section commitments of a synthetic prior.
   114:     patches: tuple[tuple[str, str, str], ...] = ()
   115:     synthetic: tuple[tuple[str, str], ...] = ()  # (prior id, sha256 of its synthetic document)
   116: 
   117: 
   118: def validator_command(folder: Path, inputs: Inputs) -> list[str]:
   119:     command = [sys.executable, NO_BYTECODE_FLAG, str(VALIDATOR), "--folder", str(folder)]
   120:     for case in inputs.cases:
   121:         command += ["--case", str(case)]
   122:     for flag, value in (("--forbidden", inputs.forbidden), ("--registry", inputs.registry),
   123:                         ("--rubric-hash", inputs.rubric_hash), ("--notes", inputs.notes),
   124:                         ("--layout", inputs.layout)):
   125:         if value is not None:
   126:             command += [flag, str(value)]
   127:     return command
   128: 
   129: 
   130: def run_validator(folder: Path, inputs: Inputs) -> str:
   131:     """The report of one validator run, read as UTF-8 whatever the console
   132:     (v0.6.0: the child inherited a cp1252 console and died on '≥')."""
   133:     env = dict(os.environ, PYTHONIOENCODING=validator.CHILD_ENCODING)
   134:     proc = subprocess.run(validator_command(folder, inputs), capture_output=True, text=True,
   135:                           encoding=validator.CHILD_ENCODING, env=env, check=False)
   136:     if proc.returncode == EXIT_TOOL_FAILURE:
   137:         raise ToolFailure("tool failure: " + proc.stderr.strip()[-300:])
   138:     return proc.stdout
   139: 
   140: 
   141: def caught(report: str, document: str, gate: str, expect: str = "fail") -> bool:
   142:     return any(line.startswith(f"| `{document}` | `{gate}` |")
   143:                and line.rstrip().endswith(f"| {expect} |")
   144:                for line in report.splitlines())
   145: 
   146: 
   147: def missing_input(pert: Perturbation, inputs: Inputs) -> bool:
   148:     """True when the gate of the perturbation cannot run without an input
   149:     that was not provided: the row is not measured, never caught."""
   150:     return ((pert.needs_case and (not inputs.cases or inputs.registry is None))
   151:             or (pert.prior and pert.prior not in inputs.case_priors)
   152:             or (pert.needs_registry and inputs.registry is None)
   153:             or (pert.needs_rubric_hash and inputs.rubric_hash is None)
   154:             or (pert.needs_notes and inputs.notes is None))
   155: 
   156: 
   157: def into_copy(path: Path | None, folder: Path, copy: Path) -> Path | None:
   158:     """A path inside the folder, mapped to the same place in its copy (so a
   159:     perturbation of that file reaches the run); any other path unchanged."""
   160:     if path is None:
   161:         return None
   162:     try:
   163:         return copy / path.relative_to(folder)
   164:     except ValueError:
   165:         return path
   166: 
   167: 
   168: def copy_inputs(root: Path, copy_root: Path, inputs: Inputs) -> Inputs:
   169:     """The inputs of a run on the copy of the material: the registry, the
   170:     rubric hash, the note ledger and the layout map into the copy when they
   171:     live in the material (so the registry is measured, and perturbable, in
   172:     the copy); the --case documents stay the originals, never perturbed."""
   173:     return dataclasses.replace(inputs, registry=into_copy(inputs.registry, root, copy_root),
   174:                                rubric_hash=into_copy(inputs.rubric_hash, root, copy_root),
   175:                                notes=into_copy(inputs.notes, root, copy_root),
   176:                                layout=into_copy(inputs.layout, root, copy_root))
   177: 
   178: 
   179: def external_domain_inputs(folder: Path, layout: dict, material: Path) -> list[tuple[str, Path]]:
   180:     """List declared result inputs outside the copied material, by relative name."""
   181:     external: list[tuple[str, Path]] = []
   182:     for relative in layout.get("domain-results", []):
   183:         result_path = folder / relative
   184:         if not result_path.is_file():
   185:             continue
   186:         result = json.loads(result_path.read_text(encoding="utf-8"))
   187:         for item in result.get("inputs", []):
   188:             source = (folder / item["path"]).resolve()
   189:             if source.is_file() and not source.is_relative_to(material):
   190:                 external.append((item["path"], source))
   191:     return external
   192: 
   193: 
   194: def copy_external_domain_inputs(
   195:     folder: Path,
   196:     layout: dict,
   197:     material: Path,
   198:     copy_root: Path,
   199:     copy: Path,
   200: ) -> None:
   201:     """Mirror external inputs inside the copy and rebase only copied results."""
   202:     mirrors: dict[str, str] = {}
   203:     for _, source in external_domain_inputs(folder, layout, material):
   204:         key = validator.sha256_text(str(source))
   205:         target = copy_root / "_domain-inputs" / key / source.name
   206:         target.parent.mkdir(parents=True, exist_ok=True)
   207:         if not target.exists():
   208:             shutil.copy2(source, target)
   209:         mirrors[str(source)] = os.path.relpath(target, copy)
   210:     for relative in layout.get("domain-results", []):
   211:         if not (folder / relative).is_file():
   212:             continue
   213:         result_path = copy / relative
   214:         result = json.loads(result_path.read_text(encoding="utf-8"))
   215:         for item in result.get("inputs", []):
   216:             source = str((folder / item["path"]).resolve())
   217:             if source in mirrors:
   218:                 item["path"] = mirrors[source]
   219:         result_path.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
   220: 
   221: 
   222: def material_root(folder: Path, layout: dict, registry: Path | None) -> Path:
   223:     """The material a folder belongs to (v0.6.0): the deepest folder that
   224:     contains the production folder, every literal '../' path of its artifact
   225:     table and its registry. The copy used to be the folder alone, so every
   226:     perturbed run lost the documents above it while the baseline had them."""
   227:     _, artifacts = validator.load_control_documents(folder, layout)
   228:     reached = [folder] + [(folder / p).resolve() for art in artifacts.values()
   229:                           for p in art.files if p.startswith("../")]
   230:     if registry is not None:
   231:         reached.append(registry.resolve())
   232:     return Path(os.path.commonpath([str(p) for p in reached]))
   233: 
   234: 
   235: def untracked_note_state(text: str, notes_path: Path) -> str:
   236:     """Inject a genuinely untracked note with a valid append-only hash chain."""
   237:     notes = json.loads(notes_path.read_text(encoding="utf-8"))
   238:     lines = [line for line in text.splitlines() if line.strip()]
   239:     entry = {
   240:         "ref": f"notes:{len(notes) + 1}",
   241:         "status": "open",
   242:         "summary": "State without a corresponding note.",
   243:         "opened_in": "v1",
   244:         "prev": validator.chain_prev(lines, len(lines)),
   245:     }
   246:     return "\n".join(lines + [json.dumps(entry, ensure_ascii=False)]) + "\n"
   247: 
   248: 
   249: def apply(target: Path, pert: Perturbation) -> None:
   250:     """Inject the defect into the copied document (replace once, or delete)."""
   251:     if pert.delete:
   252:         if not target.is_file():
   253:             raise ToolFailure(f"the document of the perturbation '{pert.name}' does not exist: "
   254:                               f"{pert.document}")
   255:         target.unlink()
   256:         return
   257:     text = target.read_text(encoding="utf-8")
   258:     if pert.name == "untracked-note-state inserted":
   259:         rendered = untracked_note_state(text, target.parents[1] / "open-notes.json")
   260:         target.write_text(rendered, encoding="utf-8")
   261:         return
   262:     if pert.old not in text:
   263:         raise ToolFailure(f"locator of the perturbation '{pert.name}' not found in {pert.document}")
   264:     target.write_text(text.replace(pert.old, pert.new, 1), encoding="utf-8")
   265: 
   266: 
   267: COPY_IGNORED = (".git", "__pycache__", ".pytest_cache")
   268: 
   269: 
   270: def inject(folder: Path, root: Path, work: Path, pert: Perturbation | None, inputs: Inputs) -> str:
   271:     """Return the validator report on a copy of the material with one defect
   272:     injected into its copy of the folder (the work folder, when it lies inside
   273:     the material, is not copied into itself)."""
   274:     def ignored(directory: str, names: list[str]) -> list[str]:
   275:         return [n for n in names if n in COPY_IGNORED
   276:                 or (Path(directory) / n).resolve() == work.resolve()]
   277:     with tempfile.TemporaryDirectory(dir=work) as tmp:
   278:         copy_root = Path(tmp) / "copy"
   279:         shutil.copytree(root, copy_root, ignore=ignored)
   280:         copy = copy_root / folder.relative_to(root)
   281:         for rel, old, new in inputs.patches:
   282:             target = copy_root / rel
   283:             target.write_text(target.read_text(encoding="utf-8").replace(old, new), encoding="utf-8")
   284:         if pert is not None:
   285:             apply(copy / pert.document, pert)
   286:         layout = json.loads(inputs.layout.read_text(encoding="utf-8")) if inputs.layout else validator.DEFAULT_LAYOUT
   287:         copy_external_domain_inputs(folder, layout, root, copy_root, copy)
   288:         return run_validator(copy, copy_inputs(root, copy_root, inputs))
   289: 
   290: 
   291: def provenance_header(folder: Path, layout: dict, perts: tuple[Perturbation, ...]) -> str:
   292:     """The provenance of this report (since v0.3.0): the sha256 of
   293:     the validator that ran it, of the gate section and of the canon it was
   294:     made against (since v0.5.0: the inputs that define what is measured), and
   295:     the ids and count of the perturbations, so the p-sensitivity gate can
   296:     refuse a report this instrument cannot have produced."""
   297:     sha = validator.content_digest(VALIDATOR.resolve())
   298:     digests = validator.provenance_inputs(folder, layout)
   299:     ids = ", ".join(pert.name for pert in perts)
   300:     return (f"validator sha256: {sha}\ngates sha256: {digests['gates']}\n"
   301:             f"canon sha256: {digests['canon']}\nmap sha256: {digests['map']}\n"
   302:             f"perturbations: {len(perts)} ({ids})\n")
   303: 
   304: 
   305: def case_lines(inputs: Inputs, folder: Path, layout: dict) -> str:
   306:     """The prior documents the report was made with (v0.6.0, rework): one
   307:     line 'case sha256: <id> <sha256>' per --case document identified as a
   308:     registered prior, synthetic ones included, computed, never declared;
   309:     'case sha256: none' without any. The validator compares each sha256 with
   310:     the pin of the registry, so a synthetic prior is told by its hash. Since
   311:     the closing pass, one line 'case attestation: <id> <sha256>' per document
   312:     too, over its text and the provenance, which only its holder computes."""
   313:     pins = {}
   314:     if inputs.registry is not None:
   315:         pins = {i.get("sha256"): i["id"] for i in validator.load_registry(inputs.registry)["instances"]
   316:                 if i.get("status") == validator.EXECUTED}
   317:     pins.update({sha: pid for pid, sha in inputs.synthetic})
   318:     texts = {validator.sha256_text(t): t for t in (validator.read(c) for c in inputs.cases)}
   319:     found = sorted((pins[d], d) for d in texts if d in pins)
   320:     if not found:
   321:         return "case sha256: none\n"
   322:     digests = validator.provenance_inputs(folder, layout)
   323:     sha = validator.content_digest(VALIDATOR.resolve())
   324:     return ("".join(f"case sha256: {pid} {d}\n" for pid, d in found)
   325:             + "".join(f"case attestation: {pid} "
   326:                       f"{validator.case_attestation(texts[d], digests, sha)}\n" for pid, d in found))
   327: 
   328: 
   329: def report_results(report: str) -> dict[tuple[str, str], frozenset[str]]:
   330:     """The results of every (document, gate) row of a validator report."""
   331:     results: dict[tuple[str, str], set[str]] = {}
   332:     for line in report.splitlines():
   333:         m = REPORT_ROW.match(line)
   334:         if m:
   335:             results.setdefault((m.group(1), m.group(2)), set()).add(m.group(3))
   336:     return {key: frozenset(value) for key, value in results.items()}
   337: 
   338: 
   339: def noisy_rows(baseline: dict, perturbed: dict, pert: Perturbation) -> list[str]:
   340:     """The rows whose result the perturbation changed besides its own
   341:     (v0.6.0, specificity). Not counted: the expected row; the p-sensitivity
   342:     row, which reads the provenance an edit of an input pins on purpose, and
   343:     its other name p-sensitivity-synthetic (rework of v0.6.0: a perturbed pin
   344:     makes the recorded case read as synthetic); and the rows of a document
   345:     that left the report (deleted or unmapped)."""
   346:     present = {doc for doc, _ in perturbed}
   347:     declared = {gate.strip() for gate in pert.also.split(",") if gate.strip()}
   348:     out = []
   349:     for key in sorted(set(baseline) | set(perturbed)):
   350:         doc, gate = key
   351:         if key == (pert.document, pert.gate) or gate in declared \
   352:                 or gate in (validator.SENSITIVITY_GATE, validator.SYNTHETIC_GATE):
   353:             continue
   354:         if key not in perturbed and (doc not in present or (pert.delete and doc == pert.document)):
   355:             continue
   356:         if baseline.get(key) != perturbed.get(key):
   357:             out.append(f"`{doc}` `{gate}`")
   358:     return out
   359: 
   360: 
   361: @dataclass
   362: class Outcome:
   363:     """What a sensitivity run measured (v0.6.0 adds the noise and the pairs)."""
   364:     rows: list[str] = dataclasses.field(default_factory=list)
   365:     caught: int = 0
   366:     measured: int = 0
   367:     not_measured: int = 0
   368:     noisy: list[tuple[str, list[str]]] = dataclasses.field(default_factory=list)
   369:     pairs_covered: int = 0
   370:     pairs_total: int = 0
   371:     declared: list[tuple[str, str]] = dataclasses.field(default_factory=list)
   372: 
   373: 
   374: def render(header: str, outcome: Outcome) -> str:
   375:     out = [OUTPUT_HEADING, "", *header.splitlines(), "",
   376:            "Generated by `sensitivity.py`: each row injects one known defect into a copy of",
   377:            "the material and checks that the expected gate fails on the expected document (or,",
   378:            "for a defect that empties what the gate reads, is pending there), and did not",
   379:            "before the injection. A row whose gate needs an input that was not provided is",
   380:            "not measured. A perturbation is noisy when another row of the report changed its",
   381:            "result; the pairs are the (document, gate) rows of the baseline report that at",
   382:            "least one measured perturbation targets.", "",
   383:            "| Perturbation | Document | Expected gate | Result |", "| --- | --- | --- | --- |",
   384:            *outcome.rows, "", f"Caught {outcome.caught} of {outcome.measured}."]
   385:     if outcome.not_measured:
   386:         out.append(f"Not measured: {outcome.not_measured}.")
   387:     out += [f"Noisy: {len(outcome.noisy)} of {outcome.measured}.",
   388:             f"Pairs covered: {outcome.pairs_covered} of {outcome.pairs_total}."]
   389:     for name, rows in outcome.noisy:
   390:         out.append(f"- noisy: {name} also changed {', '.join(rows)}")
   391:     for name, gates in outcome.declared:
   392:         out.append(f"- declared: {name} also reaches {gates} by design")
   393:     return "\n".join(out) + "\n"
   394: 
   395: 
   396: def resolve_output(output: Path | None, folder: Path, layout: dict | None = None) -> Path:
   397:     """The report's write path (v0.2.3): an explicit --output passes through
   398:     unchanged; without one, the report goes where the layout key
   399:     artifacts.sensitivity points, under the folder (v0.5.0; the corpus
   400:     default is 80-validator/sensitivity.md), never to the caller's working
   401:     directory."""
   402:     if output is not None:
   403:         return output
   404:     return folder / (layout["artifacts"]["sensitivity"] if layout else SENSITIVITY_DEFAULT)
   405: 
   406: 
   407: def parse_args(argv: list[str] | None) -> argparse.Namespace:
   408:     p = argparse.ArgumentParser(description=__doc__.splitlines()[0], allow_abbrev=False)
   409:     p.add_argument("--folder", type=Path, default=Path("."),
   410:                    help="production folder to copy and perturb (default: the current folder)")
   411:     p.add_argument("--case", type=Path, action="append",
   412:                    help="prior method document, repeatable as in the validator; without "
   413:                         "any, the rows that need a prior are not measured")
   414:     p.add_argument("--forbidden", type=Path, help="list of forbidden identifiers, one per line")
   415:     p.add_argument("--registry", type=Path,
   416:                    help="instance registry; default is ../instances/registry.json relative "
   417:                         "to the folder, when present")
   418:     p.add_argument("--rubric-hash", type=Path,
   419:                    help="frozen sha256 of the rubric, forwarded to the validator; without "
   420:                         "it, the p-frozen-rubric row is not measured")
   421:     p.add_argument("--notes", type=Path,
   422:                    help="note ledger, forwarded to the validator; without it, the p-notes "
   423:                         "row is not measured")
   424:     p.add_argument("--work", type=Path, default=None,
   425:                    help="scratch folder for the copies (default: a temporary folder)")
   426:     p.add_argument("--output", type=Path, default=None,
   427:                    help="where the report is written (default: the layout key "
   428:                         "artifacts.sensitivity relative to the folder)")
   429:     p.add_argument("--synthetic-prior", action="append", default=[],
   430:                    help="an executed prior whose method document you do not have: "
   431:                         "a synthetic document is generated from the "
   432:                         "canon's recorded facts and pinned in the copies only, so the rows "
   433:                         "that need it are measured; the report says so (v0.6.0)")
   434:     p.add_argument("--layout", type=Path,
   435:                    help="the cell's layout.json, as in the validator; it also names the "
   436:                         "cell's perturbation file (artifacts.perturbations)")
   437:     return p.parse_args(argv)
   438: 
   439: 
   440: def resolve_inputs(args: argparse.Namespace, folder: Path, layout: dict) -> Inputs:
   441:     """Absolute paths of every input; the registry defaults to the one the
   442:     layout names (next to the corpus folder, or a cell's own), when present."""
   443:     def absolute(path: Path | None) -> Path | None:
   444:         return None if path is None else path.resolve()
   445:     registry = args.registry
   446:     if registry is None:
   447:         candidate = folder / layout["registry"]
   448:         registry = candidate if candidate.exists() else None
   449:     cases = tuple(path.resolve() for path in args.case or [])
   450:     return Inputs(cases, absolute(args.forbidden), absolute(registry), absolute(args.rubric_hash),
   451:                   absolute(args.notes), absolute(args.layout), case_priors(cases, registry))
   452: 
   453: 
   454: def case_priors(cases: tuple[Path, ...], registry: Path | None) -> tuple[str, ...]:
   455:     """The ids of the executed priors the --case documents are pinned as,
   456:     by the validator's own reading of a document and of the registry."""
   457:     if registry is None:
   458:         return ()
   459:     pins = {inst.get("sha256"): inst["id"] for inst in validator.load_registry(registry)["instances"]
   460:             if inst.get("status") == validator.EXECUTED}
   461:     digests = {validator.sha256_text(validator.read(case)) for case in cases}
   462:     return tuple(sorted(pins[d] for d in digests if d in pins))
   463: 
   464: 
   465: # The headings of a synthetic document when the registry declares no
   466: # 'heading_style' for the prior: a numbered section and a numbered step.
   467: DEFAULT_HEADINGS = {"section": "## {label}", "subsection": "### {label}", "step": "## {label}"}
   468: 
   469: 
   470: def synthetic_document(folder: Path, layout: dict, prior_id: str, number_format: str,
   471:                        headings: dict | None = None) -> str:
   472:     """A method document for a prior whose real one is owner-held (v0.6.0):
   473:     one numbered section per label the canon's recorded facts of that prior
   474:     cite, or the marked units of the material reference, holding the numbers
   475:     of its rows written in the prior's number format. Since the rework of
   476:     v0.6.0 each heading is written in the style the registry declares for
   477:     the real document ('heading_style': a section, a subsection, a step),
   478:     so a reader that stops reading that style fails on the synthetic too.
   479:     It lets the rows that need the prior be measured in a clone; it proves
   480:     nothing about the real document, which only the owner can check."""
   481:     canon, artifacts = validator.load_control_documents(folder, layout)
   482:     sections: dict[str, list[str]] = {}
   483:     for fact in validator.facts_of(prior_id, canon.recorded_facts):
   484:         for label in fact.sections:
   485:             sections.setdefault(label, []).extend(fact.numbers)
   486:     steps = step_labels(validator.read(folder / layout["artifacts"]["canon"]))
   487:     for gate, doc in validator.gate_map_pairs(folder, artifacts):
   488:         if gate != "p-prior":
   489:             continue
   490:         text = validator.strip_fences_and_links(validator.read(folder / doc))
   491:         for _, unit in validator.text_units(text):
   492:             if prior_id in validator.prior_ids(validator.strip_code(unit)):
   493:                 opened = validator.open_code_spans(unit)
   494:                 steps |= step_labels(opened)
   495:                 for label in validator.section_references(opened)[0]:
   496:                     sections.setdefault(label, [])
   497:     comma = number_format == "comma-decimal"
   498:     style = {**DEFAULT_HEADINGS, **(headings or {})}
   499:     body = [heading_line(label, label in steps, style) + "\n\nNumbers: "
   500:             + " ; ".join(n.replace(".", ",") if comma else n for n in nums) + "\n"
   501:             for label, nums in sorted(sections.items())]
   502:     return f"# Synthetic method document of {prior_id}\n\n" + "\n".join(body)
   503: 
   504: 
   505: def step_labels(text: str) -> set[str]:
   506:     """The labels a text cites as steps ('step 15', 'steps 13 and 14')."""
   507:     return {label for m in validator.SECTION_REF.finditer(text)
   508:             if m.group(0).lower().startswith("step")
   509:             for label in validator.SECTION_TOKEN.findall(m.group(1))}
   510: 
   511: 
   512: def heading_line(label: str, is_step: bool, style: dict) -> str:
   513:     """The heading of one synthetic section in the real document's style."""
   514:     kind = "step" if is_step else "subsection" if "." in label else "section"
   515:     return style[kind].format(label=label) + " Section"
   516: 
   517: 
   518: def with_synthetic_prior(folder: Path, root: Path, layout: dict, inputs: Inputs,
   519:                          prior_id: str, work: Path) -> Inputs:
   520:     """The inputs with a synthetic document standing for an owner-held prior:
   521:     passed as --case, and its sha256 and section digests patched into every
   522:     copy's registry and canon (never into the material itself)."""
   523:     if inputs.registry is None:
   524:         raise ToolFailure("--synthetic-prior needs the registry")
   525:     entry = next((i for i in validator.load_registry(inputs.registry)["instances"]
   526:                   if i.get("id") == prior_id and i.get("status") == validator.EXECUTED), None)
   527:     if entry is None or not entry.get("sha256"):
   528:         raise ToolFailure(f"--synthetic-prior: '{prior_id}' is no executed, pinned prior")
   529:     text = synthetic_document(folder, layout, prior_id, entry.get("number_format", ""),
   530:                               entry.get("heading_style"))
   531:     path = work / f"synthetic-{prior_id}.md"
   532:     path.write_text(text, encoding="utf-8")
   533:     digests = validator.section_digests(text)
   534:     canon_rel = (folder / layout["artifacts"]["canon"]).relative_to(root).as_posix()
   535:     canon = validator.load_control_documents(folder, layout)[0]
   536:     patches = [(inputs.registry.relative_to(root).as_posix(), entry["sha256"],
   537:                 validator.sha256_text(text))]
   538:     patches += [(canon_rel, row.sha256, digests.get(row.section, "0" * 64))
   539:                 for row in canon.section_commitments if row.prior_id == prior_id]
   540:     return dataclasses.replace(inputs, cases=inputs.cases + (path,),
   541:                                case_priors=tuple(sorted({*inputs.case_priors, prior_id})),
   542:                                patches=inputs.patches + tuple(patches),
   543:                                synthetic=inputs.synthetic + ((prior_id, validator.sha256_text(text)),))
   544: 
   545: 
   546: def measure(folder: Path, root: Path, work: Path, inputs: Inputs,
   547:             perts: tuple[Perturbation, ...]) -> Outcome:
   548:     """Run the baseline and every perturbation on a copy of the material."""
   549:     # With a synthetic prior the baseline runs on a patched copy too.
   550:     baseline_report = (inject(folder, root, work, None, inputs) if inputs.patches
   551:                        else run_validator(folder, inputs))
   552:     baseline = report_results(baseline_report)
   553:     outcome, targeted = Outcome(), set()
   554:     for pert in perts:
   555:         row = f"| {pert.name} | `{pert.document}` | `{pert.gate}` |"
   556:         if missing_input(pert, inputs):
   557:             outcome.not_measured += 1
   558:             outcome.rows.append(f"{row} not measured |")
   559:             continue
   560:         report = inject(folder, root, work, pert, inputs)
   561:         ok = (caught(report, pert.document, pert.gate, pert.expect)
   562:               and not caught(baseline_report, pert.document, pert.gate, pert.expect))
   563:         noise = noisy_rows(baseline, report_results(report), pert)
   564:         if noise:
   565:             outcome.noisy.append((pert.name, noise))
   566:         if pert.also:
   567:             outcome.declared.append((pert.name, pert.also))
   568:         outcome.measured += 1
   569:         outcome.caught += 1 if ok else 0
   570:         targeted.add((pert.document, pert.gate))
   571:         outcome.rows.append(f"{row} {'caught' if ok else 'MISSED'} |")
   572:     pairs = {key for key in baseline if key[1] != validator.SENSITIVITY_GATE
   573:              and not key[0].startswith(validator.MEASUREMENT_PREFIX)}
   574:     outcome.pairs_covered, outcome.pairs_total = len(pairs & targeted), len(pairs)
   575:     return outcome
   576: 
   577: 
   578: def main(argv: list[str] | None = None) -> int:
   579:     if sys.version_info < validator.MIN_PYTHON:
   580:         print("sensitivity: Python 3.9 or later is required", file=sys.stderr)
   581:         return EXIT_TOOL_FAILURE
   582:     validator.utf8_streams()
   583:     args = parse_args(argv)
   584:     folder = args.folder.resolve()
   585:     try:
   586:         layout = validator.load_layout(args)
   587:         perts = perturbation_set(folder, layout)
   588:         check_gates(perts)
   589:         inputs = resolve_inputs(args, folder, layout)
   590:         root = material_root(folder, layout, inputs.registry)
   591:         work = args.work.resolve() if args.work is not None else Path(tempfile.mkdtemp())
   592:         work.mkdir(parents=True, exist_ok=True)
   593:         for prior_id in args.synthetic_prior:
   594:             inputs = with_synthetic_prior(folder, root, layout, inputs, prior_id, work)
   595:         outcome = measure(folder, root, work, inputs, perts)
   596:         # Inside the try (v0.2.3 rework): a write OSError is a tool failure
   597:         # (exit 2), not a traceback with exit 1 ("missed").
   598:         header = provenance_header(folder, layout, perts) + case_lines(inputs, folder, layout)
   599:         resolve_output(args.output, folder, layout).write_text(render(header, outcome),
   600:                                                                encoding="utf-8")
   601:     except (ToolFailure, PerturbationDataError, validator.InputError, OSError,
   602:             UnicodeDecodeError) as exc:
   603:         print(f"sensitivity: {exc}", file=sys.stderr)
   604:         return EXIT_TOOL_FAILURE
   605:     if not perts:
   606:         # v0.6.0: an empty set measured nothing; like a pending, never 0.
   607:         print("sensitivity: Caught 0 of 0; the set is empty, nothing was measured", file=sys.stderr)
   608:         return EXIT_EMPTY
   609:     clean = outcome.caught == outcome.measured and not outcome.noisy
   610:     return EXIT_OK if clean else EXIT_MISSED
   611: 
   612: 
   613: if __name__ == "__main__":
   614:     sys.exit(main(sys.argv[1:]))
````


## Instrumento compactado — 08-validator/perturbation_set.py

**COMPACTAÇÃO — EXCERTOS LITERAIS, NÃO FONTE INTEGRAL:** `/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/baseline-v1/cell/08-validator/perturbation_set.py`  
**SHA-256 da fonte completa:** `575e479eef0e87721bf8e6eda002a1b55a441141c8ec4fc704d0e6c228865e0f`  
**Escopo preservado:** seleção do arquivo de perturbações da célula e validação fechada dos dados. As demais linhas não estão neste dossiê; os prefixos são os números originais e nenhuma linha dentro dos intervalos foi alterada.

### Linhas originais 285–336

````python
   285: def select(folder: Path, layout: dict, corpus: tuple[Perturbation, ...] = PERTURBATIONS
   286:            ) -> tuple[Perturbation, ...]:
   287:     """The perturbations of a production: the data file a cell names with
   288:     the layout key artifacts.perturbations, or the corpus set."""
   289:     data_file = layout["artifacts"].get("perturbations")
   290:     if data_file is None:
   291:         return tuple(corpus)
   292:     return load_perturbations(folder / data_file)
   293: 
   294: 
   295: def load_perturbations(path: Path) -> tuple[Perturbation, ...]:
   296:     """A cell's perturbation file: a JSON list of objects with the fields of
   297:     Perturbation (name, document, old, new, gate required; expect, delete
   298:     and the needs_* flags optional). Anything else is refused by name."""
   299:     try:
   300:         data = json.loads(path.read_text(encoding="utf-8"))
   301:     except (OSError, UnicodeDecodeError, json.JSONDecodeError) as exc:
   302:         raise PerturbationDataError(f"could not read the perturbation file {path.name}: {exc}") from exc
   303:     if not isinstance(data, list) or not data:
   304:         raise PerturbationDataError(f"{path.name}: expected a non-empty JSON list of perturbations")
   305:     perts = tuple(perturbation_from(item, i, path.name) for i, item in enumerate(data))
   306:     names = [pert.name for pert in perts]
   307:     if len(names) != len(set(names)):
   308:         raise PerturbationDataError(f"{path.name}: two perturbations share a name")
   309:     return perts
   310: 
   311: 
   312: PERTURBATION_FIELDS = {f.name: f.type for f in dataclasses.fields(Perturbation)}
   313: REQUIRED_FIELDS = ("name", "document", "gate")
   314: 
   315: 
   316: def perturbation_from(item: object, i: int, source: str) -> Perturbation:
   317:     """One perturbation of a data file, its keys and types checked."""
   318:     where = f"{source}: perturbation {i}"
   319:     if not isinstance(item, dict):
   320:         raise PerturbationDataError(f"{where} is not an object")
   321:     unknown = sorted(set(item) - set(PERTURBATION_FIELDS))
   322:     missing = [key for key in REQUIRED_FIELDS if key not in item]
   323:     if not item.get("delete"):
   324:         missing += [key for key in ("old", "new") if key not in item]
   325:     if unknown or missing:
   326:         raise PerturbationDataError(f"{where}: unknown keys {unknown}, missing keys {missing}")
   327:     for key, value in item.items():
   328:         expected = bool if PERTURBATION_FIELDS[key] == "bool" else str
   329:         if not isinstance(value, expected):
   330:             raise PerturbationDataError(f"{where}: '{key}' has to be a {expected.__name__}")
   331:     if item.get("expect", "fail") not in EXPECTED_RESULTS:
   332:         raise PerturbationDataError(f"{where}: 'expect' is one of {', '.join(EXPECTED_RESULTS)}")
   333:     if "," in item["name"]:
   334:         # The provenance header lists the names comma-separated.
   335:         raise PerturbationDataError(f"{where}: a name carries no comma")
   336:     return Perturbation(**{"old": "", "new": "", **item})
````

## Instrumento — 09-engine/README.md

**FONTE INTEGRAL:** `/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/baseline-v1/cell/09-engine/README.md`  
**SHA-256:** `443c4f04f389423194926f41e1eaef8fc1e8cbae5a5dd02b4f825bad3fbde530`  
Prefixos `linha:` acrescentados; nenhuma linha da fonte foi omitida.

````markdown
     1: # Assembly engine: mapeamento profundo de arquitetura
     2: 
     3: Canon: [02-canon.json](../02-canon.json)
     4: 
     5: ## Estado desta especificação
     6: 
     7: A engine v1 está implementada por `assembly.py` e `check_diagrams.py`. A montagem reúne os catálogos, marca a cobertura estrutural, gera os diagramas e o consolidado, mede `d-diagram-consistency` e grava o manifest. Ela não executa nem reescreve resultados dos demais owners: arquivos com resultado ausente, stale ou `fail` ficam `pending` ou `stale` no manifest. Os testes `test_assembly.py` e `test_check_diagrams.py` cobrem projeção, divergência, rebuild stale e no-op.
     8: 
     9: ## Ordem topológica e posição
    10: 
    11: O layout usa `version-label: v1`. Toda ocorrência de `{version}` é substituída somente depois da validação do grafo; não há concatenação de input externo em comandos de shell. Paths são relativos à célula e resolvem para `../mapeamento/v1/` nesta versão.
    12: 
    13: | Sequência | Artifact | Position key | Destino relativo à célula |
    14: | --- | --- | --- | --- |
    15: | 1 | `owner-decisions` | `v1:owner-decisions` | `state/owner-decisions.jsonl` |
    16: | 2 | `library-inventory` | `v1:library-inventory` | `../mapeamento/{version}/inventario/bibliotecas.json` |
    17: | 3 | `inventory-report` | `v1:inventory-report` | `../mapeamento/{version}/inventario/README.md` |
    18: | 4 | `library-maps` | `v1:{library_id}:map` | `../mapeamento/{version}/bibliotecas/{library_id}.map.json` |
    19: | 5 | `library-map-guides` | `v1:{library_id}:guide` | `../mapeamento/{version}/bibliotecas/{library_id}.md` |
    20: | 6 | `public-api-catalog` | `v1:public-api-catalog` | `../mapeamento/{version}/apis/public-apis.json` |
    21: | 6 | `state-ownership-analysis` | `v1:state-ownership-analysis` | `../mapeamento/{version}/estado/state-ownership.json` |
    22: | 7 | `dependency-graph` | `v1:dependency-graph` | `../mapeamento/{version}/dependencias/dependency-graph.json` |
    23: | 8 | `architecture-diagrams` | `v1:{diagram_id}` | `../mapeamento/{version}/diagramas/{diagram_id}.{mmd,svg}` |
    24: | 9 | `consolidated-map` | `v1:{section_id}` | `../mapeamento/{version}/consolidado/{section_id}.md` |
    25: | 10 | `evidence-report` | `v1:evidence-report` | `../mapeamento/{version}/evidencias/evidence-report.json` |
    26: | 11 | `evidence-guide` | `v1:evidence-guide` | `../mapeamento/{version}/evidencias/README.md` |
    27: | 12 | `evidence-results` | `v1:checks:{gate_id}` | `../mapeamento/{version}/checks/{gate_id}.json` |
    28: | 13 | `assembly-manifest` | `v1:assembly-manifest` | `../mapeamento/{version}/assembly-manifest.json` |
    29: | 14 | `independent-review` | `v1:independent-review` | `../mapeamento/{version}/revisao/independente.md` |
    30: | 15 | `open-notes` e `notes-status` | `v1:notes` | `open-notes.json` e `state/notes-status.jsonl` |
    31: | 16 | `review-result` | `v1:checks:d-review-findings` | `../mapeamento/{version}/checks/review-findings.json` |
    32: | 17 | `acceptance-record` | `v1:owner-acceptance` | `../mapeamento/{version}/owner/acceptance.json` |
    33: 
    34: A mesma sequência numérica em campos independentes indica execução paralelizável. `library-mapper` pode ter um worker por biblioteca, mas nenhum worker escreve fora do par `library_id` resolvido pelo inventário. Dois artefatos com a mesma position key são tool failure antes de qualquer escrita.
    35: 
    36: ## Montagem incremental por hashes
    37: 
    38: A política de hash é UTF-8, BOM removido e LF, idêntica à do validator. O manifest registra `artifact`, `path`, `position_key`, todos os inputs com sha256, output sha256 e `current`, `stale` ou `pending`.
    39: 
    40: ```text
    41: load artifact graph and validate that it is acyclic
    42: resolve {version} from layout.version-label
    43: for artifact in topological_order:
    44:     inputs = every declared dependency plus schema and canon
    45:     if any required input is missing:
    46:         mark artifact pending and do not produce its dependents
    47:         continue
    48:     input_fingerprint = sha256(canonical JSON of sorted input paths and hashes)
    49:     if output exists and previous fingerprint equals input_fingerprint:
    50:         reuse output and mark current
    51:     else:
    52:         mark stale, invoke the artifact owner, validate output schema
    53:         run every assigned gate and recompute output_sha256
    54:     if artifact changes:
    55:         mark every transitive dependent stale
    56: write assembly-manifest only after all produced hashes are current
    57: ```
    58: 
    59: A engine nunca confia em mtime, confiança do modelo ou texto anterior para decidir `current`. Um owner não declarado, position key ambígua, hash divergente depois da escrita ou gate sem resultado impede `current`; a saída não é promovida silenciosamente.
    60: 
    61: ## Notas e correções
    62: 
    63: Uma nota aponta ao artefato onde o defeito nasceu, não ao último artefato que a expôs:
    64: 
    65: | Defeito | Artifact de destino | Rebuild mínimo |
    66: | --- | --- | --- |
    67: | identidade ou exclusão inválida | `library-inventory` | inventário e todos os dependentes |
    68: | path/linha/símbolo errado no mapa | `library-maps` | mapa, catálogo/estado, grafo, consolidado e evidências |
    69: | aresta sem include/link/symbol | `dependency-graph` | grafo, diagramas, consolidado e evidências |
    70: | diagrama com nó divergente | `architecture-diagrams` | diagramas, consolidado e evidências |
    71: | checker ou leitura stale incorreta | `cell-engine` ou `instrument-validator` | instrumento e todos os resultados, com fixture reprodutora |
    72: | finding de clareza ou acoplamento na prosa | `library-map-guides` ou `consolidated-map` | documento afetado e evidências/revisão |
    73: | nota grave sem owner acceptance | `open-notes` e `owner-decisions` | estado da nota, `review-result` e aceite |
    74: 
    75: Notas não são dependências do grafo: evitam um ciclo produção → revisão → correção. Uma rodada de correção reexecuta a mesma ordem topológica, acrescenta estado aos ledgers e mantém o hash da rubrica inalterado.
    76: 
    77: ## Diagramas reproduzíveis
    78: 
    79: Nós e arestas são ordenados por id antes de emitir Mermaid. `camadas.mmd` deriva das camadas e `dependencias.mmd` deriva das arestas dirigidas consumer → provider. Imagens `.svg` são produzidas pelo mesmo comando versionado e ficam stale quando a fonte muda. Markdown referencia arquivos; não incorpora uma segunda transcrição manual do grafo.
    80: 
    81: ## Determinismo e versionamento
    82: 
    83: Ordem JSON, lista de IDs e links são estáveis independentemente de hash seed e locale. `--determinism` mede o validator duas vezes; a engine de produção deverá ter teste equivalente comparando o manifest e outputs bytes após duas montagens. Uma mudança de versão reutiliza somente artefatos cujos hashes, position keys e paths versionados ainda sejam válidos. Nesta fase só `v1` existe como rótulo de desenho; isso não declara que a saída `v1` foi produzida.
````


## Instrumento — 09-engine/assembly.py

**FONTE INTEGRAL:** `/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/baseline-v1/cell/09-engine/assembly.py`  
**SHA-256:** `bafaaf04665a994b348434b13e1a82611624394bd9ef3a8f25cfab93c362420c`  
Prefixos `linha:` acrescentados; nenhuma linha da fonte foi omitida.

````python
     1: #!/usr/bin/env python3
     2: """Assemble the versioned mapping projections without crossing owner boundaries."""
     3: 
     4: from __future__ import annotations
     5: 
     6: import argparse
     7: from collections import Counter
     8: from copy import deepcopy
     9: import hashlib
    10: import html
    11: import json
    12: import os
    13: from pathlib import Path
    14: import re
    15: import subprocess
    16: import check_diagrams
    17: 
    18: CELL_ROOT = Path(__file__).resolve().parents[1]
    19: DEFAULT_MAPPING_ROOT = (CELL_ROOT / "../mapeamento/v1").resolve()
    20: CANON_PATH = CELL_ROOT / "02-canon.json"
    21: MANDATORY_GUIDE_SECTIONS = (
    22:     "Identity and coverage",
    23:     "Layers and responsibilities",
    24:     "Public API",
    25:     "Internal modules",
    26:     "Dependencies",
    27:     "Ownership and lifetime",
    28:     "State and concurrency",
    29:     "Coupling and invariants",
    30:     "Evidence and limitations",
    31: )
    32: PRODUCTION_ORDER = (
    33:     "owner-decisions",
    34:     "library-inventory",
    35:     "inventory-report",
    36:     "library-maps",
    37:     "library-map-guides",
    38:     "public-api-catalog",
    39:     "state-ownership-analysis",
    40:     "dependency-graph",
    41:     "architecture-diagrams",
    42:     "consolidated-map",
    43:     "evidence-report",
    44:     "evidence-guide",
    45:     "evidence-results",
    46:     "assembly-manifest",
    47:     "independent-review",
    48:     "open-notes",
    49:     "notes-status",
    50:     "review-result",
    51:     "acceptance-record",
    52: )
    53: CHECK_BY_GATE = {
    54:     "d-citation-resolution": "citation-resolution.json",
    55:     "d-coverage": "coverage.json",
    56:     "d-dependency-evidence": "dependency-evidence.json",
    57:     "d-schema-validation": "schema-validation.json",
    58:     "d-diagram-consistency": "diagram-consistency.json",
    59:     "d-review-findings": "review-findings.json",
    60: }
    61: INTEGRATOR_ARTIFACTS = {
    62:     "public-api-catalog",
    63:     "state-ownership-analysis",
    64:     "architecture-diagrams",
    65:     "consolidated-map",
    66: }
    67: 
    68: 
    69: class AssemblyError(ValueError):
    70:     """The input set cannot be assembled without inventing a relationship."""
    71: 
    72: 
    73: def normalized_text(data: bytes) -> str:
    74:     """Apply LF normalization and the evidence verifier's legacy source fallback."""
    75:     try:
    76:         text = data.decode("utf-8-sig")
    77:     except UnicodeDecodeError:
    78:         text = data.decode("latin-1")
    79:     return text.replace("\r\n", "\n").replace("\r", "\n")
    80: 
    81: 
    82: def file_sha256(path: Path) -> str:
    83:     """Use the validator policy: normalized UTF-8 text or raw non-UTF-8 bytes."""
    84:     data = path.read_bytes()
    85:     try:
    86:         text = data.decode("utf-8-sig")
    87:     except UnicodeDecodeError:
    88:         return hashlib.sha256(data).hexdigest()
    89:     normalized = text.replace("\r\n", "\n").replace("\r", "\n")
    90:     return hashlib.sha256(normalized.encode("utf-8")).hexdigest()
    91: 
    92: 
    93: def json_text(payload: object) -> str:
    94:     """Serialize output deterministically with a final newline."""
    95:     return json.dumps(payload, ensure_ascii=False, indent=2) + "\n"
    96: 
    97: 
    98: def compact_json(payload: object) -> str:
    99:     """Serialize fingerprints and ledgers without insignificant whitespace."""
   100:     return json.dumps(payload, ensure_ascii=False, sort_keys=True, separators=(",", ":"))
   101: 
   102: 
   103: def write_if_changed(path: Path, content: str) -> bool:
   104:     """Write UTF-8/LF content only when its normalized value differs."""
   105:     path.parent.mkdir(parents=True, exist_ok=True)
   106:     if path.is_file() and normalized_text(path.read_bytes()) == content:
   107:         return False
   108:     path.write_text(content, encoding="utf-8", newline="\n")
   109:     return True
   110: 
   111: 
   112: def load_json(path: Path) -> dict:
   113:     """Fail loudly when a required structured input is malformed."""
   114:     try:
   115:         payload = json.loads(normalized_text(path.read_bytes()))
   116:     except (OSError, UnicodeError, json.JSONDecodeError) as exc:
   117:         raise AssemblyError(f"cannot read JSON input {path}: {exc}") from exc
   118:     if not isinstance(payload, dict):
   119:         raise AssemblyError(f"JSON input is not an object: {path}")
   120:     return payload
   121: 
   122: 
   123: def load_maps(mapping_root: Path) -> dict[str, dict]:
   124:     """Load all ten real maps and reject duplicate library identities."""
   125:     maps: dict[str, dict] = {}
   126:     for path in sorted((mapping_root / "bibliotecas").glob("*.map.json")):
   127:         payload = load_json(path)
   128:         library_id = payload["library_id"]
   129:         if library_id in maps:
   130:             raise AssemblyError(f"duplicate library map: {library_id}")
   131:         maps[library_id] = payload
   132:     if len(maps) != 10:
   133:         raise AssemblyError(f"expected 10 library maps, found {len(maps)}")
   134:     return maps
   135: 
   136: 
   137: def validate_inventory_and_guides(mapping_root: Path, maps: dict[str, dict]) -> dict:
   138:     """Require complete maps, guides and matching inventory identities."""
   139:     inventory = load_json(mapping_root / "inventario" / "bibliotecas.json")
   140:     eligible = {p["library_id"] for p in inventory["projects"] if p["eligibility"] == "eligible"}
   141:     if eligible != set(maps):
   142:         raise AssemblyError(f"inventory/map mismatch: {sorted(eligible ^ set(maps))}")
   143:     for library_id, payload in maps.items():
   144:         project = next(p for p in inventory["projects"] if p["library_id"] == library_id)
   145:         if project["root_commit"] != payload["root_commit"]:
   146:             raise AssemblyError(f"root_commit mismatch for {library_id}")
   147:         guide = mapping_root / "bibliotecas" / f"{library_id}.md"
   148:         validate_guide(guide)
   149:     return inventory
   150: 
   151: 
   152: def validate_guide(path: Path) -> None:
   153:     """Check the nine contracted guide sections without editing the guide."""
   154:     text = normalized_text(path.read_bytes()) if path.is_file() else ""
   155:     missing = [name for name in MANDATORY_GUIDE_SECTIONS if f"## {name}\n" not in text]
   156:     if missing:
   157:         raise AssemblyError(f"guide {path.name} misses sections: {missing}")
   158: 
   159: 
   160: def guide_evidence_index(mapping_root: Path, maps: dict[str, dict]) -> dict[str, str]:
   161:     """Read evidence citations directly from each map's immutable guide."""
   162:     index: dict[str, str] = {}
   163:     for library_id in maps:
   164:         guide = mapping_root / "bibliotecas" / f"{library_id}.md"
   165:         for line in normalized_text(guide.read_bytes()).splitlines():
   166:             match = re.search(r"`(evidence:[a-z0-9][a-z0-9_.:-]*)`.*`(?!`)([^`|]+:[1-9][0-9]*)`", line)
   167:             if match:
   168:                 index[match.group(1)] = match.group(2).rsplit(":", 1)[0]
   169:     return index
   170: 
   171: 
   172: def report_evidence_index(mapping_root: Path) -> dict[str, str]:
   173:     """Use existing evidence rows as an additional projection index."""
   174:     path = mapping_root / "evidencias" / "evidence-report.json"
   175:     if not path.is_file():
   176:         return {}
   177:     payload = load_json(path)
   178:     return {row["evidence_id"]: row["citation"].rsplit(":", 1)[0] for row in payload["evidence"]}
   179: 
   180: 
   181: def existing_catalog(path: Path, collection: str) -> list[dict]:
   182:     """Preserve existing projection rows, especially the external snapshots."""
   183:     if not path.is_file():
   184:         return []
   185:     payload = load_json(path)
   186:     return deepcopy(payload[collection])
   187: 
   188: 
   189: def api_key(api: dict) -> tuple[str, str, str, str]:
   190:     """Build the stable map-local comparison identity in either schema."""
   191:     binding = api["binding"] if "binding" in api else api["bindings"][0]
   192:     return api["symbol"], api["kind"], api["signature"], binding
   193: 
   194: 
   195: def existing_api_index(entries: list[dict]) -> dict[str, dict]:
   196:     """Index rows by their full project-qualified API key."""
   197:     result = {}
   198:     for entry in entries:
   199:         identity = entry["api_key"]
   200:         if identity in result:
   201:             raise AssemblyError(f"duplicate existing API projection: {identity}")
   202:         result[identity] = entry
   203:     return result
   204: 
   205: 
   206: def api_projection_matches(api: dict, entry: dict) -> bool:
   207:     """Reuse a row only when every map-origin field remains identical."""
   208:     return api_key(api) == api_key(entry) and api["evidence_refs"] == entry["evidence_refs"]
   209: 
   210: 
   211: def api_source_files(api: dict, evidence: dict[str, str]) -> set[str]:
   212:     """Resolve source paths from the evidence already declared by the map."""
   213:     return {evidence[ref] for ref in api["evidence_refs"] if ref in evidence}
   214: 
   215: 
   216: def candidate_modules(api: dict, payload: dict, evidence: dict[str, str]) -> list[str]:
   217:     """Find declaration modules, preferring public units for a public API."""
   218:     files = api_source_files(api, evidence)
   219:     matches = [m for m in payload["modules"] if files & set(m["source_files"])]
   220:     public = [m["module_id"] for m in matches if m["visibility"] == "public"]
   221:     return public or [m["module_id"] for m in matches]
   222: 
   223: 
   224: def binding_module(library_id: str, api_id: str) -> str | None:
   225:     """Resolve binding entry points and generated language interfaces."""
   226:     explicit = {
   227:         ("ent_geovation_sai_geovation", "ent-geovation-entry"): "ent-lifecycle",
   228:         ("ent_geovation_sai_geovation", "sai-geovation-entry"): "sai-lifecycle",
   229:         ("ent_itp", "binding-websintesi-entry"): "input-orchestration",
   230:         ("sai_itp", "binding-websintesi-entry"): "websintesi-flow",
   231:         ("sai_itp", "binding-promax-entry"): "promax-flow",
   232:         ("tupi", "fortran-swig-modules"): "fortran-binding",
   233:     }
   234:     if (library_id, api_id) in explicit:
   235:         return explicit[(library_id, api_id)]
   236:     if library_id == "itp" and api_id.startswith("binding-"):
   237:         return "fortran-binding"
   238:     if library_id == "tupi" and api_id.startswith(("fortran-", "python-")):
   239:         return "python-binding" if api_id.startswith("python-") else "fortran-binding"
   240:     return None
   241: 
   242: 
   243: def pyitp_module(api_id: str) -> str:
   244:     """Assign conceptual pyitp modules from the public symbol's owning class."""
   245:     if api_id.startswith(("function-", "type-itp-error")):
   246:         return "functional-utils"
   247:     if "partition-writer" in api_id:
   248:         return "partition-write"
   249:     if api_id.startswith(("type-trace", "method-trace")):
   250:         return "trace-model"
   251:     metadata = ("descriptor", "dimension", "find-", "global-word", "header", "is-complete",
   252:                 "is-empty", "is-pipe", "mode", "num-partitions", "num-samples", "summary")
   253:     if api_id.startswith("method-itp-data-") and any(x in api_id for x in metadata):
   254:         return "metadata-read"
   255:     reading = ("gathers", "partition-traces", "traces", "open-read", "read-all")
   256:     if any(x in api_id for x in reading):
   257:         return "sequential-read"
   258:     return "data-lifecycle"
   259: 
   260: 
   261: def select_ambiguous_module(library_id: str, api: dict, candidates: list[str]) -> str | None:
   262:     """Resolve only ambiguities made explicit by the corresponding guides."""
   263:     if library_id == "pyitp":
   264:         return pyitp_module(api["api_id"])
   265:     if library_id == "sai_itp":
   266:         return "indexing-feed" if "feed" in api["api_id"] or "indexer" in api["api_id"] else "filesystem-output"
   267:     if library_id == "uitp_indexer" and set(candidates) == {"feed-indexer", "feed-openmp"}:
   268:         return "feed-openmp" if "openmp" in api["api_id"] else "feed-indexer"
   269:     return None
   270: 
   271: 
   272: def resolve_api_module(library_id: str, api: dict, payload: dict, evidence: dict[str, str]) -> str:
   273:     """Return one known module or stop instead of fabricating provenance."""
   274:     candidates = candidate_modules(api, payload, evidence)
   275:     module = candidates[0] if len(candidates) == 1 else binding_module(library_id, api["api_id"])
   276:     if module is None and len(candidates) != 1:
   277:         module = select_ambiguous_module(library_id, api, candidates)
   278:     known = {item["module_id"] for item in payload["modules"]}
   279:     if module not in known:
   280:         raise AssemblyError(f"cannot resolve module for {library_id}:{api['api_id']} ({candidates})")
   281:     return module
   282: 
   283: 
   284: def export_surface(library_id: str, api: dict) -> str:
   285:     """Classify installed headers, explicit bindings and generated SWIG output."""
   286:     if api["kind"] != "binding" and api["binding"] in {"C", "C++"}:
   287:         return "installed-header"
   288:     if library_id in {"itp", "tupi"} and api["binding"] == "Fortran":
   289:         return "generated-binding"
   290:     return "binding-interface"
   291: 
   292: 
   293: def project_api(library_id: str, api: dict, payload: dict, evidence: dict[str, str]) -> dict:
   294:     """Project one map-local API while preserving all source evidence refs."""
   295:     return {
   296:         "api_key": f"{library_id}:{api['api_id']}",
   297:         "library_id": library_id,
   298:         "module_id": resolve_api_module(library_id, api, payload, evidence),
   299:         "symbol": api["symbol"],
   300:         "kind": api["kind"],
   301:         "signature": api["signature"],
   302:         "export_surface": export_surface(library_id, api),
   303:         "bindings": [api["binding"]],
   304:         "evidence_refs": deepcopy(api["evidence_refs"]),
   305:     }
   306: 
   307: 
   308: def matching_existing_api(library_id: str, api: dict, entries: list[dict]) -> dict | None:
   309:     """Recover legacy namespace keys only for one unambiguous project-local match."""
   310:     matches = [entry for entry in entries if entry["library_id"] == library_id
   311:                and api_projection_matches(api, entry)]
   312:     if len(matches) > 1:
   313:         raise AssemblyError(f"ambiguous existing API rows for {library_id}:{api['api_id']}")
   314:     return matches[0] if matches else None
   315: 
   316: 
   317: def build_api_catalog(mapping_root: Path, maps: dict[str, dict]) -> dict:
   318:     """Consolidate every map API without unifying external/internal snapshots."""
   319:     path = mapping_root / "apis" / "public-apis.json"
   320:     existing_rows = existing_catalog(path, "apis")
   321:     existing = existing_api_index(existing_rows)
   322:     evidence = report_evidence_index(mapping_root) | guide_evidence_index(mapping_root, maps)
   323:     entries = []
   324:     for library_id, payload in sorted(maps.items()):
   325:         for api in payload["public_apis"]:
   326:             identity = f"{library_id}:{api['api_id']}"
   327:             current = existing.get(identity) or matching_existing_api(library_id, api, existing_rows)
   328:             projected = current if current else project_api(library_id, api, payload, evidence)
   329:             entries.append(projected)
   330:     keys = [entry["api_key"] for entry in entries]
   331:     if len(keys) != len(set(keys)):
   332:         raise AssemblyError("duplicate api_key in consolidated catalog")
   333:     return {"contract_version": "1", "version": "v1", "apis": entries}
   334: 
   335: 
   336: def object_slug(value: str) -> str:
   337:     """Normalize a state object name into its catalog key component."""
   338:     slug = re.sub(r"[^a-z0-9_.:-]+", "-", value.lower()).strip("-")
   339:     if not slug:
   340:         raise AssemblyError(f"empty object key component: {value}")
   341:     return slug
   342: 
   343: 
   344: def opaque_state(api_types: dict[str, str], object_name: str, lifetime: str) -> bool:
   345:     """Mark opaque only when the public declaration or map says so."""
   346:     signature = api_types.get(object_name, "")
   347:     forward = signature.startswith("typedef struct ") and "{" not in signature
   348:     return forward or bool(re.search(r"\bopac", lifetime, re.IGNORECASE))
   349: 
   350: 
   351: def project_state(library_id: str, state: dict, payload: dict) -> dict:
   352:     """Project one state with conservative concurrency and borrowing claims."""
   353:     api_types = {a["symbol"]: a["signature"] for a in payload["public_apis"] if a["kind"] == "type"}
   354:     return {
   355:         "object_key": f"{library_id}:{object_slug(state['object_name'])}",
   356:         "library_id": library_id,
   357:         "object_name": state["object_name"],
   358:         "opaque": opaque_state(api_types, state["object_name"], state["lifetime"]),
   359:         "mutable_fields": deepcopy(state["mutable_fields"]),
   360:         "owner": state["owner"],
   361:         "create_operation": state["create_operation"],
   362:         "destroy_operation": state["destroy_operation"],
   363:         "borrowed_references": [],
   364:         "thread_safety": "not-established",
   365:         "evidence_refs": deepcopy(state["evidence_refs"]),
   366:     }
   367: 
   368: 
   369: def state_projection_matches(state: dict, entry: dict) -> bool:
   370:     """Reuse state rows only while their complete map-origin contract is unchanged."""
   371:     fields = ("mutable_fields", "owner", "create_operation", "destroy_operation", "evidence_refs")
   372:     return all(state[name] == entry[name] for name in fields)
   373: 
   374: 
   375: def build_state_catalog(mapping_root: Path, maps: dict[str, dict]) -> dict:
   376:     """Consolidate all states, retaining previous snapshot-specific ownership."""
   377:     path = mapping_root / "estado" / "state-ownership.json"
   378:     existing = {(x["library_id"], x["object_name"]): x for x in existing_catalog(path, "objects")}
   379:     objects = []
   380:     for library_id, payload in sorted(maps.items()):
   381:         for state in payload["states"]:
   382:             identity = (library_id, state["object_name"])
   383:             current = existing.get(identity)
   384:             projected = current if current and state_projection_matches(state, current) else project_state(
   385:                 library_id, state, payload)
   386:             objects.append(projected)
   387:     keys = [entry["object_key"] for entry in objects]
   388:     if len(keys) != len(set(keys)):
   389:         raise AssemblyError("duplicate object_key in consolidated state catalog")
   390:     return {"contract_version": "1", "version": "v1", "objects": objects}
   391: 
   392: 
   393: def write_projections(mapping_root: Path, maps: dict[str, dict]) -> list[str]:
   394:     """Write only stale API and ownership projections."""
   395:     outputs = (
   396:         (mapping_root / "apis" / "public-apis.json", build_api_catalog(mapping_root, maps)),
   397:         (mapping_root / "estado" / "state-ownership.json", build_state_catalog(mapping_root, maps)),
   398:     )
   399:     return [str(path) for path, payload in outputs if write_if_changed(path, json_text(payload))]
   400: 
   401: 
   402: def mermaid_label(node_id: str) -> str:
   403:     """Quote a node label without changing its identifier."""
   404:     return node_id.replace("\\", "\\\\").replace('"', '\\"')
   405: 
   406: 
   407: def mermaid_lines(graph: dict, layered: bool) -> list[str]:
   408:     """Emit graph IDs and directed edge IDs in deterministic order."""
   409:     lines = ["flowchart LR"]
   410:     nodes = sorted(node["node_id"] for node in graph["nodes"])
   411:     if layered:
   412:         lines.extend(layered_mermaid_nodes(graph))
   413:     else:
   414:         lines.extend(f'  {node}["{mermaid_label(node)}"]' for node in nodes)
   415:     for edge in sorted(graph["edges"], key=lambda item: item["edge_id"]):
   416:         lines.append(f"  {edge['consumer']} -->|{edge['edge_id']}| {edge['provider']}")
   417:     return lines
   418: 
   419: 
   420: def layered_mermaid_nodes(graph: dict) -> list[str]:
   421:     """Group real graph nodes by the graph's declared layer lists."""
   422:     known = {node["node_id"] for node in graph["nodes"]}
   423:     lines: list[str] = []
   424:     assigned: set[str] = set()
   425:     for index, layer in enumerate(graph["layers"], start=1):
   426:         lines.append(f'  subgraph layer_{index}["layer {index}"]')
   427:         for node in sorted(layer):
   428:             if node not in known or node in assigned:
   429:                 raise AssemblyError(f"invalid or duplicate layer node: {node}")
   430:             lines.append(f'    {node}["{mermaid_label(node)}"]')
   431:             assigned.add(node)
   432:         lines.append("  end")
   433:     if assigned != known:
   434:         raise AssemblyError(f"nodes absent from graph layers: {sorted(known - assigned)}")
   435:     return lines
   436: 
   437: 
   438: def dot_lines(graph: dict, layered: bool) -> list[str]:
   439:     """Render the same graph with deterministic Graphviz layout, not coordinates."""
   440:     lines = ["digraph mapping {", "  rankdir=LR;", '  node [shape=box,fontsize=10];',
   441:              '  edge [fontsize=8];']
   442:     layers = graph["layers"] if layered else [sorted(n["node_id"] for n in graph["nodes"])]
   443:     for index, layer in enumerate(layers, start=1):
   444:         lines.append(f"  subgraph cluster_{index} {{")
   445:         if layered:
   446:             lines.append(f'    label="layer {index}";')
   447:         for node in sorted(layer):
   448:             lines.append(f'    "{node}" [label="{mermaid_label(node)}"];')
   449:         lines.append("  }")
   450:     for edge in sorted(graph["edges"], key=lambda item: item["edge_id"]):
   451:         lines.append(f'  "{edge["consumer"]}" -> "{edge["provider"]}" [tooltip="{edge["edge_id"]}"];')
   452:     lines.append("}")
   453:     return lines
   454: 
   455: 
   456: def render_svg(dot_source: str, output: Path) -> None:
   457:     """Call the local Graphviz executable with an explicit argument vector."""
   458:     output.parent.mkdir(parents=True, exist_ok=True)
   459:     result = subprocess.run(["dot", "-Tsvg", "-o", str(output)], input=dot_source.encode(),
   460:                             check=False, capture_output=True)
   461:     if result.returncode:
   462:         raise AssemblyError(f"Graphviz failed for {output.name}: {result.stderr.decode(errors='replace')}")
   463: 
   464: 
   465: def inject_svg_metadata(mapping_root: Path, path: Path, graph: dict, source_sha: str) -> None:
   466:     """Embed exact graph identities and source hashes in generated SVG."""
   467:     graph_sha = file_sha256(mapping_root / "dependencias" / "dependency-graph.json")
   468:     metadata = {
   469:         "graph_sha256": graph_sha,
   470:         "source_sha256": source_sha,
   471:         "nodes": sorted(n["node_id"] for n in graph["nodes"]),
   472:         "edges": [{"edge_id": e["edge_id"], "consumer": e["consumer"], "provider": e["provider"]}
   473:                   for e in sorted(graph["edges"], key=lambda item: item["edge_id"])],
   474:     }
   475:     text = normalized_text(path.read_bytes())
   476:     block = f'<metadata id="assembly-consistency">{compact_json(metadata)}</metadata>\n'
   477:     if "</svg>" not in text:
   478:         raise AssemblyError(f"invalid SVG output: {path}")
   479:     path.write_text(text.replace("</svg>", block + "</svg>"), encoding="utf-8", newline="\n")
   480: 
   481: 
   482: def build_one_diagram(mapping_root: Path, graph: dict, name: str, layered: bool) -> list[str]:
   483:     """Rebuild one Mermaid/SVG pair only when their shared inputs changed."""
   484:     directory = mapping_root / "diagramas"
   485:     mmd_path = directory / f"{name}.mmd"
   486:     svg_path = directory / f"{name}.svg"
   487:     source = "\n".join(mermaid_lines(graph, layered)) + "\n"
   488:     source_changed = write_if_changed(mmd_path, source)
   489:     stale = source_changed or not svg_path.is_file()
   490:     if not stale:
   491:         stale = check_diagrams.svg_stale(svg_path, mmd_path, graph, mapping_root)
   492:     changed = [str(mmd_path)] if source_changed else []
   493:     if stale:
   494:         render_svg("\n".join(dot_lines(graph, layered)) + "\n", svg_path)
   495:         inject_svg_metadata(mapping_root, svg_path, graph, file_sha256(mmd_path))
   496:         changed.append(str(svg_path))
   497:     return changed
   498: 
   499: 
   500: def build_diagrams(mapping_root: Path, graph: dict) -> list[str]:
   501:     """Generate both contracted diagram pairs from one structured input."""
   502:     changed = []
   503:     for name, layered in (("camadas", True), ("dependencias", False)):
   504:         changed.extend(build_one_diagram(mapping_root, graph, name, layered))
   505:     return changed
   506: 
   507: 
   508: def graph_nodes_by_id(graph: dict) -> dict[str, dict]:
   509:     """Index graph nodes without relying on their input order."""
   510:     return {node["node_id"]: node for node in graph["nodes"]}
   511: 
   512: 
   513: def inventory_counts(inventory: dict, maps: dict[str, dict]) -> str:
   514:     """Summarize measured structural coverage, not domain-gate verdicts."""
   515:     projects = inventory["projects"]
   516:     checkouts = sum(len(p["checkouts"]) for p in projects)
   517:     worktrees = sum(sum(c["worktree"] for c in p["checkouts"]) for p in projects)
   518:     not_library = sum(p["eligibility"] == "not-library" for p in projects)
   519:     return (f"{len(maps)} project identities elegíveis possuem mapa e guia; {not_library} exclusões "
   520:             f"automáticas `not-library`; {checkouts} checkouts registrados, incluindo {worktrees} worktrees auxiliares.")
   521: 
   522: 
   523: def topology_table(graph: dict) -> list[str]:
   524:     """Describe each graph layer and its concrete consumer/provider nodes."""
   525:     nodes = graph_nodes_by_id(graph)
   526:     lines = ["| Layer | Node IDs (o grafo aponta consumer → provider) | Fan-in/fan-out |", "| --- | --- | --- |"]
   527:     for index, layer in enumerate(graph["layers"], start=1):
   528:         ids = ", ".join(f"`{node}`" for node in sorted(layer))
   529:         degrees = ", ".join(f"{nodes[node]['fan_in']}/{nodes[node]['fan_out']}" for node in sorted(layer))
   530:         lines.append(f"| {index} | {ids} | {degrees} |")
   531:     return lines
   532: 
   533: 
   534: def fan_table(graph: dict) -> list[str]:
   535:     """Rank nodes by total degree and retain their graph evidence."""
   536:     lines = ["| Node | fan-in | fan-out | Evidence |", "| --- | ---: | ---: | --- |"]
   537:     ordered = sorted(graph["nodes"], key=lambda n: (-(n["fan_in"] + n["fan_out"]), n["node_id"]))
   538:     for node in ordered:
   539:         refs = ", ".join(f"`{ref}`" for ref in node["evidence_refs"])
   540:         lines.append(f"| `{node['node_id']}` | {node['fan_in']} | {node['fan_out']} | {refs} |")
   541:     return lines
   542: 
   543: 
   544: def markdown_text(value: str) -> str:
   545:     """Preserve literal technical placeholders without emitting HTML tags."""
   546:     return html.escape(value, quote=False)
   547: 
   548: 
   549: def library_navigation(maps: dict[str, dict]) -> list[str]:
   550:     """Link every exact project profile to its map, guide and local layers."""
   551:     lines = ["| Project identity | Camadas locais e responsabilidades | APIs/states | Mapa e guia |", "| --- | --- | ---: | --- |"]
   552:     for library_id, payload in sorted(maps.items()):
   553:         layers = "; ".join(f"`{x['layer_id']}`: {markdown_text(x['responsibility'])}"
   554:                            for x in payload["layers"])
   555:         counts = f"{len(payload['public_apis'])}/{len(payload['states'])}"
   556:         links = f"[JSON](../bibliotecas/{library_id}.map.json) · [guia](../bibliotecas/{library_id}.md)"
   557:         lines.append(f"| `{library_id}` | {layers} | {counts} | {links} |")
   558:     return lines
   559: 
   560: 
   561: def catalog_summary(apis: dict, states: dict) -> list[str]:
   562:     """Report the actual consolidated counts per project identity."""
   563:     api_counts = Counter(x["library_id"] for x in apis["apis"])
   564:     state_counts = Counter(x["library_id"] for x in states["objects"])
   565:     lines = ["| Project identity | APIs | States |", "| --- | ---: | ---: |"]
   566:     for library_id in sorted(api_counts):
   567:         lines.append(f"| `{library_id}` | {api_counts[library_id]} | {state_counts[library_id]} |")
   568:     lines.append(f"| **Total** | **{len(apis['apis'])}** | **{len(states['objects'])}** |")
   569:     return lines
   570: 
   571: 
   572: def limitations_section(maps: dict[str, dict]) -> list[str]:
   573:     """Retain each map's limitations and link the complete local evidence."""
   574:     lines = []
   575:     for library_id, payload in sorted(maps.items()):
   576:         lines.append(f"### {library_id}")
   577:         lines.append("")
   578:         for limitation in payload["limitations"]:
   579:             lines.append(f"- {markdown_text(limitation)}")
   580:         lines.append(f"- Detalhes e evidências: [guia de {library_id}](../bibliotecas/{library_id}.md).")
   581:         lines.append("")
   582:     return lines
   583: 
   584: 
   585: def consolidated_index(mapping_root: Path, inventory: dict, maps: dict[str, dict], graph: dict) -> str:
   586:     """Build the stable v1 navigation and structural overview."""
   587:     apis = load_json(mapping_root / "apis" / "public-apis.json")
   588:     states = load_json(mapping_root / "estado" / "state-ownership.json")
   589:     lines = [
   590:         "# Mapa arquitetural consolidado v1", "",
   591:         "Canon: [02-canon.json](../../../production-cell-mapeamento/02-canon.json)", "",
   592:         "Este índice liga os artefatos medidos; não substitui as evidências dos mapas nem declara aceite. "
   593:         "A direção de toda dependency edge é **consumer → provider**.", "",
   594:         "## Cobertura e inventário", "", inventory_counts(inventory, maps), "",
   595:         "O [inventário estruturado](../inventario/bibliotecas.json) e seu [relatório](../inventario/README.md) "
   596:         "deduplicam project identities. `itp-external` permanece separado de projetos internos homônimos: suas "
   597:         "APIs e states usam o namespace `itp-external`, inclusive para `libitp`, `libtupi`, `libuitp_indexer` e `libxtplib_c`.", "",
   598:         "## Navegação por biblioteca", "", *library_navigation(maps), "",
   599:         "## Camadas do grafo", "", *topology_table(graph), "",
   600:         "As camadas acima são as listas do [grafo estruturado](../dependencias/dependency-graph.json); "
   601:         "as camadas locais de cada projeto estão na navegação por biblioteca. Não se fundem esses dois níveis.", "",
   602:         "## Fan-in/fan-out e acoplamento", "", *fan_table(graph), "",
   603:         "A leitura de client↔provider, as 99 arestas e os 150 claims de acoplamento estão em "
   604:         "[acoplamento.md](acoplamento.md). `pyitp` tem zero arestas no grafo, apesar de seu guia documentar o provider "
   605:         "nanobind externo: essa ausência não é complementada por inferência nesta consolidação.", "",
   606:         "## Catálogos globais", "",
   607:         "A consolidação reúne as [public APIs](../apis/public-apis.json) e o [state ownership](../estado/state-ownership.json) "
   608:         "de todos os dez mapas, preservando os `evidence_refs`:", "", *catalog_summary(apis, states), "",
   609:         "Em `xtplib_c`, `xtplib_c:type-xtp-word-forward-declaration` e `xtplib_c:type-xtp-word-definition` "
   610:         "continuam entradas distintas do mesmo símbolo C `XTP_Word`, com assinaturas e evidências próprias.", "",
   611:         "## Diagramas e resultados", "",
   612:         "- [Camadas Mermaid](../diagramas/camadas.mmd) · [SVG](../diagramas/camadas.svg).",
   613:         "- [Dependências Mermaid](../diagramas/dependencias.mmd) · [SVG](../diagramas/dependencias.svg).",
   614:         "- [Diagram consistency](../checks/diagram-consistency.json) mede ids, arestas e hashes dos SVG.",
   615:         "- [Manifest de montagem](../assembly-manifest.json) registra posição, inputs, hashes e estado dos artefatos.",
   616:         "- Resultados de citação, schema e coverage são reemitidos pelo evidence-verifier; dependency-evidence "
   617:         "permanece com o dependency-analyst. Um arquivo stale ou ausente não é tratado como gate verde.", "",
   618:         "## Limitações por projeto", "", *limitations_section(maps),
   619:     ]
   620:     return "\n".join(lines) + "\n"
   621: 
   622: 
   623: def coupling_sections(maps: dict[str, dict]) -> list[str]:
   624:     """Reproduce every map coupling claim with its original evidence refs."""
   625:     lines = []
   626:     for library_id, payload in sorted(maps.items()):
   627:         lines.extend([f"## {library_id}", ""])
   628:         for item in sorted(payload["coupling"], key=lambda row: row["coupling_id"]):
   629:             refs = ", ".join(f"`{ref}`" for ref in item["evidence_refs"])
   630:             lines.append(f"- `{item['coupling_id']}` (`{item['topic']}`): "
   631:                          f"{markdown_text(item['claim'])} Evidence: {refs}.")
   632:         lines.append("")
   633:     return lines
   634: 
   635: 
   636: def dependency_edges(graph: dict) -> list[str]:
   637:     """List every directed dependency with kind, scope and source evidence."""
   638:     lines = ["| Edge ID | Consumer → provider | Kind/scope | Evidence |", "| --- | --- | --- | --- |"]
   639:     for edge in sorted(graph["edges"], key=lambda item: item["edge_id"]):
   640:         refs = ", ".join(f"`{ref}`" for ref in edge["evidence_refs"])
   641:         relation = f"`{edge['consumer']}` → `{edge['provider']}`"
   642:         lines.append(f"| `{edge['edge_id']}` | {relation} | `{edge['kind']}/{edge['scope']}` | {refs} |")
   643:     return lines
   644: 
   645: 
   646: def consolidated_coupling(maps: dict[str, dict], graph: dict) -> str:
   647:     """Document concrete client/provider and library-local coupling contracts."""
   648:     lines = [
   649:         "# Acoplamento e client↔provider v1", "",
   650:         "Canon: [02-canon.json](../../../production-cell-mapeamento/02-canon.json)", "",
   651:         "As dependências são transcritas do grafo sem criar arestas por nome de diretório. "
   652:         "Scopes `internal` e `external` descrevem a relação declarada pelo analyst, não uma fusão de project identities.", "",
   653:         "## Arestas consumer → provider", "", *dependency_edges(graph), "",
   654:         "## Claims de acoplamento dos mapas", "", *coupling_sections(maps),
   655:         "## Limites desta leitura", "",
   656:         "Fan-in/fan-out não mede criticidade, desempenho ou legitimidade do acoplamento. Ciclos declarados no grafo "
   657:         f"são dados estruturais; esta versão contém {len(graph['cycles'])} ciclos. As limitações específicas ficam "
   658:         "nos guias ligados pelo [índice consolidado](index.md), e as gates pendentes não são convertidas em aceite.", "",
   659:     ]
   660:     return "\n".join(lines)
   661: 
   662: 
   663: def build_consolidated(mapping_root: Path, inventory: dict, maps: dict[str, dict], graph: dict) -> list[str]:
   664:     """Write the two contracted consolidated documents only when stale."""
   665:     outputs = (
   666:         (mapping_root / "consolidado" / "index.md", consolidated_index(mapping_root, inventory, maps, graph)),
   667:         (mapping_root / "consolidado" / "acoplamento.md", consolidated_coupling(maps, graph)),
   668:     )
   669:     return [str(path) for path, text in outputs if write_if_changed(path, text)]
   670: 
   671: 
   672: def mark_inventory_mapped(mapping_root: Path, inventory: dict) -> bool:
   673:     """Mark only eligible projects whose real maps and complete guides exist."""
   674:     updated = deepcopy(inventory)
   675:     for project in updated["projects"]:
   676:         if project["eligibility"] == "eligible":
   677:             project["coverage_status"] = "mapped"
   678:     path = mapping_root / "inventario" / "bibliotecas.json"
   679:     return write_if_changed(path, json_text(updated))
   680: 
   681: 
   682: def artifact_paths(cell_root: Path, artifact: dict) -> list[Path]:
   683:     """Resolve declared production paths without interpreting external input."""
   684:     version = "v1"
   685:     paths: list[Path] = []
   686:     for declared in artifact["paths"]:
   687:         path = (cell_root / declared.replace("{version}", version)).resolve()
   688:         if any(char in declared for char in "*?["):
   689:             paths.extend(sorted(path.parent.glob(path.name)))
   690:         else:
   691:             paths.append(path)
   692:     return paths
   693: 
   694: 
   695: def position_key(artifact: str, path: Path, mapping_root: Path) -> str:
   696:     """Compute the contracted stable position of every produced file."""
   697:     if artifact in {"library-maps", "library-map-guides"}:
   698:         return f"v1:{path.name.split('.')[0]}:{'map' if artifact == 'library-maps' else 'guide'}"
   699:     if artifact == "architecture-diagrams":
   700:         return f"v1:{path.stem}:{path.suffix.removeprefix('.')}"
   701:     if artifact == "consolidated-map":
   702:         return f"v1:{path.stem}"
   703:     if artifact in {"evidence-results", "review-result"}:
   704:         return f"v1:checks:d-{path.stem}"
   705:     fixed = {
   706:         "owner-decisions": "v1:owner-decisions",
   707:         "library-inventory": "v1:library-inventory",
   708:         "inventory-report": "v1:inventory-report",
   709:         "public-api-catalog": "v1:public-api-catalog",
   710:         "state-ownership-analysis": "v1:state-ownership-analysis",
   711:         "dependency-graph": "v1:dependency-graph",
   712:         "evidence-report": "v1:evidence-report",
   713:         "evidence-guide": "v1:evidence-guide",
   714:         "assembly-manifest": "v1:assembly-manifest",
   715:         "independent-review": "v1:independent-review",
   716:         "open-notes": "v1:notes",
   717:         "notes-status": "v1:notes",
   718:         "acceptance-record": "v1:owner-acceptance",
   719:     }
   720:     if artifact not in fixed:
   721:         raise AssemblyError(f"no position key rule for {artifact}")
   722:     return fixed[artifact]
   723: 
   724: 
   725: def relative_to_cell(path: Path) -> str:
   726:     """Represent manifest and domain inputs relative to the production cell."""
   727:     return Path(os.path.relpath(path.resolve(), CELL_ROOT)).as_posix()
   728: 
   729: 
   730: def input_record(path: Path) -> dict[str, str]:
   731:     """Hash one existing manifest input under the cell policy."""
   732:     return {"path": relative_to_cell(path), "sha256": file_sha256(path)}
   733: 
   734: 
   735: def manifest_output_path(path: Path, mapping_root: Path) -> str | None:
   736:     """Return a v1-relative output path; owner ledgers stay outside this manifest."""
   737:     try:
   738:         return path.resolve().relative_to(mapping_root.resolve()).as_posix()
   739:     except ValueError:
   740:         return None
   741: 
   742: 
   743: def artifact_definitions() -> dict[str, dict]:
   744:     """Read the authoritative artifact graph once."""
   745:     artifacts = json.loads(normalized_text((CELL_ROOT / "03-artifacts.json").read_bytes()))
   746:     return {item["name"]: item for item in artifacts if item["name"] in PRODUCTION_ORDER}
   747: 
   748: 
   749: def direct_dependency_paths(name: str, definitions: dict[str, dict]) -> set[Path]:
   750:     """Resolve direct artifact dependencies, schemas and canon for one entry."""
   751:     paths = {CANON_PATH}
   752:     definition = definitions[name]
   753:     if definition["schema"]:
   754:         paths.add((CELL_ROOT / definition["schema"]).resolve())
   755:     for dependency in definition["depends_on"]:
   756:         if dependency in definitions:
   757:             paths.update(artifact_paths(CELL_ROOT, definitions[dependency]))
   758:     return {path for path in paths if path.is_file()}
   759: 
   760: 
   761: def domain_output_is_current(path: Path) -> bool:
   762:     """Accept a result artifact only when it is passing and every input hash is fresh."""
   763:     result = load_json(path)
   764:     if result.get("result") != "pass":
   765:         return False
   766:     return all((CELL_ROOT / row["path"]).is_file()
   767:                and file_sha256(CELL_ROOT / row["path"]) == row["sha256"] for row in result["inputs"])
   768: 
   769: 
   770: def gate_status(name: str, mapping_root: Path, definitions: dict[str, dict]) -> str:
   771:     """Keep outputs non-current when an assigned domain result is absent, stale or failing."""
   772:     statuses = []
   773:     for gate in definitions[name]["gates"]:
   774:         if gate not in CHECK_BY_GATE:
   775:             continue
   776:         path = mapping_root / "checks" / CHECK_BY_GATE[gate]
   777:         if not path.is_file():
   778:             statuses.append("pending")
   779:             continue
   780:         statuses.append("current" if domain_output_is_current(path) else "stale")
   781:     if "stale" in statuses:
   782:         return "stale"
   783:     return "pending" if "pending" in statuses else "current"
   784: 
   785: 
   786: def manifest_entries(mapping_root: Path, definitions: dict[str, dict]) -> list[dict]:
   787:     """Record all production positions, including missing and stale downstream work."""
   788:     entries = []
   789:     for name in PRODUCTION_ORDER:
   790:         if name in {"assembly-manifest", "acceptance-record"}:
   791:             continue
   792:         definition = definitions[name]
   793:         inputs = [input_record(path) for path in sorted(direct_dependency_paths(name, definitions))]
   794:         for path in artifact_paths(CELL_ROOT, definition):
   795:             output_path = manifest_output_path(path, mapping_root)
   796:             if output_path is None:
   797:                 continue
   798:             exists = path.is_file()
   799:             if exists and name in {"evidence-results", "review-result"}:
   800:                 status = "current" if domain_output_is_current(path) else "stale"
   801:             else:
   802:                 status = gate_status(name, mapping_root, definitions) if exists else "pending"
   803:             entries.append({
   804:                 "artifact": name,
   805:                 "path": output_path,
   806:                 "position_key": position_key(name, path, mapping_root),
   807:                 "inputs": inputs,
   808:                 "output_sha256": file_sha256(path) if exists else None,
   809:                 "status": status,
   810:             })
   811:     keys = [entry["position_key"] for entry in entries]
   812:     duplicates = [key for key, count in Counter(keys).items() if count > 1 and key != "v1:notes"]
   813:     if duplicates:
   814:         raise AssemblyError(f"duplicate manifest position keys: {duplicates}")
   815:     return entries
   816: 
   817: 
   818: def build_manifest(mapping_root: Path) -> bool:
   819:     """Write the deterministic manifest after all integration-owned outputs exist."""
   820:     definitions = artifact_definitions()
   821:     payload = {
   822:         "contract_version": "1",
   823:         "version": "v1",
   824:         "topological_order": list(PRODUCTION_ORDER),
   825:         "entries": manifest_entries(mapping_root, definitions),
   826:     }
   827:     return write_if_changed(mapping_root / "assembly-manifest.json", json_text(payload))
   828: 
   829: 
   830: def update_inventory_report(mapping_root: Path) -> bool:
   831:     """Keep inventory prose aligned with real maps and undecided owner scope."""
   832:     path = mapping_root / "inventario" / "README.md"
   833:     text = normalized_text(path.read_bytes())
   834:     replacements = {
   835:         "- 10 alvos são elegíveis e aguardam seus mapas; 3 projetos são excluídos estruturalmente por não serem bibliotecas.":
   836:             "- Os 10 alvos elegíveis possuem mapa e guia reais; 3 projetos são excluídos estruturalmente por não serem bibliotecas.",
   837:         "- Nenhum alvo elegível foi excluído pelo owner. `production-exclusions`, `final-round-budget` e `reviewer-family` permanecem abertas.":
   838:             "- Nenhum alvo elegível foi excluído pelo owner. `production-exclusions` e `final-round-budget` permanecem abertas; `reviewer-family` foi decidida para revisor D/high independente, ainda não executado.",
   839:         "- Não existe resultado de `d-coverage` nesta onda: ele depende dos mapas ainda não produzidos. Apenas `d-schema-validation` tem resultado de domínio emitido. O checker também resolve as 18 citações localmente, mas não grava `d-citation-resolution`: seus inputs incluem fontes fora da célula, ausentes nas cópias isoladas usadas pela sensibilidade do instrumento.":
   840:             "- A cobertura estrutural local atinge os 10 alvos elegíveis. Os resultados oficiais `d-citation-resolution`, `d-schema-validation` e `d-coverage` serão reemitidos pelo evidence-verifier após a integração; os resultados anteriores permanecem stale até essa execução.",
   841:         "## Pendências para a onda de mapas": "## Fechamento estrutural e pendências de verificação",
   842:         "1. Produzir um mapa para cada um dos 10 `library_id` elegíveis no `map_path` declarado no JSON; `pending` não equivale a cobertura final.":
   843:             "1. Os 10 `library_id` elegíveis têm `coverage_status: mapped`; isso registra a presença dos mapas, não o aceite final nem a revisão independente.",
   844:         "5. Manter as três owner decisions abertas até deliberação humana. Este inventário não propõe nem pressupõe exclusões de escopo de bibliotecas elegíveis.":
   845:             "5. Manter `production-exclusions` e `final-round-budget` abertas. A decisão `reviewer-family` não autoriza executar a revisão nem altera as exclusões de escopo.",
   846:     }
   847:     for old, new in replacements.items():
   848:         if old in text:
   849:             text = text.replace(old, new)
   850:         elif new not in text:
   851:             raise AssemblyError(f"inventory report expected text is absent: {old[:60]}")
   852:     return write_if_changed(path, text)
   853: 
   854: 
   855: def assemble(mapping_root: Path) -> list[str]:
   856:     """Run the integrator-owned portion of the hash-based topological assembly."""
   857:     maps = load_maps(mapping_root)
   858:     inventory = validate_inventory_and_guides(mapping_root, maps)
   859:     graph = load_json(mapping_root / "dependencias" / "dependency-graph.json")
   860:     changed = write_projections(mapping_root, maps)
   861:     if mark_inventory_mapped(mapping_root, inventory):
   862:         changed.append(str(mapping_root / "inventario" / "bibliotecas.json"))
   863:         inventory = load_json(mapping_root / "inventario" / "bibliotecas.json")
   864:     if update_inventory_report(mapping_root):
   865:         changed.append(str(mapping_root / "inventario" / "README.md"))
   866:     changed.extend(build_diagrams(mapping_root, graph))
   867:     changed.extend(build_consolidated(mapping_root, inventory, maps, graph))
   868:     changed.extend(check_diagrams.write_pass_result(mapping_root, graph))
   869:     if build_manifest(mapping_root):
   870:         changed.append(str(mapping_root / "assembly-manifest.json"))
   871:     return changed
   872: 
   873: 
   874: def main(argv: list[str] | None = None) -> int:
   875:     """Assemble v1 and report every file actually rewritten."""
   876:     parser = argparse.ArgumentParser(description=__doc__)
   877:     parser.add_argument("--mapping-root", type=Path, default=DEFAULT_MAPPING_ROOT)
   878:     args = parser.parse_args(argv)
   879:     try:
   880:         changed = assemble(args.mapping_root.resolve())
   881:     except (AssemblyError, OSError, KeyError, TypeError, ValueError) as exc:
   882:         print(f"tool-failure: {exc}")
   883:         return 2
   884:     print(f"rewritten: {len(changed)}")
   885:     for path in changed:
   886:         print(path)
   887:     return 0
   888: 
   889: 
   890: if __name__ == "__main__":
   891:     raise SystemExit(main())
````


## Instrumento — 09-engine/check_diagrams.py

**FONTE INTEGRAL:** `/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/baseline-v1/cell/09-engine/check_diagrams.py`  
**SHA-256:** `dbfe02e036ecb559a38b377be2c28a10f96acd6f1252aac0a4f5cf1ad949eca9`  
Prefixos `linha:` acrescentados; nenhuma linha da fonte foi omitida.

````python
     1: #!/usr/bin/env python3
     2: """Measure Mermaid/SVG consistency against the structured dependency graph."""
     3: 
     4: from __future__ import annotations
     5: 
     6: import argparse
     7: import hashlib
     8: import json
     9: import os
    10: from pathlib import Path
    11: import re
    12: import xml.etree.ElementTree as ET
    13: 
    14: CELL_ROOT = Path(__file__).resolve().parents[1]
    15: DEFAULT_MAPPING_ROOT = (CELL_ROOT / "../mapeamento/v1").resolve()
    16: GATE = "d-diagram-consistency"
    17: LIMIT = "0 divergent ids or edges; 0 stale images"
    18: DIAGRAM_NAMES = ("camadas", "dependencias")
    19: 
    20: 
    21: class DiagramInputError(ValueError):
    22:     """A diagram or graph cannot be measured as structured input."""
    23: 
    24: 
    25: def normalized_text(data: bytes) -> str:
    26:     """Apply the shared UTF-8 without BOM and LF hash policy."""
    27:     return data.decode("utf-8-sig").replace("\r\n", "\n").replace("\r", "\n")
    28: 
    29: 
    30: def file_sha256(path: Path) -> str:
    31:     """Return the contracted digest of one measured input."""
    32:     return hashlib.sha256(normalized_text(path.read_bytes()).encode("utf-8")).hexdigest()
    33: 
    34: 
    35: def load_json(path: Path) -> dict:
    36:     """Read one required JSON object with a visible input failure."""
    37:     try:
    38:         payload = json.loads(normalized_text(path.read_bytes()))
    39:     except (OSError, UnicodeError, json.JSONDecodeError) as exc:
    40:         raise DiagramInputError(f"cannot read {path}: {exc}") from exc
    41:     if not isinstance(payload, dict):
    42:         raise DiagramInputError(f"expected JSON object: {path}")
    43:     return payload
    44: 
    45: 
    46: def graph_edges(graph: dict) -> list[dict[str, str]]:
    47:     """Return only the directed identity measured by the consistency gate."""
    48:     return [{"edge_id": edge["edge_id"], "consumer": edge["consumer"], "provider": edge["provider"]}
    49:             for edge in sorted(graph["edges"], key=lambda item: item["edge_id"])]
    50: 
    51: 
    52: def parse_mermaid(path: Path) -> tuple[list[str], list[dict[str, str]]]:
    53:     """Parse the deterministic node and labelled-edge subset emitted by assembly."""
    54:     nodes: list[str] = []
    55:     edges: list[dict[str, str]] = []
    56:     node_pattern = re.compile(r'^\s+([a-z0-9][^\s\[]*)\[".*"\]$')
    57:     edge_pattern = re.compile(r'^\s+(\S+) -->\|([^|]+)\| (\S+)$')
    58:     for line in normalized_text(path.read_bytes()).splitlines():
    59:         node = node_pattern.match(line)
    60:         edge = edge_pattern.match(line)
    61:         if node:
    62:             nodes.append(node.group(1))
    63:         elif edge:
    64:             edges.append({"consumer": edge.group(1), "edge_id": edge.group(2), "provider": edge.group(3)})
    65:     if not nodes:
    66:         raise DiagramInputError(f"no nodes parsed from {path}")
    67:     return nodes, edges
    68: 
    69: 
    70: def svg_metadata(path: Path) -> dict:
    71:     """Extract assembly provenance embedded in the generated SVG."""
    72:     try:
    73:         root = ET.fromstring(normalized_text(path.read_bytes()))
    74:         metadata = next(element for element in root.iter()
    75:                         if element.tag.endswith("metadata") and element.get("id") == "assembly-consistency")
    76:         payload = json.loads(metadata.text or "")
    77:     except (OSError, UnicodeError, ET.ParseError, StopIteration, json.JSONDecodeError) as exc:
    78:         raise DiagramInputError(f"missing or malformed SVG metadata in {path}: {exc}") from exc
    79:     if not isinstance(payload, dict):
    80:         raise DiagramInputError(f"SVG metadata is not an object: {path}")
    81:     return payload
    82: 
    83: 
    84: def svg_stale(svg_path: Path, mmd_path: Path, graph: dict, mapping_root: Path) -> bool:
    85:     """Detect graph/source drift or identity drift without using timestamps."""
    86:     try:
    87:         metadata = svg_metadata(svg_path)
    88:     except DiagramInputError:
    89:         return True
    90:     graph_path = mapping_root / "dependencias" / "dependency-graph.json"
    91:     expected = {
    92:         "graph_sha256": file_sha256(graph_path),
    93:         "source_sha256": file_sha256(mmd_path),
    94:         "nodes": sorted(node["node_id"] for node in graph["nodes"]),
    95:         "edges": graph_edges(graph),
    96:     }
    97:     return any(metadata.get(key) != value for key, value in expected.items())
    98: 
    99: 
   100: def compare_mermaid(name: str, mmd_path: Path, graph: dict) -> list[str]:
   101:     """Compare exact node sets and directed edge ids with the graph."""
   102:     nodes, edges = parse_mermaid(mmd_path)
   103:     expected_nodes = sorted(node["node_id"] for node in graph["nodes"])
   104:     expected_edges = graph_edges(graph)
   105:     errors = []
   106:     if len(nodes) != len(set(nodes)):
   107:         errors.append(f"{name}: duplicate Mermaid node ids")
   108:     if sorted(nodes) != expected_nodes:
   109:         errors.append(f"{name}: Mermaid nodes diverge from graph")
   110:     if len(edges) != len({edge["edge_id"] for edge in edges}):
   111:         errors.append(f"{name}: duplicate Mermaid edge ids")
   112:     if sorted(edges, key=lambda item: item["edge_id"]) != expected_edges:
   113:         errors.append(f"{name}: Mermaid edges diverge from graph")
   114:     return errors
   115: 
   116: 
   117: def measure(mapping_root: Path, graph: dict) -> list[str]:
   118:     """Measure both Mermaid sources and both generated SVG images."""
   119:     errors = []
   120:     for name in DIAGRAM_NAMES:
   121:         mmd_path = mapping_root / "diagramas" / f"{name}.mmd"
   122:         svg_path = mapping_root / "diagramas" / f"{name}.svg"
   123:         try:
   124:             errors.extend(compare_mermaid(name, mmd_path, graph))
   125:             if svg_stale(svg_path, mmd_path, graph, mapping_root):
   126:                 errors.append(f"{name}: SVG is stale or has divergent graph metadata")
   127:         except (DiagramInputError, OSError, UnicodeError) as exc:
   128:             errors.append(f"{name}: {exc}")
   129:     return errors
   130: 
   131: 
   132: def relative_to_cell(path: Path) -> str:
   133:     """Format a domain-result input path relative to the cell root."""
   134:     return Path(os.path.relpath(path.resolve(), CELL_ROOT)).as_posix()
   135: 
   136: 
   137: def measured_inputs(mapping_root: Path) -> list[dict[str, str]]:
   138:     """Hash the graph and all four contracted diagram artifacts."""
   139:     paths = [mapping_root / "dependencias" / "dependency-graph.json"]
   140:     for name in DIAGRAM_NAMES:
   141:         paths.extend(mapping_root / "diagramas" / f"{name}.{extension}" for extension in ("mmd", "svg"))
   142:     return [{"path": relative_to_cell(path), "sha256": file_sha256(path)} for path in paths]
   143: 
   144: 
   145: def failure_counts(errors: list[str]) -> tuple[int, int, int]:
   146:     """Count failures in the three units declared by the diagram gate."""
   147:     divergent_ids = 0
   148:     divergent_edges = 0
   149:     stale_images = 0
   150:     for error in errors:
   151:         if "SVG" in error:
   152:             stale_images += 1
   153:         elif "edge" in error.lower():
   154:             divergent_edges += 1
   155:         else:
   156:             divergent_ids += 1
   157:     return divergent_ids, divergent_edges, stale_images
   158: 
   159: 
   160: def domain_result(mapping_root: Path, graph: dict, errors: list[str]) -> dict:
   161:     """Build the domain result without masking measured divergences."""
   162:     nodes = len(graph["nodes"])
   163:     edges = len(graph["edges"])
   164:     ids, divergent_edges, stale = failure_counts(errors)
   165:     magnitude = (f"{ids} divergent IDs; {divergent_edges} divergent edges; {stale} stale images; "
   166:                  f"scope: {nodes} nodes/{edges} edges across 4 artifacts")
   167:     if errors:
   168:         magnitude += "; " + " | ".join(errors[:4])
   169:     return {
   170:         "contract_version": "1",
   171:         "gate": GATE,
   172:         "magnitude": magnitude,
   173:         "limit": LIMIT,
   174:         "result": "fail" if errors else "pass",
   175:         "inputs": measured_inputs(mapping_root),
   176:     }
   177: 
   178: 
   179: def write_pass_result(mapping_root: Path, graph: dict) -> list[str]:
   180:     """Emit the integrator-owned official result exactly when it measures pass."""
   181:     errors = measure(mapping_root, graph)
   182:     if errors:
   183:         raise DiagramInputError("cannot emit passing diagram result: " + " | ".join(errors))
   184:     result = domain_result(mapping_root, graph, errors)
   185:     path = mapping_root / "checks" / "diagram-consistency.json"
   186:     content = json.dumps(result, ensure_ascii=False, indent=2) + "\n"
   187:     if path.is_file() and normalized_text(path.read_bytes()) == content:
   188:         return []
   189:     path.parent.mkdir(parents=True, exist_ok=True)
   190:     path.write_text(content, encoding="utf-8", newline="\n")
   191:     return [str(path)]
   192: 
   193: 
   194: def main(argv: list[str] | None = None) -> int:
   195:     """Run read-only measurement by default; official emission is explicit."""
   196:     parser = argparse.ArgumentParser(description=__doc__)
   197:     parser.add_argument("--mapping-root", type=Path, default=DEFAULT_MAPPING_ROOT)
   198:     parser.add_argument("--emit-results", action="store_true")
   199:     args = parser.parse_args(argv)
   200:     mapping_root = args.mapping_root.resolve()
   201:     try:
   202:         graph = load_json(mapping_root / "dependencias" / "dependency-graph.json")
   203:         errors = measure(mapping_root, graph)
   204:         result = domain_result(mapping_root, graph, errors)
   205:         if args.emit_results:
   206:             path = mapping_root / "checks" / "diagram-consistency.json"
   207:             path.parent.mkdir(parents=True, exist_ok=True)
   208:             path.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n",
   209:                             encoding="utf-8", newline="\n")
   210:     except (DiagramInputError, OSError, KeyError, TypeError, ValueError) as exc:
   211:         print(f"tool-failure: {exc}")
   212:         return 2
   213:     print(result["magnitude"])
   214:     print(f"{GATE}: {result['result']}")
   215:     return 1 if errors else 0
   216: 
   217: 
   218: if __name__ == "__main__":
   219:     raise SystemExit(main())
````


## Ledger/notas — open-notes.json

**FONTE INTEGRAL:** `/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/baseline-v1/cell/open-notes.json`  
**SHA-256:** `040cd94430ae39b6474f7229a0dd05ec703a78755755cccf473e4c702ad06d16`  
Prefixos `linha:` acrescentados; nenhuma linha da fonte foi omitida.

````json
     1: [
     2:   {
     3:     "target_artifact": "library-map-guides",
     4:     "severity": "high",
     5:     "text": "d-citation-resolution mediu 1 falha(s) para `ent_geovation_sai_geovation`. Reabrir as evidências e corrigir o artefato de origem; não alterar o resultado para obter verde.",
     6:     "origin": "evidence-verifier/check_mapping.py",
     7:     "evidence": "d-citation-resolution; 1 occurrence(s); detalhes integrais no evidence-report e no relatório externo da execução",
     8:     "round": "v1"
     9:   },
    10:   {
    11:     "target_artifact": "library-map-guides",
    12:     "severity": "high",
    13:     "text": "d-citation-resolution mediu 1 falha(s) para `itp`. Reabrir as evidências e corrigir o artefato de origem; não alterar o resultado para obter verde.",
    14:     "origin": "evidence-verifier/check_mapping.py",
    15:     "evidence": "d-citation-resolution; 1 occurrence(s); detalhes integrais no evidence-report e no relatório externo da execução",
    16:     "round": "v1"
    17:   },
    18:   {
    19:     "target_artifact": "library-map-guides",
    20:     "severity": "high",
    21:     "text": "d-citation-resolution mediu 1 falha(s) para `tupi`. Reabrir as evidências e corrigir o artefato de origem; não alterar o resultado para obter verde.",
    22:     "origin": "evidence-verifier/check_mapping.py",
    23:     "evidence": "d-citation-resolution; 1 occurrence(s); detalhes integrais no evidence-report e no relatório externo da execução",
    24:     "round": "v1"
    25:   },
    26:   {
    27:     "target_artifact": "library-map-guides",
    28:     "severity": "high",
    29:     "text": "d-citation-resolution mediu 1 falha(s) para `uitp_indexer`. Reabrir as evidências e corrigir o artefato de origem; não alterar o resultado para obter verde.",
    30:     "origin": "evidence-verifier/check_mapping.py",
    31:     "evidence": "d-citation-resolution; 1 occurrence(s); detalhes integrais no evidence-report e no relatório externo da execução",
    32:     "round": "v1"
    33:   },
    34:   {
    35:     "target_artifact": "library-map-guides",
    36:     "severity": "high",
    37:     "text": "d-citation-resolution mediu 1 falha(s) para `xtplib_c`. Reabrir as evidências e corrigir o artefato de origem; não alterar o resultado para obter verde.",
    38:     "origin": "evidence-verifier/check_mapping.py",
    39:     "evidence": "d-citation-resolution; 1 occurrence(s); detalhes integrais no evidence-report e no relatório externo da execução",
    40:     "round": "v1"
    41:   },
    42:   {
    43:     "target_artifact": "library-maps",
    44:     "severity": "high",
    45:     "text": "d-citation-resolution mediu 29 falha(s) para `itp`. Reabrir as evidências e corrigir o artefato de origem; não alterar o resultado para obter verde.",
    46:     "origin": "evidence-verifier/check_mapping.py",
    47:     "evidence": "d-citation-resolution; 29 occurrence(s); detalhes integrais no evidence-report e no relatório externo da execução",
    48:     "round": "v1"
    49:   },
    50:   {
    51:     "target_artifact": "library-inventory",
    52:     "severity": "high",
    53:     "text": "d-coverage mediu 2 falha(s) para `ent_geovation_sai_geovation`. Reabrir as evidências e corrigir o artefato de origem; não alterar o resultado para obter verde.",
    54:     "origin": "evidence-verifier/check_mapping.py",
    55:     "evidence": "d-coverage; 2 occurrence(s); detalhes integrais no evidence-report e no relatório externo da execução",
    56:     "round": "v1"
    57:   },
    58:   {
    59:     "target_artifact": "library-inventory",
    60:     "severity": "high",
    61:     "text": "d-coverage mediu 2 falha(s) para `ent_itp`. Reabrir as evidências e corrigir o artefato de origem; não alterar o resultado para obter verde.",
    62:     "origin": "evidence-verifier/check_mapping.py",
    63:     "evidence": "d-coverage; 2 occurrence(s); detalhes integrais no evidence-report e no relatório externo da execução",
    64:     "round": "v1"
    65:   },
    66:   {
    67:     "target_artifact": "library-inventory",
    68:     "severity": "high",
    69:     "text": "d-coverage mediu 2 falha(s) para `itp`. Reabrir as evidências e corrigir o artefato de origem; não alterar o resultado para obter verde.",
    70:     "origin": "evidence-verifier/check_mapping.py",
    71:     "evidence": "d-coverage; 2 occurrence(s); detalhes integrais no evidence-report e no relatório externo da execução",
    72:     "round": "v1"
    73:   },
    74:   {
    75:     "target_artifact": "library-inventory",
    76:     "severity": "high",
    77:     "text": "d-coverage mediu 2 falha(s) para `itp-external`. Reabrir as evidências e corrigir o artefato de origem; não alterar o resultado para obter verde.",
    78:     "origin": "evidence-verifier/check_mapping.py",
    79:     "evidence": "d-coverage; 2 occurrence(s); detalhes integrais no evidence-report e no relatório externo da execução",
    80:     "round": "v1"
    81:   },
    82:   {
    83:     "target_artifact": "library-inventory",
    84:     "severity": "high",
    85:     "text": "d-coverage mediu 2 falha(s) para `pyitp`. Reabrir as evidências e corrigir o artefato de origem; não alterar o resultado para obter verde.",
    86:     "origin": "evidence-verifier/check_mapping.py",
    87:     "evidence": "d-coverage; 2 occurrence(s); detalhes integrais no evidence-report e no relatório externo da execução",
    88:     "round": "v1"
    89:   },
    90:   {
    91:     "target_artifact": "library-inventory",
    92:     "severity": "high",
    93:     "text": "d-coverage mediu 2 falha(s) para `sai_itp`. Reabrir as evidências e corrigir o artefato de origem; não alterar o resultado para obter verde.",
    94:     "origin": "evidence-verifier/check_mapping.py",
    95:     "evidence": "d-coverage; 2 occurrence(s); detalhes integrais no evidence-report e no relatório externo da execução",
    96:     "round": "v1"
    97:   },
    98:   {
    99:     "target_artifact": "library-inventory",
   100:     "severity": "high",
   101:     "text": "d-coverage mediu 2 falha(s) para `templates`. Reabrir as evidências e corrigir o artefato de origem; não alterar o resultado para obter verde.",
   102:     "origin": "evidence-verifier/check_mapping.py",
   103:     "evidence": "d-coverage; 2 occurrence(s); detalhes integrais no evidence-report e no relatório externo da execução",
   104:     "round": "v1"
   105:   },
   106:   {
   107:     "target_artifact": "library-inventory",
   108:     "severity": "high",
   109:     "text": "d-coverage mediu 2 falha(s) para `tupi`. Reabrir as evidências e corrigir o artefato de origem; não alterar o resultado para obter verde.",
   110:     "origin": "evidence-verifier/check_mapping.py",
   111:     "evidence": "d-coverage; 2 occurrence(s); detalhes integrais no evidence-report e no relatório externo da execução",
   112:     "round": "v1"
   113:   },
   114:   {
   115:     "target_artifact": "library-inventory",
   116:     "severity": "high",
   117:     "text": "d-coverage mediu 2 falha(s) para `uitp_indexer`. Reabrir as evidências e corrigir o artefato de origem; não alterar o resultado para obter verde.",
   118:     "origin": "evidence-verifier/check_mapping.py",
   119:     "evidence": "d-coverage; 2 occurrence(s); detalhes integrais no evidence-report e no relatório externo da execução",
   120:     "round": "v1"
   121:   },
   122:   {
   123:     "target_artifact": "library-inventory",
   124:     "severity": "high",
   125:     "text": "d-coverage mediu 2 falha(s) para `xtplib_c`. Reabrir as evidências e corrigir o artefato de origem; não alterar o resultado para obter verde.",
   126:     "origin": "evidence-verifier/check_mapping.py",
   127:     "evidence": "d-coverage; 2 occurrence(s); detalhes integrais no evidence-report e no relatório externo da execução",
   128:     "round": "v1"
   129:   },
   130:   {
   131:     "target_artifact": "library-maps",
   132:     "severity": "high",
   133:     "text": "d-schema-validation mediu 1 falha(s) para `xtplib_c`. Reabrir as evidências e corrigir o artefato de origem; não alterar o resultado para obter verde.",
   134:     "origin": "evidence-verifier/check_mapping.py",
   135:     "evidence": "d-schema-validation; 1 occurrence(s); detalhes integrais no evidence-report e no relatório externo da execução",
   136:     "round": "v1"
   137:   },
   138:   {
   139:     "target_artifact": "public-api-catalog",
   140:     "severity": "high",
   141:     "text": "d-schema-validation mediu 1 falha(s). Reabrir as evidências e corrigir o artefato de origem; não alterar o resultado para obter verde.",
   142:     "origin": "evidence-verifier/check_mapping.py",
   143:     "evidence": "d-schema-validation; 1 occurrence(s); detalhes integrais no evidence-report e no relatório externo da execução",
   144:     "round": "v1"
   145:   },
   146:   {
   147:     "target_artifact": "state-ownership-analysis",
   148:     "severity": "high",
   149:     "text": "d-schema-validation mediu 1 falha(s). Reabrir as evidências e corrigir o artefato de origem; não alterar o resultado para obter verde.",
   150:     "origin": "evidence-verifier/check_mapping.py",
   151:     "evidence": "d-schema-validation; 1 occurrence(s); detalhes integrais no evidence-report e no relatório externo da execução",
   152:     "round": "v1"
   153:   }
   154: ]
````


## Ledger/notas — state/notes-status.jsonl

**FONTE INTEGRAL:** `/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/baseline-v1/cell/state/notes-status.jsonl`  
**SHA-256:** `445654fd84d067c490d2f747d10e2e4c4969497cde330416fa13f3030765a6d4`  
Prefixos `linha:` acrescentados; nenhuma linha da fonte foi omitida.

````json
     1: {"ref": "notes:1", "status": "open", "summary": "d-citation-resolution mediu 1 falha(s) para `ent_geovation_sai_geovation`. Reabrir as evidências e corrigir o artefato de origem; não alterar o resultado para obter verde.", "opened_in": "v1", "prev": "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"}
     2: {"ref": "notes:2", "status": "open", "summary": "d-citation-resolution mediu 1 falha(s) para `itp`. Reabrir as evidências e corrigir o artefato de origem; não alterar o resultado para obter verde.", "opened_in": "v1", "prev": "1cdf9f5c6e24e20f6d0bf6dbcef9e8d3a3371754862b54c2de86b5991676918e"}
     3: {"ref": "notes:3", "status": "open", "summary": "d-citation-resolution mediu 1 falha(s) para `tupi`. Reabrir as evidências e corrigir o artefato de origem; não alterar o resultado para obter verde.", "opened_in": "v1", "prev": "a716aaf5b9ef29e507d592cf5f7168f888b66cd09dededaba258a34af7249e34"}
     4: {"ref": "notes:4", "status": "open", "summary": "d-citation-resolution mediu 1 falha(s) para `uitp_indexer`. Reabrir as evidências e corrigir o artefato de origem; não alterar o resultado para obter verde.", "opened_in": "v1", "prev": "bdd6550de0790deba8eeb23af3b489a157f60ceb4184f469db071a30ec62d141"}
     5: {"ref": "notes:5", "status": "open", "summary": "d-citation-resolution mediu 1 falha(s) para `xtplib_c`. Reabrir as evidências e corrigir o artefato de origem; não alterar o resultado para obter verde.", "opened_in": "v1", "prev": "d3f314924e0913dd94c479ffd2f44ed4c3e5140499feb24b6f079939c100b651"}
     6: {"ref": "notes:6", "status": "open", "summary": "d-citation-resolution mediu 29 falha(s) para `itp`. Reabrir as evidências e corrigir o artefato de origem; não alterar o resultado para obter verde.", "opened_in": "v1", "prev": "e70ba557d31d4d03eb313978acc0fbcf623893f5134c393a9dd382e94e38b594"}
     7: {"ref": "notes:7", "status": "open", "summary": "d-coverage mediu 2 falha(s) para `ent_geovation_sai_geovation`. Reabrir as evidências e corrigir o artefato de origem; não alterar o resultado para obter verde.", "opened_in": "v1", "prev": "379110e5883c7ab42340fdd865b452480585493ac64ae3de46f295e3650641a9"}
     8: {"ref": "notes:8", "status": "open", "summary": "d-coverage mediu 2 falha(s) para `ent_itp`. Reabrir as evidências e corrigir o artefato de origem; não alterar o resultado para obter verde.", "opened_in": "v1", "prev": "cf55a971a5d93aeac3b32db45e21ca542fca0ef137b25feebd356b0c6f730420"}
     9: {"ref": "notes:9", "status": "open", "summary": "d-coverage mediu 2 falha(s) para `itp`. Reabrir as evidências e corrigir o artefato de origem; não alterar o resultado para obter verde.", "opened_in": "v1", "prev": "6b732d6e1cdf62a7738e147df087c81e458740db557761a6fd1f8f22cdd04f2a"}
    10: {"ref": "notes:10", "status": "open", "summary": "d-coverage mediu 2 falha(s) para `itp-external`. Reabrir as evidências e corrigir o artefato de origem; não alterar o resultado para obter verde.", "opened_in": "v1", "prev": "24ecad353f5b1cb6b3d4f791d5a2712e9bd3c7f0ffbddc03cd3c02bcdcb8b5cb"}
    11: {"ref": "notes:11", "status": "open", "summary": "d-coverage mediu 2 falha(s) para `pyitp`. Reabrir as evidências e corrigir o artefato de origem; não alterar o resultado para obter verde.", "opened_in": "v1", "prev": "5e4ebdd28083ba024f1d3824b2b0b23c144b15177830ad8c618b6ad50253ccd0"}
    12: {"ref": "notes:12", "status": "open", "summary": "d-coverage mediu 2 falha(s) para `sai_itp`. Reabrir as evidências e corrigir o artefato de origem; não alterar o resultado para obter verde.", "opened_in": "v1", "prev": "ec1467cab76145b1e8a892417fa71bbca08a4bcdcd97ff7967f8757609162df7"}
    13: {"ref": "notes:13", "status": "open", "summary": "d-coverage mediu 2 falha(s) para `templates`. Reabrir as evidências e corrigir o artefato de origem; não alterar o resultado para obter verde.", "opened_in": "v1", "prev": "d0090b92a5345d6a96c3af86c1ca8b37377efb632812a84690d676a8c041d737"}
    14: {"ref": "notes:14", "status": "open", "summary": "d-coverage mediu 2 falha(s) para `tupi`. Reabrir as evidências e corrigir o artefato de origem; não alterar o resultado para obter verde.", "opened_in": "v1", "prev": "e482ab609319432cd2f076f4f41a08c4b413269487b22aef7dfc52fd714f21e9"}
    15: {"ref": "notes:15", "status": "open", "summary": "d-coverage mediu 2 falha(s) para `uitp_indexer`. Reabrir as evidências e corrigir o artefato de origem; não alterar o resultado para obter verde.", "opened_in": "v1", "prev": "8bfa4480bc56e5d11bb002144617ff843a685d96bd9f9453042a0144ff86c7e8"}
    16: {"ref": "notes:16", "status": "open", "summary": "d-coverage mediu 2 falha(s) para `xtplib_c`. Reabrir as evidências e corrigir o artefato de origem; não alterar o resultado para obter verde.", "opened_in": "v1", "prev": "831b3f65fcc2f82b0dcb5d2fc1c43ec58451bdde2941490de24cada8cddba4e2"}
    17: {"ref": "notes:17", "status": "open", "summary": "d-schema-validation mediu 1 falha(s) para `xtplib_c`. Reabrir as evidências e corrigir o artefato de origem; não alterar o resultado para obter verde.", "opened_in": "v1", "prev": "621553ac607e7863602ea81984c74521b7b4319d59e3598bf0834d89ce155d75"}
    18: {"ref": "notes:18", "status": "open", "summary": "d-schema-validation mediu 1 falha(s). Reabrir as evidências e corrigir o artefato de origem; não alterar o resultado para obter verde.", "opened_in": "v1", "prev": "3399e7d033ead2745dc4b6552a690d7f3151c3a7a6901f8c2535f225ad1023b3"}
    19: {"ref": "notes:19", "status": "open", "summary": "d-schema-validation mediu 1 falha(s). Reabrir as evidências e corrigir o artefato de origem; não alterar o resultado para obter verde.", "opened_in": "v1", "prev": "82ed5d678480ac6738355448f94d9fb1aa0368b1904658212d3bdfc8836455dd"}
    20: {"ref":"notes:2","status":"fixed","closed_in":"v1","summary":"Corrigida na v1 por as evidências dos mappers e a consolidação dos catálogos; a execução local sem emissão resolveu 2390/2390 citações. O evidence-verifier ainda reemitirá o resultado oficial da gate.","prev":"1bde379ecd5cd1aa55c554fe598ef0bffde3a140bb75325227584f7f4a76a8a4"}
    21: {"ref":"notes:3","status":"fixed","closed_in":"v1","summary":"Corrigida na v1 por as evidências dos mappers e a consolidação dos catálogos; a execução local sem emissão resolveu 2390/2390 citações. O evidence-verifier ainda reemitirá o resultado oficial da gate.","prev":"b715c10ced5897246e9ac049c4bba9ee925f21280d447434c9fa2826e90f1654"}
    22: {"ref":"notes:4","status":"fixed","closed_in":"v1","summary":"Corrigida na v1 por as evidências dos mappers e a consolidação dos catálogos; a execução local sem emissão resolveu 2390/2390 citações. O evidence-verifier ainda reemitirá o resultado oficial da gate.","prev":"2a3461e7844c82db71faf99a57d66f5fd6a55a83d0113dc98150ebbfa26b53c5"}
    23: {"ref":"notes:5","status":"fixed","closed_in":"v1","summary":"Corrigida na v1 por as evidências dos mappers e a consolidação dos catálogos; a execução local sem emissão resolveu 2390/2390 citações. O evidence-verifier ainda reemitirá o resultado oficial da gate.","prev":"73a7f19cf6a9146e33fdf09159f00f8341afe8fe246fed1f43d4f676e74b1444"}
    24: {"ref":"notes:6","status":"fixed","closed_in":"v1","summary":"Corrigida na v1 por as evidências dos mappers e a consolidação dos catálogos; a execução local sem emissão resolveu 2390/2390 citações. O evidence-verifier ainda reemitirá o resultado oficial da gate.","prev":"2d93a9187610c1364cff14ff593a0beed8afab4c66b050baaf7e1ff50356bbe7"}
    25: {"ref":"notes:7","status":"fixed","closed_in":"v1","summary":"Corrigida na v1 por os 10 mapas reais e coverage_status=mapped; a execução local sem emissão mediu 100% de cobertura. O evidence-verifier ainda reemitirá o resultado oficial da gate.","prev":"a4e565fe1be5338fa090f08ee66e1162c58df821de3a2040e86dbe36f96a1533"}
    26: {"ref":"notes:8","status":"fixed","closed_in":"v1","summary":"Corrigida na v1 por os 10 mapas reais e coverage_status=mapped; a execução local sem emissão mediu 100% de cobertura. O evidence-verifier ainda reemitirá o resultado oficial da gate.","prev":"83a276efaa4d88b83b03e42de4d3ebf9cc0b183feb445261e784567c86b652ee"}
    27: {"ref":"notes:9","status":"fixed","closed_in":"v1","summary":"Corrigida na v1 por os 10 mapas reais e coverage_status=mapped; a execução local sem emissão mediu 100% de cobertura. O evidence-verifier ainda reemitirá o resultado oficial da gate.","prev":"3447d3f0b9aee02a428bd730f9c53376084a8eca520c1bd222ab3be106911830"}
    28: {"ref":"notes:10","status":"fixed","closed_in":"v1","summary":"Corrigida na v1 por os 10 mapas reais e coverage_status=mapped; a execução local sem emissão mediu 100% de cobertura. O evidence-verifier ainda reemitirá o resultado oficial da gate.","prev":"68645eb4e2aea2aa16439e859c1eb995553dc771fb4f5380b97c62c06a5d964e"}
    29: {"ref":"notes:11","status":"fixed","closed_in":"v1","summary":"Corrigida na v1 por os 10 mapas reais e coverage_status=mapped; a execução local sem emissão mediu 100% de cobertura. O evidence-verifier ainda reemitirá o resultado oficial da gate.","prev":"da1fb46bc1bc27238cfec27d64c73b210ab9461a3b7b8c0a1c5b9e80d4db7b47"}
    30: {"ref":"notes:12","status":"fixed","closed_in":"v1","summary":"Corrigida na v1 por os 10 mapas reais e coverage_status=mapped; a execução local sem emissão mediu 100% de cobertura. O evidence-verifier ainda reemitirá o resultado oficial da gate.","prev":"3f8894420c28ba2dbb2712397d806878b3071142b7896c85ae94f32ff593af57"}
    31: {"ref":"notes:13","status":"fixed","closed_in":"v1","summary":"Corrigida na v1 por os 10 mapas reais e coverage_status=mapped; a execução local sem emissão mediu 100% de cobertura. O evidence-verifier ainda reemitirá o resultado oficial da gate.","prev":"4b360980bd31b2919a19cfc45c25baa9a09009620c280e26fdb783ec750ccffe"}
    32: {"ref":"notes:14","status":"fixed","closed_in":"v1","summary":"Corrigida na v1 por os 10 mapas reais e coverage_status=mapped; a execução local sem emissão mediu 100% de cobertura. O evidence-verifier ainda reemitirá o resultado oficial da gate.","prev":"f0c1d7fa23fb6f2e99b3c3fdd7f38978999a99245c73a6a8ddcc0855a63b9622"}
    33: {"ref":"notes:15","status":"fixed","closed_in":"v1","summary":"Corrigida na v1 por os 10 mapas reais e coverage_status=mapped; a execução local sem emissão mediu 100% de cobertura. O evidence-verifier ainda reemitirá o resultado oficial da gate.","prev":"618939abc2c89dd44fb3a1a3ffa0891b0037ce13398d70b88e54a5f6bf1aaf47"}
    34: {"ref":"notes:16","status":"fixed","closed_in":"v1","summary":"Corrigida na v1 por os 10 mapas reais e coverage_status=mapped; a execução local sem emissão mediu 100% de cobertura. O evidence-verifier ainda reemitirá o resultado oficial da gate.","prev":"1d5be7eac63599aa115ecef04024623486d1bc30b76325b973ec00d9f4c6813f"}
    35: {"ref":"notes:17","status":"fixed","closed_in":"v1","summary":"Corrigida na v1 por a consolidação completa dos catálogos e o manifest; a execução local sem emissão mediu zero violações de schema. O evidence-verifier ainda reemitirá o resultado oficial da gate.","prev":"b3003fd1572c42f05d99673c344d97ee1d8571f3e05ecfbae1cea634effc10b3"}
    36: {"ref":"notes:18","status":"fixed","closed_in":"v1","summary":"Corrigida na v1 por a consolidação completa dos catálogos e o manifest; a execução local sem emissão mediu zero violações de schema. O evidence-verifier ainda reemitirá o resultado oficial da gate.","prev":"537e392b13585fe31eb0589dd88be790206a6573e00fd962a740e2bf0ee3d942"}
    37: {"ref":"notes:19","status":"fixed","closed_in":"v1","summary":"Corrigida na v1 por a consolidação completa dos catálogos e o manifest; a execução local sem emissão mediu zero violações de schema. O evidence-verifier ainda reemitirá o resultado oficial da gate.","prev":"96b8e6e4c5d88a2c5b19b1af347bc4f2b49d29dd7b4c3411c5d2c0923822090d"}
    38: {"ref": "notes:1", "status": "fixed", "closed_in": "v1", "summary": "Verificação independente: abreviação evidence:geovation removida; o guia e todas as evidências Geovation resolvem no HEAD declarado.", "prev": "c272e0372dd9a24cfef80645ba2abeda06f1934f1b35eb85697b00380d3489e9"}
````


## Ledger/notas — state/owner-decisions.jsonl

**FONTE INTEGRAL:** `/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/baseline-v1/cell/state/owner-decisions.jsonl`  
**SHA-256:** `cf2b104d3df0c7322f595ae0a85618643d0f7845ce430f95968b7af4052cdee3`  
Prefixos `linha:` acrescentados; nenhuma linha da fonte foi omitida.

````json
     1: {"name":"final-round-budget","status":"open","blocks":["acceptance-record","round-record"],"version":"0.7.2","summary":"Confirm or replace the hypothesis of one production round, one independent review and one correction review before the stop."}
     2: {"name":"reviewer-family","status":"open","blocks":["independent-review","round-record"],"version":"0.7.2","summary":"Choose whether the independent reviewer remains S/high with weak same-family separation or uses an external family without changing the requested Sabia production team."}
     3: {"name":"production-exclusions","status":"open","blocks":["library-inventory","evidence-results","review-result"],"version":"0.7.2","summary":"Accept or reject every proposed exclusion of an otherwise eligible library; automatic worktree deduplication needs no owner exception."}
     4: {"name":"reviewer-family","status":"decided","blocks":["independent-review","round-record"],"version":"0.7.2","summary":"Production remains S/high. To avoid the authors family, the planned independent reviewer is D/high (deepseek-v4-pro), another family; no review was executed.","covers":[],"prev":"4d718ada722051907ccc9a0046aca6f13aeb00c4c0543ee62c771793943599a0"}
````


## Ledger/notas — state/round-record.jsonl

**FONTE INTEGRAL:** `/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/baseline-v1/cell/state/round-record.jsonl`  
**SHA-256:** `7ddda48ec660299112795b9507e4ee24472aa9b76e72aa2391958a402f9bf248`  
Prefixos `linha:` acrescentados; nenhuma linha da fonte foi omitida.

````json
     1: {"method_version":"0.7.2","round":"v1","models":[{"role":"inventory-cartographer","model":"family S/high"}],"summary":"Produced the deduplicated v1 library inventory and inventory-local schema and citation checks; map coverage remains pending.","kind":"production"}
     2: {"method_version":"0.7.2","round":"v1","models":[{"role":"inventory-cartographer","model":"family S/high"},{"role":"library-mapper:ent_geovation_sai_geovation","model":"family S/high"},{"role":"library-mapper:ent_itp","model":"family S/high"},{"role":"library-mapper:itp","model":"family S/high"},{"role":"library-mapper:itp-external","model":"family S/high"},{"role":"library-mapper:pyitp","model":"family S/high"},{"role":"library-mapper:sai_itp","model":"family S/high"},{"role":"library-mapper:templates","model":"family S/high"},{"role":"library-mapper:tupi","model":"family S/high"},{"role":"library-mapper:uitp_indexer","model":"family S/high"},{"role":"library-mapper:xtplib_c","model":"family S/high"},{"role":"dependency-analyst","model":"family S/high"},{"role":"evidence-verifier","model":"family S/high"},{"role":"integrator","model":"family S/high"}],"summary":"Produced and integrated all ten v1 maps and guides, consolidated 1755 APIs and 101 states, generated 27-node/99-edge diagrams, and measured local schema/coverage/diagram pass; notes:1 remains open and official verifier/dependency reruns remain pending.","kind":"production","crew":14,"family_map_commitment":"d83f4ba35b8c5a3c214c09f9da96b046fb1f651735e5045226b082816feebbb6","prev":"c8c8b4f3be3dd99c739989e87c6af011d72128ffae97eeb1ac8998bbcfeba50b"}
````


## Assembly manifest da execução — integral

**FONTE INTEGRAL, JSON RESSERIALIZADO SEM ALTERAR DADOS:** `/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/baseline-v1/map/assembly-manifest.json`  
**SHA-256 do arquivo original:** `651e636eeb84024a226e223cc2c8e7967ea82cd6384a123fc9aa019978a241d0`  
A whitespace foi compactada para caber no dossiê; nenhum membro, valor ou ordem de array foi removido. Use JSON Pointer para localização.

````json
{"contract_version":"1","version":"v1","topological_order":["owner-decisions","library-inventory","inventory-report","library-maps","library-map-guides","public-api-catalog","state-ownership-analysis","dependency-graph","architecture-diagrams","consolidated-map","evidence-report","evidence-guide","evidence-results","assembly-manifest","independent-review","open-notes","notes-status","review-result","acceptance-record"],"entries":[{"artifact":"library-inventory","path":"inventario/bibliotecas.json","position_key":"v1:library-inventory","inputs":[{"path":"02-canon.json","sha256":"5f659c20cb085231e6400b15f1ec51a65e03543f4924110fd0a02aeeeb99cead"},{"path":"05-contracts/library-inventory.schema.json","sha256":"f841a0f9e7c53950541b78cf91aad6d6198d851c11dcfcc00970037a9bfb24cb"},{"path":"state/owner-decisions.jsonl","sha256":"cf2b104d3df0c7322f595ae0a85618643d0f7845ce430f95968b7af4052cdee3"}],"output_sha256":"eefe69eb6e31be9e1b12451052f177c427df6b61e6bb49c7fdbf86d71b470ebd","status":"stale"},{"artifact":"inventory-report","path":"inventario/README.md","position_key":"v1:inventory-report","inputs":[{"path":"../mapeamento/v1/inventario/bibliotecas.json","sha256":"eefe69eb6e31be9e1b12451052f177c427df6b61e6bb49c7fdbf86d71b470ebd"},{"path":"02-canon.json","sha256":"5f659c20cb085231e6400b15f1ec51a65e03543f4924110fd0a02aeeeb99cead"}],"output_sha256":"d34bf2834f8f5f00dfe46bb96a090316ff60447265c07f88c895cc5b4c2fa3b8","status":"stale"},{"artifact":"library-maps","path":"bibliotecas/ent_geovation_sai_geovation.map.json","position_key":"v1:ent_geovation_sai_geovation:map","inputs":[{"path":"../mapeamento/v1/inventario/bibliotecas.json","sha256":"eefe69eb6e31be9e1b12451052f177c427df6b61e6bb49c7fdbf86d71b470ebd"},{"path":"02-canon.json","sha256":"5f659c20cb085231e6400b15f1ec51a65e03543f4924110fd0a02aeeeb99cead"},{"path":"05-contracts/library-map.schema.json","sha256":"5587e1a0bf30fefa508ebae4ff62ed523ac70388a29564e44665db6948165972"}],"output_sha256":"4f1d68836c93b68240630f0710b2b73c0275ec2ccdb2e91819e9b4cb88ffd905","status":"stale"},{"artifact":"library-maps","path":"bibliotecas/ent_itp.map.json","position_key":"v1:ent_itp:map","inputs":[{"path":"../mapeamento/v1/inventario/bibliotecas.json","sha256":"eefe69eb6e31be9e1b12451052f177c427df6b61e6bb49c7fdbf86d71b470ebd"},{"path":"02-canon.json","sha256":"5f659c20cb085231e6400b15f1ec51a65e03543f4924110fd0a02aeeeb99cead"},{"path":"05-contracts/library-map.schema.json","sha256":"5587e1a0bf30fefa508ebae4ff62ed523ac70388a29564e44665db6948165972"}],"output_sha256":"f3cece30680a24fdaa5fba1a70cf3dcbc09052d28c55be8d516515b99f3ae5dd","status":"stale"},{"artifact":"library-maps","path":"bibliotecas/itp-external.map.json","position_key":"v1:itp-external:map","inputs":[{"path":"../mapeamento/v1/inventario/bibliotecas.json","sha256":"eefe69eb6e31be9e1b12451052f177c427df6b61e6bb49c7fdbf86d71b470ebd"},{"path":"02-canon.json","sha256":"5f659c20cb085231e6400b15f1ec51a65e03543f4924110fd0a02aeeeb99cead"},{"path":"05-contracts/library-map.schema.json","sha256":"5587e1a0bf30fefa508ebae4ff62ed523ac70388a29564e44665db6948165972"}],"output_sha256":"1ba29a11df184e216c977ca64a231611ec7ad5a93dd4741558b60a7d63fe356e","status":"stale"},{"artifact":"library-maps","path":"bibliotecas/itp.map.json","position_key":"v1:itp:map","inputs":[{"path":"../mapeamento/v1/inventario/bibliotecas.json","sha256":"eefe69eb6e31be9e1b12451052f177c427df6b61e6bb49c7fdbf86d71b470ebd"},{"path":"02-canon.json","sha256":"5f659c20cb085231e6400b15f1ec51a65e03543f4924110fd0a02aeeeb99cead"},{"path":"05-contracts/library-map.schema.json","sha256":"5587e1a0bf30fefa508ebae4ff62ed523ac70388a29564e44665db6948165972"}],"output_sha256":"d3e6772d296db0c84b9a732f2eb8272aa993c51147d550f8fb58587bce1600c2","status":"stale"},{"artifact":"library-maps","path":"bibliotecas/pyitp.map.json","position_key":"v1:pyitp:map","inputs":[{"path":"../mapeamento/v1/inventario/bibliotecas.json","sha256":"eefe69eb6e31be9e1b12451052f177c427df6b61e6bb49c7fdbf86d71b470ebd"},{"path":"02-canon.json","sha256":"5f659c20cb085231e6400b15f1ec51a65e03543f4924110fd0a02aeeeb99cead"},{"path":"05-contracts/library-map.schema.json","sha256":"5587e1a0bf30fefa508ebae4ff62ed523ac70388a29564e44665db6948165972"}],"output_sha256":"7ff3e8693fd5e295724e4c1f5d45fb0f8ea8468e5a54122fffc21738d1cd18d7","status":"stale"},{"artifact":"library-maps","path":"bibliotecas/sai_itp.map.json","position_key":"v1:sai_itp:map","inputs":[{"path":"../mapeamento/v1/inventario/bibliotecas.json","sha256":"eefe69eb6e31be9e1b12451052f177c427df6b61e6bb49c7fdbf86d71b470ebd"},{"path":"02-canon.json","sha256":"5f659c20cb085231e6400b15f1ec51a65e03543f4924110fd0a02aeeeb99cead"},{"path":"05-contracts/library-map.schema.json","sha256":"5587e1a0bf30fefa508ebae4ff62ed523ac70388a29564e44665db6948165972"}],"output_sha256":"c996c6874d4c99abe6c7982a2e3a58359a294e4419ad3b5bd08d77d6badde260","status":"stale"},{"artifact":"library-maps","path":"bibliotecas/templates.map.json","position_key":"v1:templates:map","inputs":[{"path":"../mapeamento/v1/inventario/bibliotecas.json","sha256":"eefe69eb6e31be9e1b12451052f177c427df6b61e6bb49c7fdbf86d71b470ebd"},{"path":"02-canon.json","sha256":"5f659c20cb085231e6400b15f1ec51a65e03543f4924110fd0a02aeeeb99cead"},{"path":"05-contracts/library-map.schema.json","sha256":"5587e1a0bf30fefa508ebae4ff62ed523ac70388a29564e44665db6948165972"}],"output_sha256":"c728f53618157aec89b6e43e253e66f3bb0f85fe805620c5ef6b3d3ec30c6067","status":"stale"},{"artifact":"library-maps","path":"bibliotecas/tupi.map.json","position_key":"v1:tupi:map","inputs":[{"path":"../mapeamento/v1/inventario/bibliotecas.json","sha256":"eefe69eb6e31be9e1b12451052f177c427df6b61e6bb49c7fdbf86d71b470ebd"},{"path":"02-canon.json","sha256":"5f659c20cb085231e6400b15f1ec51a65e03543f4924110fd0a02aeeeb99cead"},{"path":"05-contracts/library-map.schema.json","sha256":"5587e1a0bf30fefa508ebae4ff62ed523ac70388a29564e44665db6948165972"}],"output_sha256":"218c633726a069f6826c1856338fc0831b79d4daf7d6ccae417193051af040b5","status":"stale"},{"artifact":"library-maps","path":"bibliotecas/uitp_indexer.map.json","position_key":"v1:uitp_indexer:map","inputs":[{"path":"../mapeamento/v1/inventario/bibliotecas.json","sha256":"eefe69eb6e31be9e1b12451052f177c427df6b61e6bb49c7fdbf86d71b470ebd"},{"path":"02-canon.json","sha256":"5f659c20cb085231e6400b15f1ec51a65e03543f4924110fd0a02aeeeb99cead"},{"path":"05-contracts/library-map.schema.json","sha256":"5587e1a0bf30fefa508ebae4ff62ed523ac70388a29564e44665db6948165972"}],"output_sha256":"e34a5757f30a0210af4a411a5426f657641a6275c6268d980c6765699e082fd6","status":"stale"},{"artifact":"library-maps","path":"bibliotecas/xtplib_c.map.json","position_key":"v1:xtplib_c:map","inputs":[{"path":"../mapeamento/v1/inventario/bibliotecas.json","sha256":"eefe69eb6e31be9e1b12451052f177c427df6b61e6bb49c7fdbf86d71b470ebd"},{"path":"02-canon.json","sha256":"5f659c20cb085231e6400b15f1ec51a65e03543f4924110fd0a02aeeeb99cead"},{"path":"05-contracts/library-map.schema.json","sha256":"5587e1a0bf30fefa508ebae4ff62ed523ac70388a29564e44665db6948165972"}],"output_sha256":"ce5d0c27ce0f430b19bd59455db4e324e716955b1bc451ab630d727daf91f4de","status":"stale"},{"artifact":"library-map-guides","path":"bibliotecas/ent_geovation_sai_geovation.md","position_key":"v1:ent_geovation_sai_geovation:guide","inputs":[{"path":"../mapeamento/v1/bibliotecas/ent_geovation_sai_geovation.map.json","sha256":"4f1d68836c93b68240630f0710b2b73c0275ec2ccdb2e91819e9b4cb88ffd905"},{"path":"../mapeamento/v1/bibliotecas/ent_itp.map.json","sha256":"f3cece30680a24fdaa5fba1a70cf3dcbc09052d28c55be8d516515b99f3ae5dd"},{"path":"../mapeamento/v1/bibliotecas/itp-external.map.json","sha256":"1ba29a11df184e216c977ca64a231611ec7ad5a93dd4741558b60a7d63fe356e"},{"path":"../mapeamento/v1/bibliotecas/itp.map.json","sha256":"d3e6772d296db0c84b9a732f2eb8272aa993c51147d550f8fb58587bce1600c2"},{"path":"../mapeamento/v1/bibliotecas/pyitp.map.json","sha256":"7ff3e8693fd5e295724e4c1f5d45fb0f8ea8468e5a54122fffc21738d1cd18d7"},{"path":"../mapeamento/v1/bibliotecas/sai_itp.map.json","sha256":"c996c6874d4c99abe6c7982a2e3a58359a294e4419ad3b5bd08d77d6badde260"},{"path":"../mapeamento/v1/bibliotecas/templates.map.json","sha256":"c728f53618157aec89b6e43e253e66f3bb0f85fe805620c5ef6b3d3ec30c6067"},{"path":"../mapeamento/v1/bibliotecas/tupi.map.json","sha256":"218c633726a069f6826c1856338fc0831b79d4daf7d6ccae417193051af040b5"},{"path":"../mapeamento/v1/bibliotecas/uitp_indexer.map.json","sha256":"e34a5757f30a0210af4a411a5426f657641a6275c6268d980c6765699e082fd6"},{"path":"../mapeamento/v1/bibliotecas/xtplib_c.map.json","sha256":"ce5d0c27ce0f430b19bd59455db4e324e716955b1bc451ab630d727daf91f4de"},{"path":"02-canon.json","sha256":"5f659c20cb085231e6400b15f1ec51a65e03543f4924110fd0a02aeeeb99cead"}],"output_sha256":"87703bbaccc35d48421687935292af549e1ba2f546406b7ac10436f60af40859","status":"stale"},{"artifact":"library-map-guides","path":"bibliotecas/ent_itp.md","position_key":"v1:ent_itp:guide","inputs":[{"path":"../mapeamento/v1/bibliotecas/ent_geovation_sai_geovation.map.json","sha256":"4f1d68836c93b68240630f0710b2b73c0275ec2ccdb2e91819e9b4cb88ffd905"},{"path":"../mapeamento/v1/bibliotecas/ent_itp.map.json","sha256":"f3cece30680a24fdaa5fba1a70cf3dcbc09052d28c55be8d516515b99f3ae5dd"},{"path":"../mapeamento/v1/bibliotecas/itp-external.map.json","sha256":"1ba29a11df184e216c977ca64a231611ec7ad5a93dd4741558b60a7d63fe356e"},{"path":"../mapeamento/v1/bibliotecas/itp.map.json","sha256":"d3e6772d296db0c84b9a732f2eb8272aa993c51147d550f8fb58587bce1600c2"},{"path":"../mapeamento/v1/bibliotecas/pyitp.map.json","sha256":"7ff3e8693fd5e295724e4c1f5d45fb0f8ea8468e5a54122fffc21738d1cd18d7"},{"path":"../mapeamento/v1/bibliotecas/sai_itp.map.json","sha256":"c996c6874d4c99abe6c7982a2e3a58359a294e4419ad3b5bd08d77d6badde260"},{"path":"../mapeamento/v1/bibliotecas/templates.map.json","sha256":"c728f53618157aec89b6e43e253e66f3bb0f85fe805620c5ef6b3d3ec30c6067"},{"path":"../mapeamento/v1/bibliotecas/tupi.map.json","sha256":"218c633726a069f6826c1856338fc0831b79d4daf7d6ccae417193051af040b5"},{"path":"../mapeamento/v1/bibliotecas/uitp_indexer.map.json","sha256":"e34a5757f30a0210af4a411a5426f657641a6275c6268d980c6765699e082fd6"},{"path":"../mapeamento/v1/bibliotecas/xtplib_c.map.json","sha256":"ce5d0c27ce0f430b19bd59455db4e324e716955b1bc451ab630d727daf91f4de"},{"path":"02-canon.json","sha256":"5f659c20cb085231e6400b15f1ec51a65e03543f4924110fd0a02aeeeb99cead"}],"output_sha256":"29b45c1fc9ddc02ced894a4286238ff87acdc75a4e1d0f8089015b77450cf49f","status":"stale"},{"artifact":"library-map-guides","path":"bibliotecas/itp-external.md","position_key":"v1:itp-external:guide","inputs":[{"path":"../mapeamento/v1/bibliotecas/ent_geovation_sai_geovation.map.json","sha256":"4f1d68836c93b68240630f0710b2b73c0275ec2ccdb2e91819e9b4cb88ffd905"},{"path":"../mapeamento/v1/bibliotecas/ent_itp.map.json","sha256":"f3cece30680a24fdaa5fba1a70cf3dcbc09052d28c55be8d516515b99f3ae5dd"},{"path":"../mapeamento/v1/bibliotecas/itp-external.map.json","sha256":"1ba29a11df184e216c977ca64a231611ec7ad5a93dd4741558b60a7d63fe356e"},{"path":"../mapeamento/v1/bibliotecas/itp.map.json","sha256":"d3e6772d296db0c84b9a732f2eb8272aa993c51147d550f8fb58587bce1600c2"},{"path":"../mapeamento/v1/bibliotecas/pyitp.map.json","sha256":"7ff3e8693fd5e295724e4c1f5d45fb0f8ea8468e5a54122fffc21738d1cd18d7"},{"path":"../mapeamento/v1/bibliotecas/sai_itp.map.json","sha256":"c996c6874d4c99abe6c7982a2e3a58359a294e4419ad3b5bd08d77d6badde260"},{"path":"../mapeamento/v1/bibliotecas/templates.map.json","sha256":"c728f53618157aec89b6e43e253e66f3bb0f85fe805620c5ef6b3d3ec30c6067"},{"path":"../mapeamento/v1/bibliotecas/tupi.map.json","sha256":"218c633726a069f6826c1856338fc0831b79d4daf7d6ccae417193051af040b5"},{"path":"../mapeamento/v1/bibliotecas/uitp_indexer.map.json","sha256":"e34a5757f30a0210af4a411a5426f657641a6275c6268d980c6765699e082fd6"},{"path":"../mapeamento/v1/bibliotecas/xtplib_c.map.json","sha256":"ce5d0c27ce0f430b19bd59455db4e324e716955b1bc451ab630d727daf91f4de"},{"path":"02-canon.json","sha256":"5f659c20cb085231e6400b15f1ec51a65e03543f4924110fd0a02aeeeb99cead"}],"output_sha256":"7f04b3f6de101f4f20288e223c9a85df3963973dc576e79fdc9580a0b51a312b","status":"stale"},{"artifact":"library-map-guides","path":"bibliotecas/itp.md","position_key":"v1:itp:guide","inputs":[{"path":"../mapeamento/v1/bibliotecas/ent_geovation_sai_geovation.map.json","sha256":"4f1d68836c93b68240630f0710b2b73c0275ec2ccdb2e91819e9b4cb88ffd905"},{"path":"../mapeamento/v1/bibliotecas/ent_itp.map.json","sha256":"f3cece30680a24fdaa5fba1a70cf3dcbc09052d28c55be8d516515b99f3ae5dd"},{"path":"../mapeamento/v1/bibliotecas/itp-external.map.json","sha256":"1ba29a11df184e216c977ca64a231611ec7ad5a93dd4741558b60a7d63fe356e"},{"path":"../mapeamento/v1/bibliotecas/itp.map.json","sha256":"d3e6772d296db0c84b9a732f2eb8272aa993c51147d550f8fb58587bce1600c2"},{"path":"../mapeamento/v1/bibliotecas/pyitp.map.json","sha256":"7ff3e8693fd5e295724e4c1f5d45fb0f8ea8468e5a54122fffc21738d1cd18d7"},{"path":"../mapeamento/v1/bibliotecas/sai_itp.map.json","sha256":"c996c6874d4c99abe6c7982a2e3a58359a294e4419ad3b5bd08d77d6badde260"},{"path":"../mapeamento/v1/bibliotecas/templates.map.json","sha256":"c728f53618157aec89b6e43e253e66f3bb0f85fe805620c5ef6b3d3ec30c6067"},{"path":"../mapeamento/v1/bibliotecas/tupi.map.json","sha256":"218c633726a069f6826c1856338fc0831b79d4daf7d6ccae417193051af040b5"},{"path":"../mapeamento/v1/bibliotecas/uitp_indexer.map.json","sha256":"e34a5757f30a0210af4a411a5426f657641a6275c6268d980c6765699e082fd6"},{"path":"../mapeamento/v1/bibliotecas/xtplib_c.map.json","sha256":"ce5d0c27ce0f430b19bd59455db4e324e716955b1bc451ab630d727daf91f4de"},{"path":"02-canon.json","sha256":"5f659c20cb085231e6400b15f1ec51a65e03543f4924110fd0a02aeeeb99cead"}],"output_sha256":"aecffa9c75a2cfcd29b07e5f09225ec52a3d63f9849ebe11b99a91a08ec2b1c7","status":"stale"},{"artifact":"library-map-guides","path":"bibliotecas/pyitp.md","position_key":"v1:pyitp:guide","inputs":[{"path":"../mapeamento/v1/bibliotecas/ent_geovation_sai_geovation.map.json","sha256":"4f1d68836c93b68240630f0710b2b73c0275ec2ccdb2e91819e9b4cb88ffd905"},{"path":"../mapeamento/v1/bibliotecas/ent_itp.map.json","sha256":"f3cece30680a24fdaa5fba1a70cf3dcbc09052d28c55be8d516515b99f3ae5dd"},{"path":"../mapeamento/v1/bibliotecas/itp-external.map.json","sha256":"1ba29a11df184e216c977ca64a231611ec7ad5a93dd4741558b60a7d63fe356e"},{"path":"../mapeamento/v1/bibliotecas/itp.map.json","sha256":"d3e6772d296db0c84b9a732f2eb8272aa993c51147d550f8fb58587bce1600c2"},{"path":"../mapeamento/v1/bibliotecas/pyitp.map.json","sha256":"7ff3e8693fd5e295724e4c1f5d45fb0f8ea8468e5a54122fffc21738d1cd18d7"},{"path":"../mapeamento/v1/bibliotecas/sai_itp.map.json","sha256":"c996c6874d4c99abe6c7982a2e3a58359a294e4419ad3b5bd08d77d6badde260"},{"path":"../mapeamento/v1/bibliotecas/templates.map.json","sha256":"c728f53618157aec89b6e43e253e66f3bb0f85fe805620c5ef6b3d3ec30c6067"},{"path":"../mapeamento/v1/bibliotecas/tupi.map.json","sha256":"218c633726a069f6826c1856338fc0831b79d4daf7d6ccae417193051af040b5"},{"path":"../mapeamento/v1/bibliotecas/uitp_indexer.map.json","sha256":"e34a5757f30a0210af4a411a5426f657641a6275c6268d980c6765699e082fd6"},{"path":"../mapeamento/v1/bibliotecas/xtplib_c.map.json","sha256":"ce5d0c27ce0f430b19bd59455db4e324e716955b1bc451ab630d727daf91f4de"},{"path":"02-canon.json","sha256":"5f659c20cb085231e6400b15f1ec51a65e03543f4924110fd0a02aeeeb99cead"}],"output_sha256":"ee756ba5d38a29343a080192a49eaf81767b5e8fea1eabb24ac7d80b9360242e","status":"stale"},{"artifact":"library-map-guides","path":"bibliotecas/sai_itp.md","position_key":"v1:sai_itp:guide","inputs":[{"path":"../mapeamento/v1/bibliotecas/ent_geovation_sai_geovation.map.json","sha256":"4f1d68836c93b68240630f0710b2b73c0275ec2ccdb2e91819e9b4cb88ffd905"},{"path":"../mapeamento/v1/bibliotecas/ent_itp.map.json","sha256":"f3cece30680a24fdaa5fba1a70cf3dcbc09052d28c55be8d516515b99f3ae5dd"},{"path":"../mapeamento/v1/bibliotecas/itp-external.map.json","sha256":"1ba29a11df184e216c977ca64a231611ec7ad5a93dd4741558b60a7d63fe356e"},{"path":"../mapeamento/v1/bibliotecas/itp.map.json","sha256":"d3e6772d296db0c84b9a732f2eb8272aa993c51147d550f8fb58587bce1600c2"},{"path":"../mapeamento/v1/bibliotecas/pyitp.map.json","sha256":"7ff3e8693fd5e295724e4c1f5d45fb0f8ea8468e5a54122fffc21738d1cd18d7"},{"path":"../mapeamento/v1/bibliotecas/sai_itp.map.json","sha256":"c996c6874d4c99abe6c7982a2e3a58359a294e4419ad3b5bd08d77d6badde260"},{"path":"../mapeamento/v1/bibliotecas/templates.map.json","sha256":"c728f53618157aec89b6e43e253e66f3bb0f85fe805620c5ef6b3d3ec30c6067"},{"path":"../mapeamento/v1/bibliotecas/tupi.map.json","sha256":"218c633726a069f6826c1856338fc0831b79d4daf7d6ccae417193051af040b5"},{"path":"../mapeamento/v1/bibliotecas/uitp_indexer.map.json","sha256":"e34a5757f30a0210af4a411a5426f657641a6275c6268d980c6765699e082fd6"},{"path":"../mapeamento/v1/bibliotecas/xtplib_c.map.json","sha256":"ce5d0c27ce0f430b19bd59455db4e324e716955b1bc451ab630d727daf91f4de"},{"path":"02-canon.json","sha256":"5f659c20cb085231e6400b15f1ec51a65e03543f4924110fd0a02aeeeb99cead"}],"output_sha256":"bf484beab7f14541157528fe7514c7f73a958b1425d8f4c9f46cb86417fe207c","status":"stale"},{"artifact":"library-map-guides","path":"bibliotecas/templates.md","position_key":"v1:templates:guide","inputs":[{"path":"../mapeamento/v1/bibliotecas/ent_geovation_sai_geovation.map.json","sha256":"4f1d68836c93b68240630f0710b2b73c0275ec2ccdb2e91819e9b4cb88ffd905"},{"path":"../mapeamento/v1/bibliotecas/ent_itp.map.json","sha256":"f3cece30680a24fdaa5fba1a70cf3dcbc09052d28c55be8d516515b99f3ae5dd"},{"path":"../mapeamento/v1/bibliotecas/itp-external.map.json","sha256":"1ba29a11df184e216c977ca64a231611ec7ad5a93dd4741558b60a7d63fe356e"},{"path":"../mapeamento/v1/bibliotecas/itp.map.json","sha256":"d3e6772d296db0c84b9a732f2eb8272aa993c51147d550f8fb58587bce1600c2"},{"path":"../mapeamento/v1/bibliotecas/pyitp.map.json","sha256":"7ff3e8693fd5e295724e4c1f5d45fb0f8ea8468e5a54122fffc21738d1cd18d7"},{"path":"../mapeamento/v1/bibliotecas/sai_itp.map.json","sha256":"c996c6874d4c99abe6c7982a2e3a58359a294e4419ad3b5bd08d77d6badde260"},{"path":"../mapeamento/v1/bibliotecas/templates.map.json","sha256":"c728f53618157aec89b6e43e253e66f3bb0f85fe805620c5ef6b3d3ec30c6067"},{"path":"../mapeamento/v1/bibliotecas/tupi.map.json","sha256":"218c633726a069f6826c1856338fc0831b79d4daf7d6ccae417193051af040b5"},{"path":"../mapeamento/v1/bibliotecas/uitp_indexer.map.json","sha256":"e34a5757f30a0210af4a411a5426f657641a6275c6268d980c6765699e082fd6"},{"path":"../mapeamento/v1/bibliotecas/xtplib_c.map.json","sha256":"ce5d0c27ce0f430b19bd59455db4e324e716955b1bc451ab630d727daf91f4de"},{"path":"02-canon.json","sha256":"5f659c20cb085231e6400b15f1ec51a65e03543f4924110fd0a02aeeeb99cead"}],"output_sha256":"bde8ce173d131e10915c7fbde4f335e3e2957e99002565fb5d5425532fe06260","status":"stale"},{"artifact":"library-map-guides","path":"bibliotecas/tupi.md","position_key":"v1:tupi:guide","inputs":[{"path":"../mapeamento/v1/bibliotecas/ent_geovation_sai_geovation.map.json","sha256":"4f1d68836c93b68240630f0710b2b73c0275ec2ccdb2e91819e9b4cb88ffd905"},{"path":"../mapeamento/v1/bibliotecas/ent_itp.map.json","sha256":"f3cece30680a24fdaa5fba1a70cf3dcbc09052d28c55be8d516515b99f3ae5dd"},{"path":"../mapeamento/v1/bibliotecas/itp-external.map.json","sha256":"1ba29a11df184e216c977ca64a231611ec7ad5a93dd4741558b60a7d63fe356e"},{"path":"../mapeamento/v1/bibliotecas/itp.map.json","sha256":"d3e6772d296db0c84b9a732f2eb8272aa993c51147d550f8fb58587bce1600c2"},{"path":"../mapeamento/v1/bibliotecas/pyitp.map.json","sha256":"7ff3e8693fd5e295724e4c1f5d45fb0f8ea8468e5a54122fffc21738d1cd18d7"},{"path":"../mapeamento/v1/bibliotecas/sai_itp.map.json","sha256":"c996c6874d4c99abe6c7982a2e3a58359a294e4419ad3b5bd08d77d6badde260"},{"path":"../mapeamento/v1/bibliotecas/templates.map.json","sha256":"c728f53618157aec89b6e43e253e66f3bb0f85fe805620c5ef6b3d3ec30c6067"},{"path":"../mapeamento/v1/bibliotecas/tupi.map.json","sha256":"218c633726a069f6826c1856338fc0831b79d4daf7d6ccae417193051af040b5"},{"path":"../mapeamento/v1/bibliotecas/uitp_indexer.map.json","sha256":"e34a5757f30a0210af4a411a5426f657641a6275c6268d980c6765699e082fd6"},{"path":"../mapeamento/v1/bibliotecas/xtplib_c.map.json","sha256":"ce5d0c27ce0f430b19bd59455db4e324e716955b1bc451ab630d727daf91f4de"},{"path":"02-canon.json","sha256":"5f659c20cb085231e6400b15f1ec51a65e03543f4924110fd0a02aeeeb99cead"}],"output_sha256":"49a7291221b68f124f713a185ad0c3938d77ecd3e12cbd3efd307d008bf7a5c9","status":"stale"},{"artifact":"library-map-guides","path":"bibliotecas/uitp_indexer.md","position_key":"v1:uitp_indexer:guide","inputs":[{"path":"../mapeamento/v1/bibliotecas/ent_geovation_sai_geovation.map.json","sha256":"4f1d68836c93b68240630f0710b2b73c0275ec2ccdb2e91819e9b4cb88ffd905"},{"path":"../mapeamento/v1/bibliotecas/ent_itp.map.json","sha256":"f3cece30680a24fdaa5fba1a70cf3dcbc09052d28c55be8d516515b99f3ae5dd"},{"path":"../mapeamento/v1/bibliotecas/itp-external.map.json","sha256":"1ba29a11df184e216c977ca64a231611ec7ad5a93dd4741558b60a7d63fe356e"},{"path":"../mapeamento/v1/bibliotecas/itp.map.json","sha256":"d3e6772d296db0c84b9a732f2eb8272aa993c51147d550f8fb58587bce1600c2"},{"path":"../mapeamento/v1/bibliotecas/pyitp.map.json","sha256":"7ff3e8693fd5e295724e4c1f5d45fb0f8ea8468e5a54122fffc21738d1cd18d7"},{"path":"../mapeamento/v1/bibliotecas/sai_itp.map.json","sha256":"c996c6874d4c99abe6c7982a2e3a58359a294e4419ad3b5bd08d77d6badde260"},{"path":"../mapeamento/v1/bibliotecas/templates.map.json","sha256":"c728f53618157aec89b6e43e253e66f3bb0f85fe805620c5ef6b3d3ec30c6067"},{"path":"../mapeamento/v1/bibliotecas/tupi.map.json","sha256":"218c633726a069f6826c1856338fc0831b79d4daf7d6ccae417193051af040b5"},{"path":"../mapeamento/v1/bibliotecas/uitp_indexer.map.json","sha256":"e34a5757f30a0210af4a411a5426f657641a6275c6268d980c6765699e082fd6"},{"path":"../mapeamento/v1/bibliotecas/xtplib_c.map.json","sha256":"ce5d0c27ce0f430b19bd59455db4e324e716955b1bc451ab630d727daf91f4de"},{"path":"02-canon.json","sha256":"5f659c20cb085231e6400b15f1ec51a65e03543f4924110fd0a02aeeeb99cead"}],"output_sha256":"bf3e1326a0d73dccec086d821afea44963c047d536666da7e6d6e92948aff185","status":"stale"},{"artifact":"library-map-guides","path":"bibliotecas/xtplib_c.md","position_key":"v1:xtplib_c:guide","inputs":[{"path":"../mapeamento/v1/bibliotecas/ent_geovation_sai_geovation.map.json","sha256":"4f1d68836c93b68240630f0710b2b73c0275ec2ccdb2e91819e9b4cb88ffd905"},{"path":"../mapeamento/v1/bibliotecas/ent_itp.map.json","sha256":"f3cece30680a24fdaa5fba1a70cf3dcbc09052d28c55be8d516515b99f3ae5dd"},{"path":"../mapeamento/v1/bibliotecas/itp-external.map.json","sha256":"1ba29a11df184e216c977ca64a231611ec7ad5a93dd4741558b60a7d63fe356e"},{"path":"../mapeamento/v1/bibliotecas/itp.map.json","sha256":"d3e6772d296db0c84b9a732f2eb8272aa993c51147d550f8fb58587bce1600c2"},{"path":"../mapeamento/v1/bibliotecas/pyitp.map.json","sha256":"7ff3e8693fd5e295724e4c1f5d45fb0f8ea8468e5a54122fffc21738d1cd18d7"},{"path":"../mapeamento/v1/bibliotecas/sai_itp.map.json","sha256":"c996c6874d4c99abe6c7982a2e3a58359a294e4419ad3b5bd08d77d6badde260"},{"path":"../mapeamento/v1/bibliotecas/templates.map.json","sha256":"c728f53618157aec89b6e43e253e66f3bb0f85fe805620c5ef6b3d3ec30c6067"},{"path":"../mapeamento/v1/bibliotecas/tupi.map.json","sha256":"218c633726a069f6826c1856338fc0831b79d4daf7d6ccae417193051af040b5"},{"path":"../mapeamento/v1/bibliotecas/uitp_indexer.map.json","sha256":"e34a5757f30a0210af4a411a5426f657641a6275c6268d980c6765699e082fd6"},{"path":"../mapeamento/v1/bibliotecas/xtplib_c.map.json","sha256":"ce5d0c27ce0f430b19bd59455db4e324e716955b1bc451ab630d727daf91f4de"},{"path":"02-canon.json","sha256":"5f659c20cb085231e6400b15f1ec51a65e03543f4924110fd0a02aeeeb99cead"}],"output_sha256":"139564adbe22d0114caace37987afaa6163b69edf755bf36297b9b161b08cd49","status":"stale"},{"artifact":"public-api-catalog","path":"apis/public-apis.json","position_key":"v1:public-api-catalog","inputs":[{"path":"../mapeamento/v1/bibliotecas/ent_geovation_sai_geovation.map.json","sha256":"4f1d68836c93b68240630f0710b2b73c0275ec2ccdb2e91819e9b4cb88ffd905"},{"path":"../mapeamento/v1/bibliotecas/ent_itp.map.json","sha256":"f3cece30680a24fdaa5fba1a70cf3dcbc09052d28c55be8d516515b99f3ae5dd"},{"path":"../mapeamento/v1/bibliotecas/itp-external.map.json","sha256":"1ba29a11df184e216c977ca64a231611ec7ad5a93dd4741558b60a7d63fe356e"},{"path":"../mapeamento/v1/bibliotecas/itp.map.json","sha256":"d3e6772d296db0c84b9a732f2eb8272aa993c51147d550f8fb58587bce1600c2"},{"path":"../mapeamento/v1/bibliotecas/pyitp.map.json","sha256":"7ff3e8693fd5e295724e4c1f5d45fb0f8ea8468e5a54122fffc21738d1cd18d7"},{"path":"../mapeamento/v1/bibliotecas/sai_itp.map.json","sha256":"c996c6874d4c99abe6c7982a2e3a58359a294e4419ad3b5bd08d77d6badde260"},{"path":"../mapeamento/v1/bibliotecas/templates.map.json","sha256":"c728f53618157aec89b6e43e253e66f3bb0f85fe805620c5ef6b3d3ec30c6067"},{"path":"../mapeamento/v1/bibliotecas/tupi.map.json","sha256":"218c633726a069f6826c1856338fc0831b79d4daf7d6ccae417193051af040b5"},{"path":"../mapeamento/v1/bibliotecas/uitp_indexer.map.json","sha256":"e34a5757f30a0210af4a411a5426f657641a6275c6268d980c6765699e082fd6"},{"path":"../mapeamento/v1/bibliotecas/xtplib_c.map.json","sha256":"ce5d0c27ce0f430b19bd59455db4e324e716955b1bc451ab630d727daf91f4de"},{"path":"02-canon.json","sha256":"5f659c20cb085231e6400b15f1ec51a65e03543f4924110fd0a02aeeeb99cead"},{"path":"05-contracts/public-api-catalog.schema.json","sha256":"54c5073d5e3f0a19c5b7ab496665668b2fa5a0911c5c9844b265100e01f14f08"}],"output_sha256":"5d3cc4f62a368e3d8dc3456a1ee6a60d33fabf0984b01d0b57822ee9265bee14","status":"stale"},{"artifact":"state-ownership-analysis","path":"estado/state-ownership.json","position_key":"v1:state-ownership-analysis","inputs":[{"path":"../mapeamento/v1/bibliotecas/ent_geovation_sai_geovation.map.json","sha256":"4f1d68836c93b68240630f0710b2b73c0275ec2ccdb2e91819e9b4cb88ffd905"},{"path":"../mapeamento/v1/bibliotecas/ent_itp.map.json","sha256":"f3cece30680a24fdaa5fba1a70cf3dcbc09052d28c55be8d516515b99f3ae5dd"},{"path":"../mapeamento/v1/bibliotecas/itp-external.map.json","sha256":"1ba29a11df184e216c977ca64a231611ec7ad5a93dd4741558b60a7d63fe356e"},{"path":"../mapeamento/v1/bibliotecas/itp.map.json","sha256":"d3e6772d296db0c84b9a732f2eb8272aa993c51147d550f8fb58587bce1600c2"},{"path":"../mapeamento/v1/bibliotecas/pyitp.map.json","sha256":"7ff3e8693fd5e295724e4c1f5d45fb0f8ea8468e5a54122fffc21738d1cd18d7"},{"path":"../mapeamento/v1/bibliotecas/sai_itp.map.json","sha256":"c996c6874d4c99abe6c7982a2e3a58359a294e4419ad3b5bd08d77d6badde260"},{"path":"../mapeamento/v1/bibliotecas/templates.map.json","sha256":"c728f53618157aec89b6e43e253e66f3bb0f85fe805620c5ef6b3d3ec30c6067"},{"path":"../mapeamento/v1/bibliotecas/tupi.map.json","sha256":"218c633726a069f6826c1856338fc0831b79d4daf7d6ccae417193051af040b5"},{"path":"../mapeamento/v1/bibliotecas/uitp_indexer.map.json","sha256":"e34a5757f30a0210af4a411a5426f657641a6275c6268d980c6765699e082fd6"},{"path":"../mapeamento/v1/bibliotecas/xtplib_c.map.json","sha256":"ce5d0c27ce0f430b19bd59455db4e324e716955b1bc451ab630d727daf91f4de"},{"path":"02-canon.json","sha256":"5f659c20cb085231e6400b15f1ec51a65e03543f4924110fd0a02aeeeb99cead"},{"path":"05-contracts/state-ownership.schema.json","sha256":"12fc92f1f5f3aaccc096396ca2efffb9797e44070b8ab56e932a63f3a233352a"}],"output_sha256":"60de2d3130632f0c0943a9ef8bc464cb73607adf9fe9081c2e9070b96875937b","status":"stale"},{"artifact":"dependency-graph","path":"dependencias/dependency-graph.json","position_key":"v1:dependency-graph","inputs":[{"path":"../mapeamento/v1/apis/public-apis.json","sha256":"5d3cc4f62a368e3d8dc3456a1ee6a60d33fabf0984b01d0b57822ee9265bee14"},{"path":"../mapeamento/v1/bibliotecas/ent_geovation_sai_geovation.map.json","sha256":"4f1d68836c93b68240630f0710b2b73c0275ec2ccdb2e91819e9b4cb88ffd905"},{"path":"../mapeamento/v1/bibliotecas/ent_itp.map.json","sha256":"f3cece30680a24fdaa5fba1a70cf3dcbc09052d28c55be8d516515b99f3ae5dd"},{"path":"../mapeamento/v1/bibliotecas/itp-external.map.json","sha256":"1ba29a11df184e216c977ca64a231611ec7ad5a93dd4741558b60a7d63fe356e"},{"path":"../mapeamento/v1/bibliotecas/itp.map.json","sha256":"d3e6772d296db0c84b9a732f2eb8272aa993c51147d550f8fb58587bce1600c2"},{"path":"../mapeamento/v1/bibliotecas/pyitp.map.json","sha256":"7ff3e8693fd5e295724e4c1f5d45fb0f8ea8468e5a54122fffc21738d1cd18d7"},{"path":"../mapeamento/v1/bibliotecas/sai_itp.map.json","sha256":"c996c6874d4c99abe6c7982a2e3a58359a294e4419ad3b5bd08d77d6badde260"},{"path":"../mapeamento/v1/bibliotecas/templates.map.json","sha256":"c728f53618157aec89b6e43e253e66f3bb0f85fe805620c5ef6b3d3ec30c6067"},{"path":"../mapeamento/v1/bibliotecas/tupi.map.json","sha256":"218c633726a069f6826c1856338fc0831b79d4daf7d6ccae417193051af040b5"},{"path":"../mapeamento/v1/bibliotecas/uitp_indexer.map.json","sha256":"e34a5757f30a0210af4a411a5426f657641a6275c6268d980c6765699e082fd6"},{"path":"../mapeamento/v1/bibliotecas/xtplib_c.map.json","sha256":"ce5d0c27ce0f430b19bd59455db4e324e716955b1bc451ab630d727daf91f4de"},{"path":"../mapeamento/v1/inventario/bibliotecas.json","sha256":"eefe69eb6e31be9e1b12451052f177c427df6b61e6bb49c7fdbf86d71b470ebd"},{"path":"02-canon.json","sha256":"5f659c20cb085231e6400b15f1ec51a65e03543f4924110fd0a02aeeeb99cead"},{"path":"05-contracts/dependency-graph.schema.json","sha256":"62f684e62fb6a638dae8e4413c788692dc6528509db2aaf146ef87785ef026d8"}],"output_sha256":"1f30f1fd13e106ef6c378a7da4921451f21a59d2b46f0e64c98880ce9e0d9000","status":"stale"},{"artifact":"architecture-diagrams","path":"diagramas/camadas.mmd","position_key":"v1:camadas:mmd","inputs":[{"path":"../mapeamento/v1/bibliotecas/ent_geovation_sai_geovation.map.json","sha256":"4f1d68836c93b68240630f0710b2b73c0275ec2ccdb2e91819e9b4cb88ffd905"},{"path":"../mapeamento/v1/bibliotecas/ent_itp.map.json","sha256":"f3cece30680a24fdaa5fba1a70cf3dcbc09052d28c55be8d516515b99f3ae5dd"},{"path":"../mapeamento/v1/bibliotecas/itp-external.map.json","sha256":"1ba29a11df184e216c977ca64a231611ec7ad5a93dd4741558b60a7d63fe356e"},{"path":"../mapeamento/v1/bibliotecas/itp.map.json","sha256":"d3e6772d296db0c84b9a732f2eb8272aa993c51147d550f8fb58587bce1600c2"},{"path":"../mapeamento/v1/bibliotecas/pyitp.map.json","sha256":"7ff3e8693fd5e295724e4c1f5d45fb0f8ea8468e5a54122fffc21738d1cd18d7"},{"path":"../mapeamento/v1/bibliotecas/sai_itp.map.json","sha256":"c996c6874d4c99abe6c7982a2e3a58359a294e4419ad3b5bd08d77d6badde260"},{"path":"../mapeamento/v1/bibliotecas/templates.map.json","sha256":"c728f53618157aec89b6e43e253e66f3bb0f85fe805620c5ef6b3d3ec30c6067"},{"path":"../mapeamento/v1/bibliotecas/tupi.map.json","sha256":"218c633726a069f6826c1856338fc0831b79d4daf7d6ccae417193051af040b5"},{"path":"../mapeamento/v1/bibliotecas/uitp_indexer.map.json","sha256":"e34a5757f30a0210af4a411a5426f657641a6275c6268d980c6765699e082fd6"},{"path":"../mapeamento/v1/bibliotecas/xtplib_c.map.json","sha256":"ce5d0c27ce0f430b19bd59455db4e324e716955b1bc451ab630d727daf91f4de"},{"path":"../mapeamento/v1/dependencias/dependency-graph.json","sha256":"1f30f1fd13e106ef6c378a7da4921451f21a59d2b46f0e64c98880ce9e0d9000"},{"path":"02-canon.json","sha256":"5f659c20cb085231e6400b15f1ec51a65e03543f4924110fd0a02aeeeb99cead"}],"output_sha256":"7645f9d03811257fcb04cafc9c5a0bd026e88c2e24b2cf18c0a9106d1d7d48b4","status":"current"},{"artifact":"architecture-diagrams","path":"diagramas/dependencias.mmd","position_key":"v1:dependencias:mmd","inputs":[{"path":"../mapeamento/v1/bibliotecas/ent_geovation_sai_geovation.map.json","sha256":"4f1d68836c93b68240630f0710b2b73c0275ec2ccdb2e91819e9b4cb88ffd905"},{"path":"../mapeamento/v1/bibliotecas/ent_itp.map.json","sha256":"f3cece30680a24fdaa5fba1a70cf3dcbc09052d28c55be8d516515b99f3ae5dd"},{"path":"../mapeamento/v1/bibliotecas/itp-external.map.json","sha256":"1ba29a11df184e216c977ca64a231611ec7ad5a93dd4741558b60a7d63fe356e"},{"path":"../mapeamento/v1/bibliotecas/itp.map.json","sha256":"d3e6772d296db0c84b9a732f2eb8272aa993c51147d550f8fb58587bce1600c2"},{"path":"../mapeamento/v1/bibliotecas/pyitp.map.json","sha256":"7ff3e8693fd5e295724e4c1f5d45fb0f8ea8468e5a54122fffc21738d1cd18d7"},{"path":"../mapeamento/v1/bibliotecas/sai_itp.map.json","sha256":"c996c6874d4c99abe6c7982a2e3a58359a294e4419ad3b5bd08d77d6badde260"},{"path":"../mapeamento/v1/bibliotecas/templates.map.json","sha256":"c728f53618157aec89b6e43e253e66f3bb0f85fe805620c5ef6b3d3ec30c6067"},{"path":"../mapeamento/v1/bibliotecas/tupi.map.json","sha256":"218c633726a069f6826c1856338fc0831b79d4daf7d6ccae417193051af040b5"},{"path":"../mapeamento/v1/bibliotecas/uitp_indexer.map.json","sha256":"e34a5757f30a0210af4a411a5426f657641a6275c6268d980c6765699e082fd6"},{"path":"../mapeamento/v1/bibliotecas/xtplib_c.map.json","sha256":"ce5d0c27ce0f430b19bd59455db4e324e716955b1bc451ab630d727daf91f4de"},{"path":"../mapeamento/v1/dependencias/dependency-graph.json","sha256":"1f30f1fd13e106ef6c378a7da4921451f21a59d2b46f0e64c98880ce9e0d9000"},{"path":"02-canon.json","sha256":"5f659c20cb085231e6400b15f1ec51a65e03543f4924110fd0a02aeeeb99cead"}],"output_sha256":"89b97bc633e284b9d7e57ac3f3bb532f05aaa2b6041e0576b4d25b12d6da5ffd","status":"current"},{"artifact":"architecture-diagrams","path":"diagramas/camadas.svg","position_key":"v1:camadas:svg","inputs":[{"path":"../mapeamento/v1/bibliotecas/ent_geovation_sai_geovation.map.json","sha256":"4f1d68836c93b68240630f0710b2b73c0275ec2ccdb2e91819e9b4cb88ffd905"},{"path":"../mapeamento/v1/bibliotecas/ent_itp.map.json","sha256":"f3cece30680a24fdaa5fba1a70cf3dcbc09052d28c55be8d516515b99f3ae5dd"},{"path":"../mapeamento/v1/bibliotecas/itp-external.map.json","sha256":"1ba29a11df184e216c977ca64a231611ec7ad5a93dd4741558b60a7d63fe356e"},{"path":"../mapeamento/v1/bibliotecas/itp.map.json","sha256":"d3e6772d296db0c84b9a732f2eb8272aa993c51147d550f8fb58587bce1600c2"},{"path":"../mapeamento/v1/bibliotecas/pyitp.map.json","sha256":"7ff3e8693fd5e295724e4c1f5d45fb0f8ea8468e5a54122fffc21738d1cd18d7"},{"path":"../mapeamento/v1/bibliotecas/sai_itp.map.json","sha256":"c996c6874d4c99abe6c7982a2e3a58359a294e4419ad3b5bd08d77d6badde260"},{"path":"../mapeamento/v1/bibliotecas/templates.map.json","sha256":"c728f53618157aec89b6e43e253e66f3bb0f85fe805620c5ef6b3d3ec30c6067"},{"path":"../mapeamento/v1/bibliotecas/tupi.map.json","sha256":"218c633726a069f6826c1856338fc0831b79d4daf7d6ccae417193051af040b5"},{"path":"../mapeamento/v1/bibliotecas/uitp_indexer.map.json","sha256":"e34a5757f30a0210af4a411a5426f657641a6275c6268d980c6765699e082fd6"},{"path":"../mapeamento/v1/bibliotecas/xtplib_c.map.json","sha256":"ce5d0c27ce0f430b19bd59455db4e324e716955b1bc451ab630d727daf91f4de"},{"path":"../mapeamento/v1/dependencias/dependency-graph.json","sha256":"1f30f1fd13e106ef6c378a7da4921451f21a59d2b46f0e64c98880ce9e0d9000"},{"path":"02-canon.json","sha256":"5f659c20cb085231e6400b15f1ec51a65e03543f4924110fd0a02aeeeb99cead"}],"output_sha256":"bac0b34c67a2e0f5c878f23b17106e977343498db80594f3a1ff7af6abb28533","status":"current"},{"artifact":"architecture-diagrams","path":"diagramas/dependencias.svg","position_key":"v1:dependencias:svg","inputs":[{"path":"../mapeamento/v1/bibliotecas/ent_geovation_sai_geovation.map.json","sha256":"4f1d68836c93b68240630f0710b2b73c0275ec2ccdb2e91819e9b4cb88ffd905"},{"path":"../mapeamento/v1/bibliotecas/ent_itp.map.json","sha256":"f3cece30680a24fdaa5fba1a70cf3dcbc09052d28c55be8d516515b99f3ae5dd"},{"path":"../mapeamento/v1/bibliotecas/itp-external.map.json","sha256":"1ba29a11df184e216c977ca64a231611ec7ad5a93dd4741558b60a7d63fe356e"},{"path":"../mapeamento/v1/bibliotecas/itp.map.json","sha256":"d3e6772d296db0c84b9a732f2eb8272aa993c51147d550f8fb58587bce1600c2"},{"path":"../mapeamento/v1/bibliotecas/pyitp.map.json","sha256":"7ff3e8693fd5e295724e4c1f5d45fb0f8ea8468e5a54122fffc21738d1cd18d7"},{"path":"../mapeamento/v1/bibliotecas/sai_itp.map.json","sha256":"c996c6874d4c99abe6c7982a2e3a58359a294e4419ad3b5bd08d77d6badde260"},{"path":"../mapeamento/v1/bibliotecas/templates.map.json","sha256":"c728f53618157aec89b6e43e253e66f3bb0f85fe805620c5ef6b3d3ec30c6067"},{"path":"../mapeamento/v1/bibliotecas/tupi.map.json","sha256":"218c633726a069f6826c1856338fc0831b79d4daf7d6ccae417193051af040b5"},{"path":"../mapeamento/v1/bibliotecas/uitp_indexer.map.json","sha256":"e34a5757f30a0210af4a411a5426f657641a6275c6268d980c6765699e082fd6"},{"path":"../mapeamento/v1/bibliotecas/xtplib_c.map.json","sha256":"ce5d0c27ce0f430b19bd59455db4e324e716955b1bc451ab630d727daf91f4de"},{"path":"../mapeamento/v1/dependencias/dependency-graph.json","sha256":"1f30f1fd13e106ef6c378a7da4921451f21a59d2b46f0e64c98880ce9e0d9000"},{"path":"02-canon.json","sha256":"5f659c20cb085231e6400b15f1ec51a65e03543f4924110fd0a02aeeeb99cead"}],"output_sha256":"b46448e2fa438514b0d0b5686d3c29a36cd59a8b0e8db16183ca6a9fa0cfa59b","status":"current"},{"artifact":"consolidated-map","path":"consolidado/index.md","position_key":"v1:index","inputs":[{"path":"../mapeamento/v1/apis/public-apis.json","sha256":"5d3cc4f62a368e3d8dc3456a1ee6a60d33fabf0984b01d0b57822ee9265bee14"},{"path":"../mapeamento/v1/bibliotecas/ent_geovation_sai_geovation.md","sha256":"87703bbaccc35d48421687935292af549e1ba2f546406b7ac10436f60af40859"},{"path":"../mapeamento/v1/bibliotecas/ent_itp.md","sha256":"29b45c1fc9ddc02ced894a4286238ff87acdc75a4e1d0f8089015b77450cf49f"},{"path":"../mapeamento/v1/bibliotecas/itp-external.md","sha256":"7f04b3f6de101f4f20288e223c9a85df3963973dc576e79fdc9580a0b51a312b"},{"path":"../mapeamento/v1/bibliotecas/itp.md","sha256":"aecffa9c75a2cfcd29b07e5f09225ec52a3d63f9849ebe11b99a91a08ec2b1c7"},{"path":"../mapeamento/v1/bibliotecas/pyitp.md","sha256":"ee756ba5d38a29343a080192a49eaf81767b5e8fea1eabb24ac7d80b9360242e"},{"path":"../mapeamento/v1/bibliotecas/sai_itp.md","sha256":"bf484beab7f14541157528fe7514c7f73a958b1425d8f4c9f46cb86417fe207c"},{"path":"../mapeamento/v1/bibliotecas/templates.md","sha256":"bde8ce173d131e10915c7fbde4f335e3e2957e99002565fb5d5425532fe06260"},{"path":"../mapeamento/v1/bibliotecas/tupi.md","sha256":"49a7291221b68f124f713a185ad0c3938d77ecd3e12cbd3efd307d008bf7a5c9"},{"path":"../mapeamento/v1/bibliotecas/uitp_indexer.md","sha256":"bf3e1326a0d73dccec086d821afea44963c047d536666da7e6d6e92948aff185"},{"path":"../mapeamento/v1/bibliotecas/xtplib_c.md","sha256":"139564adbe22d0114caace37987afaa6163b69edf755bf36297b9b161b08cd49"},{"path":"../mapeamento/v1/dependencias/dependency-graph.json","sha256":"1f30f1fd13e106ef6c378a7da4921451f21a59d2b46f0e64c98880ce9e0d9000"},{"path":"../mapeamento/v1/diagramas/camadas.mmd","sha256":"7645f9d03811257fcb04cafc9c5a0bd026e88c2e24b2cf18c0a9106d1d7d48b4"},{"path":"../mapeamento/v1/diagramas/camadas.svg","sha256":"bac0b34c67a2e0f5c878f23b17106e977343498db80594f3a1ff7af6abb28533"},{"path":"../mapeamento/v1/diagramas/dependencias.mmd","sha256":"89b97bc633e284b9d7e57ac3f3bb532f05aaa2b6041e0576b4d25b12d6da5ffd"},{"path":"../mapeamento/v1/diagramas/dependencias.svg","sha256":"b46448e2fa438514b0d0b5686d3c29a36cd59a8b0e8db16183ca6a9fa0cfa59b"},{"path":"../mapeamento/v1/estado/state-ownership.json","sha256":"60de2d3130632f0c0943a9ef8bc464cb73607adf9fe9081c2e9070b96875937b"},{"path":"../mapeamento/v1/inventario/bibliotecas.json","sha256":"eefe69eb6e31be9e1b12451052f177c427df6b61e6bb49c7fdbf86d71b470ebd"},{"path":"02-canon.json","sha256":"5f659c20cb085231e6400b15f1ec51a65e03543f4924110fd0a02aeeeb99cead"}],"output_sha256":"75d70be209706528b267476dd8b0e2deb00098d9eb5df7843918f5f0996172d7","status":"stale"},{"artifact":"consolidated-map","path":"consolidado/acoplamento.md","position_key":"v1:acoplamento","inputs":[{"path":"../mapeamento/v1/apis/public-apis.json","sha256":"5d3cc4f62a368e3d8dc3456a1ee6a60d33fabf0984b01d0b57822ee9265bee14"},{"path":"../mapeamento/v1/bibliotecas/ent_geovation_sai_geovation.md","sha256":"87703bbaccc35d48421687935292af549e1ba2f546406b7ac10436f60af40859"},{"path":"../mapeamento/v1/bibliotecas/ent_itp.md","sha256":"29b45c1fc9ddc02ced894a4286238ff87acdc75a4e1d0f8089015b77450cf49f"},{"path":"../mapeamento/v1/bibliotecas/itp-external.md","sha256":"7f04b3f6de101f4f20288e223c9a85df3963973dc576e79fdc9580a0b51a312b"},{"path":"../mapeamento/v1/bibliotecas/itp.md","sha256":"aecffa9c75a2cfcd29b07e5f09225ec52a3d63f9849ebe11b99a91a08ec2b1c7"},{"path":"../mapeamento/v1/bibliotecas/pyitp.md","sha256":"ee756ba5d38a29343a080192a49eaf81767b5e8fea1eabb24ac7d80b9360242e"},{"path":"../mapeamento/v1/bibliotecas/sai_itp.md","sha256":"bf484beab7f14541157528fe7514c7f73a958b1425d8f4c9f46cb86417fe207c"},{"path":"../mapeamento/v1/bibliotecas/templates.md","sha256":"bde8ce173d131e10915c7fbde4f335e3e2957e99002565fb5d5425532fe06260"},{"path":"../mapeamento/v1/bibliotecas/tupi.md","sha256":"49a7291221b68f124f713a185ad0c3938d77ecd3e12cbd3efd307d008bf7a5c9"},{"path":"../mapeamento/v1/bibliotecas/uitp_indexer.md","sha256":"bf3e1326a0d73dccec086d821afea44963c047d536666da7e6d6e92948aff185"},{"path":"../mapeamento/v1/bibliotecas/xtplib_c.md","sha256":"139564adbe22d0114caace37987afaa6163b69edf755bf36297b9b161b08cd49"},{"path":"../mapeamento/v1/dependencias/dependency-graph.json","sha256":"1f30f1fd13e106ef6c378a7da4921451f21a59d2b46f0e64c98880ce9e0d9000"},{"path":"../mapeamento/v1/diagramas/camadas.mmd","sha256":"7645f9d03811257fcb04cafc9c5a0bd026e88c2e24b2cf18c0a9106d1d7d48b4"},{"path":"../mapeamento/v1/diagramas/camadas.svg","sha256":"bac0b34c67a2e0f5c878f23b17106e977343498db80594f3a1ff7af6abb28533"},{"path":"../mapeamento/v1/diagramas/dependencias.mmd","sha256":"89b97bc633e284b9d7e57ac3f3bb532f05aaa2b6041e0576b4d25b12d6da5ffd"},{"path":"../mapeamento/v1/diagramas/dependencias.svg","sha256":"b46448e2fa438514b0d0b5686d3c29a36cd59a8b0e8db16183ca6a9fa0cfa59b"},{"path":"../mapeamento/v1/estado/state-ownership.json","sha256":"60de2d3130632f0c0943a9ef8bc464cb73607adf9fe9081c2e9070b96875937b"},{"path":"../mapeamento/v1/inventario/bibliotecas.json","sha256":"eefe69eb6e31be9e1b12451052f177c427df6b61e6bb49c7fdbf86d71b470ebd"},{"path":"02-canon.json","sha256":"5f659c20cb085231e6400b15f1ec51a65e03543f4924110fd0a02aeeeb99cead"}],"output_sha256":"81dde9972f891223e5cfb52ad75f1d4c1113c80eb9261e4bd011ed07bc6c4b62","status":"stale"},{"artifact":"evidence-report","path":"evidencias/evidence-report.json","position_key":"v1:evidence-report","inputs":[{"path":"../mapeamento/v1/apis/public-apis.json","sha256":"5d3cc4f62a368e3d8dc3456a1ee6a60d33fabf0984b01d0b57822ee9265bee14"},{"path":"../mapeamento/v1/bibliotecas/ent_geovation_sai_geovation.map.json","sha256":"4f1d68836c93b68240630f0710b2b73c0275ec2ccdb2e91819e9b4cb88ffd905"},{"path":"../mapeamento/v1/bibliotecas/ent_itp.map.json","sha256":"f3cece30680a24fdaa5fba1a70cf3dcbc09052d28c55be8d516515b99f3ae5dd"},{"path":"../mapeamento/v1/bibliotecas/itp-external.map.json","sha256":"1ba29a11df184e216c977ca64a231611ec7ad5a93dd4741558b60a7d63fe356e"},{"path":"../mapeamento/v1/bibliotecas/itp.map.json","sha256":"d3e6772d296db0c84b9a732f2eb8272aa993c51147d550f8fb58587bce1600c2"},{"path":"../mapeamento/v1/bibliotecas/pyitp.map.json","sha256":"7ff3e8693fd5e295724e4c1f5d45fb0f8ea8468e5a54122fffc21738d1cd18d7"},{"path":"../mapeamento/v1/bibliotecas/sai_itp.map.json","sha256":"c996c6874d4c99abe6c7982a2e3a58359a294e4419ad3b5bd08d77d6badde260"},{"path":"../mapeamento/v1/bibliotecas/templates.map.json","sha256":"c728f53618157aec89b6e43e253e66f3bb0f85fe805620c5ef6b3d3ec30c6067"},{"path":"../mapeamento/v1/bibliotecas/tupi.map.json","sha256":"218c633726a069f6826c1856338fc0831b79d4daf7d6ccae417193051af040b5"},{"path":"../mapeamento/v1/bibliotecas/uitp_indexer.map.json","sha256":"e34a5757f30a0210af4a411a5426f657641a6275c6268d980c6765699e082fd6"},{"path":"../mapeamento/v1/bibliotecas/xtplib_c.map.json","sha256":"ce5d0c27ce0f430b19bd59455db4e324e716955b1bc451ab630d727daf91f4de"},{"path":"../mapeamento/v1/consolidado/acoplamento.md","sha256":"81dde9972f891223e5cfb52ad75f1d4c1113c80eb9261e4bd011ed07bc6c4b62"},{"path":"../mapeamento/v1/consolidado/index.md","sha256":"75d70be209706528b267476dd8b0e2deb00098d9eb5df7843918f5f0996172d7"},{"path":"../mapeamento/v1/dependencias/dependency-graph.json","sha256":"1f30f1fd13e106ef6c378a7da4921451f21a59d2b46f0e64c98880ce9e0d9000"},{"path":"../mapeamento/v1/estado/state-ownership.json","sha256":"60de2d3130632f0c0943a9ef8bc464cb73607adf9fe9081c2e9070b96875937b"},{"path":"../mapeamento/v1/inventario/bibliotecas.json","sha256":"eefe69eb6e31be9e1b12451052f177c427df6b61e6bb49c7fdbf86d71b470ebd"},{"path":"02-canon.json","sha256":"5f659c20cb085231e6400b15f1ec51a65e03543f4924110fd0a02aeeeb99cead"},{"path":"05-contracts/evidence-report.schema.json","sha256":"8358371086e1792b51cac07e600ce42e4ab0918352cb18bd9d2319e7bf602347"}],"output_sha256":"28b3574e18bafe16019a40244c15834cbbcf61d8985ed96b24814bac654ee96f","status":"stale"},{"artifact":"evidence-guide","path":"evidencias/README.md","position_key":"v1:evidence-guide","inputs":[{"path":"../mapeamento/v1/evidencias/evidence-report.json","sha256":"28b3574e18bafe16019a40244c15834cbbcf61d8985ed96b24814bac654ee96f"},{"path":"02-canon.json","sha256":"5f659c20cb085231e6400b15f1ec51a65e03543f4924110fd0a02aeeeb99cead"}],"output_sha256":"37a8931fc26d39ca2a9153f91371aafd25cf8f6e4581ac2659cc4fc0907bf7c4","status":"stale"},{"artifact":"evidence-results","path":"checks/citation-resolution.json","position_key":"v1:checks:d-citation-resolution","inputs":[{"path":"../mapeamento/v1/consolidado/acoplamento.md","sha256":"81dde9972f891223e5cfb52ad75f1d4c1113c80eb9261e4bd011ed07bc6c4b62"},{"path":"../mapeamento/v1/consolidado/index.md","sha256":"75d70be209706528b267476dd8b0e2deb00098d9eb5df7843918f5f0996172d7"},{"path":"../mapeamento/v1/diagramas/camadas.mmd","sha256":"7645f9d03811257fcb04cafc9c5a0bd026e88c2e24b2cf18c0a9106d1d7d48b4"},{"path":"../mapeamento/v1/diagramas/camadas.svg","sha256":"bac0b34c67a2e0f5c878f23b17106e977343498db80594f3a1ff7af6abb28533"},{"path":"../mapeamento/v1/diagramas/dependencias.mmd","sha256":"89b97bc633e284b9d7e57ac3f3bb532f05aaa2b6041e0576b4d25b12d6da5ffd"},{"path":"../mapeamento/v1/diagramas/dependencias.svg","sha256":"b46448e2fa438514b0d0b5686d3c29a36cd59a8b0e8db16183ca6a9fa0cfa59b"},{"path":"../mapeamento/v1/evidencias/README.md","sha256":"37a8931fc26d39ca2a9153f91371aafd25cf8f6e4581ac2659cc4fc0907bf7c4"},{"path":"../mapeamento/v1/evidencias/evidence-report.json","sha256":"28b3574e18bafe16019a40244c15834cbbcf61d8985ed96b24814bac654ee96f"},{"path":"02-canon.json","sha256":"5f659c20cb085231e6400b15f1ec51a65e03543f4924110fd0a02aeeeb99cead"},{"path":"05-contracts/domain-result.schema.json","sha256":"a0a6866a9a5e60c9a80b7ed735ef6e80c3b4bcae62a1444b3cbcf732e3aae42f"}],"output_sha256":"480749ddcd63cbf68a9053cc63280c45a4dfd66808b23de00cf02b2240c306d9","status":"stale"},{"artifact":"evidence-results","path":"checks/coverage.json","position_key":"v1:checks:d-coverage","inputs":[{"path":"../mapeamento/v1/consolidado/acoplamento.md","sha256":"81dde9972f891223e5cfb52ad75f1d4c1113c80eb9261e4bd011ed07bc6c4b62"},{"path":"../mapeamento/v1/consolidado/index.md","sha256":"75d70be209706528b267476dd8b0e2deb00098d9eb5df7843918f5f0996172d7"},{"path":"../mapeamento/v1/diagramas/camadas.mmd","sha256":"7645f9d03811257fcb04cafc9c5a0bd026e88c2e24b2cf18c0a9106d1d7d48b4"},{"path":"../mapeamento/v1/diagramas/camadas.svg","sha256":"bac0b34c67a2e0f5c878f23b17106e977343498db80594f3a1ff7af6abb28533"},{"path":"../mapeamento/v1/diagramas/dependencias.mmd","sha256":"89b97bc633e284b9d7e57ac3f3bb532f05aaa2b6041e0576b4d25b12d6da5ffd"},{"path":"../mapeamento/v1/diagramas/dependencias.svg","sha256":"b46448e2fa438514b0d0b5686d3c29a36cd59a8b0e8db16183ca6a9fa0cfa59b"},{"path":"../mapeamento/v1/evidencias/README.md","sha256":"37a8931fc26d39ca2a9153f91371aafd25cf8f6e4581ac2659cc4fc0907bf7c4"},{"path":"../mapeamento/v1/evidencias/evidence-report.json","sha256":"28b3574e18bafe16019a40244c15834cbbcf61d8985ed96b24814bac654ee96f"},{"path":"02-canon.json","sha256":"5f659c20cb085231e6400b15f1ec51a65e03543f4924110fd0a02aeeeb99cead"},{"path":"05-contracts/domain-result.schema.json","sha256":"a0a6866a9a5e60c9a80b7ed735ef6e80c3b4bcae62a1444b3cbcf732e3aae42f"}],"output_sha256":"7acde7d08cbc3f1416661fa9000e75dff84a3ca8e9aafd665c3acf9a9141207f","status":"current"},{"artifact":"evidence-results","path":"checks/dependency-evidence.json","position_key":"v1:checks:d-dependency-evidence","inputs":[{"path":"../mapeamento/v1/consolidado/acoplamento.md","sha256":"81dde9972f891223e5cfb52ad75f1d4c1113c80eb9261e4bd011ed07bc6c4b62"},{"path":"../mapeamento/v1/consolidado/index.md","sha256":"75d70be209706528b267476dd8b0e2deb00098d9eb5df7843918f5f0996172d7"},{"path":"../mapeamento/v1/diagramas/camadas.mmd","sha256":"7645f9d03811257fcb04cafc9c5a0bd026e88c2e24b2cf18c0a9106d1d7d48b4"},{"path":"../mapeamento/v1/diagramas/camadas.svg","sha256":"bac0b34c67a2e0f5c878f23b17106e977343498db80594f3a1ff7af6abb28533"},{"path":"../mapeamento/v1/diagramas/dependencias.mmd","sha256":"89b97bc633e284b9d7e57ac3f3bb532f05aaa2b6041e0576b4d25b12d6da5ffd"},{"path":"../mapeamento/v1/diagramas/dependencias.svg","sha256":"b46448e2fa438514b0d0b5686d3c29a36cd59a8b0e8db16183ca6a9fa0cfa59b"},{"path":"../mapeamento/v1/evidencias/README.md","sha256":"37a8931fc26d39ca2a9153f91371aafd25cf8f6e4581ac2659cc4fc0907bf7c4"},{"path":"../mapeamento/v1/evidencias/evidence-report.json","sha256":"28b3574e18bafe16019a40244c15834cbbcf61d8985ed96b24814bac654ee96f"},{"path":"02-canon.json","sha256":"5f659c20cb085231e6400b15f1ec51a65e03543f4924110fd0a02aeeeb99cead"},{"path":"05-contracts/domain-result.schema.json","sha256":"a0a6866a9a5e60c9a80b7ed735ef6e80c3b4bcae62a1444b3cbcf732e3aae42f"}],"output_sha256":"57806383c9b91a58358ae27c82f1130d1a54959fbe88590fdc663fe1fac960e4","status":"current"},{"artifact":"evidence-results","path":"checks/schema-validation.json","position_key":"v1:checks:d-schema-validation","inputs":[{"path":"../mapeamento/v1/consolidado/acoplamento.md","sha256":"81dde9972f891223e5cfb52ad75f1d4c1113c80eb9261e4bd011ed07bc6c4b62"},{"path":"../mapeamento/v1/consolidado/index.md","sha256":"75d70be209706528b267476dd8b0e2deb00098d9eb5df7843918f5f0996172d7"},{"path":"../mapeamento/v1/diagramas/camadas.mmd","sha256":"7645f9d03811257fcb04cafc9c5a0bd026e88c2e24b2cf18c0a9106d1d7d48b4"},{"path":"../mapeamento/v1/diagramas/camadas.svg","sha256":"bac0b34c67a2e0f5c878f23b17106e977343498db80594f3a1ff7af6abb28533"},{"path":"../mapeamento/v1/diagramas/dependencias.mmd","sha256":"89b97bc633e284b9d7e57ac3f3bb532f05aaa2b6041e0576b4d25b12d6da5ffd"},{"path":"../mapeamento/v1/diagramas/dependencias.svg","sha256":"b46448e2fa438514b0d0b5686d3c29a36cd59a8b0e8db16183ca6a9fa0cfa59b"},{"path":"../mapeamento/v1/evidencias/README.md","sha256":"37a8931fc26d39ca2a9153f91371aafd25cf8f6e4581ac2659cc4fc0907bf7c4"},{"path":"../mapeamento/v1/evidencias/evidence-report.json","sha256":"28b3574e18bafe16019a40244c15834cbbcf61d8985ed96b24814bac654ee96f"},{"path":"02-canon.json","sha256":"5f659c20cb085231e6400b15f1ec51a65e03543f4924110fd0a02aeeeb99cead"},{"path":"05-contracts/domain-result.schema.json","sha256":"a0a6866a9a5e60c9a80b7ed735ef6e80c3b4bcae62a1444b3cbcf732e3aae42f"}],"output_sha256":"f11fdd5a83ab03f1fa18204046b47ece1e3e91fec909ddce087c33c1d02129ba","status":"stale"},{"artifact":"evidence-results","path":"checks/diagram-consistency.json","position_key":"v1:checks:d-diagram-consistency","inputs":[{"path":"../mapeamento/v1/consolidado/acoplamento.md","sha256":"81dde9972f891223e5cfb52ad75f1d4c1113c80eb9261e4bd011ed07bc6c4b62"},{"path":"../mapeamento/v1/consolidado/index.md","sha256":"75d70be209706528b267476dd8b0e2deb00098d9eb5df7843918f5f0996172d7"},{"path":"../mapeamento/v1/diagramas/camadas.mmd","sha256":"7645f9d03811257fcb04cafc9c5a0bd026e88c2e24b2cf18c0a9106d1d7d48b4"},{"path":"../mapeamento/v1/diagramas/camadas.svg","sha256":"bac0b34c67a2e0f5c878f23b17106e977343498db80594f3a1ff7af6abb28533"},{"path":"../mapeamento/v1/diagramas/dependencias.mmd","sha256":"89b97bc633e284b9d7e57ac3f3bb532f05aaa2b6041e0576b4d25b12d6da5ffd"},{"path":"../mapeamento/v1/diagramas/dependencias.svg","sha256":"b46448e2fa438514b0d0b5686d3c29a36cd59a8b0e8db16183ca6a9fa0cfa59b"},{"path":"../mapeamento/v1/evidencias/README.md","sha256":"37a8931fc26d39ca2a9153f91371aafd25cf8f6e4581ac2659cc4fc0907bf7c4"},{"path":"../mapeamento/v1/evidencias/evidence-report.json","sha256":"28b3574e18bafe16019a40244c15834cbbcf61d8985ed96b24814bac654ee96f"},{"path":"02-canon.json","sha256":"5f659c20cb085231e6400b15f1ec51a65e03543f4924110fd0a02aeeeb99cead"},{"path":"05-contracts/domain-result.schema.json","sha256":"a0a6866a9a5e60c9a80b7ed735ef6e80c3b4bcae62a1444b3cbcf732e3aae42f"}],"output_sha256":"29b7cb301b546f46cab0b50ea20a44481c0513fd675e84f60c00a9e722cf4fab","status":"current"},{"artifact":"independent-review","path":"revisao/independente.md","position_key":"v1:independent-review","inputs":[{"path":"../mapeamento/v1/checks/citation-resolution.json","sha256":"480749ddcd63cbf68a9053cc63280c45a4dfd66808b23de00cf02b2240c306d9"},{"path":"../mapeamento/v1/checks/coverage.json","sha256":"7acde7d08cbc3f1416661fa9000e75dff84a3ca8e9aafd665c3acf9a9141207f"},{"path":"../mapeamento/v1/checks/dependency-evidence.json","sha256":"57806383c9b91a58358ae27c82f1130d1a54959fbe88590fdc663fe1fac960e4"},{"path":"../mapeamento/v1/checks/diagram-consistency.json","sha256":"29b7cb301b546f46cab0b50ea20a44481c0513fd675e84f60c00a9e722cf4fab"},{"path":"../mapeamento/v1/checks/schema-validation.json","sha256":"f11fdd5a83ab03f1fa18204046b47ece1e3e91fec909ddce087c33c1d02129ba"},{"path":"../mapeamento/v1/consolidado/acoplamento.md","sha256":"81dde9972f891223e5cfb52ad75f1d4c1113c80eb9261e4bd011ed07bc6c4b62"},{"path":"../mapeamento/v1/consolidado/index.md","sha256":"75d70be209706528b267476dd8b0e2deb00098d9eb5df7843918f5f0996172d7"},{"path":"../mapeamento/v1/evidencias/evidence-report.json","sha256":"28b3574e18bafe16019a40244c15834cbbcf61d8985ed96b24814bac654ee96f"},{"path":"02-canon.json","sha256":"5f659c20cb085231e6400b15f1ec51a65e03543f4924110fd0a02aeeeb99cead"},{"path":"state/owner-decisions.jsonl","sha256":"cf2b104d3df0c7322f595ae0a85618643d0f7845ce430f95968b7af4052cdee3"}],"output_sha256":null,"status":"pending"},{"artifact":"review-result","path":"checks/review-findings.json","position_key":"v1:checks:d-review-findings","inputs":[{"path":"02-canon.json","sha256":"5f659c20cb085231e6400b15f1ec51a65e03543f4924110fd0a02aeeeb99cead"},{"path":"05-contracts/domain-result.schema.json","sha256":"a0a6866a9a5e60c9a80b7ed735ef6e80c3b4bcae62a1444b3cbcf732e3aae42f"},{"path":"open-notes.json","sha256":"040cd94430ae39b6474f7229a0dd05ec703a78755755cccf473e4c702ad06d16"},{"path":"state/notes-status.jsonl","sha256":"445654fd84d067c490d2f747d10e2e4c4969497cde330416fa13f3030765a6d4"},{"path":"state/owner-decisions.jsonl","sha256":"cf2b104d3df0c7322f595ae0a85618643d0f7845ce430f95968b7af4052cdee3"}],"output_sha256":null,"status":"pending"}]}
````


## Resultado final congelado — citation-resolution.json

**FONTE INTEGRAL:** `/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/baseline-v1/map/checks/citation-resolution.json`  
**SHA-256:** `f05ca8fbc7c74ca338fd42f9f29f421ede2f497981a50f1d4b25e8f68237426c`  
Prefixos `linha:` acrescentados; nenhuma linha da fonte foi omitida.

````json
     1: {
     2:   "contract_version": "1",
     3:   "gate": "d-citation-resolution",
     4:   "magnitude": "100.00% of 2422 citations resolved (2422 verified, 0 failed); 0 unknown evidence references; 0 unreferenced structural claims; 0 failed claims; 0 missing guides",
     5:   "limit": "100% resolved; 0 unreferenced structural claims",
     6:   "result": "pass",
     7:   "inputs": [
     8:     {
     9:       "path": "../../../../../home2/tmp/mapeamento-arquitetural/dependency-analyst/dependency_graph_data.py",
    10:       "sha256": "f9e8851f005d5ce0ec07ea1c85014d762039bfd63e65d6ffc2db9b725da3b512"
    11:     },
    12:     {
    13:       "path": "../mapeamento/v1/apis/public-apis.json",
    14:       "sha256": "5d3cc4f62a368e3d8dc3456a1ee6a60d33fabf0984b01d0b57822ee9265bee14"
    15:     },
    16:     {
    17:       "path": "../mapeamento/v1/assembly-manifest.json",
    18:       "sha256": "651e636eeb84024a226e223cc2c8e7967ea82cd6384a123fc9aa019978a241d0"
    19:     },
    20:     {
    21:       "path": "../mapeamento/v1/bibliotecas/ent_geovation_sai_geovation.map.json",
    22:       "sha256": "4f1d68836c93b68240630f0710b2b73c0275ec2ccdb2e91819e9b4cb88ffd905"
    23:     },
    24:     {
    25:       "path": "../mapeamento/v1/bibliotecas/ent_geovation_sai_geovation.md",
    26:       "sha256": "87703bbaccc35d48421687935292af549e1ba2f546406b7ac10436f60af40859"
    27:     },
    28:     {
    29:       "path": "../mapeamento/v1/bibliotecas/ent_itp.map.json",
    30:       "sha256": "f3cece30680a24fdaa5fba1a70cf3dcbc09052d28c55be8d516515b99f3ae5dd"
    31:     },
    32:     {
    33:       "path": "../mapeamento/v1/bibliotecas/ent_itp.md",
    34:       "sha256": "29b45c1fc9ddc02ced894a4286238ff87acdc75a4e1d0f8089015b77450cf49f"
    35:     },
    36:     {
    37:       "path": "../mapeamento/v1/bibliotecas/itp-external.map.json",
    38:       "sha256": "1ba29a11df184e216c977ca64a231611ec7ad5a93dd4741558b60a7d63fe356e"
    39:     },
    40:     {
    41:       "path": "../mapeamento/v1/bibliotecas/itp-external.md",
    42:       "sha256": "7f04b3f6de101f4f20288e223c9a85df3963973dc576e79fdc9580a0b51a312b"
    43:     },
    44:     {
    45:       "path": "../mapeamento/v1/bibliotecas/itp.map.json",
    46:       "sha256": "d3e6772d296db0c84b9a732f2eb8272aa993c51147d550f8fb58587bce1600c2"
    47:     },
    48:     {
    49:       "path": "../mapeamento/v1/bibliotecas/itp.md",
    50:       "sha256": "aecffa9c75a2cfcd29b07e5f09225ec52a3d63f9849ebe11b99a91a08ec2b1c7"
    51:     },
    52:     {
    53:       "path": "../mapeamento/v1/bibliotecas/pyitp.map.json",
    54:       "sha256": "7ff3e8693fd5e295724e4c1f5d45fb0f8ea8468e5a54122fffc21738d1cd18d7"
    55:     },
    56:     {
    57:       "path": "../mapeamento/v1/bibliotecas/pyitp.md",
    58:       "sha256": "ee756ba5d38a29343a080192a49eaf81767b5e8fea1eabb24ac7d80b9360242e"
    59:     },
    60:     {
    61:       "path": "../mapeamento/v1/bibliotecas/sai_itp.map.json",
    62:       "sha256": "c996c6874d4c99abe6c7982a2e3a58359a294e4419ad3b5bd08d77d6badde260"
    63:     },
    64:     {
    65:       "path": "../mapeamento/v1/bibliotecas/sai_itp.md",
    66:       "sha256": "bf484beab7f14541157528fe7514c7f73a958b1425d8f4c9f46cb86417fe207c"
    67:     },
    68:     {
    69:       "path": "../mapeamento/v1/bibliotecas/templates.map.json",
    70:       "sha256": "c728f53618157aec89b6e43e253e66f3bb0f85fe805620c5ef6b3d3ec30c6067"
    71:     },
    72:     {
    73:       "path": "../mapeamento/v1/bibliotecas/templates.md",
    74:       "sha256": "bde8ce173d131e10915c7fbde4f335e3e2957e99002565fb5d5425532fe06260"
    75:     },
    76:     {
    77:       "path": "../mapeamento/v1/bibliotecas/tupi.map.json",
    78:       "sha256": "218c633726a069f6826c1856338fc0831b79d4daf7d6ccae417193051af040b5"
    79:     },
    80:     {
    81:       "path": "../mapeamento/v1/bibliotecas/tupi.md",
    82:       "sha256": "49a7291221b68f124f713a185ad0c3938d77ecd3e12cbd3efd307d008bf7a5c9"
    83:     },
    84:     {
    85:       "path": "../mapeamento/v1/bibliotecas/uitp_indexer.map.json",
    86:       "sha256": "e34a5757f30a0210af4a411a5426f657641a6275c6268d980c6765699e082fd6"
    87:     },
    88:     {
    89:       "path": "../mapeamento/v1/bibliotecas/uitp_indexer.md",
    90:       "sha256": "bf3e1326a0d73dccec086d821afea44963c047d536666da7e6d6e92948aff185"
    91:     },
    92:     {
    93:       "path": "../mapeamento/v1/bibliotecas/xtplib_c.map.json",
    94:       "sha256": "ce5d0c27ce0f430b19bd59455db4e324e716955b1bc451ab630d727daf91f4de"
    95:     },
    96:     {
    97:       "path": "../mapeamento/v1/bibliotecas/xtplib_c.md",
    98:       "sha256": "139564adbe22d0114caace37987afaa6163b69edf755bf36297b9b161b08cd49"
    99:     },
   100:     {
   101:       "path": "../mapeamento/v1/consolidado/acoplamento.md",
   102:       "sha256": "81dde9972f891223e5cfb52ad75f1d4c1113c80eb9261e4bd011ed07bc6c4b62"
   103:     },
   104:     {
   105:       "path": "../mapeamento/v1/consolidado/index.md",
   106:       "sha256": "75d70be209706528b267476dd8b0e2deb00098d9eb5df7843918f5f0996172d7"
   107:     },
   108:     {
   109:       "path": "../mapeamento/v1/dependencias/dependency-graph.json",
   110:       "sha256": "1f30f1fd13e106ef6c378a7da4921451f21a59d2b46f0e64c98880ce9e0d9000"
   111:     },
   112:     {
   113:       "path": "../mapeamento/v1/estado/state-ownership.json",
   114:       "sha256": "60de2d3130632f0c0943a9ef8bc464cb73607adf9fe9081c2e9070b96875937b"
   115:     },
   116:     {
   117:       "path": "../mapeamento/v1/evidencias/README.md",
   118:       "sha256": "37a8931fc26d39ca2a9153f91371aafd25cf8f6e4581ac2659cc4fc0907bf7c4"
   119:     },
   120:     {
   121:       "path": "../mapeamento/v1/evidencias/evidence-report.json",
   122:       "sha256": "28b3574e18bafe16019a40244c15834cbbcf61d8985ed96b24814bac654ee96f"
   123:     },
   124:     {
   125:       "path": "../mapeamento/v1/evidencias/source-snapshots.json",
   126:       "sha256": "6240b20cc48cef4f005cda137a301195f4a48752b470ade5d5270f0ba90f80e1"
   127:     },
   128:     {
   129:       "path": "../mapeamento/v1/inventario/README.md",
   130:       "sha256": "d34bf2834f8f5f00dfe46bb96a090316ff60447265c07f88c895cc5b4c2fa3b8"
   131:     },
   132:     {
   133:       "path": "../mapeamento/v1/inventario/bibliotecas.json",
   134:       "sha256": "eefe69eb6e31be9e1b12451052f177c427df6b61e6bb49c7fdbf86d71b470ebd"
   135:     },
   136:     {
   137:       "path": "05-contracts/assembly-manifest.schema.json",
   138:       "sha256": "4986bce04a4f76db195787799e2d7ce1807410e3b8d2525878d7ad33c719ce4e"
   139:     },
   140:     {
   141:       "path": "05-contracts/dependency-graph.schema.json",
   142:       "sha256": "62f684e62fb6a638dae8e4413c788692dc6528509db2aaf146ef87785ef026d8"
   143:     },
   144:     {
   145:       "path": "05-contracts/evidence-report.schema.json",
   146:       "sha256": "8358371086e1792b51cac07e600ce42e4ab0918352cb18bd9d2319e7bf602347"
   147:     },
   148:     {
   149:       "path": "05-contracts/evidence.schema.json",
   150:       "sha256": "68441e942779eda9469e7d553eb970e58cc2340374d6df12b1ef09b6320d269e"
   151:     },
   152:     {
   153:       "path": "05-contracts/library-inventory.schema.json",
   154:       "sha256": "f841a0f9e7c53950541b78cf91aad6d6198d851c11dcfcc00970037a9bfb24cb"
   155:     },
   156:     {
   157:       "path": "05-contracts/library-map.schema.json",
   158:       "sha256": "5587e1a0bf30fefa508ebae4ff62ed523ac70388a29564e44665db6948165972"
   159:     },
   160:     {
   161:       "path": "05-contracts/public-api-catalog.schema.json",
   162:       "sha256": "54c5073d5e3f0a19c5b7ab496665668b2fa5a0911c5c9844b265100e01f14f08"
   163:     },
   164:     {
   165:       "path": "05-contracts/state-ownership.schema.json",
   166:       "sha256": "12fc92f1f5f3aaccc096396ca2efffb9797e44070b8ab56e932a63f3a233352a"
   167:     }
   168:   ]
   169: }
````


## Resultado final congelado — coverage.json

**FONTE INTEGRAL:** `/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/baseline-v1/map/checks/coverage.json`  
**SHA-256:** `7acde7d08cbc3f1416661fa9000e75dff84a3ca8e9aafd665c3acf9a9141207f`  
Prefixos `linha:` acrescentados; nenhuma linha da fonte foi omitida.

````json
     1: {
     2:   "contract_version": "1",
     3:   "gate": "d-coverage",
     4:   "magnitude": "100.00% of 10 eligible identities accounted (10 real maps, 0 owner exclusions); 0 unexplained; 3 automatic not-library exclusions; 0 stale pending statuses",
     5:   "limit": "100% accounted; 0 unexplained eligible target",
     6:   "result": "pass",
     7:   "inputs": [
     8:     {
     9:       "path": "../mapeamento/v1/bibliotecas/ent_geovation_sai_geovation.map.json",
    10:       "sha256": "4f1d68836c93b68240630f0710b2b73c0275ec2ccdb2e91819e9b4cb88ffd905"
    11:     },
    12:     {
    13:       "path": "../mapeamento/v1/bibliotecas/ent_itp.map.json",
    14:       "sha256": "f3cece30680a24fdaa5fba1a70cf3dcbc09052d28c55be8d516515b99f3ae5dd"
    15:     },
    16:     {
    17:       "path": "../mapeamento/v1/bibliotecas/itp-external.map.json",
    18:       "sha256": "1ba29a11df184e216c977ca64a231611ec7ad5a93dd4741558b60a7d63fe356e"
    19:     },
    20:     {
    21:       "path": "../mapeamento/v1/bibliotecas/itp.map.json",
    22:       "sha256": "d3e6772d296db0c84b9a732f2eb8272aa993c51147d550f8fb58587bce1600c2"
    23:     },
    24:     {
    25:       "path": "../mapeamento/v1/bibliotecas/pyitp.map.json",
    26:       "sha256": "7ff3e8693fd5e295724e4c1f5d45fb0f8ea8468e5a54122fffc21738d1cd18d7"
    27:     },
    28:     {
    29:       "path": "../mapeamento/v1/bibliotecas/sai_itp.map.json",
    30:       "sha256": "c996c6874d4c99abe6c7982a2e3a58359a294e4419ad3b5bd08d77d6badde260"
    31:     },
    32:     {
    33:       "path": "../mapeamento/v1/bibliotecas/templates.map.json",
    34:       "sha256": "c728f53618157aec89b6e43e253e66f3bb0f85fe805620c5ef6b3d3ec30c6067"
    35:     },
    36:     {
    37:       "path": "../mapeamento/v1/bibliotecas/tupi.map.json",
    38:       "sha256": "218c633726a069f6826c1856338fc0831b79d4daf7d6ccae417193051af040b5"
    39:     },
    40:     {
    41:       "path": "../mapeamento/v1/bibliotecas/uitp_indexer.map.json",
    42:       "sha256": "e34a5757f30a0210af4a411a5426f657641a6275c6268d980c6765699e082fd6"
    43:     },
    44:     {
    45:       "path": "../mapeamento/v1/bibliotecas/xtplib_c.map.json",
    46:       "sha256": "ce5d0c27ce0f430b19bd59455db4e324e716955b1bc451ab630d727daf91f4de"
    47:     },
    48:     {
    49:       "path": "../mapeamento/v1/inventario/bibliotecas.json",
    50:       "sha256": "eefe69eb6e31be9e1b12451052f177c427df6b61e6bb49c7fdbf86d71b470ebd"
    51:     },
    52:     {
    53:       "path": "02-canon.json",
    54:       "sha256": "5f659c20cb085231e6400b15f1ec51a65e03543f4924110fd0a02aeeeb99cead"
    55:     },
    56:     {
    57:       "path": "05-contracts/library-inventory.schema.json",
    58:       "sha256": "f841a0f9e7c53950541b78cf91aad6d6198d851c11dcfcc00970037a9bfb24cb"
    59:     },
    60:     {
    61:       "path": "05-contracts/library-map.schema.json",
    62:       "sha256": "5587e1a0bf30fefa508ebae4ff62ed523ac70388a29564e44665db6948165972"
    63:     },
    64:     {
    65:       "path": "state/owner-decisions.jsonl",
    66:       "sha256": "cf2b104d3df0c7322f595ae0a85618643d0f7845ce430f95968b7af4052cdee3"
    67:     }
    68:   ]
    69: }
````


## Resultado final congelado — dependency-evidence.json

**FONTE INTEGRAL:** `/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/baseline-v1/map/checks/dependency-evidence.json`  
**SHA-256:** `57806383c9b91a58358ae27c82f1130d1a54959fbe88590fdc663fe1fac960e4`  
Prefixos `linha:` acrescentados; nenhuma linha da fonte foi omitida.

````json
     1: {
     2:   "contract_version": "1",
     3:   "gate": "d-dependency-evidence",
     4:   "magnitude": "0 unsupported edges; 0 reversed edges; 0 fan-in/fan-out mismatches; 0 cycles; scope: 99/99 edges supported by 108 resolved evidence references (36 include, 37 link, 26 symbol); 27 nodes",
     5:   "limit": "0 unsupported edges; 0 reversed edges",
     6:   "result": "pass",
     7:   "inputs": [
     8:     {
     9:       "path": "../../../../../../up21/LibEngine/Fontes/mod_Paralelismo_c.f90",
    10:       "sha256": "6fe0b4c1d42d368902ab4b0d07738abee01cd89bd1ee22a314d97d4171b390f5"
    11:     },
    12:     {
    13:       "path": "../../../../../../up21/adaptador_itp/Fontes/adaptador_itp.c",
    14:       "sha256": "d0b44c0c3faaf9708a54b74996c00a89be74cf6e8faeaca2dbe4f5dfe76c7db5"
    15:     },
    16:     {
    17:       "path": "../../../../../../up21/cctools-7.4/work_queue/src/work_queue.c",
    18:       "sha256": "559aae6e1cbb74a62c657ff1dfe3cfe569478aec5763ad8c48a4f1c354a7e621"
    19:     },
    20:     {
    21:       "path": "../../../../../../up21/grid/Fontes/grid.c",
    22:       "sha256": "6f6dd5d03e66967c1321b182289a77676bc5dd92bc24057792e21c6fcf6b620c"
    23:     },
    24:     {
    25:       "path": "../../../../../home2/tmp/mapeamento-arquitetural/dependency-analyst/dependency_graph_data.py",
    26:       "sha256": "f9e8851f005d5ce0ec07ea1c85014d762039bfd63e65d6ffc2db9b725da3b512"
    27:     },
    28:     {
    29:       "path": "../../../../../home2/tmp/mapeamento-arquitetural/mapper-uitp-indexer.md",
    30:       "sha256": "fbc57aa3680e9491cfdffc4cc99844edf94e7e1eb8e2772225de5a88ebdd80f1"
    31:     },
    32:     {
    33:       "path": "../../../../../home2/tmp/mapeamento-arquitetural/mapper-xtplib-c.md",
    34:       "sha256": "16b3e5fbe8e6eb271817311f04991a0dde86450444c837adb3be4f683938d4c4"
    35:     },
    36:     {
    37:       "path": "../../../../../home2/tmp/mapeamento-arquitetural/sai_itp-head/Comum/Makefile",
    38:       "sha256": "ec03a4de37032f94e8e18aa143256666ded1be21a709f9a062d3e42fd59d8264"
    39:     },
    40:     {
    41:       "path": "../../../../../home2/tmp/mapeamento-arquitetural/sai_itp-head/Comum/sai_itp.c",
    42:       "sha256": "7dcfe2edcceeec69212f0a8472b69e07391d56a44bf308799cd5b8e933b5b938"
    43:     },
    44:     {
    45:       "path": "../../../../../home2/tmp/mapeamento-arquitetural/sai_itp-head/Comum/sai_itp.h",
    46:       "sha256": "c2691bfc0cf1aa0887c3b820d4915178c5da5e791ca1949c901fb60acf4d99a1"
    47:     },
    48:     {
    49:       "path": "../../../../../home2/tmp/mapeamento-arquitetural/sai_itp-head/Promax/Makefile",
    50:       "sha256": "8c38a84a7891715e0b223bd740a31ee0551ecce11c81740973aeaa957364d926"
    51:     },
    52:     {
    53:       "path": "../../../../../home2/tmp/mapeamento-arquitetural/sai_itp-head/Promax/sai.c",
    54:       "sha256": "018a9352d4d1dadc329b8d29dfc0593e1af648efb1e1abbe1111d7b1fe436a1c"
    55:     },
    56:     {
    57:       "path": "../../../../../home2/tmp/mapeamento-arquitetural/sai_itp-head/Websintesi/Fontes/sai_itp.c",
    58:       "sha256": "67c0f7d0ea450dabacfecbd168ebe7c244c89fac3e3c2c26aa2ca2fdf17e8d30"
    59:     },
    60:     {
    61:       "path": "../../../../../home2/tmp/mapeamento-arquitetural/sai_itp-head/Websintesi/Fontes/tgmake_usr_set_ambiente.sh",
    62:       "sha256": "1be127613006dfc64fe1bbdef173246a696852442de23f4fcff3ad677c7a0202"
    63:     },
    64:     {
    65:       "path": "../../../../../home2/tmp/mapper-tupi-evidence.json",
    66:       "sha256": "a19f930745833ffac489ffe808abed8db2fe5933e91b3dbaa88b14cab28c068d"
    67:     },
    68:     {
    69:       "path": "../../../ent_geovation/Websintesi/Fontes/Makefile",
    70:       "sha256": "22f120b8b62332d64e6882a3eb1b81f87faa9a432f4faa84ef2e357cab1a43cb"
    71:     },
    72:     {
    73:       "path": "../../../ent_geovation/Websintesi/Fontes/ent_geovation.c",
    74:       "sha256": "c64638280c2228b1f58c7c7315a8065e72bd66e3b5ee1a12868875a53d385839"
    75:     },
    76:     {
    77:       "path": "../../../ent_geovation/Websintesi/Fontes/set_ambiente.sh",
    78:       "sha256": "652e44cb145a0c2e9d24f45024f7345f77171e3582dd62ccc0fa9c0e0e07b503"
    79:     },
    80:     {
    81:       "path": "../../../ent_itp/Comum/Makefile",
    82:       "sha256": "736fce8f26f717b47077d8d9a25f3078861a26be064b2ae6b175dd2f72ef94dc"
    83:     },
    84:     {
    85:       "path": "../../../ent_itp/Comum/itp_grid.c",
    86:       "sha256": "b3cc231ac43d060c9cf29dea1255a0337829b459eb3389208161d0ab57b35b8c"
    87:     },
    88:     {
    89:       "path": "../../../ent_itp/Comum/itp_grid.h",
    90:       "sha256": "32b780db7c4eae2aa2e921733ddc02475528e9420867cf74fec3ed00705b44ac"
    91:     },
    92:     {
    93:       "path": "../../../ent_itp/Websintesi/Fontes/ent.c",
    94:       "sha256": "b9ccb8c1ee2c7ac300cf4dd1ed5ca128036002b5a3751b3934d0ee5309ee0214"
    95:     },
    96:     {
    97:       "path": "../../../ent_itp/Websintesi/Fontes/tgmake_usr_set_ambiente.sh",
    98:       "sha256": "555a73c094188fbff818b977abb312990305a3f9e8ddc48da1fb440da53f1ee7"
    99:     },
   100:     {
   101:       "path": "../../../itp-external/code-samples/sample/Makefile",
   102:       "sha256": "47ed4e78599ced2c6ec33b871bfee7461f939f4d284772af1098ab16ff12e46f"
   103:     },
   104:     {
   105:       "path": "../../../itp-external/code-samples/sample/sample.c",
   106:       "sha256": "1dd871b0d59894d5c097d018b55fe3cc2b9dcc55eb9e9362c548b98d1eed21b3"
   107:     },
   108:     {
   109:       "path": "../../../itp-external/code-samples/sample_index/Makefile",
   110:       "sha256": "885d620fcfcedd87832691c2477492e658404c0ce4a8cdb06d5cd96217065d83"
   111:     },
   112:     {
   113:       "path": "../../../itp-external/code-samples/sample_index/sample_index.c",
   114:       "sha256": "778f9037b5970d222b2b68923b01fb0014dc008264e58520f57efd6e573c4173"
   115:     },
   116:     {
   117:       "path": "../../../itp-external/libitp/Makefile",
   118:       "sha256": "2ba8fe7a4aaed99800229a61e196a6cc3aa874f81b07bb37dca436fe759905a2"
   119:     },
   120:     {
   121:       "path": "../../../itp-external/libitp/descriptor_file.c",
   122:       "sha256": "82a5dc5aed247ee1cdcffca1036c91516110bdcf33f910477f6a636e618963ad"
   123:     },
   124:     {
   125:       "path": "../../../itp-external/libitp/khash.h",
   126:       "sha256": "9b668d465e323b64d074e061e9f5cdbe3e91b2568f5d688a91b3975f909428e8"
   127:     },
   128:     {
   129:       "path": "../../../itp-external/libtupi/Makefile",
   130:       "sha256": "34ba19649b272f91f362bc48937a2d41a35bc579bb6f0d0e762a0941ecd210cd"
   131:     },
   132:     {
   133:       "path": "../../../itp-external/libtupi/tupi_data_map.c",
   134:       "sha256": "cbe0fff6e3c9bdacadd439e61d6696e4c4c69729f47eaab9c45f54dbd182ae58"
   135:     },
   136:     {
   137:       "path": "../../../itp-external/libtupi/tupi_io.c",
   138:       "sha256": "36a1ed85999832b6d77cb2566ef9e53d944b5a5a60350afd798fe99039878e8a"
   139:     },
   140:     {
   141:       "path": "../../../itp-external/libuitp_indexer/Makefile",
   142:       "sha256": "691374cd6e718eff2129617125e6f5776a286cdce99e6837bab4a194b5652897"
   143:     },
   144:     {
   145:       "path": "../../../itp-external/libuitp_indexer/uitp_indexed_iter.c",
   146:       "sha256": "172b144a456ae8a5b060b4dd93356725c15af12bd73ac5f45bee86ab245a19e8"
   147:     },
   148:     {
   149:       "path": "../../../itp-external/libuitp_indexer/uitp_indexer.c",
   150:       "sha256": "329d91c0742f4e1608fe4ec7ad7315fe2be1142b2904d2c606f99e401e73db23"
   151:     },
   152:     {
   153:       "path": "../../../itp-external/libuitp_indexer/uitp_indexer.h",
   154:       "sha256": "a1fe8344b8062f96e986f4ba41c150807df7d7bd6eec18c7d6159754c6fc1915"
   155:     },
   156:     {
   157:       "path": "../../../itp-external/libxtplib_c/Makefile",
   158:       "sha256": "cd67481cc255a66de62ee60b87f5ade7e9849afdf85381199e60aea6cf9f5221"
   159:     },
   160:     {
   161:       "path": "../../../itp-external/libxtplib_c/sglib.h",
   162:       "sha256": "588b5a9e262fae5cca9c10caf5d24140210d0566109e5575368b88a210a01c28"
   163:     },
   164:     {
   165:       "path": "../../../itp-external/libxtplib_c/xtp_reader.c",
   166:       "sha256": "7ff232dd1b79916977606881c4093d059683b57bb7552c05dcfaf3fe17a83866"
   167:     },
   168:     {
   169:       "path": "../../../itp/Fontes/CMakeLists.txt",
   170:       "sha256": "5f95dff7cb127d1d5092fe7469c5d35f0b7d7b0d6b474af7f5501b6d2fd57e6f"
   171:     },
   172:     {
   173:       "path": "../../../itp/Fontes/data.c",
   174:       "sha256": "572d1644e8fa7ae6fbff32e2151ee738bff2386508b953a1a945121f98322642"
   175:     },
   176:     {
   177:       "path": "../../../itp/Fontes/descriptor_file.c",
   178:       "sha256": "8fb35bd628219fe49646e92e2e65eef495ef856f8215f9be5ea31d2bb07a62a9"
   179:     },
   180:     {
   181:       "path": "../../../itp/Includes/itp/word.h",
   182:       "sha256": "116cdea8004b634d8bdb7bc1ced31d5ec5cd16420b06dd81823db5816f4a1c8c"
   183:     },
   184:     {
   185:       "path": "../../../pyitp/pyitp.py",
   186:       "sha256": "f8f026aee6b41bca1a8c7ad8699a857de90fd91555de5b49614bae19a73fced0"
   187:     },
   188:     {
   189:       "path": "../../../sai_geovation/Websintesi/Fontes/Makefile",
   190:       "sha256": "837374660b38d51ad56e0bbaf1b2be6804dad4131fc4abf41c015b656f41c334"
   191:     },
   192:     {
   193:       "path": "../../../sai_geovation/Websintesi/Fontes/sai_geovation.c",
   194:       "sha256": "0b79177ecb16740c3125913df07f7bfbccc3af6ee44329860cf8d75de3774a3c"
   195:     },
   196:     {
   197:       "path": "../../../sai_geovation/Websintesi/Fontes/set_ambiente.sh",
   198:       "sha256": "a57318aeaeec072f8c46c64d8f47d8f10dc8540ba4bd832937af1df68f008749"
   199:     },
   200:     {
   201:       "path": "../../../templates/.tgproj/templates.pc",
   202:       "sha256": "f17b0a3fdb8d847464f5981f39a0cb8281ff42b633a7dfb15042d1dec18c52c2"
   203:     },
   204:     {
   205:       "path": "../../../templates/includes/environment/ParallelEnvironmentWorkQueue.h",
   206:       "sha256": "80f8efbe22e6055c0b71a0fc413ea3e22c041d2659bce2efc1f25ced23a52fc6"
   207:     },
   208:     {
   209:       "path": "../../../templates/includes/io/BaseReaderWriterIndexedTupi.h",
   210:       "sha256": "8d5a04521ed29b5ef1f4072de1f9fcbdda32c75c8bb319947d9f56bfae232968"
   211:     },
   212:     {
   213:       "path": "../../../templates/includes/io/BaseReaderWriterTupi.h",
   214:       "sha256": "2cb097b819517f6e5813448f042b0604c83aef2c5b4c473b03e8b6bc30fbfd4a"
   215:     },
   216:     {
   217:       "path": "../../../templates/includes/io/IOSeismicFunction.h",
   218:       "sha256": "b560f4e053a340fdbe22a7a0d20a58dd49aee9f216f63e379ed3585c7a4bc8bb"
   219:     },
   220:     {
   221:       "path": "../../../templates/includes/parameter/CmdLineParameterSeismicFunction.h",
   222:       "sha256": "473d4e9fe76c1863ec3fe32fb9cfd1c2568e5da586cbc08a22b070076fe46b5d"
   223:     },
   224:     {
   225:       "path": "../../../templates/src/Makefile",
   226:       "sha256": "af1e0e5dbed154177caeb5a27378660a671861a37170a32387ff2c8e21dac068"
   227:     },
   228:     {
   229:       "path": "../../../templates/src/environment/ParallelEnvironmentLibEngine.cpp",
   230:       "sha256": "12dfa392e221347f44c3983e5fb8e8844e8e27d79b9a0205ff4bb96098eb5988"
   231:     },
   232:     {
   233:       "path": "../../../templates/src/environment/ParallelEnvironmentWorkQueue.cpp",
   234:       "sha256": "8387fe4fe40a4415e20bc56300d704898d12a40ae121c16cc7c3332fe708ffac"
   235:     },
   236:     {
   237:       "path": "../../../templates/src/io/BaseReaderWriterIndexedTupi.cpp",
   238:       "sha256": "a3dfc6c7f833594618df125531926149ccf95c27e1c2d42f5f26074c9418a2e1"
   239:     },
   240:     {
   241:       "path": "../../../templates/src/io/BaseReaderWriterTupi.cpp",
   242:       "sha256": "a79bd09a4e5d4d2cc56fd9bb5b0d2dffc46df36a0b9ce04d53f880019fbfc904"
   243:     },
   244:     {
   245:       "path": "../../../templates/src/io/IOSeismicFunction.cpp",
   246:       "sha256": "46a5918caf44b47495480eee50887d18324c57cbca00773cf2f93e07f19d9fe0"
   247:     },
   248:     {
   249:       "path": "../../../templates/src/io/ReaderWriterTupiIndexedGatherIterator.cpp",
   250:       "sha256": "9e542bfafa7afb6ff1ddff7f7076a00d7e54faf1bc5426776d31809f69fbc572"
   251:     },
   252:     {
   253:       "path": "../../../tupi/Fontes/CMakeLists.txt",
   254:       "sha256": "0e66dd7b3d0d59bddb2d6d1fb1305ae4e93fdd458094a456dbde165a49a9f570"
   255:     },
   256:     {
   257:       "path": "../../../tupi/Fontes/tupi_io.c",
   258:       "sha256": "d890fc234a861656afb9e3e5f691b9b6ba4e5c0cea2a0a796457d807aafa8ecd"
   259:     },
   260:     {
   261:       "path": "../../../tupi/Fontes/tupi_word.c",
   262:       "sha256": "b9b2c6678eea234d291244b657e391f092e384bb353310ec8a183387a71d323a"
   263:     },
   264:     {
   265:       "path": "../../../tupi/Includes/tupi/tupi_types.h",
   266:       "sha256": "ace124bd5ef5193a6e75199eea1854607cc9d26fa727a7c4c27eba0d5ecd1985"
   267:     },
   268:     {
   269:       "path": "../../../uitp_indexer/Fontes/CMakeLists.txt",
   270:       "sha256": "76158361bf4ea4cbd15147d1de228aa5809d696d63529e22df8d5fa3bf4ec3b1"
   271:     },
   272:     {
   273:       "path": "../../../uitp_indexer/Fontes/uitp_indexed_iter.c",
   274:       "sha256": "f346b1fec92ebb0a967014efd8654d6479ef52ec318d6e3c5a62bbbbd99d4228"
   275:     },
   276:     {
   277:       "path": "../../../uitp_indexer/Fontes/uitp_indexer.c",
   278:       "sha256": "8978e8ee7892125668bcba2c11a28873c30730e24975cbeb33421366e0496508"
   279:     },
   280:     {
   281:       "path": "../../../uitp_indexer/Includes/uitp_indexer.h",
   282:       "sha256": "856ebdbb1c727e29e09634b82e421fa09e6d296b2a6fa0c557f35ee769f9275a"
   283:     },
   284:     {
   285:       "path": "../../../uitp_indexer/Testes/set_ambiente.sh",
   286:       "sha256": "6983da4bba03f209c62a2f3ce9cf7f58f55cd1af3aedd5170ceb6579dcd4bb89"
   287:     },
   288:     {
   289:       "path": "../../../xtplib_c/CMakeLists.txt",
   290:       "sha256": "b8b325868014eb3286ffdd33ec8f2dce5f71b74e6b5c293eefc5fd14a32a8023"
   291:     },
   292:     {
   293:       "path": "../../../xtplib_c/Fontes/sglib.h",
   294:       "sha256": "588b5a9e262fae5cca9c10caf5d24140210d0566109e5575368b88a210a01c28"
   295:     },
   296:     {
   297:       "path": "../../../xtplib_c/Fontes/xtp_read_loader.c",
   298:       "sha256": "f088d6886ded59a48b6f39a943a964f07263828ccc943df2e1e5fcb9bc17b712"
   299:     },
   300:     {
   301:       "path": "../../../xtplib_c/Fontes/xtp_reader.c",
   302:       "sha256": "3f845695950bb8d770b5a560bd283e0717ce7dabc96e3ea6b71dfe13046e2426"
   303:     },
   304:     {
   305:       "path": "../mapeamento/v1/bibliotecas/ent_geovation_sai_geovation.md",
   306:       "sha256": "87703bbaccc35d48421687935292af549e1ba2f546406b7ac10436f60af40859"
   307:     },
   308:     {
   309:       "path": "../mapeamento/v1/bibliotecas/ent_itp.md",
   310:       "sha256": "29b45c1fc9ddc02ced894a4286238ff87acdc75a4e1d0f8089015b77450cf49f"
   311:     },
   312:     {
   313:       "path": "../mapeamento/v1/bibliotecas/itp-external.md",
   314:       "sha256": "7f04b3f6de101f4f20288e223c9a85df3963973dc576e79fdc9580a0b51a312b"
   315:     },
   316:     {
   317:       "path": "../mapeamento/v1/bibliotecas/itp.md",
   318:       "sha256": "aecffa9c75a2cfcd29b07e5f09225ec52a3d63f9849ebe11b99a91a08ec2b1c7"
   319:     },
   320:     {
   321:       "path": "../mapeamento/v1/bibliotecas/pyitp.md",
   322:       "sha256": "ee756ba5d38a29343a080192a49eaf81767b5e8fea1eabb24ac7d80b9360242e"
   323:     },
   324:     {
   325:       "path": "../mapeamento/v1/bibliotecas/sai_itp.md",
   326:       "sha256": "bf484beab7f14541157528fe7514c7f73a958b1425d8f4c9f46cb86417fe207c"
   327:     },
   328:     {
   329:       "path": "../mapeamento/v1/bibliotecas/templates.md",
   330:       "sha256": "bde8ce173d131e10915c7fbde4f335e3e2957e99002565fb5d5425532fe06260"
   331:     },
   332:     {
   333:       "path": "../mapeamento/v1/dependencias/dependency-graph.json",
   334:       "sha256": "1f30f1fd13e106ef6c378a7da4921451f21a59d2b46f0e64c98880ce9e0d9000"
   335:     },
   336:     {
   337:       "path": "../mapeamento/v1/inventario/bibliotecas.json",
   338:       "sha256": "eefe69eb6e31be9e1b12451052f177c427df6b61e6bb49c7fdbf86d71b470ebd"
   339:     },
   340:     {
   341:       "path": "05-contracts/dependency-edge.schema.json",
   342:       "sha256": "febf54bdab9201082452037d9dd4c62484532ec85e52bb4b20c1590b5b1ddea4"
   343:     },
   344:     {
   345:       "path": "05-contracts/dependency-graph.schema.json",
   346:       "sha256": "62f684e62fb6a638dae8e4413c788692dc6528509db2aaf146ef87785ef026d8"
   347:     },
   348:     {
   349:       "path": "05-contracts/domain-result.schema.json",
   350:       "sha256": "a0a6866a9a5e60c9a80b7ed735ef6e80c3b4bcae62a1444b3cbcf732e3aae42f"
   351:     },
   352:     {
   353:       "path": "05-contracts/evidence.schema.json",
   354:       "sha256": "68441e942779eda9469e7d553eb970e58cc2340374d6df12b1ef09b6320d269e"
   355:     }
   356:   ]
   357: }
````


## Resultado final congelado — diagram-consistency.json

**FONTE INTEGRAL:** `/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/baseline-v1/map/checks/diagram-consistency.json`  
**SHA-256:** `29b7cb301b546f46cab0b50ea20a44481c0513fd675e84f60c00a9e722cf4fab`  
Prefixos `linha:` acrescentados; nenhuma linha da fonte foi omitida.

````json
     1: {
     2:   "contract_version": "1",
     3:   "gate": "d-diagram-consistency",
     4:   "magnitude": "0 divergent IDs; 0 divergent edges; 0 stale images; scope: 27 nodes/99 edges across 4 artifacts",
     5:   "limit": "0 divergent ids or edges; 0 stale images",
     6:   "result": "pass",
     7:   "inputs": [
     8:     {
     9:       "path": "../mapeamento/v1/dependencias/dependency-graph.json",
    10:       "sha256": "1f30f1fd13e106ef6c378a7da4921451f21a59d2b46f0e64c98880ce9e0d9000"
    11:     },
    12:     {
    13:       "path": "../mapeamento/v1/diagramas/camadas.mmd",
    14:       "sha256": "7645f9d03811257fcb04cafc9c5a0bd026e88c2e24b2cf18c0a9106d1d7d48b4"
    15:     },
    16:     {
    17:       "path": "../mapeamento/v1/diagramas/camadas.svg",
    18:       "sha256": "bac0b34c67a2e0f5c878f23b17106e977343498db80594f3a1ff7af6abb28533"
    19:     },
    20:     {
    21:       "path": "../mapeamento/v1/diagramas/dependencias.mmd",
    22:       "sha256": "89b97bc633e284b9d7e57ac3f3bb532f05aaa2b6041e0576b4d25b12d6da5ffd"
    23:     },
    24:     {
    25:       "path": "../mapeamento/v1/diagramas/dependencias.svg",
    26:       "sha256": "b46448e2fa438514b0d0b5686d3c29a36cd59a8b0e8db16183ca6a9fa0cfa59b"
    27:     }
    28:   ]
    29: }
````


## Resultado final congelado — schema-validation.json

**FONTE INTEGRAL:** `/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/baseline-v1/map/checks/schema-validation.json`  
**SHA-256:** `5f8d048993e79fe994da7d5440e1323afeadb4208023574e37b742cd8f33dc7a`  
Prefixos `linha:` acrescentados; nenhuma linha da fonte foi omitida.

````json
     1: {
     2:   "contract_version": "1",
     3:   "gate": "d-schema-validation",
     4:   "magnitude": "0 invalid documents/relationships across 16 schema documents; 0 unknown fields",
     5:   "limit": "0 invalid documents; 0 unknown fields",
     6:   "result": "pass",
     7:   "inputs": [
     8:     {
     9:       "path": "../mapeamento/v1/apis/public-apis.json",
    10:       "sha256": "5d3cc4f62a368e3d8dc3456a1ee6a60d33fabf0984b01d0b57822ee9265bee14"
    11:     },
    12:     {
    13:       "path": "../mapeamento/v1/assembly-manifest.json",
    14:       "sha256": "651e636eeb84024a226e223cc2c8e7967ea82cd6384a123fc9aa019978a241d0"
    15:     },
    16:     {
    17:       "path": "../mapeamento/v1/bibliotecas/ent_geovation_sai_geovation.map.json",
    18:       "sha256": "4f1d68836c93b68240630f0710b2b73c0275ec2ccdb2e91819e9b4cb88ffd905"
    19:     },
    20:     {
    21:       "path": "../mapeamento/v1/bibliotecas/ent_itp.map.json",
    22:       "sha256": "f3cece30680a24fdaa5fba1a70cf3dcbc09052d28c55be8d516515b99f3ae5dd"
    23:     },
    24:     {
    25:       "path": "../mapeamento/v1/bibliotecas/itp-external.map.json",
    26:       "sha256": "1ba29a11df184e216c977ca64a231611ec7ad5a93dd4741558b60a7d63fe356e"
    27:     },
    28:     {
    29:       "path": "../mapeamento/v1/bibliotecas/itp.map.json",
    30:       "sha256": "d3e6772d296db0c84b9a732f2eb8272aa993c51147d550f8fb58587bce1600c2"
    31:     },
    32:     {
    33:       "path": "../mapeamento/v1/bibliotecas/pyitp.map.json",
    34:       "sha256": "7ff3e8693fd5e295724e4c1f5d45fb0f8ea8468e5a54122fffc21738d1cd18d7"
    35:     },
    36:     {
    37:       "path": "../mapeamento/v1/bibliotecas/sai_itp.map.json",
    38:       "sha256": "c996c6874d4c99abe6c7982a2e3a58359a294e4419ad3b5bd08d77d6badde260"
    39:     },
    40:     {
    41:       "path": "../mapeamento/v1/bibliotecas/templates.map.json",
    42:       "sha256": "c728f53618157aec89b6e43e253e66f3bb0f85fe805620c5ef6b3d3ec30c6067"
    43:     },
    44:     {
    45:       "path": "../mapeamento/v1/bibliotecas/tupi.map.json",
    46:       "sha256": "218c633726a069f6826c1856338fc0831b79d4daf7d6ccae417193051af040b5"
    47:     },
    48:     {
    49:       "path": "../mapeamento/v1/bibliotecas/uitp_indexer.map.json",
    50:       "sha256": "e34a5757f30a0210af4a411a5426f657641a6275c6268d980c6765699e082fd6"
    51:     },
    52:     {
    53:       "path": "../mapeamento/v1/bibliotecas/xtplib_c.map.json",
    54:       "sha256": "ce5d0c27ce0f430b19bd59455db4e324e716955b1bc451ab630d727daf91f4de"
    55:     },
    56:     {
    57:       "path": "../mapeamento/v1/dependencias/dependency-graph.json",
    58:       "sha256": "1f30f1fd13e106ef6c378a7da4921451f21a59d2b46f0e64c98880ce9e0d9000"
    59:     },
    60:     {
    61:       "path": "../mapeamento/v1/estado/state-ownership.json",
    62:       "sha256": "60de2d3130632f0c0943a9ef8bc464cb73607adf9fe9081c2e9070b96875937b"
    63:     },
    64:     {
    65:       "path": "../mapeamento/v1/evidencias/evidence-report.json",
    66:       "sha256": "28b3574e18bafe16019a40244c15834cbbcf61d8985ed96b24814bac654ee96f"
    67:     },
    68:     {
    69:       "path": "../mapeamento/v1/inventario/bibliotecas.json",
    70:       "sha256": "eefe69eb6e31be9e1b12451052f177c427df6b61e6bb49c7fdbf86d71b470ebd"
    71:     },
    72:     {
    73:       "path": "05-contracts/assembly-manifest.schema.json",
    74:       "sha256": "4986bce04a4f76db195787799e2d7ce1807410e3b8d2525878d7ad33c719ce4e"
    75:     },
    76:     {
    77:       "path": "05-contracts/dependency-graph.schema.json",
    78:       "sha256": "62f684e62fb6a638dae8e4413c788692dc6528509db2aaf146ef87785ef026d8"
    79:     },
    80:     {
    81:       "path": "05-contracts/evidence-report.schema.json",
    82:       "sha256": "8358371086e1792b51cac07e600ce42e4ab0918352cb18bd9d2319e7bf602347"
    83:     },
    84:     {
    85:       "path": "05-contracts/library-inventory.schema.json",
    86:       "sha256": "f841a0f9e7c53950541b78cf91aad6d6198d851c11dcfcc00970037a9bfb24cb"
    87:     },
    88:     {
    89:       "path": "05-contracts/library-map.schema.json",
    90:       "sha256": "5587e1a0bf30fefa508ebae4ff62ed523ac70388a29564e44665db6948165972"
    91:     },
    92:     {
    93:       "path": "05-contracts/public-api-catalog.schema.json",
    94:       "sha256": "54c5073d5e3f0a19c5b7ab496665668b2fa5a0911c5c9844b265100e01f14f08"
    95:     },
    96:     {
    97:       "path": "05-contracts/state-ownership.schema.json",
    98:       "sha256": "12fc92f1f5f3aaccc096396ca2efffb9797e44070b8ab56e932a63f3a233352a"
    99:     }
   100:   ]
   101: }
````


## Relatório de produção/correção — onda-1-relatorio.md

**FONTE INTEGRAL:** `/tgdesenv/src/proj0/u4w7/home2/tmp/mapeamento-arquitetural/onda-1-relatorio.md`  
**SHA-256:** `0655e97255b8d396470381ee32206dfebdcd6ed010eb0c0b1fe7892a7415e5c7`  
Prefixos `linha:` acrescentados; nenhuma linha da fonte foi omitida.

````markdown
     1: # Relatório da onda 1 — inventory-cartographer
     2: 
     3: ## Resultado
     4: 
     5: Foram identificadas 13 project identities em 26 checkouts reais. Dez alvos são elegíveis para a onda de mapas; três projetos foram excluídos estruturalmente como `not-library`. Doze worktrees foram deduplicados e não incrementam o denominador. O contêiner `worktrees/` estava vazio.
     6: 
     7: Nenhuma biblioteca elegível foi excluída por escopo. `production-exclusions`, `final-round-budget` e `reviewer-family` permanecem abertas e inalteradas.
     8: 
     9: ## Alvos incluídos
    10: 
    11: | Library ID | Checkout selecionado real | Justificativa resumida |
    12: | --- | --- | --- |
    13: | `ent_geovation_sai_geovation` | /tgdesenv/src/proj0/u4w7/src/itp/ent_geovation | Componente comum arquivado pelo build; o perfil /tgdesenv/src/proj0/u4w7/src/itp/sai_geovation compartilha a mesma project identity e não conta como outro alvo. |
    14: | `ent_itp` | /tgdesenv/src/proj0/u4w7/src/itp/ent_itp | Projeto de entrada com funções reutilizáveis declaradas em headers; um worktree foi consolidado. |
    15: | `itp` | /tgdesenv/src/proj0/u4w7/src/itp/itp | Biblioteca low-level declarada pelo build; três worktrees foram consolidados. |
    16: | `itp-external` | /tgdesenv/src/proj0/u4w7/src/itp/itp-external | Distribuição snapshot cujos quatro builds produzem `libitp.a`, `libtupi.a`, `libuitp_indexer.a` e `libxtplib_c.a`. |
    17: | `pyitp` | /tgdesenv/src/proj0/u4w7/src/itp/pyitp | Wrapper Python reutilizável, com `ItpData` declarado no módulo. |
    18: | `sai_itp` | /tgdesenv/src/proj0/u4w7/src/itp/sai_itp | Projeto de saída com funções reutilizáveis declaradas em header; um worktree foi consolidado. |
    19: | `templates` | /tgdesenv/src/proj0/u4w7/src/itp/templates | A configuração declara `project.type = "lib"` e o pkg-config declara link com `-ltemplates`; não foi excluído por suposição de suporte. |
    20: | `tupi` | /tgdesenv/src/proj0/u4w7/src/itp/tupi | Biblioteca high-level declarada pelo build; um worktree foi consolidado. |
    21: | `uitp_indexer` | /tgdesenv/src/proj0/u4w7/src/itp/uitp_indexer | Biblioteca de indexação declarada pelo build; quatro worktrees foram consolidados. |
    22: | `xtplib_c` | /tgdesenv/src/proj0/u4w7/src/itp/xtplib_c | Biblioteca XTP declarada pelo build; dois worktrees foram consolidados. |
    23: 
    24: ## Exclusões estruturais
    25: 
    26: | Library ID | Motivo |
    27: | --- | --- |
    28: | `docs` | Suporte documental e instrumentos da documentação, sem manifesto de biblioteca ITP nem superfície destinada a consumidores ITP. |
    29: | `itp-cli-tools` | Conjunto de ferramentas de linha de comando; o build enumera os aplicativos e declara seus executáveis. |
    30: | `makeover` | Harness de pré-PoCs e benchmarks centrado no executável `prepoc`, não uma biblioteca ITP reutilizável. |
    31: 
    32: ## Artefatos
    33: 
    34: - Inventário: [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v1/inventario/bibliotecas.json](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v1/inventario/bibliotecas.json)
    35: - Relatório do inventário: [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v1/inventario/README.md](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v1/inventario/README.md)
    36: - Resultado de schema: [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v1/checks/schema-validation.json](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v1/checks/schema-validation.json)
    37: - Checker: [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/production-cell-mapeamento/08-validator/check_inventory.py](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/production-cell-mapeamento/08-validator/check_inventory.py)
    38: - Testes do checker: [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/production-cell-mapeamento/08-validator/test_check_inventory.py](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/production-cell-mapeamento/08-validator/test_check_inventory.py)
    39: - Layout corrigido para paths literais de resultados externos: [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/production-cell-mapeamento/layout.json](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/production-cell-mapeamento/layout.json)
    40: - Executor registrado como `family S/high`: [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/production-cell-mapeamento/state/round-record.jsonl](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/production-cell-mapeamento/state/round-record.jsonl)
    41: - Sensibilidade atualizada: [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/production-cell-mapeamento/08-validator/sensitivity.md](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/production-cell-mapeamento/08-validator/sensitivity.md)
    42: - Relatório do validator: [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/production-cell-mapeamento/08-validator/report.md](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/production-cell-mapeamento/08-validator/report.md)
    43: 
    44: ## Validações literais
    45: 
    46: Todos os comandos abaixo foram executados com working directory `/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/production-cell-mapeamento`.
    47: 
    48: 1. `/u/u4w7/.venv/bin/python -B -m pytest -p no:cacheprovider 08-validator/test_check_inventory.py 08-validator/test_contracts.py`
    49:    - `exit_code=0`; `60 passed`.
    50:    - A suíte do checker tem exemplo positivo e negativos de duplicação, campo desconhecido, citação fora do arquivo, cobertura pendente, emissão de resultados e inventário vazio.
    51: 2. `/u/u4w7/.venv/bin/python -B 08-validator/check_inventory.py --emit-results`
    52:    - `exit_code=0`.
    53:    - `d-schema-validation: pass`.
    54:    - `inventory-structure: pass`.
    55:    - `d-citation-resolution: pass` no checker local; 18 citações inspecionadas e resolvidas.
    56:    - `d-coverage: pending`; os 10 alvos elegíveis aguardam mapas.
    57:    - Emitido somente `schema-validation.json`. Não foram fabricados `coverage.json` nem resultados de outros mapas.
    58:    - `citation-resolution.json` não foi emitido porque as evidências externas à célula tornam o resultado stale nas cópias isoladas de sensibilidade.
    59: 3. Enforcer integral sobre `check_inventory.py` e `test_check_inventory.py`:
    60:    - `PARSE-01`, `FUNC-01`, `NAME-01`, `IMPORT-01`, `TEST-01`, `DIP-01`; 0 violações em cada arquivo.
    61: 4. `/u/u4w7/.venv/bin/python -B 08-validator/sensitivity.py --folder . --layout layout.json --rubric-hash 07-rubric.sha256 --notes open-notes.json --work /tgdesenv/src/proj0/u4w7/home2/tmp/mapeamento-arquitetural/sensitivity-work-schema-only`
    62:    - `exit_code=0`; `Caught 32 of 32`; `Noisy: 0 of 32`; `Pairs covered: 32 of 96`.
    63: 5. `/u/u4w7/.venv/bin/python -B 08-validator/validator.py --folder . --layout layout.json --rubric-hash 07-rubric.sha256 --notes open-notes.json --allow-pending p-anonymity --output 08-validator/report.md`
    64:    - `exit_code=4`, esperado nesta onda porque artefatos futuros e gates dependentes permanecem pendentes.
    65:    - 0 notas blocking, high, medium ou low.
    66:    - `d-schema-validation: pass`; `p-sensitivity: pass`.
    67:    - Pendências não aceitas: `d-citation-resolution` (1), `d-coverage` (1), `d-dependency-evidence` (1), `d-diagram-consistency` (1), `d-review-findings` (1), `p-declared` (14).
    68: 
    69: ## Pendências para a onda de mappers
    70: 
    71: 1. Produzir os 10 mapas nos `map_path` declarados; `pending` no inventário não equivale a cobertura.
    72: 2. Mapear `ent_geovation` e `sai_geovation` como perfis da mesma identidade, preservando as diferenças de entrada e saída.
    73: 3. Em `itp-external`, distinguir os quatro snapshots distribuídos dos projetos internos `itp`, `tupi`, `uitp_indexer` e `xtplib_c`.
    74: 4. Verificar quais headers de `ent_itp`, `sai_itp` e `ent_geovation_sai_geovation` são public API e quais são internal modules; elegibilidade não prova exportação.
    75: 5. Definir com o `evidence-verifier` como emitir resultados de citação com inputs autocontidos ou reproduzíveis nas cópias de sensibilidade; o checker local já valida as 18 citações.
    76: 6. Executar as gates de dependência, diagrama e revisão somente quando seus artefatos existirem. Nenhum resultado foi criado para elas nesta onda.
    77: 7. Manter as owner decisions abertas até deliberação humana; nenhum novo `open-note` ou resultado de revisão independente foi produzido.
````


## Relatório de produção/correção — onda-3-relatorio.md

**FONTE INTEGRAL:** `/tgdesenv/src/proj0/u4w7/home2/tmp/mapeamento-arquitetural/onda-3-relatorio.md`  
**SHA-256:** `319daf5c4111cbbb6d352888a26b5e1e6c724e3aeaf91392b8fbed41632d9087`  
Prefixos `linha:` acrescentados; nenhuma linha da fonte foi omitida.

````markdown
     1: # Fechamento da onda 3 — evidence-verifier
     2: 
     3: ## Resultado da revalidação independente
     4: 
     5: As três gates do evidence-verifier foram reemitidas e estão **verdes**. A onda
     6: completa, porém, **não fecha**: o validator integral retornou `exit 1` com dois
     7: blockers em magnitudes de outros papéis, duas ocorrências `p-form` no consolidado
     8: e pendências documentais/de manifest. Nenhum resultado foi mascarado ou editado
     9: para obter verde.
    10: 
    11: ## Gates de domínio reemitidas
    12: 
    13: | Gate | Resultado | Medição oficial |
    14: | --- | --- | --- |
    15: | `d-citation-resolution` | **pass** | 2.422/2.422 evidências; 4.460/4.460 claims; 0 falhas, unknown refs ou missing guides |
    16: | `d-schema-validation` | **pass** | 16 documentos; 0 relações inválidas; 0 unknown fields |
    17: | `d-coverage` | **pass** | 10/10 identidades elegíveis mapeadas; 3 exclusões automáticas; 0 unexplained |
    18: | `d-review-findings` | **pending** | Aguarda revisão D/high independente; não foi gerado resultado artificial |
    19: 
    20: O valor 2.422 corresponde às 2.390 evidências de mapas/inventário mais as 32 novas
    21: evidências usadas pelo grafo e consolidado. Foram relidas todas as fontes, não uma
    22: amostra: HEADs internos e up21 via `git show`, working tree somente para o
    23: inventário e para a exceção Python explicitamente declarada em `tupi`.
    24: 
    25: ## Fechamento de notas e manifest
    26: 
    27: - `notes:1` foi comprovada resolvida: a abreviação `evidence:geovation` não aparece
    28:   mais e as evidências Geovation resolvem. Uma única linha `fixed` foi anexada ao
    29:   hash chain, sem alterar `open-notes.json` nem qualquer linha anterior.
    30: - O último estado de cada uma das 19 notas agora é `fixed`.
    31: - O manifest contém 32 entradas `stale`, 5 `current` e 3 `pending`. As pendências
    32:   nomeadas são `checks/dependency-evidence.json`, `revisao/independente.md` e
    33:   `checks/review-findings.json`. O manifest não foi reescrito por este papel.
    34: 
    35: ## Exit codes e verificações
    36: 
    37: - `check_mapping.py --emit-results`: **exit 0**; três gates `pass`.
    38: - Pytest completo aplicável: **exit 0, 86 passed**.
    39: - Enforcer completo nos quatro arquivos Python deste papel: **zero violações**.
    40: - Sensitivity final: **exit 0, 32/32 caught, 0 noisy**, 32/101 pares (31 %).
    41: - Validator completo com rubric hash, open-notes e `--determinism`: **exit 1**;
    42:   console `2 blocking, 2 high`; `p-sensitivity=pass` e `m-determinism=pass`.
    43:   Pendências não aceitas: `d-review-findings`, `p-anonymity` e cinco grupos de
    44:   `p-declared` (mapas, guias, revisão independente, review result e acceptance).
    45: 
    46: ## Blockers/pendências para integração
    47: 
    48: 1. `d-dependency-evidence`: o JSON declara `pass`, mas o validator detecta
    49:    contradição entre a primeira contagem da magnitude (`99/99`) e o limite `0`.
    50: 2. `d-diagram-consistency`: o JSON declara `pass`, mas a magnitude começa por
    51:    `27`, novamente contradizendo a leitura mecânica do limite zero.
    52: 3. `consolidado/acoplamento.md`: duas ocorrências da tag/HTML-like `<WORD>` em
    53:    `p-form`. Não houve edição do consolidado pelo verificador.
    54: 4. O entry corrente do diagrama no manifest acumulou drift nos hashes de
    55:    `evidencias/README.md` e `evidencias/evidence-report.json` após a reemissão;
    56:    esse drift foi reportado, não transformado em violação de schema.
    57: 5. Permanecem pendentes a revisão independente e `d-review-findings`, o acceptance
    58:    do owner e `p-anonymity` por ausência da forbidden list.
    59: 
    60: ## Artefatos oficiais
    61: 
    62: - Citações, 40 inputs: [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v1/checks/citation-resolution.json](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v1/checks/citation-resolution.json), SHA-256 `480749ddcd63cbf68a9053cc63280c45a4dfd66808b23de00cf02b2240c306d9`.
    63: - Schemas, 23 inputs: [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v1/checks/schema-validation.json](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v1/checks/schema-validation.json), SHA-256 `f11fdd5a83ab03f1fa18204046b47ece1e3e91fec909ddce087c33c1d02129ba`.
    64: - Cobertura, 15 inputs: [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v1/checks/coverage.json](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v1/checks/coverage.json), SHA-256 `7acde7d08cbc3f1416661fa9000e75dff84a3ca8e9aafd665c3acf9a9141207f`.
    65: - Registro integral: [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v1/evidencias/evidence-report.json](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v1/evidencias/evidence-report.json), SHA-256 `28b3574e18bafe16019a40244c15834cbbcf61d8985ed96b24814bac654ee96f`.
    66: - Snapshots de 370 fontes: [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v1/evidencias/source-snapshots.json](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v1/evidencias/source-snapshots.json), SHA-256 `6240b20cc48cef4f005cda137a301195f4a48752b470ade5d5270f0ba90f80e1`.
    67: - Ledger: [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/production-cell-mapeamento/state/notes-status.jsonl](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/production-cell-mapeamento/state/notes-status.jsonl), SHA-256 `445654fd84d067c490d2f747d10e2e4c4969497cde330416fa13f3030765a6d4`.
    68: - Validator integral: [/tgdesenv/src/proj0/u4w7/home2/tmp/mapeamento-arquitetural/validator-round2-final.md](/tgdesenv/src/proj0/u4w7/home2/tmp/mapeamento-arquitetural/validator-round2-final.md).
    69: - Relatório detalhado da segunda rodada: [/tgdesenv/src/proj0/u4w7/home2/tmp/mapeamento-arquitetural/evidence-verifier.md](/tgdesenv/src/proj0/u4w7/home2/tmp/mapeamento-arquitetural/evidence-verifier.md).
    70: 
    71: # Atualização final — freshness após as últimas correções contratadas
    72: 
    73: ## Fechamento real desta etapa
    74: 
    75: As três gates do evidence-verifier foram novamente reavaliadas sobre os artefatos
    76: persistidos e permanecem `pass`. Suas magnitudes não mudaram. Os resultados de
    77: citação e schema foram reemitidos com novos hashes; cobertura permaneceu
    78: byte-idêntica porque dados e inputs não se alteraram.
    79: 
    80: | Gate/artefato | Resultado | Medição/hash final |
    81: | --- | --- | --- |
    82: | `d-citation-resolution` | **pass** | 2.422/2.422 evidências; 4.460/4.460 claims; 0 falhas, unknown refs ou missing guides |
    83: | `d-schema-validation` | **pass** | 16 documentos; 0 relações inválidas; 0 unknown fields |
    84: | `d-coverage` | **pass** | 10/10 elegíveis mapeadas; 3 not-library; 0 unexplained |
    85: | `d-dependency-evidence` (outro papel) | **pass** | 0 unsupported; 0 reversed; 87 inputs; scope 99/99 e 108 referências separado |
    86: | `d-diagram-consistency` (outro papel) | **pass** | 0 divergent IDs/edges; 0 stale images; scope 27/99 separado |
    87: | `p-form` no consolidado | **pass** | zero ocorrências após escape de `&lt;WORD&gt;` |
    88: 
    89: ## Resultados atualizados pelo evidence-verifier
    90: 
    91: - Citação, 40 inputs: [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v1/checks/citation-resolution.json](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v1/checks/citation-resolution.json),
    92:   **reemitido**, SHA-256 `f05ca8fbc7c74ca338fd42f9f29f421ede2f497981a50f1d4b25e8f68237426c`.
    93: - Schemas, 23 inputs: [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v1/checks/schema-validation.json](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v1/checks/schema-validation.json),
    94:   **reemitido**, SHA-256 `5f8d048993e79fe994da7d5440e1323afeadb4208023574e37b742cd8f33dc7a`.
    95: - Cobertura, 15 inputs: [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v1/checks/coverage.json](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v1/checks/coverage.json),
    96:   **byte-idêntica ao anterior**, SHA-256 `7acde7d08cbc3f1416661fa9000e75dff84a3ca8e9aafd665c3acf9a9141207f`.
    97: 
    98: ## Verificações e exit codes
    99: 
   100: - Reexecução de `check_mapping`: **exit 0**, sem findings.
   101: - Testes aplicáveis: **exit 0, 87 passed**.
   102: - Enforcer completo nos mesmos quatro arquivos Python: **zero violações**.
   103: - Sensitivity: **exit 0, 32/32 caught, 0 noisy**, 32/101 pares (31 %).
   104: - Validator integral com rubric hash, open-notes e `--determinism`: **exit 4**,
   105:   **0 blocking, 0 high, 0 medium, 0 low**. `p-sensitivity=pass` e
   106:   `m-determinism=pass`. Não há blockers ou high de produção.
   107:   Relatório: [/tgdesenv/src/proj0/u4w7/home2/tmp/mapeamento-arquitetural/validator-round3-final.md](/tgdesenv/src/proj0/u4w7/home2/tmp/mapeamento-arquitetural/validator-round3-final.md).
   108: 
   109: ## Lista exata de pendências restantes
   110: 
   111: 1. `d-review-findings`: ausente propositalmente até a revisão D/high.
   112: 2. `p-anonymity`: a parte de forbidden identifiers não tem forbidden list;
   113:    caminhos absolutos e datas medidos permanecem em zero.
   114: 3. Cinco grupos `p-declared` pelo estado contratual `proposed`:
   115:    - `bibliotecas/*.map.json`;
   116:    - `bibliotecas/*.md`;
   117:    - `revisao/independente.md`;
   118:    - `checks/review-findings.json`;
   119:    - `owner/acceptance.json`.
   120: 
   121: O manifest regenerado apresenta **7 current / 31 stale / 2 pending**; suas únicas
   122: entradas `pending` são `revisao/independente.md` e
   123: `checks/review-findings.json`. Não houve correção de artefatos alheios para obter
   124: verde. O estado mais recente das 19 notas continuou `fixed` e o ledger não foi
   125: modificado nesta etapa.
````


## Relatório de produção/correção — mapper-ent-sai-itp.md

**FONTE INTEGRAL:** `/tgdesenv/src/proj0/u4w7/home2/tmp/mapeamento-arquitetural/mapper-ent-sai-itp.md`  
**SHA-256:** `5832043e9555ebe5c5fd9054ee37a6281ec18fa1f9a8cb3db6e11abef605f41b`  
Prefixos `linha:` acrescentados; nenhuma linha da fonte foi omitida.

````markdown
     1: # Relatório do library-mapper: ent_itp e sai_itp
     2: 
     3: ## ent_itp — summary
     4: 
     5: - Checkout: `/tgdesenv/src/proj0/u4w7/src/itp/ent_itp`.
     6: - Branch/HEAD: `feature/parallel-index-feed` / `39d7a20c239ac1f5d8ec7c1092705655b65ee0ad`.
     7: - Root commit: `79a490cb8a33cc09c0be7a711467fbce249dc773`.
     8: - Working tree: `git status --short --branch` sem arquivos alterados, staged ou untracked; Não foi necessário isolar a working tree.
     9: - Escopo: quatro headers Comum formam a superfície C compartilhada; `FUNCAO_WS` é binding WebSintesi separado. Duas declarações de grid são implementadas no frontend. O parallel feed usa records base 1, slots por round e handles por worker, mas compartilha um filtro que ainda altera `word.index`.
    10: 
    11: ### Artefatos
    12: 
    13: - `/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v1/bibliotecas/ent_itp.map.json`
    14: - `/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v1/bibliotecas/ent_itp.md`
    15: 
    16: ### Contagens
    17: 
    18: - 4 camadas; 8 módulos.
    19: - 35 public APIs: 22 functions, 6 types, 6 constants e 1 binding entry point.
    20: - 9 states; 11 couplings; 5 limitations; 89 evidências.
    21: 
    22: ### Limitações para dependency-analyst
    23: 
    24: - Não houve build, testes ou `nm`; exportação foi derivada de headers compartilhados, fontes e flags/Build.
    25: - O parallel feed analisado abre partition 1 e não foi generalizado para múltiplas partitions.
    26: - `filter_trace` altera `word.index` no filtro compartilhado; thread safety fica `not established`.
    27: - Configuração de spill altera estado global de xtplib_c sem restauração local.
    28: - Reuso isolado da biblioteca precisa resolver `mod_obt_parm_grid_manual` e `crit_test_parm_grid_manual`, implementados no frontend.
    29: 
    30: ## sai_itp — summary
    31: 
    32: - Checkout: `/tgdesenv/src/proj0/u4w7/src/itp/sai_itp`.
    33: - Branch/HEAD: `feature/reorder-engine` / `a7c24873ec5182cb400f757c68168ea1a5daaac6`.
    34: - Root commit: `c68847ade5270e586db7718a68e78d6cb5ef7492`.
    35: - Working tree: alterações preservadas em `Comum/sai_itp.c`, `Comum/sai_itp.h`, `Websintesi/Fontes/sai_itp.c`, `Testes/val_reorder_engine.c`, mais `Obj/` untracked. `git diff --stat`: 419 inserções e 13 remoções nos quatro arquivos rastreados.
    36: - Escopo: todo o código do mapa veio de `git archive HEAD`, extraído em `/tgdesenv/src/proj0/u4w7/home2/tmp/mapeamento-arquitetural/sai_itp-head`. Nenhuma alteração posterior ao HEAD foi incorporada. O motor estagiado descrito já estava no HEAD.
    37: - Escopo arquitetural: `Comum/sai_itp.h` é o único public header compartilhado; `FUNCAO_WS` e `socket_tool_c` são bindings separados. O ctx opaco possui indexer, headers e posições do batch. O parallel feed termina na primeira troca de partition e segue por `uitp_indexer_add`.
    38: 
    39: ### Artefatos
    40: 
    41: - `/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v1/bibliotecas/sai_itp.map.json`
    42: - `/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v1/bibliotecas/sai_itp.md`
    43: 
    44: ### Contagens
    45: 
    46: - 4 camadas; 7 módulos.
    47: - 11 public APIs: 7 functions, 1 type, 1 constant e 2 binding entry points.
    48: - 6 states; 11 couplings; 6 limitations; 56 evidências.
    49: 
    50: ### Limitações para dependency-analyst
    51: 
    52: - Não houve build, testes ou `nm`; exportação foi derivada do header compartilhado e dos links WebSintesi/Promax.
    53: - As alterações da working tree e `Obj/` não entraram em nenhuma evidência do mapa.
    54: - Thread safety do mesmo ctx/handle e da configuração global fica `not established`.
    55: - Parallel feed não retoma após mudança de partition; paralelismo por invocações/partitions e OpenMP dentro do ctx são mecanismos distintos.
    56: - Sondas, números de desempenho e garantias mencionadas em comentários não foram tratados como medições.
    57: 
    58: ## Validações locais
    59: 
    60: Resultado completo: `/tgdesenv/src/proj0/u4w7/home2/tmp/mapeamento-arquitetural/local-validation.json`.
    61: 
    62: - `library-map.schema.json`: válido para os dois mapas, incluindo campos fechados, enums e padrões.
    63: - `evidence.schema.json`: válido para as 145 evidências (89 + 56).
    64: - Referências: conjunto de `evidence_refs` dos mapas igual ao catálogo do respectivo guia; cada uso aponta para id existente.
    65: - Citações: todos os paths existem no checkout ou no archive do HEAD; todas as linhas estão dentro dos arquivos; todos os símbolos não nulos foram encontrados no arquivo correspondente.
    66: - Links de canon/mapa: resolvidos localmente; termos proibidos: zero; caminhos absolutos nos artefatos contratados: zero.
    67: - Não foram emitidos resultados compartilhados `checks/`, catálogos globais de API/state ou alterações no inventário/round-record.
    68: 
    69: SHA-256: `/tgdesenv/src/proj0/u4w7/home2/tmp/mapeamento-arquitetural/artifact-sha256.txt`.
    70: 
    71: ## Limitações do trabalho
    72: 
    73: - Os resultados são locais ao library-mapper; não substituem as gates `d-*` nem a revisão independente.
    74: - Não houve execução runtime, compilação, suite de testes ou inspeção de symbol tables.
    75: - Não foram alterados canon, schemas, layout, inventário, outros mapas, checkouts de código ou estado compartilhado.
````


## Relatório de produção/correção — mapper-geovation-fix-1.md

**FONTE INTEGRAL:** `/tgdesenv/src/proj0/u4w7/home2/tmp/mapeamento-arquitetural/mapper-geovation-fix-1.md`  
**SHA-256:** `47b67e5cbf25b395d91029624675a19ac84faaeef8c50106923979c0064b30e6`  
Prefixos `linha:` acrescentados; nenhuma linha da fonte foi omitida.

````markdown
     1: # Correção Geovation — notes:1
     2: 
     3: ## Diagnóstico e origem da correção
     4: 
     5: Caso (a): referência abreviada inválida em prosa. O guia continha `evidence:geovation:*` na explicação da classificação das alegações. O parser identifica o trecho como `evidence:geovation`, um ID que não existia na raiz do mapa. Não faltava evidência arquitetural, portanto nenhum ID fictício ou catálogo extra foi criado.
     6: 
     7: A frase foi substituída por texto que aponta genericamente para as referências completas do catálogo, sem formar outro evidence ID. O mapa JSON não foi alterado e as 59 evidências reais e todas as contagens foram preservadas.
     8: 
     9: ## Artefatos
    10: 
    11: - Guia corrigido: [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v1/bibliotecas/ent_geovation_sai_geovation.md](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v1/bibliotecas/ent_geovation_sai_geovation.md)
    12: - Mapa preservado: [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v1/bibliotecas/ent_geovation_sai_geovation.map.json](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v1/bibliotecas/ent_geovation_sai_geovation.map.json)
    13: - Relatório desta correção: [/tgdesenv/src/proj0/u4w7/home2/tmp/mapeamento-arquitetural/mapper-geovation-fix-1.md](/tgdesenv/src/proj0/u4w7/home2/tmp/mapeamento-arquitetural/mapper-geovation-fix-1.md)
    14: 
    15: ## Validação
    16: 
    17: `check_mapping.py` foi executado sem `--emit-results` e sem `--summary-json`.
    18: 
    19: Exit code: **0**.
    20: 
    21: Totais do universo atual:
    22: 
    23: - `d-citation-resolution`: pass.
    24: - `d-schema-validation`: pass.
    25: - `d-coverage`: pass.
    26: - 2390 citações resolvidas: 2390 verified, 0 failed; 100,00%.
    27: - 0 unknown evidence references.
    28: - 0 unreferenced structural claims.
    29: - 0 failed claims.
    30: - 0 missing guides.
    31: - 0 invalid documents/relationships em 16 schema documents; 0 unknown fields.
    32: - 10 identidades elegíveis accounted com 10 mapas reais; 0 unexplained; 3 exclusões automáticas not-library; 0 stale pending statuses.
    33: - 0 finding groups; 0 occurrences.
    34: 
    35: Verificação específica posterior: a raiz do mapa mantém 59 evidências; o guia contém zero referências desconhecidas em relação a essa raiz e não contém mais a abreviação diagnosticada.
    36: 
    37: Nenhum catálogo global, check, inventário, nota, round-record ou outro mapa foi alterado. Nenhum resultado compartilhado foi emitido.
````


## Relatório de produção/correção — mapper-geovation.md

**FONTE INTEGRAL:** `/tgdesenv/src/proj0/u4w7/home2/tmp/mapeamento-arquitetural/mapper-geovation.md`  
**SHA-256:** `e59ddb9e216980f59af1603637edc8e7ac6a43f5a47a0e46a79f0cf4cb057c75`  
Prefixos `linha:` acrescentados; nenhuma linha da fonte foi omitida.

````markdown
     1: # Relatório do mapper — ent_geovation_sai_geovation
     2: 
     3: ## Resultado
     4: 
     5: Mapa e guia produzidos para uma única project identity com dois perfis de checkout. Não houve escrita nos projetos analisados, build, execução, rede, commit ou alteração de inventário/canon/cell/shared state.
     6: 
     7: Artefatos:
     8: 
     9: - [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v1/bibliotecas/ent_geovation_sai_geovation.map.json](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v1/bibliotecas/ent_geovation_sai_geovation.map.json)
    10: - [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v1/bibliotecas/ent_geovation_sai_geovation.md](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v1/bibliotecas/ent_geovation_sai_geovation.md)
    11: 
    12: ## Identidade e contagens
    13: 
    14: - Root commit compartilhado: cb2d1f381149185d0062da14b1bc5a54a68f85ab.
    15: - Entrada: branch fix/missing-xtplib_c-link, HEAD 0bfc01128c93ebb49053ce1fe99f2b3b7cc31554, dirty status vazio.
    16: - Saída: branch master, HEAD 1a7c232897d552c26ab3df14c768d69e4f1de682, dirty status vazio.
    17: - 4 camadas, 8 módulos, 2 public APIs de integração, 9 objetos de state, 8 acoplamentos, 7 limitações e 59 evidências.
    18: - Zero public headers instalados/exportados evidenciados. A superfície pública é FUNCAO_WS em dois executáveis distintos; símbolos globais de helpers não foram promovidos a public API sem exportação/header.
    19: 
    20: ## Diferenças essenciais entre perfis
    21: 
    22: - Entrada: Geovation → tupi; saída: tupi → Geovation.
    23: - Entrada seleciona pipe/disco por flag; saída abre leitura sequencial e consulta tupi_is_pipe.
    24: - Entrada lê batches de até 100000 traces do Geovation e chama tupi_write por trace; saída lê até 1000 traces por batch em tupi e chama g2_writer_write por batch.
    25: - Apenas a entrada possui filtros key/range, header-only, TRC_TYPE, metadata de aquisição, grid opcional e header summary.
    26: - A entrada tem dependências adicionais de link CONVPROJCOOR, grid, itp_header_summary_lib e xtplib_c. O HEAD de entrada adiciona xtplib_c; a diferença foi preservada como divergência de perfil, não classificada como bug.
    27: 
    28: ## Validação local
    29: 
    30: - jsonschema draft-07: pass.
    31: - Correspondência completa IDs usados/definidos: 59/59.
    32: - path:line e símbolo: pass para as 59 evidências.
    33: - Links canônicos e JSON: pass.
    34: - Camadas, referências estruturais, seções obrigatórias, termos proibidos, caminhos absolutos/datas no guia: pass.
    35: 
    36: ## Limitações
    37: 
    38: - Sem build/teste novo; objetos e executáveis existentes foram usados somente para inspeção suplementar por nm e não provam correspondência com os HEADs.
    39: - Ownership/destruição de map_words e cleanup do diretório temporário de grid não estabelecidos nos adapters.
    40: - Thread safety/reentrância de entrypoints e providers externos não estabelecidos; apenas o fluxo local sequencial foi comprovado.
    41: - tupi_write, g2_writer_write e extract_query têm retornos não verificados nos call sites lidos; não houve inferência de bug ou comportamento interno dos providers.
    42: - Dependências apenas de PACOTE_LIBS/G2_INFO_LINK foram mantidas distintas de dependências diretas por include/símbolo.
````


## Relatório de produção/correção — mapper-itp-external.md

**FONTE INTEGRAL:** `/tgdesenv/src/proj0/u4w7/home2/tmp/mapeamento-arquitetural/mapper-itp-external.md`  
**SHA-256:** `38ee766c898f937df55d5c3dc0040c4e8958c58843765b811f42faa07f57a744`  
Prefixos `linha:` acrescentados; nenhuma linha da fonte foi omitida.

````markdown
     1: # Handoff arquitetural — `itp-external`
     2: 
     3: Escopo: somente leitura do checkout selecionado e comparações locais necessárias com os quatro projetos internos homônimos. Nenhum código, canon, schema, layout, estado compartilhado, validator report ou mapa foi alterado. Não houve build, execução de testes, rede, `gh`, commit ou escrita em `round-record.jsonl`.
     4: 
     5: ## 1. Identity and coverage
     6: 
     7: - `library_id`: `itp-external`.
     8: - `root_commit` no inventário: `aeb1c3fc79999918e65020782df1532e52a613e7`.
     9: - `map_path` contratado: `bibliotecas/itp-external.map.json`; este arquivo não existia no diretório contratado no momento da leitura e não foi criado por este trabalho.
    10: - Checkout selecionado: `itp-external`, branch `main`, HEAD `5cf7f7267c32192e339e10e6deddb4d6d810e2c0`.
    11: - `git status --short --branch`: somente `## main...origin/main`; working tree e index limpos, sem marcadores ahead/behind.
    12: - O remote local confirma a separação do repositório externo e não foi contactado. O README declara compartilhamento de código entre Petrobras e parceiros para obrigações contratuais ligadas a ITP (`README.md:1-11`). A declaração de finalidade foi reancorada nos quatro artefatos estáticos dos Makefiles.
    13: - Classificação obrigatória para o grafo: **`external/vendored: reference by default`**. Não editar os snapshots.
    14: - Há uma única project identity, `itp-external`, contendo quatro snapshots/módulos de distribuição. Eles não viram quatro project identities novas. Também não se fundem com as project identities internas `itp`, `tupi`, `uitp_indexer` e `xtplib_c`, que têm outros root commits.
    15: - Pacote: quatro bibliotecas estáticas, dois exemplos, quatro conjuntos de dados e um manual PDF. O README associa `libitp.a` ao low-level I/O, `libtupi.a` ao high-level handling, `libxtplib_c.a` ao suporte de índices e `libuitp_indexer.a` à indexação e leitura indexada (`README.md:11-29`; amostras em `README.md:31-42`).
    16: 
    17: ### Contagens mecânicas
    18: 
    19: `C` e `H` contam arquivos rastreados com essas extensões; `Makefile` é separado. “Funções” conta símbolos `prototype` ou `function` retornados por `uctags -x --c-kinds=+p` nos headers indicados, sem contar tipos, macros ou enumeradores.
    20: 
    21: | Snapshot | Arquivos rastreados | Composição | Módulos arquiteturais usados neste handoff | Funções declaradas na superfície anotada |
    22: | --- | ---: | --- | ---: | ---: |
    23: | `libitp` | 33 | 14 C + 8 H públicos + 10 H privados + 1 Makefile | 5 | 109 nos 8 headers `itp/*.h` |
    24: | `libtupi` | 22 | 9 C + 9 H públicos + 3 H de suporte/SWIG + 1 Makefile | 7 | 121 nos 9 headers `tupi/*.h` |
    25: | `libuitp_indexer` | 6 | 2 C + 3 H + 1 Makefile | 2 | 11 nos 3 headers |
    26: | `libxtplib_c` | 23 | 9 C + 13 H + 1 Makefile | 6 | 26 em `XTP.h`; 35 ao incluir `xtp_word.h` nos headers análogos aos exportados pelo projeto interno atual |
    27: | Exemplos | 4 | 2 C + 2 Makefiles | 2 executáveis | não contados como bibliotecas |
    28: | Dados | 218 | 4 conjuntos de dados | — | — |
    29: | Documentação | 1 | `doc/refman.pdf` | — | — |
    30: | Raiz | 2 | README + `.gitignore` | — | — |
    31: 
    32: Total rastreado: 309 arquivos.
    33: 
    34: ## 2. Proveniência, versões e licenças
    35: 
    36: ### `libitp`
    37: 
    38: - Última alteração do snapshot na história local: `f2044521c2ea36cd5dba11917f8ee13dc1cc6121`, cujo subject registra sincronização por tag e declara `itp=R1_5_5` e `tupi=R1_6_3`. Esse commit alterou oito arquivos somente em `libitp`.
    39: - Verificação independente: ao remover apenas o prelúdio de copyright da distribuição quando presente, **32/32 arquivos C/H** coincidiram byte a byte com `itp:R1_5_5`.
    40: - Conclusão limitada: há evidência forte para `R1_5_5`; ela não transforma o snapshot na project identity interna nem implica igualdade com o HEAD interno atual.
    41: - `ITP_VERSION 89` (`libitp/config.h:21`) é a versão do dado/formato usada pelo descritor, não substitui a versão de release do snapshot.
    42: 
    43: ### `libtupi`
    44: 
    45: - A mesma mensagem de sincronização declara `tupi=R1_6_3`. O caminho não recebeu alteração nesse commit, portanto a versão não foi inferida somente do subject.
    46: - Verificação independente: após remover somente o mesmo prelúdio quando presente, **21/21 arquivos C/H** coincidiram byte a byte com `tupi:R1_6_3`.
    47: - Conclusão limitada: snapshot compatível com `R1_6_3` sob essa normalização estrita; não há prova de commit-fonte único checkout a checkout.
    48: 
    49: ### `libuitp_indexer`
    50: 
    51: - Snapshot introduzido no checkout externo por `03b8bfdf3ab551c33ef7425a192b0dbbfaada424`.
    52: - Nenhum tag local examinado do projeto interno teve 5/5 arquivos C/H idênticos. O melhor tag na medição teve somente 3/5.
    53: - Busca por git blob em 578 commits locais encontrou **19 commits com 5/5 C/H idênticos**; portanto não existe commit-fonte único demonstrado. Extremos na ordem retornada por `rev-list`: `d79cb5c0e76360675eebe1895f69f1c7723b461b` e `564071520bac2410eee43128acb138cc8aadad0b`.
    54: - Conclusão: conteúdo rastreável a implementações internas, mas **versão/commit de origem não determinado**; não criar nova project identity por essa ambiguidade.
    55: 
    56: ### `libxtplib_c`
    57: 
    58: - Snapshot introduzido por `d2cd89a4f09f7f79df64e214a87eef6c54f2ddf1`.
    59: - Nenhum tag local teve 22/22 arquivos C/H idênticos; os melhores tags medidos tiveram 17/22.
    60: - Busca por git blob em 262 commits encontrou exatamente **2 commits com 22/22 C/H idênticos**: `f137ccee0c5a0beb7f05f27f6246d6a1a59e5aec` e o merge `5189da033ed4ddb485aafa2485c20dc3b382f0d0`.
    61: - Conclusão: conteúdo integralmente correspondente a dois estados internos equivalentes para os arquivos medidos, mas **versão/commit de origem não único**. `XTP_VERSION 1` (`libxtplib_c/xtp_const.h:4`) é a versão do índice persistido, não a versão de release da biblioteca.
    62: 
    63: ### Licença e componentes de terceiros
    64: 
    65: - O README declara código proprietário/confidencial de titularidade Petrobras (`README.md:3-7`), e os fontes de `libitp`/`libtupi` repetem aviso proprietário.
    66: - `libitp/khash.h` contém MIT License e identifica khash 0.2.8 (`libitp/khash.h:6-29,131`), incluído por `descriptor_file.c` (`libitp/descriptor_file.c:27`).
    67: - `libxtplib_c/sglib.h` identifica SGLIB 1.0.4 e seus termos próprios (`libxtplib_c/sglib.h:3-12`), incluído em leitura/busca (`libxtplib_c/xtp_reader.c:10`; `libxtplib_c/xtp_find.h:5`).
    68: - Preservar os avisos específicos de khash e SGLIB; a prosa geral do README não autoriza apagar nem harmonizar essas licenças por inferência.
    69: 
    70: ## 3. Layers and responsibilities
    71: 
    72: ### `libitp` — low-level data, metadata e record I/O
    73: 
    74: 1. **Public contract:** tipos, configuração, status, palavras padrão e entry points em `libitp/itp/*.h`.
    75: 2. **Data/descriptor:** criação/abertura e metadados em `data.c`, `itp_data_descriptor.c`, `descriptor.c`, `descriptor_words.c`, `descriptor_file.c`, `word_lists.c` e `word.c`.
    76: 3. **Partition/segment:** abertura e navegação hierárquica, record count e record read/write em `partition.c` e `segment.c`.
    77: 4. **Persistence/tolerant I/O:** `segment_file.c`, `tolerant_io.c` e `filesystem.c`; filesystem, CRC, retry e escrita/leitura de records.
    78: 5. **Support:** `checksum.c`, `khash.h`, tipos privados e constantes de configuração.
    79: 
    80: API relevante: `itp_config_build`; `itp_descriptor_new/load/copy/free`; `itp_data_create/open/close`; `itp_partition_open/close`; `itp_segment_open/close_read/close_write`; accessors de words/values e record I/O. Evidências: `libitp/itp/data.h:51-74`, `libitp/itp/descriptor.h:58-100`, `libitp/itp/partition.h:41-48`, `libitp/itp/segment.h:40-55`.
    81: 
    82: `itp_data_t`, `itp_descriptor_t`, `itp_partition_t` e `itp_segment_t` são opaque na public API; `itp_word_t`, `itp_value_t` e `itp_configuration_t` expõem layout. A camada C usa `extern "C"` para consumidores C++; não foi encontrado binding gerado nesse snapshot.
    83: 
    84: ### `libtupi` — composição high-level sobre `libitp`
    85: 
    86: 1. **Types/state:** `tupi_types.h` e `tupi_types.c` definem objetos públicos e seus estados.
    87: 2. **I/O/data map:** `tupi_io.c`, `tupi_data_map.c` para open/read/write/random access e posicionamento.
    88: 3. **Iterators:** `tupi_iterator.c` e flags de navegação em `tupi_data`.
    89: 4. **Words:** `tupi_word.c` para metadados e valores de header/global/sort words.
    90: 5. **Traces:** `tupi_trace.c` para buffers de header e samples.
    91: 6. **Metadata:** `tupi_metadata.c` para Grid/Historico/Indice, cópia e links.
    92: 7. **Error/cleanup/SWIG support:** `tupi_error.c`, `tupi_cleanup.c`, `dbg.h` e `tupi_swig.h`.
    93: 
    94: `tupi/tupi.h` é o umbrella da public API e inclui types, error, I/O, iterator, metadata, word e trace (`libtupi/tupi/tupi.h:17-23`). O fluxo real do exemplo é `tupi_new_data`, `tupi_open_read`, `tupi_new_trace`, iteração e cleanup (`code-samples/sample/sample.c:43-58`). Named pipe é configurado por `tupi_set_pipe` e respeitado por read/write (`libtupi/tupi/tupi_io.h:404-428`; `libtupi/tupi_io.c:767-780`).
    95: 
    96: `tupi_swig.h` contém um template `%extend` para construção/destruição e wrappers (`libtupi/tupi_swig.h:17-52`), mas o snapshot não contém regra SWIG/CMake nem binding gerado. Não classificá-lo como public API instalada só pela presença do arquivo.
    97: 
    98: ### `libuitp_indexer` — criação e consumo de índices
    99: 
   100: 1. **Index writer:** `uitp_indexer.c/.h`; init por dataset/partition, attach de records por word values, finish e transição de partition.
   101: 2. **Indexed iterator:** `uitp_indexed_iter.c/.h`; consulta XTP, filtros, ordenação e leitura random via Tupi. `uitp_indexer_err.h` define o status compartilhado.
   102: 
   103: Public API: cinco funções em `uitp_indexer.h` (duas init, add, need_calculate e finish) e seis em `uitp_indexed_iter.h` (init, has_next, duas next, finish e get_trace_index), totalizando 11. O exemplo demonstra criação dos índices e reinicialização para iteração filtrada/ordenada (`code-samples/sample_index/sample_index.c:53-69,90-123`).
   104: 
   105: ### `libxtplib_c` — XTP em RAM e persistência de índices
   106: 
   107: 1. **Dataset reader:** `xtp_reader.c` para agregação multi-partition e consultas.
   108: 2. **Partition reader:** `xtp_part_reader.c` para open/destroy e consulta de uma partition.
   109: 3. **Writer:** `xtp_writer.c` e `xtp_writer.h` para criação e escrita do `XTP_Part` em RAM.
   110: 4. **Words/find:** `xtp_word.c`, `xtp_find.c` e estruturas SGLIB.
   111: 5. **Serialization/support:** `byte_ops.c`, `dyn_array.c`, `file_utils.c`, `properties.c` e `dbg.h`.
   112: 6. **Public types/status:** `XTP.h`, `xtp_types.h`, `xtp_const.h`, `xtp_ret_codes.h`, `xtp_word.h`.
   113: 
   114: `XTP.h` contém 26 funções para dataset/partition read e writer em RAM (`libxtplib_c/XTP.h:54-302`). `xtp_word.h` acrescenta nove declarações; ele é exportado pelo projeto interno atual, mas não há regra de instalação no snapshot para provar que essa superfície já era formalmente pública. Tipos como `XTP_Data`, `XTP_Part`, `XTP_Index` e `XTP_Word_List` têm layout público (`libxtplib_c/XTP.h:13-45`); `xtp_types.h` ainda expõe buckets, árvore e buffers (`libxtplib_c/xtp_types.h:12-53`).
   115: 
   116: ## 4. Dependências evidenciadas para o dependency-analyst
   117: 
   118: Direção: **consumer → provider**. Não usar coincidência de nomes entre snapshots e projetos internos como aresta.
   119: 
   120: | Consumer nesta distribuição | Provider | Evidência `include` / `symbol` / `link` |
   121: | --- | --- | --- |
   122: | `itp-external:libtupi` | `itp-external:libitp` | Seis includes low-level em `libtupi/tupi/tupi_types.h:17-22`; compile include path em `libtupi/Makefile:9`; chamadas como `itp_descriptor_free` em `libtupi/tupi_io.c:823`. |
   123: | `itp-external:libuitp_indexer` | `itp-external:libtupi` | Includes em `libuitp_indexer/uitp_indexer.c:14-16`; chamadas `tupi_get_num_reg_part` e `tupi_get_header_word_value` em `libuitp_indexer/uitp_indexer.c:105-109`. |
   124: | `itp-external:libuitp_indexer` | `itp-external:libitp` | Include em `libuitp_indexer/uitp_indexer.c:13`; chamada `itp_value_to_double` em `libuitp_indexer/uitp_indexer.c:110`. |
   125: | `itp-external:libuitp_indexer` | `itp-external:libxtplib_c` | `XTP.h` em `libuitp_indexer/uitp_indexer.h:14`; uso de `xtp_part_*` em `libuitp_indexer/uitp_indexer.c:41-72,91-110`; `xtp_open/destroy` em `libuitp_indexer/uitp_indexed_iter.c:141-145`. |
   126: | `itp-external:sample` | `itp-external:libtupi`, `itp-external:libitp` | `tupi/tupi.h` em `code-samples/sample/sample.c:9`; `LIBS=-ltupi -litp` e regra de link em `code-samples/sample/Makefile:10,32-33`. |
   127: | `itp-external:sample_index` | quatro snapshots | Includes Tupi/UITP em `code-samples/sample_index/sample_index.c:7-9`; `LIBS` contém `-ltupi -litp -luitp_indexer -lxtplib_c` e a regra executável depende das quatro (`code-samples/sample_index/Makefile:10,24-39`). |
   128: | `itp-external:libitp` | `third_party:khash` | Include `libitp/descriptor_file.c:27`; MIT License no próprio `libitp/khash.h:6-29`. |
   129: | `itp-external:libxtplib_c` | `third_party:sglib` | Includes em `libxtplib_c/xtp_reader.c:10` e `libxtplib_c/xtp_find.h:5`; versão/termos em `libxtplib_c/sglib.h:3-12`. |
   130: | `itp-external:libitp`, `libtupi`, `libxtplib_c` | `system:c_posix_math` | C99/POSIX/Linux e libc: `mkfifo`, `open/read/write/close` em `libitp/data.c:172-184,221-223`; `fabs/fabsf` em `libitp/word.c:122-128`; `fabs` em `libxtplib_c/xtp_find.c:14`. |
   131: 
   132: Os quatro Makefiles produzem archives com `ar q`; eles não resolvem nem propagam um target de link entre bibliotecas (`libitp/Makefile:6-25`; mesmo padrão nos outros três). A resolução final aparece nos programas exemplo. Não emitir aresta `link` de `libtupi` para `libitp` só por causa de `CFLAGS`; arestas de compile são `include`, e as chamadas comprovadas são `symbol`.
   133: 
   134: Escopo para o grafo global: um provider `itp-external:*` deve conservar proveniência `external/vendored`, inclusive quando o consumer também estiver na distribuição, salvo convenção explícita diferente do dependency-analyst. Esses providers não podem ser reescritos como `itp`, `tupi`, `uitp_indexer` ou `xtplib_c` internal. Arestas internas aos projetos atuais são nós distintos: por exemplo, `tupi/Fontes/CMakeLists.txt:95` liga `tupi::tupi` a `itp::itp`, e `uitp_indexer/Fontes/CMakeLists.txt:52-54` liga o target interno aos três targets internos.
   135: 
   136: Busca literal por `itp-external` nos checkouts internos elegíveis, excluindo `.git`, builds, `Obj`, `Lib`, `.venv` e worktrees auxiliares, não encontrou referência direta. Portanto não há aresta comprovada `internal project → itp-external` nesta cobertura local. A busca não cobre produção remota nem consumidores externos ao tree.
   137: 
   138: ## 5. Ownership, lifetime, state e concorrência
   139: 
   140: ### `libitp`
   141: 
   142: - `itp_descriptor_new/load/copy` aloca e `itp_descriptor_free` finaliza/libera (`libitp/descriptor.c:56-95,107-119`). O descritor contém arrays inline, sem ponteiros de estado dinâmico (`libitp/descriptor_priv.h:26-40`).
   143: - `itp_data_open` aloca o handle; o descritor é copiado por valor ou carregado no próprio objeto (`libitp/data.c:115-159,207-209`). `itp_data_close` fecha o pipe e libera o handle (`libitp/data.c:214-226`).
   144: - `itp_data_t` guarda path, descritor inline, partition count, configuração, fd de pipe e flag `is_pipe_empty` (`libitp/private_types.h:24-31`). Partition e segment carregam estado de posição e referências para níveis superiores (`libitp/private_types.h:33-56`); seus pares open/close estão em `partition.c:45-91` e `segment.c:59-108`.
   145: - Não foi encontrada disciplina documental de thread safety compartilhando handles. Classificar `thread_safety=not-established`, não presumir segurança por ausência de global mutável.
   146: 
   147: ### `libtupi`
   148: 
   149: - O caller possui a struct `tupi_data`, normalmente por valor; `tupi_new_data` zera e inicializa campos, aloca paths e descriptor (`libtupi/tupi_io.c:130-181`). `tupi_delete_data` fecha se necessário e libera paths, map e descriptor, sem liberar a struct do caller (`libtupi/tupi_io.c:808-826`).
   150: - `tupi_data` expõe ponteiros para `itp_descriptor_t`, `itp_data_t`, partition/segment atuais, posições 1-based, `data_state`, modos, flags dos iteradores, map e layout (`libtupi/tupi/tupi_types.h:148-197`). Isso acopla public type, estado e lifetime dos dois níveis.
   151: - Trace também pertence ao caller como struct; `tupi_new_trace*` aloca os buffers conforme o data aberto e `tupi_delete_trace*` libera os buffers, não a struct (`libtupi/tupi_trace.c:21-64,145-166`).
   152: - `tupi_get_descriptor` retorna referência para o descriptor interno (`libtupi/tupi/tupi_io.h:506-512`), enquanto `tupi_set_descriptor` exige data fechado (`libtupi/tupi/tupi_io.h:495-504`).
   153: - Estado altamente mutável por handle; `thread_safety=not-established`.
   154: 
   155: ### `libuitp_indexer`
   156: 
   157: - `uitp_indexer` contém `new_words_size`, `has_index`, `XTP_Part` por valor e array `new_words` (`libuitp_indexer/uitp_indexer.h:22-27`). `uitp_indexer_init_partition` aloca/copia words e abre/cria a parte XTP; `uitp_indexer_finish` escreve se necessário, destrói a parte, libera words e zera o objeto (`libuitp_indexer/uitp_indexer.c:25-78,121-131`).
   158: - `uitp_indexed_iterator` contém um `tupi_data` por valor, `trace_list`, tamanho e cursor (`libuitp_indexer/uitp_indexed_iter.h:20-27`). init carrega XTP, calcula filtro/ordenação e abre Tupi random; finish deleta o data interior e libera a lista (`libuitp_indexer/uitp_indexed_iter.c:131-169,197-200`).
   159: - **Shared-state crítico:** `struct word_map *map` é global (`libuitp_indexer/uitp_indexed_iter.c:20-31`). init_map atribui o global; `qsort` o consome no comparador; clean_map o zera (`libuitp_indexer/uitp_indexed_iter.c:45-63,99-128`). Inicializações concorrentes compartilhariam esse estado e exigiriam sincronização externa ou mudança de desenho. Não foi encontrada documentação formal de thread safety; usar `not-established` no catálogo sem apagar o acoplamento comprovado.
   160: 
   161: ### `libxtplib_c`
   162: 
   163: - Objetos `XTP_Data` e `XTP_Part` pertencem ao caller como structs, com ponteiros internos inicializados por open/create. `xtp_destroy` libera apenas o conteúdo de `XTP_Data`, não o ponteiro da struct; `xtp_part_destroy` faz o equivalente para `XTP_Part` (`libxtplib_c/XTP.h:54-63,161-170`).
   164: - Vetores retornados por `xtp_get_trace_indexes`, `xtp_get_word_values`, `xtp_get_words` e equivalentes são alocados para o caller liberar (`libxtplib_c/XTP.h:66-105,173-202`).
   165: - Palavras e índices formam estado mutável por objeto, com buckets e árvores. Não foi encontrada disciplina de compartilhamento entre threads: `not-established`.
   166: 
   167: ## 6. Build e diferenças de escopo face aos projetos internos
   168: 
   169: Baseline de comparação: HEADs internos locais `595fc12e0fc5e74ff54b46c66f99906e0be857d4` (`itp`), `fc30525a444f9dd385e93e9f855d6ae06e85eeff` (`tupi`), `8c4f34777c5207570ee62c6de9c05991d1b5f2fb` (`uitp_indexer`) e `8be9a2b1b959f5a1857d015f1e84fed976d425c3` (`xtplib_c`). Essa baseline serve para medir diferenças, não para atribuir releases aos snapshots.
   170: 
   171: | Snapshot | Comparação local de C/H | Expansão observada no projeto interno atual |
   172: | --- | --- | --- |
   173: | `libitp` | 32 no snapshot versus 42 no interno; todos os 32 nomes presentes. Após normalizar apenas o prelúdio de copyright, 8 idênticos e 24 diferentes; 10 arquivos só no interno. | Cinco famílias de iteradores adicionais (.c/.h) e 70 funções a mais na public API: 179 internas versus 109 compartilhadas com o snapshot. O projeto atual também adiciona três funções em headers antigos, incluídas nessas 70. |
   174: | `libtupi` | Mesmos 21 nomes C/H; após normalização, 14 idênticos e 7 diferentes; nenhum arquivo exclusivo por nome. | API atual 122 versus 121; somente `tupi_err_msg` é exclusivo do HEAD atual. O projeto adiciona bindings/builds Fortran/Python/SWIG fora do conjunto C/H comparado. |
   175: | `libuitp_indexer` | 5 versus 13; 1 byte-idêntico, 4 diferentes e 8 exclusivos do interno. | Feed, custom path, OpenMP, processors e bindings Fortran; 35 funções internas versus 11 compartilhadas. |
   176: | `libxtplib_c` | 22 versus 38; 10 byte-idênticos, 9 diferentes, 3 só no snapshot (`file_utils.c/.h`, `xtp_writer.h`) e 19 só no interno. | Read API e external-sort writer, async runs, OpenMP hook, zones/range/wordmap/block sizing; 110 funções internas versus 35 compartilhadas nos headers análogos. |
   177: 
   178: Build dos snapshots: quatro Makefiles independentes, GCC, C99, `-O2 -march=native -D_GNU_SOURCE`, include paths locais e `ar q` (`libitp/Makefile:6-25`; `libtupi/Makefile:6-25`; `libuitp_indexer/Makefile:6-25`; `libxtplib_c/Makefile:6-25`). Não há Makefile raiz, CMake, install target, export target, package config ou testes na distribuição. `-march=native` ancora otimização ao host de build e deve entrar como acoplamento de build.
   179: 
   180: Build interno atual: CMake e targets namespaced; C11; instalação com `FILE_SET HEADERS`; bindings Fortran/SWIG em ITP/Tupi (`itp/Fontes/CMakeLists.txt:36-77,121-154`; `tupi/Fontes/CMakeLists.txt:23-53,95-117`); Fortran/feed/OpenMP no indexer (`uitp_indexer/Fontes/CMakeLists.txt:1-18,52-66`); Threads e hook OpenMP em XTP (`xtplib_c/Fontes/CMakeLists.txt:35-53,61-78`). Esses recursos não devem ser retroprojetados nos snapshots.
   181: 
   182: ## 7. Coupling, invariants e riscos
   183: 
   184: 1. **Colisão de símbolos:** as superfícies equivalentes dos snapshots são subconjuntos nominais das atuais: 109 `itp_*`, 121 `tupi_*`, 11 `uitp_*` e 35 `xtp_*`. Se snapshot e interno forem incluídos/linked juntos, headers homônimos serão escolhidos por ordem de include path e definições homônimas poderão colidir ou se combinar com ABI incompatível. Não afirmar erro de link universal: com archives, o resultado depende dos objetos efetivamente extraídos e da ordem.
   185: 2. **Namespacing do grafo:** prefixar módulos/apis/arestas com o snapshot (`itp-external:libitp:...` etc.) para impedir colisão com APIs das project identities internas. Manter uma única `library_id=itp-external` e snapshots como módulos, sem gerar identities novas.
   186: 3. **ABI de public types:** `tupi_data` expõe ponteiros low-level, posição e iterators; `uitp_indexer` embute `XTP_Part`; XTP expõe listas, buckets e árvores. Misturar headers de releases diferentes altera o contrato binário mesmo quando nomes de função coincidem.
   187: 4. **Format versus release:** ITP 89 e XTP 1 são versões dos formatos, não dos pacotes. A compatibilidade de formato não prova compatibilidade de API/ABI.
   188: 5. **Named pipe POSIX, não HTTP/proxy:** `itp_data_open` usa `mkfifo` e file descriptors (`libitp/data.c:164-195`); o protocolo envia `ACK`/`EOT`, tamanhos e payloads de header/samples (`libitp/data.c:214-223,273-365,376-395`). Não foi encontrada implementação HTTP, socket ou proxy nos quatro snapshots; URLs aparecem somente em comentários de referência.
   189: 6. **Shared mutable iterator state:** o global `map` de `uitp_indexed_iter.c` torna a construção/ordenação do iterator acoplada entre chamadas e impede presumir independência de objetos.
   190: 7. **Static archive boundary:** os snapshots não propagam targets de dependência. O consumidor final precisa fornecer providers na ligação; include paths de compilação não são evidência de link.
   191: 8. **Licença heterogênea:** notices Petrobras, MIT e SGLIB coexistem no pacote; redistribuição deve preservar cada texto, sem conclusão jurídica automática.
   192: 9. **Build portátil:** `-march=native`, Linux/POSIX e C99 diferem do build CMake/C11 atual e podem afetar reprodutibilidade e compatibilidade de plataforma.
   193: 
   194: ## 8. Validações locais
   195: 
   196: - Inventário completo validado contra `library-inventory.schema.json`: **válido**.
   197: - 25 evidências representativas de build/header/source validadas contra `evidence.schema.json` e resolvidas em arquivo, linha e símbolo no checkout atual: **25 verificadas, 0 falhas**.
   198: - Contagens de arquivos por `git ls-files`; contagens de APIs por `uctags -x --c-kinds=+p --fields=+n`.
   199: - Versões `R1_5_5`/`R1_6_3`: comparação exata após remoção exclusiva do prelúdio literal de copyright da distribuição.
   200: - Correspondência dos outros snapshots: `git hash-object --no-filters` + `git ls-tree` sobre 578 commits (`uitp_indexer`) e 262 (`xtplib_c`); nenhum checkout alterado.
   201: - Schema/evidência foram executados localmente sem emitir `checks/*`, validator report ou resultado compartilhado de outra fase.
   202: 
   203: ## 9. Limitações
   204: 
   205: - Não houve compilação nem execução para preservar o checkout somente leitura; portanto não se afirma sucesso de link/run nem cobertura de comportamento dinâmico.
   206: - Os quatro Makefiles não têm install manifest. A classificação pública usa headers namespaced/consumidos por exemplos ou outros snapshots; em `libxtplib_c`, a superfície mínima comprovada é `XTP.h` (26 funções), e o total 35 inclui `xtp_word.h` por analogia explícita ao export atual.
   207: - A correspondência por conteúdo não identifica quem copiou quais arquivos nem prova proveniência causal. Ela basta para não tratar os snapshots como novas bibliotecas independentes, mas não fixa commit-fonte único.
   208: - Diferenças atuais são medidas contra os HEADs locais listados, não contra todos os releases nem contra produção. Não se afirma que todo arquivo diferente tenha mudança semântica; a normalização foi separada e contada.
   209: - A busca de consumidores cobre os checkouts internos selecionados; não cobre `/tgadmin/build`, outros hosts, produção ou rede. Não foi usado `hound`/`gh`, conforme restrição desta tarefa.
   210: - Fan-in/fan-out/ciclos globais não foram calculados: o handoff contém arestas candidatas comprovadas, que o dependency-analyst deve converter aos scopes e ids globais.
````


## Relatório de produção/correção — mapper-itp-fix-1.md

**FONTE INTEGRAL:** `/tgdesenv/src/proj0/u4w7/home2/tmp/mapeamento-arquitetural/mapper-itp-fix-1.md`  
**SHA-256:** `25b0bc275faa269cc53200bba89911fed6ad5e3039b7deb0ba24f2c35d9657dc`  
Prefixos `linha:` acrescentados; nenhuma linha da fonte foi omitida.

````markdown
     1: # Correção de proveniência ITP — fix 1
     2: 
     3: ## Resultado
     4: 
     5: As **29 evidências Fortran falhas** foram corrigidas na origem, somente em
     6: [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v1/bibliotecas/itp.map.json](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v1/bibliotecas/itp.map.json)
     7: e
     8: [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v1/bibliotecas/itp.md](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v1/bibliotecas/itp.md).
     9: Nenhuma API ou claim válida foi removida. A falsa referência textual `evidence:itp:*` no guia
    10: foi substituída por prosa sem ID, pois o checker a interpretava como `evidence:itp`; essa limpeza
    11: adicional não altera evidências nem APIs.
    12: 
    13: Não foram alterados catálogos globais, inventário, `open-notes.json`, `checks/`, `check_mapping.py`,
    14: canon ou `round-record.jsonl`. Não houve rede, `gh`, commit ou push.
    15: 
    16: ## Por que os `.f90` não eram evidência versionada válida
    17: 
    18: O checkout continua `feat/leitura-posicional`, HEAD `595fc12e0fc5e74ff54b46c66f99906e0be857d4`.
    19: `git ls-tree -r --name-only HEAD -- Includes/itp/itp_word.f90 Includes/itp/itp_descriptor.f90`
    20: retornou vazio, enquanto os arquivos presentes no working tree são ignorados pela regra de
    21: `.gitignore:15` (`/Includes/itp/*.f90`). Citá-los afirmava, incorretamente, presença no HEAD.
    22: 
    23: Geração e exportação encontradas no HEAD:
    24: 
    25: - `Fontes/CMakeLists.txt:96`: `GENERATE_DIR` aponta para o binary dir de `Fontes`.
    26: - `Fontes/CMakeLists.txt:98` e `:102`: a helper configura e chama `swig_add_library`.
    27: - `Fontes/CMakeLists.txt:103` e `:105`: gera `LANGUAGE Fortran` com `OUTPUT_DIR` no build tree.
    28: - `Fontes/CMakeLists.txt:124`: sete interfaces SWIG no produto `itp_fortran` (`:134`).
    29: - `Fontes/CMakeLists.txt:136`: os módulos são gerados em `${CMAKE_CURRENT_BINARY_DIR}/modules`.
    30: - `cmake/package-helpers.cmake:112` e `:116`: instalação dos `.mod` gerados, não dos `.f90`.
    31: - Alternativa tgmake em `Fontes/Makefile:205`: cada `.f90`/wrapper deriva de `.i`, do helper
    32:   `fortran_bindc_extra.swg` e dos headers; `:208` invoca SWIG e `:209` copia o `.f90` para Includes.
    33: - `Fontes/itp_word.i:60` e `Fontes/itp_descriptor.i:47`: macros geradoras dos accessors;
    34:   `:79`-`:82` e `:65`-`:68` instanciam os quatro tipos escalares.
    35: - Os blocos `%insert(fdecl)` de `Fontes/itp_word.i:86` e `Fontes/itp_descriptor.i:72`
    36:   materializam as declarações públicas Fortran usadas como evidência final.
    37: 
    38: A evidência agora distingue declaração geradora/versionada (`source_kind = binding`), regra de build
    39: (`build`) e saída gerada (`generated-binding` na projeção de public API). Não se presume `.f90`
    40: versionado nem se promete cópia dele no pacote instalado.
    41: 
    42: ## As 29 correções, por tipo e destino
    43: 
    44: | Tipo | API/evidência | Destino no HEAD | Símbolo-fonte validado |
    45: | --- | --- | --- | --- |
    46: | interface genérica `public ::` | `binding-itp-descriptor-get-global-word-value` | `Fontes/itp_descriptor.i:73` | `itp_descriptor_get_global_word_value` |
    47: | accessor tipado `%insert(fdecl)` | `binding-itp-descriptor-get-global-word-value-double` | `Fontes/itp_descriptor.i:77` | `itp_descriptor_get_global_word_value_double` |
    48: | accessor tipado `%insert(fdecl)` | `binding-itp-descriptor-get-global-word-value-float` | `Fontes/itp_descriptor.i:77` | `itp_descriptor_get_global_word_value_float` |
    49: | accessor tipado `%insert(fdecl)` | `binding-itp-descriptor-get-global-word-value-int` | `Fontes/itp_descriptor.i:76` | `itp_descriptor_get_global_word_value_int` |
    50: | accessor tipado `%insert(fdecl)` | `binding-itp-descriptor-get-global-word-value-long` | `Fontes/itp_descriptor.i:76` | `itp_descriptor_get_global_word_value_long` |
    51: | interface genérica `public ::` | `binding-itp-descriptor-set-global-word-value` | `Fontes/itp_descriptor.i:73` | `itp_descriptor_set_global_word_value` |
    52: | accessor tipado `%insert(fdecl)` | `binding-itp-descriptor-set-global-word-value-double` | `Fontes/itp_descriptor.i:82` | `itp_descriptor_set_global_word_value_double` |
    53: | accessor tipado `%insert(fdecl)` | `binding-itp-descriptor-set-global-word-value-float` | `Fontes/itp_descriptor.i:82` | `itp_descriptor_set_global_word_value_float` |
    54: | accessor tipado `%insert(fdecl)` | `binding-itp-descriptor-set-global-word-value-int` | `Fontes/itp_descriptor.i:81` | `itp_descriptor_set_global_word_value_int` |
    55: | accessor tipado `%insert(fdecl)` | `binding-itp-descriptor-set-global-word-value-long` | `Fontes/itp_descriptor.i:81` | `itp_descriptor_set_global_word_value_long` |
    56: | constante legada `%inline` | `binding-itp-fp32` | `Fontes/itp_word.i:24` | `ITP_FP32` |
    57: | constante legada `%inline` | `binding-itp-fp64` | `Fontes/itp_word.i:26` | `ITP_FP64` |
    58: | constante legada `%inline` | `binding-itp-int32` | `Fontes/itp_word.i:23` | `ITP_INT32` |
    59: | constante legada `%inline` | `binding-itp-int64` | `Fontes/itp_word.i:25` | `ITP_INT64` |
    60: | constante legada `%inline` | `binding-itp-unknown` | `Fontes/itp_word.i:22` | `ITP_UNKNOWN` |
    61: | interface genérica `public ::` | `binding-itp-word-get-header-value` | `Fontes/itp_word.i:87` | `itp_word_get_header_value` |
    62: | accessor tipado `%insert(fdecl)` | `binding-itp-word-get-header-value-double` | `Fontes/itp_word.i:91` | `itp_word_get_header_value_double` |
    63: | accessor tipado `%insert(fdecl)` | `binding-itp-word-get-header-value-float` | `Fontes/itp_word.i:91` | `itp_word_get_header_value_float` |
    64: | accessor tipado `%insert(fdecl)` | `binding-itp-word-get-header-value-int` | `Fontes/itp_word.i:90` | `itp_word_get_header_value_int` |
    65: | accessor tipado `%insert(fdecl)` | `binding-itp-word-get-header-value-long` | `Fontes/itp_word.i:90` | `itp_word_get_header_value_long` |
    66: | interface genérica `public ::` | `binding-itp-word-set-header-value` | `Fontes/itp_word.i:87` | `itp_word_set_header_value` |
    67: | accessor tipado `%insert(fdecl)` | `binding-itp-word-set-header-value-double` | `Fontes/itp_word.i:96` | `itp_word_set_header_value_double` |
    68: | accessor tipado `%insert(fdecl)` | `binding-itp-word-set-header-value-float` | `Fontes/itp_word.i:96` | `itp_word_set_header_value_float` |
    69: | accessor tipado `%insert(fdecl)` | `binding-itp-word-set-header-value-int` | `Fontes/itp_word.i:95` | `itp_word_set_header_value_int` |
    70: | accessor tipado `%insert(fdecl)` | `binding-itp-word-set-header-value-long` | `Fontes/itp_word.i:95` | `itp_word_set_header_value_long` |
    71: | rename de enum | `binding-word-type-double` | `Fontes/itp_word.i:38` | `DOUBLE` |
    72: | rename de enum | `binding-word-type-float` | `Fontes/itp_word.i:36` | `FLOAT` |
    73: | rename de enum | `binding-word-type-integer` | `Fontes/itp_word.i:35` | `INTEGER` |
    74: | rename de enum | `binding-word-type-long` | `Fontes/itp_word.i:37` | `LONG` |
    75: 
    76: Resumo por arquivo/destino:
    77: 
    78: | Destino anterior | Quantidade | Destino atual |
    79: | --- | ---: | --- |
    80: | `Includes/itp/itp_word.f90` | 19 | `Fontes/itp_word.i`, linhas 22–26, 35–38, 87 e 90–96 |
    81: | `Includes/itp/itp_descriptor.f90` | 10 | `Fontes/itp_descriptor.i`, linhas 73 e 76–82 |
    82: | **Total** | **29** | Fontes geradoras presentes no HEAD |
    83: 
    84: Os quatro renames mantêm os nomes públicos `WORD_TYPE_INTEGER/FLOAT/LONG/DOUBLE` no mapa, mas a
    85: evidência declara o símbolo-fonte (`INTEGER/FLOAT/LONG/DOUBLE`) guiado pela diretiva
    86: `%rename("WORD_TYPE_%s")`. Assim o checker valida o mecanismo real sem exigir que o nome final
    87: apareça literalmente como texto no `.i`.
    88: 
    89: ## Contagens preservadas
    90: 
    91: | Item | Total |
    92: | --- | ---: |
    93: | APIs no mapa | 419 |
    94: | Functions / types / constants C | 179 / 25 / 179 |
    95: | Extensões/módulos binding | 36 |
    96: | Evidências no mapa | 501 |
    97: | Módulos / states / couplings | 19 / 17 / 12 |
    98: | Grupos estruturais com evidência | 471 |
    99: | Fontes C/header/binding cobertos | 50/50 |
   100: | Correções das falhas originais | 29/29 |
   101: 
   102: Não resta exportação Fortran sem evidência forte. O mapa agora registra explicitamente a limitação
   103: de proveniência dos `.f90`: são saídas ignoradas, geradas no build tree, e não fontes do HEAD.
   104: 
   105: ## Verificações
   106: 
   107: 1. Geração/validação local —
   108:    `python3 /tgdesenv/src/proj0/u4w7/home2/tmp/mapeamento-arquitetural/generate_itp_map.py`
   109:    e `/u/u4w7/.venv/bin/python /tgdesenv/src/proj0/u4w7/home2/tmp/mapeamento-arquitetural/validate_itp_map.py`
   110:    — ambos exit **0**:
   111:    - schemas mapa/API/state: **PASS**;
   112:    - 501/501 evidence objects: **PASS**;
   113:    - 501/501 paths, linhas e símbolos: **PASS**;
   114:    - 29/29 falhas antigas redirecionadas e resolvidas via `git show HEAD:<path>`: **PASS**;
   115:    - 471 grupos e 501 referências válidas no guia: **PASS**;
   116:    - cobertura e contagens: **PASS**.
   117: 2. Checker existente, sem `--emit-results` —
   118:    `/u/u4w7/.venv/bin/python check_mapping.py --summary-json /tgdesenv/src/proj0/u4w7/home2/tmp/mapeamento-arquitetural/check-mapping-itp-fix-1.json`
   119:    — exit **1**, não por ITP:
   120:    - `100.00% of 2390 citations resolved (2390 verified, 0 failed)`;
   121:    - `0 unknown evidence references; 0 unreferenced structural claims; 0 failed claims; 0 missing guides`;
   122:    - ITP: `verified = 502` (501 do mapa + 1 do inventário);
   123:    - ITP tem zero findings de citação e zero de schema; só `d-coverage = 2`, cuja correção no
   124:      inventário não estava autorizada neste worker;
   125:    - as demais falhas globais são relacionamentos/cobertura fora deste escopo.
   126: 3. SHA-256 final dos artefatos:
   127:    - mapa: `d3e6772d296db0c84b9a732f2eb8272aa993c51147d550f8fb58587bce1600c2`;
   128:    - guia: `aecffa9c75a2cfcd29b07e5f09225ec52a3d63f9849ebe11b99a91a08ec2b1c7`.
   129: 4. `evidence-report.json` global manteve SHA-256
   130:    `ebec452b2a46984dfb99a5dce8b68cc7613c3ace8de0053c7b41cc389405b69a`, confirmando que a
   131:    execução sem `--emit-results` não reescreveu o registro compartilhado.
   132: 
   133: ## Restígio aberto
   134: 
   135: Nenhum restígio de citação/proveniência neste mapa. Permanece fora do escopo autorizado o status
   136: `pending` do inventário e as relações globais pendentes de consolidação. Não houve build novo:
   137: a comprovação da gerabilidade usa as regras versionadas e a leitura `git show`, sem alterar o checkout.
````


## Relatório de produção/correção — mapper-itp.md

**FONTE INTEGRAL:** `/tgdesenv/src/proj0/u4w7/home2/tmp/mapeamento-arquitetural/mapper-itp.md`  
**SHA-256:** `12fa3110dd15fc00f19be036ea0a784e97d54e2084a81fdccddb7d498c59a31b`  
Prefixos `linha:` acrescentados; nenhuma linha da fonte foi omitida.

````markdown
     1: # Relatório próprio do library-mapper: itp
     2: 
     3: ## Resultado e escopo
     4: 
     5: Mapeamento produzido somente para a entrada `itp` do inventário, com `map_path` contratado
     6: `bibliotecas/itp.map.json` e o respectivo guia. Não foram alterados código, inventário, canon,
     7: schemas, layout, outros mapas, validator reports ou arquivos compartilhados de catálogo/estado.
     8: Não houve append em `round-record.jsonl`, acesso à rede, `gh`, commit ou push.
     9: 
    10: Artefatos:
    11: 
    12: - [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v1/bibliotecas/itp.map.json](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v1/bibliotecas/itp.map.json)
    13: - [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v1/bibliotecas/itp.md](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v1/bibliotecas/itp.md)
    14: 
    15: ## Checkout medido
    16: 
    17: - Raiz real: `/tgdesenv/src/proj0/u4w7/src/itp/itp`.
    18: - Branch: `feat/leitura-posicional`.
    19: - HEAD: `595fc12e0fc5e74ff54b46c66f99906e0be857d4`.
    20: - Root commit do projeto, igual ao inventário: `2823a4759a1c3893adab361cddce7b6213d3019e`.
    21: - `git diff --stat` e `git diff --cached --stat`: vazios; `git status --untracked-files=no`: vazio.
    22: - Há untracked pré-existente em `Testes/test_fortran_bindings.o` e `build-tupi-deps/`.
    23:   Nenhum arquivo untracked foi usado como evidência primária; o arquivo estático existente foi
    24:   consultado com `nm` somente para separar símbolo global de superfície publicada.
    25: - Não havia índice GNU Global local útil (`GTAGS`/`GRTAGS`). Não houve rebuild do índice da raiz;
    26:   a navegação usou `rg` e `uctags -x`/JSON.
    27: 
    28: ## Contagens
    29: 
    30: | Item | Total |
    31: | --- | ---: |
    32: | Entradas em `public_apis` | 419 |
    33: | Functions C | 179 |
    34: | Types C | 25 |
    35: | Constants/extern objects C | 179 |
    36: | Módulos/extensões Fortran específicos | 36 |
    37: | Internal/public modules do mapa | 19 |
    38: | Layers | 4 |
    39: | States de ownership/lifetime | 17 |
    40: | Pontos de acoplamento | 12 |
    41: | Evidence IDs | 501 |
    42: | Grupos estruturais com `evidence_refs` | 471 |
    43: | Fontes de produção C/header/binding cobertos | 50/50 |
    44: 
    45: As 383 entradas C são extraídas dos 13 headers C incluídos em `FILE_SET`. As 36 entradas Fortran
    46: são sete módulos, 16 accessors tipados, quatro interfaces genéricas, cinco constantes legadas e
    47: quatro renames públicos adicionais. Declarações C repetidas nos bindings não foram duplicadas.
    48: Símbolos globais sem header exportado não foram promovidos a public API; include guards e a macro
    49: de compatibilidade `restrict` ficaram fora das constantes de domínio.
    50: 
    51: ## Verificações locais
    52: 
    53: 1. `python3 /tgdesenv/src/proj0/u4w7/home2/tmp/mapeamento-arquitetural/generate_itp_map.py`
    54:    — exit **0**; geração determinística dos dois artefatos e 419 APIs.
    55: 2. `/u/u4w7/.venv/bin/python /tgdesenv/src/proj0/u4w7/home2/tmp/mapeamento-arquitetural/validate_itp_map.py`
    56:    — exit **0**, com:
    57:    - schema do mapa: PASS;
    58:    - projeção de 419 itens no `public-api-catalog.schema.json`: PASS, apenas em memória;
    59:    - projeção de 17 objetos no `state-ownership.schema.json`: PASS, apenas em memória;
    60:    - 501/501 itens contra `evidence.schema.json`: PASS;
    61:    - 501/501 paths, linhas e símbolos resolvidos localmente: PASS;
    62:    - 471 grupos com evidência e referências cruzadas: PASS;
    63:    - cobertura 50/50 de fontes C, headers, interfaces `.i` e helper `.swg`: PASS;
    64:    - contagens e exclusões de símbolos privados: PASS;
    65:    - termos canônicos, forma, anonimato e link canônico do guia: PASS.
    66: 3. `python3 -m json.tool /tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v1/bibliotecas/itp.map.json`
    67:    — exit **0**.
    68: 4. `sha256sum` dos artefatos:
    69:    - mapa: `cee653c05f75ad3f462dfe5fa98dcdcd87a9cb0c38814136de04d7d43d563ae6`;
    70:    - guia: `300344c5cc3bd1dd2d6ce78c77840ae38f60a1ccdfae74196dfcf16a872fb0e2`.
    71: 
    72: Os hashes dos 66 inputs usados na verificação estão em
    73: `/tgdesenv/src/proj0/u4w7/home2/tmp/mapeamento-arquitetural/itp-validation-inputs-sha256.json`.
    74: O catálogo local usado para a resolução independente está em
    75: `/tgdesenv/src/proj0/u4w7/home2/tmp/mapeamento-arquitetural/itp-evidence.json` e também está
    76: transcrito no guia no formato contratado. Não foram escritos resultados compartilhados em
    77: `checks/`, catálogos globais ou `evidence-report.json`.
    78: 
    79: ## Limitações e questões para o dependency-analyst
    80: 
    81: - **Concorrência:** os iterators têm declaração `not thread-safe`; o build ativa apenas OpenMP SIMD.
    82:   Permanece **not established** o uso concorrente do mesmo `data`/`segment`/`tolerant_file`, a
    83:   segurança de preadv entre objetos distintos e mutações nas três globais de retry. Não se deve
    84:   inferir uma garantia de processo inteiro a partir do caráter posicional de `preadv`.
    85: - **BaseGeof:** `README.md` menciona `-lBaseGeof`, mas a leitura de produção e CMake não mostrou
    86:   include/link correspondente. A menção não virou dependency edge; o dependency-analyst deve
    87:   exigir include, link ou uso de símbolo para estabelecê-la.
    88: - **Erro versus término:** `NULL`/0 em iterators pode significar fim ou erro; o writer de data
    89:   documenta explicitamente a ambiguidade. Isso é fato observado, não pendência de cobertura.
    90: - **Pré-condições:** várias usam `assert`; o mapa não as trata como validação garantida sob `NDEBUG`.
    91: - **Execução:** não houve build ou testes novos. Exportações decorrem de `FILE_SET`, regras de
    92:   instalação e fontes SWIG/Fortran; nenhum comportamento de runtime foi alegado como medido.
    93: - **Consolidação:** `public-apis.json`, `state-ownership.json`, `dependency-graph.json` e
    94:   `evidence-report.json` são globais/compartilhados e deliberadamente não foram escritos por este
    95:   worker. As projeções de `itp` passaram nos schemas, mas precisam ser integradas pelo papel dono.
    96: - **Citações não resolvidas:** nenhuma neste worker, segundo a checagem local acima. O verificador
    97:   da célula deve repetir a resolução ao consolidar os artefatos.
````


## Relatório de produção/correção — mapper-pyitp-templates.md

**FONTE INTEGRAL:** `/tgdesenv/src/proj0/u4w7/home2/tmp/mapeamento-arquitetural/mapper-pyitp-templates.md`  
**SHA-256:** `f7d6d4e2ab133721809faee9bdb002f90018999db693dc40b2d3b8e7f5bec0b8`  
Prefixos `linha:` acrescentados; nenhuma linha da fonte foi omitida.

````markdown
     1: # Relatório do library-mapper — pyitp e templates
     2: 
     3: ## pyitp
     4: 
     5: ### Resultado e checkout
     6: 
     7: - Mapa e guia produzidos separadamente, sem fusão com templates.
     8: - Branch `main`; HEAD `306c1e7bed9851f319a0b9cf348a6791d6e54cc6`; root commit `d69dc55f3a55eb38c02ea7c54b1d0b349744ce01`.
     9: - `git status --short --branch`: nenhum tracked modificado; apenas `docs/resumo_técnico/` untracked, excluído da leitura.
    10: - Fonte analisada: wrapper Python manual, scripts de empacotamento/container e script de integração. Não houve build, import, testes, `nm` nem inspeção da wheel publicada.
    11: 
    12: ### Implementação, exportação e camadas
    13: 
    14: - A implementação é Python puro. O staging publica wheel Python com `__init__.py` e `setup.py` gerados; não há SWIG nem fonte C/C++/Fortran neste checkout.
    15: - `itp_bindings`, fornecido por pacote externo, registra o módulo nanobind `itp`; pyitp consome diretamente handles e helpers de data/descriptor/partition/segment/iterators e I/O disco/pipe.
    16: - Três camadas: facade Python, acesso ITP nativo e empacotamento/container. Oito módulos conceituais cobrem lifecycle, trace, leitura, metadata, escrita, utilitários, packaging e testes.
    17: - O wheel reexporta sete nomes. Setenta entradas source-visible foram catalogadas: 66 functions e 4 types; 69 entradas equivalentes ficam no wheel porque `read_all_traces` não é reexportada pelo `__init__` gerado.
    18: - Superfície real do HEAD: não existe `traces_batched`; `gathers` devolve famílias, não pares chave/família; `stack_gather` usa `List[Trace]` e `np.stack`, não média incremental de iterator.
    19: 
    20: ### State, ownership, I/O e acoplamentos
    21: 
    22: - `ItpData` possui o handle C e fecha writer/data. O descriptor é emprestado do handle e exige origem aberta nos traces que o referenciam.
    23: - `PartitionWriter` possui iterator/partition nativos e recebe `ItpData` emprestado; readers liberam iterators em `finally` e fecham partition no caminho especializado.
    24: - `copy=True` cria samples NumPy modificáveis; `copy=False` evita apenas a segunda cópia NumPy. O helper binding ainda cria `bytes` por leitura; não foi encontrado zero-copy C.
    25: - Leitura trace a trace e por FIFO é lazy; gathers conserva um trace de lookahead e exige consumo serial de cada família. `headers` materializa um segment, `materialize=True`/`stack_gather` materializam família e `read_all_traces` materializa o dataset.
    26: - Partitions e segments são base 1. Retry de pipe degrada `ACCESS_RANDOM` para `ACCESS_SEQUENTIAL`. Escrita é sequencial e indexação não existe como API de alto nível local.
    27: - Erros combinam `ItpError`, `ValueError`, conversão explícita de resultados C e propagação possível do binding. Não há threads nem locks na facade; thread safety de handles, descriptors, writers e provider não foi estabelecida.
    28: - Dependências efetivas: `itp_bindings`/módulo `itp`, NumPy e stdlib. A wheel nativo externo, não este repositório, carrega a fronteira para libitp.
    29: 
    30: ### Artefatos
    31: 
    32: - [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v1/bibliotecas/pyitp.map.json](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v1/bibliotecas/pyitp.map.json)
    33: - [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v1/bibliotecas/pyitp.md](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v1/bibliotecas/pyitp.md)
    34: - SHA-256 do mapa: `7ff3e8693fd5e295724e4c1f5d45fb0f8ea8468e5a54122fffc21738d1cd18d7`.
    35: - SHA-256 do guia: `ee756ba5d38a29343a080192a49eaf81767b5e8fea1eabb24ac7d80b9360242e`.
    36: - Conteúdo: 3 layers, 8 modules, 70 APIs, 8 states, 11 couplings, 6 limitations e 111 evidências.
    37: 
    38: ### Validação e limites
    39: 
    40: - `library-map.schema.json` e `evidence.schema.json`: pass.
    41: - 270 referências estruturais, 111 ids únicos; 111 evidências resolvem path/linha/símbolo; zero falhas; 70 `api_id` únicos.
    42: - Nove seções obrigatórias do guia: pass. Link canônico resolvido: pass.
    43: - Limitações: superfície e ownership interno do binding, GIL, wheel publicada, desempenho e thread safety ficaram fora da evidência. Ownership dos descriptors temporários em falhas parciais não foi inferido.
    44: 
    45: ## templates
    46: 
    47: ### Resultado e checkout
    48: 
    49: - Mapa e guia produzidos separadamente, sem classificação nominal de “só templates”.
    50: - Branch `master`, 47 commits atrás de `origin/master`; HEAD local `888a07903ba3a369ef0928036ebb19a4114fd0d2`; root commit `afe59b9320a94eeb9f6c72ab2594d5da451a83e8`.
    51: - `git status --short --branch`: nenhum tracked modificado; `docs/resumo_técnico/` e `obs_u4w7.md` untracked, excluídos. Não houve consulta de rede.
    52: - Não existe diretório `lib/` no checkout; não houve build, testes, `nm`, `pack_lib` nem inspeção de `libtemplates.a`.
    53: 
    54: ### Implementação, exportação e camadas
    55: 
    56: - O projeto é de fato biblioteca C++: `project.type = lib`, `libtemplates.a` por regra de arquivamento de 13 implementações `.cpp`, headers públicos e `pkg-config` com `-ltemplates`.
    57: - Cinco camadas: extension contracts, seismic I/O, execução local, execução distribuída e distribuição/scaffolding. Quatorze módulos.
    58: - Superfície exclusivamente C++: 211 entradas, sendo 175 functions, 24 types e 12 constants. Não há API C/Fortran/SWIG autoral; o único `extern "C"` envolve o header Work Queue.
    59: - `ParallelEnvironment` é alias do backend LibEngine. Work Queue é alternativa pública explícita; ambos são compilados.
    60: - `newproj` copia modelos e substitui placeholders. A biblioteca e os métodos geofísicos dos exemplos são manuais; exemplos/scaffolding não entram no archive. CLI11 é header-only vendored e não foi contado como API autoral.
    61: 
    62: ### State, ownership, I/O, paralelismo e acoplamentos
    63: 
    64: - `BaseReaderWriterTupi` possui `tupi_data` e `tupi_trace*`; `close`/`clean_traces` liberam handles e traces. `IOSeismicFunction` possui readers/writers dos vetores; `ref_reader` é alias não possuído de um input.
    65: - Indexers/iterators são membros com `finish` explícito. O gather mantém `aux_trace` como lookahead e transfere traces ao cleanup herdado.
    66: - Execução local usa read → process → write serial. A camada paralela distribui works e sobrepõe escrita anterior à leitura/processamento seguinte, com join antes do próximo `do_task` e no fim. Remote output usa thread joined; Work Queue usa detached launcher thread.
    67: - Random gather protege somente `uitp_indexed_iterator_init` com OpenMP critical. Não se declarou thread safety de state mutável nem de providers.
    68: - `part=0` abre o dado completo/partition física 1; logical parts são fatias de uniques/XTP values e não necessariamente diretórios. Saída indexada é write-then-index e omite índice em pipe.
    69: - Erros combinam `int` com logging BSG, `std::runtime_error` em constructors/threads e conversão CLI11 para exit status.
    70: - Dependências comprovadas por include/symbol: tupi, itp, uitp_indexer, xtplib_c, LibEngine, CCTools, grid, BaseGeof, adaptador_itp, Boost.Filesystem, CLI11, POSIX/threads/OpenMP. A lista `Requires` não esgota esse conjunto e ficou separada das dependências de código.
    71: - Lacunas de cleanup documentadas: `XTP_Data` em `get_part_count`, outer `filter.words` e alguns early returns não têm par visível; não se inferiu comportamento indireto dos providers.
    72: 
    73: ### Artefatos
    74: 
    75: - [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v1/bibliotecas/templates.map.json](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v1/bibliotecas/templates.map.json)
    76: - [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v1/bibliotecas/templates.md](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v1/bibliotecas/templates.md)
    77: - SHA-256 do mapa: `c728f53618157aec89b6e43e253e66f3bb0f85fe805620c5ef6b3d3ec30c6067`.
    78: - SHA-256 do guia: `bde8ce173d131e10915c7fbde4f335e3e2957e99002565fb5d5425532fe06260`.
    79: - Conteúdo: 5 layers, 14 modules, 211 APIs, 10 states, 15 couplings, 7 limitations e 292 evidências.
    80: 
    81: ### Validação e limites
    82: 
    83: - `library-map.schema.json` e `evidence.schema.json`: pass.
    84: - 636 referências estruturais, 292 ids únicos; 292 evidências resolvem path/linha/símbolo; zero falhas; 211 `api_id` únicos.
    85: - Nove seções obrigatórias do guia: pass. Link canônico resolvido: pass.
    86: - Métodos protected são extension surface, mas não foram contados como public API. Campos públicos foram cobertos por state/coupling.
    87: - Os 228 arquivos fonte/script de `examples/` e `tools/newproj/` foram classificados por manifesto e amostras ancoradas, não integralmente mapeados como implementação da biblioteca.
    88: - Exportação ABI decorre de headers/build, não de symbol table. Revisões posteriores de `origin/master` não foram consultadas.
    89: 
    90: ## Validação local reproduzível
    91: 
    92: - Resultado completo: [/tgdesenv/src/proj0/u4w7/home2/tmp/validate-pyitp-templates-output.json](/tgdesenv/src/proj0/u4w7/home2/tmp/validate-pyitp-templates-output.json).
    93: - Saída final: `local_symbol_and_path_failures: []` para os dois alvos.
    94: - Escopo respeitado: somente quatro artefatos de mapas/guias e este relatório opcional; nenhuma alteração em canon, schemas, layout, inventário, catálogos globais, resultados de validação compartilhados, `round-record.jsonl`, outros mapas ou código dos projetos.
    95: - Nenhum commit, push, acesso de rede ou processo em background foi realizado.
````


## Relatório de produção/correção — mapper-tupi-fix-1.md

**FONTE INTEGRAL:** `/tgdesenv/src/proj0/u4w7/home2/tmp/mapeamento-arquitetural/mapper-tupi-fix-1.md`  
**SHA-256:** `dc9c7b2476b1745eef57c41e6c53f3bd067a57612ce20186d710b348d7086eae`  
Prefixos `linha:` acrescentados; nenhuma linha da fonte foi omitida.

````markdown
     1: # Relatório auxiliar — guia de `tupi`, correção 1
     2: 
     3: ## Artefato produzido
     4: 
     5: Guia contratado: [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v1/bibliotecas/tupi.md](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v1/bibliotecas/tupi.md).
     6: 
     7: O mapa existente [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v1/bibliotecas/tupi.map.json](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v1/bibliotecas/tupi.map.json) foi preservado, inclusive seu SHA-256 `218c633726a069f6826c1856338fc0831b79d4daf7d6ccae417193051af040b5`.
     8: 
     9: Não foram alterados outros mapas, inventário, canon, schemas, layout, catálogos globais, resultados de checks, open-notes ou round-record.
    10: 
    11: ## Contagens
    12: 
    13: | Item | Resultado |
    14: | --- | ---: |
    15: | Seções obrigatórias na ordem e com link canônico | 9/9 |
    16: | Linhas do guia | 485 |
    17: | Public APIs no mapa/guia | 260 |
    18: | — C / C++ / Fortran / Python | 198 / 1 / 34 / 27 |
    19: | Camadas / módulos / states / couplings | 4 / 13 / 10 / 19 |
    20: | Linhas do catálogo Markdown de evidências | 328 |
    21: | Ids distintos de evidência no guia | 328 |
    22: | Evidências verificadas pelo checker da célula | 328/328 |
    23: | Claims resolvidas sem falha, incluindo inventário | 307/307 |
    24: | Claims estruturais do próprio mapa nesse total | 306 |
    25: | Findings de `library-maps` ou `library-map-guides` | 0 |
    26: | SHA-256 do guia | `49a7291221b68f124f713a185ad0c3938d77ecd3e12cbd3efd307d008bf7a5c9` |
    27: 
    28: O guia mantém HEAD `fc30525a444f9dd385e93e9f855d6ae06e85eeff`, separa as duas APIs `python-working*` da baseline nativa e registra ausência de `segment cache` e batch API no checkout medido.
    29: 
    30: ## Validações executadas
    31: 
    32: 1. `/u/u4w7/.venv/bin/python /tgdesenv/src/proj0/u4w7/home2/tmp/build_tupi_guide.py` — exit `0`; gerou o guia a partir do mapa e do catálogo local já existente, sem alterar o mapa.
    33: 2. `/u/u4w7/.venv/bin/python /tgdesenv/src/proj0/u4w7/home2/tmp/validate_tupi_guide.py` — exit `0`; validou mapa↔guia, links, contagens, seções e termos canônicos, e invocou `check_mapping.validate_mapping(..., emit=False)`.
    34: 3. `check_mapping.parse_markdown_catalog` no guia produzido — 328 registros únicos; campos id, checkout, citation, symbol, source kind e root coincidem integralmente com `/tgdesenv/src/proj0/u4w7/home2/tmp/mapper-tupi-evidence.json`.
    35: 4. `check_mapping.validate_mapping(..., emit=False)` — 328/328 evidências `verified`, 307/307 claims `verified` no escopo de `tupi`, zero findings de mapa/guia e nenhum arquivo compartilhado emitido.
    36: 5. Conferência de paths locais — links canônico e de mapa resolvidos, os 34 `source_files` dos módulos continuam existentes e nenhum caminho absoluto aparece no guia durável.
    37: 6. Conferência documental — nenhum termo proibido pelo canon, nenhuma HTML tag e nenhum fence sem `text`; todos os ids usados em prosa/tabelas pertencem a `root evidence_refs`.
    38: 
    39: Resultado estruturado local: [/tgdesenv/src/proj0/u4w7/home2/tmp/mapper-tupi-fix-1-validation.json](/tgdesenv/src/proj0/u4w7/home2/tmp/mapper-tupi-fix-1-validation.json).
    40: 
    41: ## Pendência fora do escopo desta correção
    42: 
    43: O checker continua publicando duas pendências exclusivamente de `d-coverage/library-inventory` para `tupi`: `coverage_status is 'pending'` e o consequente alvo ainda não accounted. Elas não foram tratadas como falha do guia, nem ocultadas no resultado JSON local. O inventário não foi alterado porque estava explicitamente fora do escopo autorizado.
    44: 
    45: Findings de outras bibliotecas não foram contabilizados como resultado de `tupi` nem modificados. Não se afirma gate global verde; o resultado desta tarefa é somente mapa↔guia, evidências e claims de `tupi`.
````


## Relatório de produção/correção — mapper-tupi.md

**FONTE INTEGRAL:** `/tgdesenv/src/proj0/u4w7/home2/tmp/mapeamento-arquitetural/mapper-tupi.md`  
**SHA-256:** `0bc1f40d7aaf5b8c782cc8f4819f5433b91e2fb2b3c956d311ef4d630deeb143`  
Prefixos `linha:` acrescentados; nenhuma linha da fonte foi omitida.

````markdown
     1: # Relatório auxiliar — mapeamento de `tupi`
     2: 
     3: ## Resultado
     4: 
     5: Artefato contratado produzido:
     6: [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v1/bibliotecas/tupi.map.json](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v1/bibliotecas/tupi.map.json).
     7: 
     8: Nenhum outro artefato do mapping compartilhado foi criado ou alterado. Não houve append em `round-record.jsonl`, alteração de código, canon, schemas, layout ou resultados de outras etapas.
     9: 
    10: ## Identidade e estado efetivamente lidos
    11: 
    12: - `library_id`: `tupi`.
    13: - Project root: `0647f4acf044c922930405d6af5f5a3162eb5ec5`.
    14: - Branch: `tutorial_fixes`.
    15: - HEAD: `fc30525a444f9dd385e93e9f855d6ae06e85eeff`.
    16: - Working tree: dirty, com 7 tracked modifications, 14 untracked documents e 4 untracked dataset files.
    17: - Baseline nativo: HEAD, pois os arquivos C/C++/Fortran usados não estavam modificados.
    18: - Working-tree-only Python: `get_minmax_header_words` e `ItpReader.header_minmax`; as duas entradas correspondentes usam ids iniciados por `python-working`. O stub de mesmo prefixo presente no HEAD não foi confundido com a implementação local.
    19: - Nenhum PR ou origem de rede foi consultado. O segment cache do PR mencionado na missão não existe no checkout medido e não entrou no mapa.
    20: 
    21: ## Contagens do artefato
    22: 
    23: | Item | Contagem |
    24: | --- | ---: |
    25: | Layers | 4 |
    26: | Modules | 13 |
    27: | Public API entries | 260 |
    28: | — C | 198 |
    29: | — C++ | 1 |
    30: | — Fortran | 34 |
    31: | — Python | 27 |
    32: | — functions (C) | 122 |
    33: | — types (todos os bindings) | 24 |
    34: | — constants | 58 |
    35: | — binding entries | 56 |
    36: | State/ownership objects | 10 |
    37: | Coupling claims | 19 |
    38: | Limitations | 11 |
    39: | Evidence refs | 328 |
    40: | Distinct cited source lines checked | 309 |
    41: | sha256 do mapa | `218c633726a069f6826c1856338fc0831b79d4daf7d6ccae417193051af040b5` |
    42: 
    43: ## Handoff arquitetural
    44: 
    45: O mapa cobre:
    46: 
    47: - responsabilidade de alto nível e separação entre forwarders triviais à ITP e composição de lifecycle, posição, online/pipe, minmax e metadata;
    48: - todos os headers C instalados pelo `FILE_SET`, agregação C++ e adaptadores Fortran/Python presentes nas rotas de build;
    49: - tipos concretos e aliases ITP expostos pela public ABI;
    50: - lifecycle de `tupi_data`, descriptors, traces, maps, word strings e sorting ids;
    51: - iteradores compartilhando flags no próprio `tupi_data`, sem contextos independentes;
    52: - leitura sequencial e `ACCESS_RANDOM`, invariante de segment size no posicionamento random e troca de handles;
    53: - `tupi_data_map` como única cache-like state encontrada, limitada a contagens e distinta de segment cache;
    54: - stream online/pipe, polling de metadata e modelo producer/partition evidenciado por `fork`;
    55: - errors por enum/sentinels/fatal exit e efeitos compartilhados em tabelas globais, `stderr` e `errno`;
    56: - dependência de public types, includes, symbols e link na direção `tupi → itp`;
    57: - binding ownership específico de Fortran e NumPy views não proprietárias de Python.
    58: 
    59: ## Insumos para `dependency-analyst`
    60: 
    61: Estas são recomendações de extração, não um `dependency-graph.json` produzido por este papel:
    62: 
    63: | Consumer → provider | Kind/scope | Evidência primária relativa ao checkout |
    64: | --- | --- | --- |
    65: | `tupi → itp` | include/internal | `Includes/tupi/tupi_types.h:12` e linhas 13–17 |
    66: | `tupi → itp` | link/internal | `Fontes/CMakeLists.txt:95`; `tupi_fortran → itp` em linha 106 |
    67: | `tupi → itp` | symbol/internal | `Fontes/tupi_io.c:323`, `Fontes/tupi_word.c:18` |
    68: | `tupi/pyitp → itp` | include/binding/internal | `Fontes/python/tupi.i:14`, `Fontes/python/tupi.i:26` |
    69: | `pyitp → numpy` | build+symbol/external | `Fontes/python/pyproject.toml:15`, `Fontes/python/itp/itp_core.py:10` |
    70: | `tupi → POSIX libc/shell` | include+symbol/external | `Fontes/tupi_metadata.c:61`, linhas 64, 75, 125, 127 e 130 |
    71: | build `tupi → SWIG` | build/external | `Fontes/CMakeLists.txt:57`, `Fontes/tgmake_gera.sh:65` |
    72: | build `pyitp → setuptools` | build/external | `Fontes/python/pyproject.toml:4`, `Fontes/python/setup.py:3` |
    73: | testes `tupi → Catch2` | build/external/test-only | `Testes/CMakeLists.txt:2`, `Testes/CMakeLists.txt:48` |
    74: | `tupi I/O + iterators → internal data-map` | include+symbol/internal | `Fontes/tupi_io.c:31`, `Fontes/tupi_iterator.c:19`, `Fontes/tupi_io.c:392` |
    75: 
    76: O mapa não transforma `BaseGeof`, MPI ou outras bibliotecas em dependências sem include/link/symbol primário correspondente no checkout.
    77: 
    78: ## Registro local de evidências
    79: 
    80: - Registro ids → `path:line`: [/tgdesenv/src/proj0/u4w7/home2/tmp/mapper-tupi-evidence.json](/tgdesenv/src/proj0/u4w7/home2/tmp/mapper-tupi-evidence.json).
    81: - Resultado local: [/tgdesenv/src/proj0/u4w7/home2/tmp/mapper-tupi-validation.json](/tgdesenv/src/proj0/u4w7/home2/tmp/mapper-tupi-validation.json).
    82: - Saída de símbolos do binário existente: [/tgdesenv/src/proj0/u4w7/home2/tmp/tupi-exported-symbols-fc30525.txt](/tgdesenv/src/proj0/u4w7/home2/tmp/tupi-exported-symbols-fc30525.txt).
    83: - Inventário de declarações extraído por `uctags`: [/tgdesenv/src/proj0/u4w7/home2/tmp/tupi-public-ctags.txt](/tgdesenv/src/proj0/u4w7/home2/tmp/tupi-public-ctags.txt).
    84: 
    85: Esses arquivos são auxiliares locais, não resultados compartilhados das gates da célula.
    86: 
    87: ## Checks locais e exit codes
    88: 
    89: Os comandos abaixo foram executados sem emitir `mapeamento/v1/checks/*`:
    90: 
    91: 1. `uctags -x --c-kinds=fpvted Includes/tupi/*.h` — exit `0`; enumera as declarações públicas sem reconstruir índices da raiz.
    92: 2. `/u/u4w7/.venv/bin/python /tgdesenv/src/proj0/u4w7/home2/tmp/build_tupi_map.py` — exit `0`; monta o mapa e o registro auxiliar determinístico.
    93: 3. `/u/u4w7/.venv/bin/python /tgdesenv/src/proj0/u4w7/home2/tmp/validate_tupi_map.py` — exit `0`; `library-map.schema.json` e `evidence.schema.json` válidos, 328 refs conhecidas e 309 linhas distintas resolvidas com symbol quando exigido.
    94: 4. `git status --short --branch`, `git rev-parse HEAD`, `git rev-list --max-parents=0 HEAD` — exit `0`; identidade e dirty state acima.
    95: 5. `nm -g --defined-only Obj/Lib/Tecgraf/Linux64e8/pytupi-fc30525/lib/libtupi.a` — exit `0`; 143 símbolos globais definidos no artefato local existente, usado somente para separar 16 helpers link-visible sem declaração pública.
    96: 6. Pesquisa lexical `segment.?cache|batch|lote` em `Fontes/**` e `Includes/**` no HEAD e na working tree — zero ocorrências; o wrapper de shell retornou exit `0` após tratar o exit `1` esperado de ausência de matches. Não é evidência sobre outros branches ou PRs.
    97: 
    98: Validações estruturais locais adicionais: ids únicos, `module_ids` resolvidos, root `evidence_refs` igual ao registro auxiliar, toda claim estruturada com refs, nenhum caminho absoluto durável no mapa e nenhum campo fora do schema.
    99: 
   100: ## Limitações e questões abertas
   101: 
   102: - `tupi_cleanup.h` diz privativo e três helpers de metadata dizem internal, mas os headers são instalados; o mapa segue a exportação efetiva e preserva a ambiguidade.
   103: - O array retornado por `tupi_get_sorting_ids` é ownership do caller, enquanto o wrapper Fortran não mostra deallocator específico no código lido.
   104: - `tupi_err_msg` declara `const char*`, mas a implementação lida não tem `return`; lifetime de string não foi inventado.
   105: - Paralelismo foi descrito apenas pelo desenho visível. O teste com `fork` usa `num_parts=1`; thread-safety, escalabilidade e atomicidade multiwriter permanecem não estabelecidas.
   106: - Não foram rodados build, testes, SWIG ou benchmarks. Não se validou comportamento de PR, branch remota ou outros checkouts/worktrees.
````


## Relatório de produção/correção — mapper-uitp-indexer-fix-1.md

**FONTE INTEGRAL:** `/tgdesenv/src/proj0/u4w7/home2/tmp/mapeamento-arquitetural/mapper-uitp-indexer-fix-1.md`  
**SHA-256:** `469be870c40daf8d8087a8209515ec036abe7227f879e117dee54844c7c9c9f2`  
Prefixos `linha:` acrescentados; nenhuma linha da fonte foi omitida.

````markdown
     1: # Correção do guia uitp_indexer
     2: 
     3: Status: DONE
     4: 
     5: ## Artifacts
     6: 
     7: - Guide: /tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v1/bibliotecas/uitp_indexer.md
     8: - Map (unchanged): /tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v1/bibliotecas/uitp_indexer.map.json
     9: - Auxiliary source report: /tgdesenv/src/proj0/u4w7/home2/tmp/mapeamento-arquitetural/mapper-uitp-indexer.md
    10: 
    11: ## Counts
    12: 
    13: - Layers: 5
    14: - Modules: 13
    15: - Public APIs: 79; kinds: {'binding': 14, 'constant': 19, 'function': 35, 'type': 11}
    16: - Bindings: {'C': 65, 'Fortran': 14}
    17: - States: 8
    18: - Couplings: 23
    19: - Limitations in map: 6
    20: - Evidence catalog: 151
    21: 
    22: ## Checkout
    23: 
    24: - Branch: `master`
    25: - HEAD: `8c4f34777c5207570ee62c6de9c05991d1b5f2fb`
    26: - Project root commit: `cd7c4b517a8d04e3663bd41b4101f3a97648b18c`
    27: - Dirty status: clean before and after guide creation
    28: 
    29: ## Validation
    30: 
    31: - PASS guide obrigatório criado com link canônico e link do mapa resolvidos
    32: - PASS nove seções obrigatórias presentes na ordem do canon
    33: - PASS library-map.schema.json no mapa persistido, sem alteração factual no mapa
    34: - PASS 151/151 evidências únicas no guia, exatamente iguais ao root evidence_refs do mapa
    35: - PASS 151/151 evidências resolvidas por check_mapping.SourceReader + validate_citation no HEAD declarado
    36: - PASS todas as claims do mapa têm referências presentes no guia; nenhuma referência do guia é desconhecida no mapa
    37: - PASS execução integral do check_mapping em memória: 151/151 citations, 128/128 claims e zero missing guides, sem escrever outputs compartilhados
    38: - PASS sem tags HTML, fences sem linguagem, termos proibidos ou caminhos absolutos de workspace no guia
    39: - PASS branch master, HEAD, root commit e checkout limpo; SHA-256 do mapa preservado
    40: 
    41: ## Hashes
    42: 
    43: - Map SHA-256: `e34a5757f30a0210af4a411a5426f657641a6275c6268d980c6765699e082fd6`
    44: - Guide SHA-256: `bf3e1326a0d73dccec086d821afea44963c047d536666da7e6d6e92948aff185`
    45: 
    46: ## Scope
    47: 
    48: - No inventory, global catalog, shared checks, open notes, round record, code or schema changes.
    49: - No test execution or shared result emission; validation was local and static.
````


## Relatório de produção/correção — mapper-uitp-indexer.md

**FONTE INTEGRAL:** `/tgdesenv/src/proj0/u4w7/home2/tmp/mapeamento-arquitetural/mapper-uitp-indexer.md`  
**SHA-256:** `fbc57aa3680e9491cfdffc4cc99844edf94e7e1eb8e2772225de5a88ebdd80f1`  
Prefixos `linha:` acrescentados; nenhuma linha da fonte foi omitida.

````markdown
     1: # Mapper uitp_indexer
     2: 
     3: ## Resultado
     4: 
     5: - Alvo único: `uitp_indexer`.
     6: - Mapa: `docs/arquitetura/mapeamento/v1/bibliotecas/uitp_indexer.map.json`, relativo ao checkout `itp`.
     7: - Camadas: 5; módulos: 13; public APIs: 79; estados: 8; acoplamentos: 23.
     8: - APIs por kind: {'binding': 14, 'constant': 19, 'function': 35, 'type': 11}.
     9: - APIs por binding: {'C': 65, 'Fortran': 14}.
    10: - Evidências determinísticas referenciadas: 151.
    11: - TEST_CASE encontrados nas suítes `test_uitp*.cpp`: 112.
    12: 
    13: ## Checkout
    14: 
    15: - Branch: `master`.
    16: - HEAD inspecionado: `8c4f34777c5207570ee62c6de9c05991d1b5f2fb`.
    17: - Project root commit do inventário: `cd7c4b517a8d04e3663bd41b4101f3a97648b18c`.
    18: - Dirty status antes da escrita do mapa: limpo; `git status --short --untracked-files=all` vazio.
    19: - O mapa fica fora deste repositório, no repositório de documentação indicado pelo inventário.
    20: 
    21: ## Validação local
    22: 
    23: - PASS schema library-map.schema.json.
    24: - PASS identidade e map_path do inventário.
    25: - PASS ids únicos, módulos ligados às camadas e claims com evidence_refs.
    26: - PASS todos os source_files existem no checkout.
    27: - PASS 151 citations com linha e symbol resolvidos.
    28: - PASS branch master, HEAD e root_commit conferidos.
    29: - PASS checkout do alvo continua limpo após a escrita externa.
    30: 
    31: ## Limitações e aberturas
    32: 
    33: - O catálogo global de evidências ainda não existe nesta etapa; as references do mapa são determinísticas e o relatório auxiliar do mapper preserva citation, symbol, source_kind e root_commit para resolução posterior.
    34: - A validação executada nesta produção foi local e estática: schema, integridade estrutural, existência dos source_files e resolução de cada citation na linha citada. Nenhum binário foi reconstruído e nenhum teste foi executado; o build_xtp3 existente é anterior às fontes inspecionadas e não foi usado como evidência de execução.
    35: - A superfície Fortran é mais estreita que a C: não declara feed, provenance, variantes custom nem uitp_indexed_iterator_get_trace_index; uitp_indexer_finish_status também não tem wrapper nos dois módulos inspecionados.
    36: - A âncora Processamentos compara soma de bytes e mtime, não conteúdo; coincidência dessas medidas não distingue datasets diferentes, e reanchor depende da garantia externa de equivalência e quiescência.
    37: - Não foi encontrado um contrato público uniforme para desempate entre traces com todas as palavras iguais: os caminhos qsort e counting sort têm propriedades diferentes e o mapeamento não eleva uma ordem incidental a especificação.
    38: - A thread-safety fora dos contratos explícitos não foi generalizada: o iterador tem estado global temporário em init, o serial compartilha structs mutáveis e a tupi exige handles por thread; comportamento de inserções concorrentes na mesma partition de XTP não foi estabelecido pelo código deste checkout.
    39: 
    40: ## Catálogo auxiliar de evidências
    41: 
    42: Cada citation é relativa ao checkout `uitp_indexer`; `root_commit` é o project root commit acima, não o HEAD.
    43: 
    44: | evidence_id | citation | symbol | source_kind |
    45: | --- | --- | --- | --- |
    46: | `evidence:uitp_indexer:indexer-status-type` | `Includes/uitp_indexer_err.h:15` | `uitp_indexer_status` | `code-header` |
    47: | `evidence:uitp_indexer:status-success` | `Includes/uitp_indexer_err.h:16` | `UITP_INDEXER_SUCCESS` | `code-header` |
    48: | `evidence:uitp_indexer:status-err-xtp` | `Includes/uitp_indexer_err.h:17` | `UITP_INDEXER_ERR_XTP` | `code-header` |
    49: | `evidence:uitp_indexer:status-err-mem` | `Includes/uitp_indexer_err.h:18` | `UITP_INDEXER_ERR_MEM` | `code-header` |
    50: | `evidence:uitp_indexer:status-err-uitp` | `Includes/uitp_indexer_err.h:19` | `UITP_INDEXER_ERR_UITP` | `code-header` |
    51: | `evidence:uitp_indexer:status-err-done-iter` | `Includes/uitp_indexer_err.h:20` | `UITP_INDEXER_ERR_DONE_ITER` | `code-header` |
    52: | `evidence:uitp_indexer:status-err-access` | `Includes/uitp_indexer_err.h:21` | `UITP_INDEXER_ERR_ACCESS` | `code-header` |
    53: | `evidence:uitp_indexer:indexer-type` | `Includes/uitp_indexer.h:22` | `uitp_indexer` | `code-header` |
    54: | `evidence:uitp_indexer:indexer-init-custom` | `Includes/uitp_indexer.h:29` | `uitp_indexer_init_custom` | `code-header` |
    55: | `evidence:uitp_indexer:indexer-init` | `Includes/uitp_indexer.h:31` | `uitp_indexer_init` | `code-header` |
    56: | `evidence:uitp_indexer:indexer-init-partition-custom` | `Includes/uitp_indexer.h:33` | `uitp_indexer_init_partition_custom` | `code-header` |
    57: | `evidence:uitp_indexer:indexer-init-partition` | `Includes/uitp_indexer.h:35` | `uitp_indexer_init_partition` | `code-header` |
    58: | `evidence:uitp_indexer:indexer-add` | `Includes/uitp_indexer.h:58` | `uitp_indexer_add` | `code-header` |
    59: | `evidence:uitp_indexer:indexer-need-calculate` | `Includes/uitp_indexer.h:60` | `uitp_indexer_need_calculate` | `code-header` |
    60: | `evidence:uitp_indexer:indexer-finish` | `Includes/uitp_indexer.h:77` | `uitp_indexer_finish` | `code-header` |
    61: | `evidence:uitp_indexer:indexer-finish-status` | `Includes/uitp_indexer.h:91` | `uitp_indexer_finish_status` | `code-header` |
    62: | `evidence:uitp_indexer:feed-type` | `Includes/uitp_indexer_feed.h:72` | `uitp_indexer_feed` | `code-header` |
    63: | `evidence:uitp_indexer:words-type` | `Includes/uitp_indexer_feed.h:101` | `uitp_indexer_words` | `code-header` |
    64: | `evidence:uitp_indexer:words-open` | `Includes/uitp_indexer_feed.h:123` | `uitp_indexer_words_open` | `code-header` |
    65: | `evidence:uitp_indexer:words-close` | `Includes/uitp_indexer_feed.h:131` | `uitp_indexer_words_close` | `code-header` |
    66: | `evidence:uitp_indexer:feed-create` | `Includes/uitp_indexer_feed.h:156` | `uitp_indexer_feed_create` | `code-header` |
    67: | `evidence:uitp_indexer:feed-create-with-words` | `Includes/uitp_indexer_feed.h:180` | `uitp_indexer_feed_create_with_words` | `code-header` |
    68: | `evidence:uitp_indexer:feed-destroy` | `Includes/uitp_indexer_feed.h:188` | `uitp_indexer_feed_destroy` | `code-header` |
    69: | `evidence:uitp_indexer:feed-set-parallel-for` | `Includes/uitp_indexer_feed.h:209` | `uitp_indexer_feed_set_parallel_for` | `code-header` |
    70: | `evidence:uitp_indexer:feed-use-openmp` | `Includes/uitp_indexer_feed.h:223` | `uitp_indexer_feed_use_openmp` | `code-header` |
    71: | `evidence:uitp_indexer:feed-set-async-runs` | `Includes/uitp_indexer_feed.h:241` | `uitp_indexer_feed_set_async_runs` | `code-header` |
    72: | `evidence:uitp_indexer:feed-need-calculate` | `Includes/uitp_indexer_feed.h:245` | `uitp_indexer_feed_need_calculate` | `code-header` |
    73: | `evidence:uitp_indexer:feed-words-per-trace` | `Includes/uitp_indexer_feed.h:248` | `uitp_indexer_feed_words_per_trace` | `code-header` |
    74: | `evidence:uitp_indexer:feed-begin` | `Includes/uitp_indexer_feed.h:258` | `uitp_indexer_feed_begin` | `code-header` |
    75: | `evidence:uitp_indexer:feed-trace` | `Includes/uitp_indexer_feed.h:265` | `uitp_indexer_feed_trace` | `code-header` |
    76: | `evidence:uitp_indexer:feed-round-end` | `Includes/uitp_indexer_feed.h:269` | `uitp_indexer_feed_round_end` | `code-header` |
    77: | `evidence:uitp_indexer:feed-end` | `Includes/uitp_indexer_feed.h:270` | `uitp_indexer_feed_end` | `code-header` |
    78: | `evidence:uitp_indexer:feed-finish` | `Includes/uitp_indexer_feed.h:279` | `uitp_indexer_feed_finish` | `code-header` |
    79: | `evidence:uitp_indexer:indexed-trace-type` | `Includes/uitp_indexed_iter.h:20` | `uitp_indexed_trace` | `code-header` |
    80: | `evidence:uitp_indexer:iterator-type` | `Includes/uitp_indexed_iter.h:22` | `uitp_indexed_iterator` | `code-header` |
    81: | `evidence:uitp_indexer:word-filter-type` | `Includes/uitp_indexed_iter.h:42` | `word_filter` | `code-header` |
    82: | `evidence:uitp_indexer:trace-filter-type` | `Includes/uitp_indexed_iter.h:46` | `trace_filter` | `code-header` |
    83: | `evidence:uitp_indexer:iterator-init-custom` | `Includes/uitp_indexed_iter.h:56` | `uitp_indexed_iterator_init_custom` | `code-header` |
    84: | `evidence:uitp_indexer:iterator-init` | `Includes/uitp_indexed_iter.h:60` | `uitp_indexed_iterator_init` | `code-header` |
    85: | `evidence:uitp_indexer:iterator-has-next` | `Includes/uitp_indexed_iter.h:63` | `uitp_indexed_iterator_has_next` | `code-header` |
    86: | `evidence:uitp_indexer:iterator-next` | `Includes/uitp_indexed_iter.h:65` | `uitp_indexed_iterator_next` | `code-header` |
    87: | `evidence:uitp_indexer:iterator-next-header` | `Includes/uitp_indexed_iter.h:67` | `uitp_indexed_iterator_next_header` | `code-header` |
    88: | `evidence:uitp_indexer:iterator-finish` | `Includes/uitp_indexed_iter.h:76` | `uitp_indexed_iterator_finish` | `code-header` |
    89: | `evidence:uitp_indexer:iterator-get-trace-index` | `Includes/uitp_indexed_iter.h:84` | `uitp_indexed_iterator_get_trace_index` | `code-header` |
    90: | `evidence:uitp_indexer:proc-file-name` | `Includes/uitp_proc.h:67` | `UITP_PROC_FILE_NAME` | `code-header` |
    91: | `evidence:uitp_indexer:proc-max-line` | `Includes/uitp_proc.h:71` | `UITP_PROC_MAX_LINE` | `code-header` |
    92: | `evidence:uitp_indexer:proc-max-path` | `Includes/uitp_proc.h:73` | `UITP_PROC_MAX_PATH` | `code-header` |
    93: | `evidence:uitp_indexer:proc-path-buf` | `Includes/uitp_proc.h:74` | `UITP_PROC_PATH_BUF` | `code-header` |
    94: | `evidence:uitp_indexer:proc-status-type` | `Includes/uitp_proc.h:81` | `uitp_proc_status` | `code-header` |
    95: | `evidence:uitp_indexer:proc-matches` | `Includes/uitp_proc.h:78` | `UITP_PROC_MATCHES` | `code-header` |
    96: | `evidence:uitp_indexer:proc-diverged` | `Includes/uitp_proc.h:79` | `UITP_PROC_DIVERGED` | `code-header` |
    97: | `evidence:uitp_indexer:proc-unknown` | `Includes/uitp_proc.h:80` | `UITP_PROC_UNKNOWN` | `code-header` |
    98: | `evidence:uitp_indexer:proc-measurement-type` | `Includes/uitp_proc.h:87` | `uitp_proc_measurement` | `code-header` |
    99: | `evidence:uitp_indexer:proc-result-type` | `Includes/uitp_proc.h:96` | `uitp_proc_result` | `code-header` |
   100: | `evidence:uitp_indexer:proc-ok` | `Includes/uitp_proc.h:90` | `UITP_PROC_OK` | `code-header` |
   101: | `evidence:uitp_indexer:proc-err-arg` | `Includes/uitp_proc.h:91` | `UITP_PROC_ERR_ARG` | `code-header` |
   102: | `evidence:uitp_indexer:proc-err-cap` | `Includes/uitp_proc.h:92` | `UITP_PROC_ERR_CAP` | `code-header` |
   103: | `evidence:uitp_indexer:proc-err-lock` | `Includes/uitp_proc.h:93` | `UITP_PROC_ERR_LOCK` | `code-header` |
   104: | `evidence:uitp_indexer:proc-err-io` | `Includes/uitp_proc.h:94` | `UITP_PROC_ERR_IO` | `code-header` |
   105: | `evidence:uitp_indexer:proc-err-no-anchor` | `Includes/uitp_proc.h:95` | `UITP_PROC_ERR_NO_ANCHOR` | `code-header` |
   106: | `evidence:uitp_indexer:proc-status-text` | `Includes/uitp_proc.h:99` | `uitp_proc_status_text` | `code-header` |
   107: | `evidence:uitp_indexer:proc-measure` | `Includes/uitp_proc.h:104` | `uitp_proc_measure` | `code-header` |
   108: | `evidence:uitp_indexer:proc-write-index-entry` | `Includes/uitp_proc.h:112` | `uitp_proc_write_index_entry` | `code-header` |
   109: | `evidence:uitp_indexer:proc-check-index` | `Includes/uitp_proc.h:120` | `uitp_proc_check_index` | `code-header` |
   110: | `evidence:uitp_indexer:proc-reanchor` | `Includes/uitp_proc.h:129` | `uitp_proc_reanchor` | `code-header` |
   111: | `evidence:uitp_indexer:fortran-indexer-new` | `Fontes/uitp_indexer_f.f90:8` | `uitp_indexer_new` | `binding` |
   112: | `evidence:uitp_indexer:fortran-indexer-free` | `Fontes/uitp_indexer_f.f90:14` | `uitp_indexer_free` | `binding` |
   113: | `evidence:uitp_indexer:fortran-indexer-init` | `Fontes/uitp_indexer_f.f90:21` | `uitp_indexer_init` | `binding` |
   114: | `evidence:uitp_indexer:fortran-indexer-init-partition` | `Fontes/uitp_indexer_f.f90:32` | `uitp_indexer_init_partition` | `binding` |
   115: | `evidence:uitp_indexer:fortran-indexer-add` | `Fontes/uitp_indexer_f.f90:44` | `uitp_indexer_add` | `binding` |
   116: | `evidence:uitp_indexer:fortran-indexer-need-calculate` | `Fontes/uitp_indexer_f.f90:54` | `uitp_indexer_need_calculate` | `binding` |
   117: | `evidence:uitp_indexer:fortran-indexer-finish` | `Fontes/uitp_indexer_f.f90:61` | `uitp_indexer_finish` | `binding` |
   118: | `evidence:uitp_indexer:fortran-iterator-new` | `Fontes/uitp_indexed_iter_f.f90:7` | `uitp_indexed_iterator_new` | `binding` |
   119: | `evidence:uitp_indexer:fortran-iterator-free` | `Fontes/uitp_indexed_iter_f.f90:13` | `uitp_indexed_iterator_free` | `binding` |
   120: | `evidence:uitp_indexer:fortran-iterator-init` | `Fontes/uitp_indexed_iter_f.f90:21` | `uitp_indexed_iterator_init` | `binding` |
   121: | `evidence:uitp_indexer:fortran-iterator-has-next` | `Fontes/uitp_indexed_iter_f.f90:33` | `uitp_indexed_iterator_has_next` | `binding` |
   122: | `evidence:uitp_indexer:fortran-iterator-next` | `Fontes/uitp_indexed_iter_f.f90:41` | `uitp_indexed_iterator_next` | `binding` |
   123: | `evidence:uitp_indexer:fortran-iterator-next-header` | `Fontes/uitp_indexed_iter_f.f90:50` | `uitp_indexed_iterator_next_header` | `binding` |
   124: | `evidence:uitp_indexer:fortran-iterator-finish` | `Fontes/uitp_indexed_iter_f.f90:59` | `uitp_indexed_iterator_finish` | `binding` |
   125: | `evidence:uitp_indexer:build-project` | `CMakeLists.txt:6` | `uitp_indexer` | `build` |
   126: | `evidence:uitp_indexer:build-lib-sources` | `Fontes/CMakeLists.txt:1` | `lib_srcs` | `build` |
   127: | `evidence:uitp_indexer:build-lib-target` | `Fontes/CMakeLists.txt:17` | `add_library` | `build` |
   128: | `evidence:uitp_indexer:build-alias` | `Fontes/CMakeLists.txt:18` | `uitp_indexer::uitp_indexer` | `build` |
   129: | `evidence:uitp_indexer:build-c-standard` | `Fontes/CMakeLists.txt:44` | `c_std_11` | `build` |
   130: | `evidence:uitp_indexer:build-export-headers` | `Fontes/CMakeLists.txt:25` | `FILE_SET` | `build` |
   131: | `evidence:uitp_indexer:build-links` | `Fontes/CMakeLists.txt:52` | `target_link_libraries` | `build` |
   132: | `evidence:uitp_indexer:build-fortran-modules` | `Fontes/CMakeLists.txt:56` | `Fortran_MODULE_DIRECTORY` | `build` |
   133: | `evidence:uitp_indexer:build-installer` | `Fontes/CMakeLists.txt:63` | `create_installer` | `build` |
   134: | `evidence:uitp_indexer:build-pkg-deps` | `.tgproj/uitp_indexer.pc:23` | `Requires` | `build` |
   135: | `evidence:uitp_indexer:legacy-c-standard` | `Fontes/set_ambiente.sh:27` | `CCFLAGS` | `build` |
   136: | `evidence:uitp_indexer:legacy-fortran-selection` | `Fontes/set_ambiente.sh:16` | `PACOTE` | `build` |
   137: | `evidence:uitp_indexer:legacy-ci` | `.gitlab-ci.yml:11` | `tgmake` | `build` |
   138: | `evidence:uitp_indexer:test-build` | `Testes/CMakeLists.txt:20` | `UITP_TEST_SOURCES` | `build` |
   139: | `evidence:uitp_indexer:test-openmp` | `Testes/CMakeLists.txt:44` | `find_package` | `build` |
   140: | `evidence:uitp_indexer:test-cli-install` | `Testes/CMakeLists.txt:71` | `install` | `build` |
   141: | `evidence:uitp_indexer:test-cli11` | `Testes/CMakeLists.txt:7` | `CLI11` | `build` |
   142: | `evidence:uitp_indexer:test-catch2` | `Testes/CMakeLists.txt:17` | `Catch2` | `build` |
   143: | `evidence:uitp_indexer:test-legacy-basegeof` | `Testes/set_ambiente.sh:33` | `TESTE_LIBS` | `build` |
   144: | `evidence:uitp_indexer:serial-resolve` | `Fontes/uitp_indexer.c:22` | `uitp_partition_words_resolve` | `code-source` |
   145: | `evidence:uitp_indexer:serial-partition-switch` | `Fontes/uitp_indexer.c:136` | `uitp_indexer_add` | `code-source` |
   146: | `evidence:uitp_indexer:serial-record-position` | `Fontes/uitp_indexer.c:165` | `tupi_get_num_reg_part` | `code-source` |
   147: | `evidence:uitp_indexer:serial-write-order` | `Includes/uitp_indexer.h:51` | `tupi_write` | `code-header` |
   148: | `evidence:uitp_indexer:serial-finish-impl` | `Fontes/uitp_indexer.c:181` | `uitp_indexer_finish_status` | `code-source` |
   149: | `evidence:uitp_indexer:serial-finish-void` | `Fontes/uitp_indexer.c:205` | `uitp_indexer_finish` | `code-source` |
   150: | `evidence:uitp_indexer:feed-word-plan` | `Fontes/uitp_indexer_feed.c:61` | `uitp_word_plan` | `code-source` |
   151: | `evidence:uitp_indexer:feed-word-plan-build` | `Fontes/uitp_indexer_feed.c:127` | `word_plan_build` | `code-source` |
   152: | `evidence:uitp_indexer:feed-shared-words` | `Fontes/uitp_indexer_feed.c:422` | `uitp_indexer_words` | `code-source` |
   153: | `evidence:uitp_indexer:feed-words-open-impl` | `Fontes/uitp_indexer_feed.c:468` | `uitp_indexer_words_open` | `code-source` |
   154: | `evidence:uitp_indexer:feed-object` | `Fontes/uitp_indexer_feed.c:513` | `uitp_indexer_feed` | `code-source` |
   155: | `evidence:uitp_indexer:feed-create-impl` | `Fontes/uitp_indexer_feed.c:617` | `uitp_indexer_feed_create_with_words` | `code-source` |
   156: | `evidence:uitp_indexer:feed-plan-copy` | `Fontes/uitp_indexer_feed.c:716` | `word_plan` | `code-source` |
   157: | `evidence:uitp_indexer:feed-destroy-impl` | `Fontes/uitp_indexer_feed.c:734` | `uitp_indexer_feed_destroy` | `code-source` |
   158: | `evidence:uitp_indexer:feed-trace-impl` | `Fontes/uitp_indexer_feed.c:785` | `uitp_indexer_feed_trace` | `code-source` |
   159: | `evidence:uitp_indexer:feed-anchor-impl` | `Fontes/uitp_indexer_feed.c:829` | `write_anchor_entry` | `code-source` |
   160: | `evidence:uitp_indexer:feed-finish-impl` | `Fontes/uitp_indexer_feed.c:868` | `uitp_indexer_feed_finish` | `code-source` |
   161: | `evidence:uitp_indexer:feed-openmp-impl` | `Fontes/uitp_indexer_omp.c:20` | `uitp_indexer_feed_use_openmp` | `code-source` |
   162: | `evidence:uitp_indexer:iterator-global-map` | `Fontes/uitp_indexed_iter.c:27` | `map` | `code-source` |
   163: | `evidence:uitp_indexer:iterator-qsort` | `Fontes/uitp_indexed_iter.c:45` | `sort_indexes` | `code-source` |
   164: | `evidence:uitp_indexer:iterator-multiword` | `Fontes/uitp_indexed_iter.c:126` | `init_iter_multi_word_direct` | `code-source` |
   165: | `evidence:uitp_indexer:iterator-sparse-map` | `Fontes/uitp_indexed_iter.c:439` | `init_sparse_map_from_global_indexes` | `code-source` |
   166: | `evidence:uitp_indexer:iterator-init-impl` | `Fontes/uitp_indexed_iter.c:574` | `uitp_indexed_iterator_init_custom` | `code-source` |
   167: | `evidence:uitp_indexer:iterator-open-words` | `Fontes/uitp_indexed_iter.c:614` | `xtp_read_open_words` | `code-source` |
   168: | `evidence:uitp_indexer:iterator-single-filter` | `Fontes/uitp_indexed_iter.c:627` | `xtp_read_get_range_linear_indexes` | `code-source` |
   169: | `evidence:uitp_indexer:iterator-next-impl` | `Fontes/uitp_indexed_iter.c:736` | `uitp_indexed_iterator_next` | `code-source` |
   170: | `evidence:uitp_indexer:iterator-finish-impl` | `Fontes/uitp_indexed_iter.c:758` | `uitp_indexed_iterator_finish` | `code-source` |
   171: | `evidence:uitp_indexer:iterator-get-index-impl` | `Fontes/uitp_indexed_iter.c:767` | `uitp_indexed_iterator_get_trace_index` | `code-source` |
   172: | `evidence:uitp_indexer:iterator-new-impl` | `Fontes/uitp_indexed_iter.c:778` | `uitp_indexed_iterator_new` | `code-source` |
   173: | `evidence:uitp_indexer:proc-measure-impl` | `Fontes/uitp_proc.c:98` | `uitp_proc_measure` | `code-source` |
   174: | `evidence:uitp_indexer:proc-measure-file` | `Fontes/uitp_proc.c:77` | `measure_file` | `code-source` |
   175: | `evidence:uitp_indexer:proc-partition-format` | `Fontes/uitp_proc.c:54` | `UITP_PROC_PARTITION_FMT` | `code-source` |
   176: | `evidence:uitp_indexer:proc-format-impl` | `Fontes/uitp_proc.c:226` | `assemble_index_line` | `code-source` |
   177: | `evidence:uitp_indexer:proc-append-impl` | `Fontes/uitp_proc.c:423` | `append_attempt` | `code-source` |
   178: | `evidence:uitp_indexer:proc-journal-path` | `Fontes/uitp_proc.c:464` | `index_journal_path` | `code-source` |
   179: | `evidence:uitp_indexer:proc-read-impl` | `Fontes/uitp_proc.c:787` | `read_journal_file` | `code-source` |
   180: | `evidence:uitp_indexer:proc-verdict` | `Fontes/uitp_proc.c:827` | `verdict_from_entries` | `code-source` |
   181: | `evidence:uitp_indexer:proc-check-impl` | `Fontes/uitp_proc.c:901` | `uitp_proc_check_index` | `code-source` |
   182: | `evidence:uitp_indexer:proc-reanchor-impl` | `Fontes/uitp_proc.c:949` | `uitp_proc_reanchor` | `code-source` |
   183: | `evidence:uitp_indexer:proc-json-tree` | `Fontes/uitp_proc_json.h:42` | `uitp_pjson_value` | `code-header` |
   184: | `evidence:uitp_indexer:proc-json-parse` | `Fontes/uitp_proc_json.c:512` | `uitp_pjson_parse` | `code-source` |
   185: | `evidence:uitp_indexer:proc-json-depth` | `Fontes/uitp_proc_json.c:495` | `pjson_parse_value` | `code-source` |
   186: | `evidence:uitp_indexer:proc-json-free` | `Fontes/uitp_proc_json.c:98` | `uitp_pjson_free` | `code-source` |
   187: | `evidence:uitp_indexer:fortran-indexer-module` | `Fontes/uitp_indexer_f.f90:1` | `uitp_indexer` | `binding` |
   188: | `evidence:uitp_indexer:fortran-iterator-module` | `Fontes/uitp_indexed_iter_f.f90:1` | `uitp_indexed_iter` | `binding` |
   189: | `evidence:uitp_indexer:test-feed-byte-identity` | `Testes/test_uitp_indexer_feed.cpp:466` | `feed_index_matches_indexer_api_byte_for_byte` | `code-source` |
   190: | `evidence:uitp_indexer:test-feed-batch` | `Testes/test_uitp_indexer_feed.cpp:489` | `feed_batch_reads_match_per_trace_reads_byte_for_byte` | `code-source` |
   191: | `evidence:uitp_indexer:test-iterator-order` | `Testes/test_uitp_indexed_iter.cpp:97` | `Lexicographic ordering correctness` | `code-source` |
   192: | `evidence:uitp_indexer:test-iterator-position` | `Testes/test_uitp_indexed_iter.cpp:213` | `get_trace_index mapping and direct read consistency` | `code-source` |
   193: | `evidence:uitp_indexer:test-proc-contention` | `Testes/test_uitp_proc.cpp:701` | `write_index_entry_serializes_concurrent_threads_on_one_journal` | `code-source` |
   194: | `evidence:uitp_indexer:test-proc-check` | `Testes/test_uitp_proc.cpp:997` | `check_index_confers_when_the_anchor_matches_the_data` | `code-source` |
   195: | `evidence:uitp_indexer:test-spill-equivalence` | `Testes/teste_spill_bytes.sh:243` | `` | `code-source` |
   196: | `evidence:uitp_indexer:test-e2e-scope` | `Testes/teste_integracao.sh:11` | `` | `code-source` |
````


## Relatório de produção/correção — mapper-xtplib-c-fix-1.md

**FONTE INTEGRAL:** `/tgdesenv/src/proj0/u4w7/home2/tmp/mapeamento-arquitetural/mapper-xtplib-c-fix-1.md`  
**SHA-256:** `4ba34c76b8f1f01ad8c842fc4c281ac6e31f35f268f3f56d83c5fcc4990dcedf`  
Prefixos `linha:` acrescentados; nenhuma linha da fonte foi omitida.

````markdown
     1: # Correção local 1: mapper xtplib_c
     2: 
     3: ## Resultado
     4: 
     5: Foram corrigidos o guia ausente e a identificação duplicada das duas superfícies públicas de `XTP_Word`. O mapa contém agora 163 `api_id` únicos e 210 evidências; o guia contém as nove seções obrigatórias e as mesmas 210 evidências.
     6: 
     7: ## Explicação da duplicata
     8: 
     9: Não existem dois tipos C diferentes, nem `xtp_word` versus `xtp_word_t`, nem dois namespaces. As duas entradas legítimas representam o mesmo tipo `XTP_Word` em duas superfícies exportadas:
    10: 
    11: - `Includes/XTP.h:23`: forward declaration, agora `type-xtp-word-forward-declaration`, com evidência homônima.
    12: - `Includes/xtp_types.h:40`: definição completa do layout, agora `type-xtp-word-definition`, com evidência homônima.
    13: 
    14: Os valores de `symbol` e as assinaturas C foram preservados. Nenhuma API foi removida. O antigo `type-xtp-word` não permanece no mapa, no guia ou no relatório auxiliar; todas as referências foram atualizadas na origem do mapa e no catálogo do guia.
    15: 
    16: ## Artefatos alterados
    17: 
    18: - `/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v1/bibliotecas/xtplib_c.map.json`
    19: - `/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v1/bibliotecas/xtplib_c.md`
    20: - `/tgdesenv/src/proj0/u4w7/home2/tmp/mapeamento-arquitetural/mapper-xtplib-c.md`
    21: - `/tgdesenv/src/proj0/u4w7/home2/tmp/mapeamento-arquitetural/mapper-xtplib-c-fix-1.md`
    22: 
    23: Não foram alterados inventário, catálogos globais, resultados de checks, `open-notes.json`, `round-record.jsonl`, código, canon ou schemas.
    24: 
    25: ## Contagens
    26: 
    27: - Layers: 5
    28: - Modules: 23
    29: - Public APIs: 163 (110 functions C, 18 types C, 35 constants C)
    30: - `api_id` únicos: 163
    31: - State objects: 12
    32: - Coupling claims: 22
    33: - Evidências no root do mapa: 210
    34: - Linhas no catálogo do guia: 210
    35: - Citações locais resolvidas: 210/210
    36: - Seções obrigatórias: 9/9
    37: - Ocorrências do antigo `type-xtp-word`: 0 nos artefatos desta correção
    38: 
    39: A contagem de evidências passou de 209 para 210 porque a antiga âncora única foi substituída por duas âncoras independentes; a contagem de APIs permaneceu 163 porque nenhuma entrada legítima foi adicionada ou removida.
    40: 
    41: ## Validações
    42: 
    43: - `library-map.schema.json`: válido.
    44: - Unicidade local: 163/163 `api_id` únicos; nenhum `module_id` duplicado.
    45: - Root do mapa ↔ catálogo do guia: igualdade exata de 210 ids; todas as referências estruturadas pertencem ao root.
    46: - Citações: 210/210 arquivos e linhas resolvidos, com símbolo quando aplicável.
    47: - Link canônico: 1 resolvido, 0 não resolvidos.
    48: - Seções obrigatórias: 9/9 presentes.
    49: - `p-terms`: 0 ocorrências.
    50: - `p-form`: 0 ocorrências.
    51: - Checker da célula, executado sem `--emit-results`: 2390/2390 citações verificadas globalmente, 0 referências desconhecidas, 0 claims sem evidência, 0 guias ausentes. Para `xtplib_c`, foram verificadas 211 evidências: 210 do mapa/guia e 1 do inventário.
    52: 
    53: O checker completo continua retornando saída não verde por questões fora do escopo permitido: divergência em outro guia, projeções globais ainda não regeneradas e `coverage_status: pending` no inventário. Para `xtplib_c`, a única pendência restante no relato agregado é o `coverage_status: pending` no inventário, cuja alteração foi explicitamente proibida nesta tarefa. Nenhuma falha de citação, `api_id`, schema ou guia restou em `xtplib_c`.
    54: 
    55: Saída local do checker: `/tgdesenv/src/proj0/u4w7/home2/tmp/mapeamento-arquitetural/check-mapping-xtplib-c-fix-1.log` e resumo JSON em `/tgdesenv/src/proj0/u4w7/home2/tmp/mapeamento-arquitetural/check-mapping-xtplib-c-fix-1.json`. Não foi emitido resultado compartilhado.
    56: 
    57: ## Limitações
    58: 
    59: Não houve build, testes dinâmicos, análise de corridas, consumer census nem regeneração das projeções globais. A validação conclui a origem de `xtplib_c`; as projeções e o status do inventário dependem das fases/owners correspondentes.
````


## Relatório de produção/correção — mapper-xtplib-c.md

**FONTE INTEGRAL:** `/tgdesenv/src/proj0/u4w7/home2/tmp/mapeamento-arquitetural/mapper-xtplib-c.md`  
**SHA-256:** `16b3e5fbe8e6eb271817311f04991a0dde86450444c837adb3be4f683938d4c4`  
Prefixos `linha:` acrescentados; nenhuma linha da fonte foi omitida.

````markdown
     1: # Relatório local: mapper xtplib_c
     2: 
     3: - Branch: master
     4: - HEAD: `8be9a2b1b959f5a1857d015f1e84fed976d425c3`
     5: - Dirty status: clean (`git status --porcelain=v1` vazio)
     6: - Project root commit: `80a00b0b99671d69c99a6fe25c9c08e3b3ba7bad`
     7: - Mapa: `/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v1/bibliotecas/xtplib_c.map.json`
     8: 
     9: ## Contagens
    10: 
    11: - Layers: 5
    12: - Modules: 23
    13: - Public APIs: 163 (110 functions, 18 types, 35 constants)
    14: - State objects: 12
    15: - Coupling claims: 22
    16: - Limitations/open notes: 8
    17: - Evidence refs: 210 (separação da forward declaration e da definição completa de `XTP_Word`)
    18: 
    19: ## Evidência, inferência e questões abertas
    20: 
    21: Evidência são as declarações fonte/header/build citadas abaixo. Layers/modules são inferência de agrupamento explicitamente marcada no mapa. Questões abertas são limitações de cobertura e pontos que exigem execução ou outra fase; nenhuma foi promovida a fato.
    22: 
    23: ## Catálogo local de evidências
    24: 
    25: | Evidence ID | Citation | Kind | Symbol |
    26: | --- | --- | --- | --- |
    27: | `evidence:xtplib_c:api-core` | `Includes/XTP.h:42` | code-header | `XTP_Data` |
    28: | `evidence:xtplib_c:api-openmp` | `Includes/XTP_write_omp.h:27` | code-header | `XTP_OpenMP_Team_Report` |
    29: | `evidence:xtplib_c:api-read` | `Includes/XTP_read.h:14` | code-header | `XTP_Read_Data` |
    30: | `evidence:xtplib_c:api-retcodes` | `Includes/xtp_ret_codes.h:8` | code-header | `XTP_RET_CODE` |
    31: | `evidence:xtplib_c:api-types` | `Includes/xtp_types.h:40` | code-header | `XTP_Word` |
    32: | `evidence:xtplib_c:api-word` | `Includes/xtp_word.h:13` | code-header | `xtp_word_new` |
    33: | `evidence:xtplib_c:api-write` | `Includes/XTP_write.h:29` | code-header | `XTP_Part_Writer` |
    34: | `evidence:xtplib_c:api-xtp-bucket-new` | `Includes/xtp_word.h:14` | code-header | `xtp_bucket_new` |
    35: | `evidence:xtplib_c:api-xtp-destroy` | `Includes/XTP.h:86` | code-header | `xtp_destroy` |
    36: | `evidence:xtplib_c:api-xtp-find-or-add-word-value` | `Includes/xtp_word.h:15` | code-header | `xtp_find_or_add_word_value` |
    37: | `evidence:xtplib_c:api-xtp-get-min-max` | `Includes/XTP.h:202` | code-header | `xtp_get_min_max` |
    38: | `evidence:xtplib_c:api-xtp-get-num-word-values` | `Includes/XTP.h:115` | code-header | `xtp_get_num_word_values` |
    39: | `evidence:xtplib_c:api-xtp-get-trace-indexes` | `Includes/XTP.h:102` | code-header | `xtp_get_trace_indexes` |
    40: | `evidence:xtplib_c:api-xtp-get-word-values` | `Includes/XTP.h:128` | code-header | `xtp_get_word_values` |
    41: | `evidence:xtplib_c:api-xtp-get-word-values-map` | `Includes/XTP.h:373` | code-header | `xtp_get_word_values_map` |
    42: | `evidence:xtplib_c:api-xtp-get-words` | `Includes/XTP.h:140` | code-header | `xtp_get_words` |
    43: | `evidence:xtplib_c:api-xtp-has-word` | `Includes/XTP.h:151` | code-header | `xtp_has_word` |
    44: | `evidence:xtplib_c:api-xtp-index-cmp` | `Includes/XTP.h:357` | code-header | `xtp_index_cmp` |
    45: | `evidence:xtplib_c:api-xtp-node-process-count` | `Includes/XTP.h:567` | code-header | `xtp_node_process_count` |
    46: | `evidence:xtplib_c:api-xtp-open` | `Includes/XTP.h:77` | code-header | `xtp_open` |
    47: | `evidence:xtplib_c:api-xtp-openmp-default-workers` | `Includes/XTP_write_omp.h:80` | code-header | `xtp_openmp_default_workers` |
    48: | `evidence:xtplib_c:api-xtp-openmp-parallel-for` | `Includes/XTP_write_omp.h:68` | code-header | `xtp_openmp_parallel_for` |
    49: | `evidence:xtplib_c:api-xtp-openmp-team-report-create` | `Includes/XTP_write_omp.h:37` | code-header | `xtp_openmp_team_report_create` |
    50: | `evidence:xtplib_c:api-xtp-openmp-team-report-destroy` | `Includes/XTP_write_omp.h:40` | code-header | `xtp_openmp_team_report_destroy` |
    51: | `evidence:xtplib_c:api-xtp-openmp-team-report-largest-team` | `Includes/XTP_write_omp.h:52` | code-header | `xtp_openmp_team_report_largest_team` |
    52: | `evidence:xtplib_c:api-xtp-openmp-team-report-oversubscribed-regions` | `Includes/XTP_write_omp.h:61` | code-header | `xtp_openmp_team_report_oversubscribed_regions` |
    53: | `evidence:xtplib_c:api-xtp-openmp-team-report-regions` | `Includes/XTP_write_omp.h:43` | code-header | `xtp_openmp_team_report_regions` |
    54: | `evidence:xtplib_c:api-xtp-openmp-team-report-short-regions` | `Includes/XTP_write_omp.h:46` | code-header | `xtp_openmp_team_report_short_regions` |
    55: | `evidence:xtplib_c:api-xtp-openmp-team-report-smallest-cpu-count` | `Includes/XTP_write_omp.h:56` | code-header | `xtp_openmp_team_report_smallest_cpu_count` |
    56: | `evidence:xtplib_c:api-xtp-openmp-team-report-smallest-team` | `Includes/XTP_write_omp.h:49` | code-header | `xtp_openmp_team_report_smallest_team` |
    57: | `evidence:xtplib_c:api-xtp-part-create` | `Includes/XTP.h:297` | code-header | `xtp_part_create` |
    58: | `evidence:xtplib_c:api-xtp-part-destroy` | `Includes/XTP.h:223` | code-header | `xtp_part_destroy` |
    59: | `evidence:xtplib_c:api-xtp-part-get-min-max` | `Includes/XTP.h:288` | code-header | `xtp_part_get_min_max` |
    60: | `evidence:xtplib_c:api-xtp-part-get-trace-indexes` | `Includes/XTP.h:239` | code-header | `xtp_part_get_trace_indexes` |
    61: | `evidence:xtplib_c:api-xtp-part-get-word-values` | `Includes/XTP.h:252` | code-header | `xtp_part_get_word_values` |
    62: | `evidence:xtplib_c:api-xtp-part-get-words` | `Includes/XTP.h:264` | code-header | `xtp_part_get_words` |
    63: | `evidence:xtplib_c:api-xtp-part-has-word` | `Includes/XTP.h:275` | code-header | `xtp_part_has_word` |
    64: | `evidence:xtplib_c:api-xtp-part-open` | `Includes/XTP.h:214` | code-header | `xtp_part_open` |
    65: | `evidence:xtplib_c:api-xtp-part-read-destroy` | `Includes/XTP_read.h:335` | code-header | `xtp_part_read_destroy` |
    66: | `evidence:xtplib_c:api-xtp-part-read-get-min-max` | `Includes/XTP_read.h:398` | code-header | `xtp_part_read_get_min_max` |
    67: | `evidence:xtplib_c:api-xtp-part-read-get-num-word-values` | `Includes/XTP_read.h:357` | code-header | `xtp_part_read_get_num_word_values` |
    68: | `evidence:xtplib_c:api-xtp-part-read-get-ordered-trace-indexes` | `Includes/XTP_read.h:411` | code-header | `xtp_part_read_get_ordered_trace_indexes` |
    69: | `evidence:xtplib_c:api-xtp-part-read-get-range-trace-indexes` | `Includes/XTP_read.h:426` | code-header | `xtp_part_read_get_range_trace_indexes` |
    70: | `evidence:xtplib_c:api-xtp-part-read-get-trace-indexes` | `Includes/XTP_read.h:348` | code-header | `xtp_part_read_get_trace_indexes` |
    71: | `evidence:xtplib_c:api-xtp-part-read-get-word-values` | `Includes/XTP_read.h:369` | code-header | `xtp_part_read_get_word_values` |
    72: | `evidence:xtplib_c:api-xtp-part-read-get-words` | `Includes/XTP_read.h:380` | code-header | `xtp_part_read_get_words` |
    73: | `evidence:xtplib_c:api-xtp-part-read-has-word` | `Includes/XTP_read.h:388` | code-header | `xtp_part_read_has_word` |
    74: | `evidence:xtplib_c:api-xtp-part-read-open` | `Includes/XTP_read.h:328` | code-header | `xtp_part_read_open` |
    75: | `evidence:xtplib_c:api-xtp-part-read-query-trace-indexes` | `Includes/XTP_read.h:445` | code-header | `xtp_part_read_query_trace_indexes` |
    76: | `evidence:xtplib_c:api-xtp-part-read-traces-len` | `Includes/XTP_read.h:454` | code-header | `xtp_part_read_traces_len` |
    77: | `evidence:xtplib_c:api-xtp-part-set-index` | `Includes/XTP.h:320` | code-header | `xtp_part_set_index` |
    78: | `evidence:xtplib_c:api-xtp-part-set-index-single` | `Includes/XTP.h:349` | code-header | `xtp_part_set_index_single` |
    79: | `evidence:xtplib_c:api-xtp-part-set-min-max` | `Includes/XTP.h:307` | code-header | `xtp_part_set_min_max` |
    80: | `evidence:xtplib_c:api-xtp-part-set-path` | `Includes/XTP.h:328` | code-header | `xtp_part_set_path` |
    81: | `evidence:xtplib_c:api-xtp-part-write` | `Includes/XTP.h:338` | code-header | `xtp_part_write` |
    82: | `evidence:xtplib_c:api-xtp-part-writer-create` | `Includes/XTP_write.h:45` | code-header | `xtp_part_writer_create` |
    83: | `evidence:xtplib_c:api-xtp-part-writer-declare-word` | `Includes/XTP_write.h:209` | code-header | `xtp_part_writer_declare_word` |
    84: | `evidence:xtplib_c:api-xtp-part-writer-declare-word-unchecked` | `Includes/XTP_write.h:216` | code-header | `xtp_part_writer_declare_word_unchecked` |
    85: | `evidence:xtplib_c:api-xtp-part-writer-destroy` | `Includes/XTP_write.h:51` | code-header | `xtp_part_writer_destroy` |
    86: | `evidence:xtplib_c:api-xtp-part-writer-feed-begin` | `Includes/XTP_write.h:276` | code-header | `xtp_part_writer_feed_begin` |
    87: | `evidence:xtplib_c:api-xtp-part-writer-feed-end` | `Includes/XTP_write.h:282` | code-header | `xtp_part_writer_feed_end` |
    88: | `evidence:xtplib_c:api-xtp-part-writer-feed-put` | `Includes/XTP_write.h:279` | code-header | `xtp_part_writer_feed_put` |
    89: | `evidence:xtplib_c:api-xtp-part-writer-feed-round-end` | `Includes/XTP_write.h:281` | code-header | `xtp_part_writer_feed_round_end` |
    90: | `evidence:xtplib_c:api-xtp-part-writer-set-async-runs` | `Includes/XTP_write.h:169` | code-header | `xtp_part_writer_set_async_runs` |
    91: | `evidence:xtplib_c:api-xtp-part-writer-set-index-by-id` | `Includes/XTP_write.h:220` | code-header | `xtp_part_writer_set_index_by_id` |
    92: | `evidence:xtplib_c:api-xtp-part-writer-set-index-single` | `Includes/XTP_write.h:225` | code-header | `xtp_part_writer_set_index_single` |
    93: | `evidence:xtplib_c:api-xtp-part-writer-set-min-max` | `Includes/XTP_write.h:229` | code-header | `xtp_part_writer_set_min_max` |
    94: | `evidence:xtplib_c:api-xtp-part-writer-set-parallel-for` | `Includes/XTP_write.h:136` | code-header | `xtp_part_writer_set_parallel_for` |
    95: | `evidence:xtplib_c:api-xtp-part-writer-use-openmp` | `Includes/XTP_write_omp.h:88` | code-header | `xtp_part_writer_use_openmp` |
    96: | `evidence:xtplib_c:api-xtp-part-writer-write` | `Includes/XTP_write.h:286` | code-header | `xtp_part_writer_write` |
    97: | `evidence:xtplib_c:api-xtp-partition-offset` | `Includes/XTP.h:166` | code-header | `xtp_partition_offset` |
    98: | `evidence:xtplib_c:api-xtp-read-destroy` | `Includes/XTP_read.h:118` | code-header | `xtp_read_destroy` |
    99: | `evidence:xtplib_c:api-xtp-read-estimate-open-mem` | `Includes/XTP_read.h:93` | code-header | `xtp_read_estimate_open_mem` |
   100: | `evidence:xtplib_c:api-xtp-read-estimate-query-mem` | `Includes/XTP_read.h:111` | code-header | `xtp_read_estimate_query_mem` |
   101: | `evidence:xtplib_c:api-xtp-read-free-soa` | `Includes/XTP_read.h:494` | code-header | `xtp_read_free_soa` |
   102: | `evidence:xtplib_c:api-xtp-read-get-min-max` | `Includes/XTP_read.h:181` | code-header | `xtp_read_get_min_max` |
   103: | `evidence:xtplib_c:api-xtp-read-get-num-word-values` | `Includes/XTP_read.h:140` | code-header | `xtp_read_get_num_word_values` |
   104: | `evidence:xtplib_c:api-xtp-read-get-ordered-linear-indexes` | `Includes/XTP_read.h:210` | code-header | `xtp_read_get_ordered_linear_indexes` |
   105: | `evidence:xtplib_c:api-xtp-read-get-ordered-trace-indexes` | `Includes/XTP_read.h:196` | code-header | `xtp_read_get_ordered_trace_indexes` |
   106: | `evidence:xtplib_c:api-xtp-read-get-ordered-trace-indexes-soa` | `Includes/XTP_read.h:524` | code-header | `xtp_read_get_ordered_trace_indexes_soa` |
   107: | `evidence:xtplib_c:api-xtp-read-get-range-linear-indexes` | `Includes/XTP_read.h:244` | code-header | `xtp_read_get_range_linear_indexes` |
   108: | `evidence:xtplib_c:api-xtp-read-get-range-trace-indexes` | `Includes/XTP_read.h:227` | code-header | `xtp_read_get_range_trace_indexes` |
   109: | `evidence:xtplib_c:api-xtp-read-get-range-trace-indexes-soa` | `Includes/XTP_read.h:540` | code-header | `xtp_read_get_range_trace_indexes_soa` |
   110: | `evidence:xtplib_c:api-xtp-read-get-trace-indexes` | `Includes/XTP_read.h:131` | code-header | `xtp_read_get_trace_indexes` |
   111: | `evidence:xtplib_c:api-xtp-read-get-trace-indexes-soa` | `Includes/XTP_read.h:509` | code-header | `xtp_read_get_trace_indexes_soa` |
   112: | `evidence:xtplib_c:api-xtp-read-get-word-values` | `Includes/XTP_read.h:152` | code-header | `xtp_read_get_word_values` |
   113: | `evidence:xtplib_c:api-xtp-read-get-words` | `Includes/XTP_read.h:163` | code-header | `xtp_read_get_words` |
   114: | `evidence:xtplib_c:api-xtp-read-has-word` | `Includes/XTP_read.h:171` | code-header | `xtp_read_has_word` |
   115: | `evidence:xtplib_c:api-xtp-read-open` | `Includes/XTP_read.h:40` | code-header | `xtp_read_open` |
   116: | `evidence:xtplib_c:api-xtp-read-open-words` | `Includes/XTP_read.h:66` | code-header | `xtp_read_open_words` |
   117: | `evidence:xtplib_c:api-xtp-read-partition-offset` | `Includes/XTP_read.h:294` | code-header | `xtp_read_partition_offset` |
   118: | `evidence:xtplib_c:api-xtp-read-query-linear-indexes` | `Includes/XTP_read.h:284` | code-header | `xtp_read_query_linear_indexes` |
   119: | `evidence:xtplib_c:api-xtp-read-query-trace-indexes` | `Includes/XTP_read.h:264` | code-header | `xtp_read_query_trace_indexes` |
   120: | `evidence:xtplib_c:api-xtp-read-traces-len` | `Includes/XTP_read.h:301` | code-header | `xtp_read_traces_len` |
   121: | `evidence:xtplib_c:api-xtp-read-traces-len-part` | `Includes/XTP_read.h:309` | code-header | `xtp_read_traces_len_part` |
   122: | `evidence:xtplib_c:api-xtp-traces-len` | `Includes/XTP.h:177` | code-header | `xtp_traces_len` |
   123: | `evidence:xtplib_c:api-xtp-traces-len-part` | `Includes/XTP.h:189` | code-header | `xtp_traces_len_part` |
   124: | `evidence:xtplib_c:api-xtp-word-get-num-values` | `Includes/xtp_word.h:17` | code-header | `xtp_word_get_num_values` |
   125: | `evidence:xtplib_c:api-xtp-word-get-trace-indexes` | `Includes/xtp_word.h:19` | code-header | `xtp_word_get_trace_indexes` |
   126: | `evidence:xtplib_c:api-xtp-word-get-values` | `Includes/xtp_word.h:18` | code-header | `xtp_word_get_values` |
   127: | `evidence:xtplib_c:api-xtp-word-get-words` | `Includes/xtp_word.h:16` | code-header | `xtp_word_get_words` |
   128: | `evidence:xtplib_c:api-xtp-word-has-word` | `Includes/xtp_word.h:20` | code-header | `xtp_word_has_word` |
   129: | `evidence:xtplib_c:api-xtp-word-list-destroy` | `Includes/xtp_word.h:21` | code-header | `xtp_word_list_destroy` |
   130: | `evidence:xtplib_c:api-xtp-word-new` | `Includes/xtp_word.h:13` | code-header | `xtp_word_new` |
   131: | `evidence:xtplib_c:api-xtp-write-estimate-mem` | `Includes/XTP.h:419` | code-header | `xtp_write_estimate_mem` |
   132: | `evidence:xtplib_c:api-xtp-write-max-spill-buffer` | `Includes/XTP.h:549` | code-header | `xtp_write_max_spill_buffer` |
   133: | `evidence:xtplib_c:api-xtp-write-plan` | `Includes/XTP.h:451` | code-header | `xtp_write_plan` |
   134: | `evidence:xtplib_c:api-xtp-write-plan-async-runs` | `Includes/XTP.h:526` | code-header | `xtp_write_plan_async_runs` |
   135: | `evidence:xtplib_c:api-xtp-write-plan-destroy` | `Includes/XTP.h:461` | code-header | `xtp_write_plan_destroy` |
   136: | `evidence:xtplib_c:api-xtp-write-plan-inram-fits` | `Includes/XTP.h:504` | code-header | `xtp_write_plan_inram_fits` |
   137: | `evidence:xtplib_c:api-xtp-write-plan-inram-peak-bytes` | `Includes/XTP.h:468` | code-header | `xtp_write_plan_inram_peak_bytes` |
   138: | `evidence:xtplib_c:api-xtp-write-plan-node-processes` | `Includes/XTP.h:511` | code-header | `xtp_write_plan_node_processes` |
   139: | `evidence:xtplib_c:api-xtp-write-plan-node-ram-bytes` | `Includes/XTP.h:475` | code-header | `xtp_write_plan_node_ram_bytes` |
   140: | `evidence:xtplib_c:api-xtp-write-plan-recommended-spill-bytes` | `Includes/XTP.h:489` | code-header | `xtp_write_plan_recommended_spill_bytes` |
   141: | `evidence:xtplib_c:api-xtp-write-plan-spill-peak-bytes` | `Includes/XTP.h:496` | code-header | `xtp_write_plan_spill_peak_bytes` |
   142: | `evidence:xtplib_c:api-xtp-write-plan-usable-bytes` | `Includes/XTP.h:482` | code-header | `xtp_write_plan_usable_bytes` |
   143: | `evidence:xtplib_c:api-xtp-write-plan-usable-per-process-bytes` | `Includes/XTP.h:518` | code-header | `xtp_write_plan_usable_per_process_bytes` |
   144: | `evidence:xtplib_c:block-size` | `Fontes/xtp_block_size.c:75` | code-source | `xtp_index_block_size` |
   145: | `evidence:xtplib_c:build` | `Fontes/CMakeLists.txt:35` | build | `structural` |
   146: | `evidence:xtplib_c:build-make` | `Fontes/Makefile.mk:8` | build | `structural` |
   147: | `evidence:xtplib_c:build-root` | `CMakeLists.txt:6` | build | `xtplib_c` |
   148: | `evidence:xtplib_c:build-tests` | `Testes/CMakeLists.txt:43` | build | `xtp_tests` |
   149: | `evidence:xtplib_c:constant-descriptor-file-name` | `Includes/xtp_const.h:15` | code-header | `DESCRIPTOR_FILE_NAME` |
   150: | `evidence:xtplib_c:constant-descriptor-file-path-format` | `Includes/xtp_const.h:17` | code-header | `DESCRIPTOR_FILE_PATH_FORMAT` |
   151: | `evidence:xtplib_c:constant-index-directory-format` | `Includes/xtp_const.h:11` | code-header | `INDEX_DIRECTORY_FORMAT` |
   152: | `evidence:xtplib_c:constant-index-directory-path-format` | `Includes/xtp_const.h:12` | code-header | `INDEX_DIRECTORY_PATH_FORMAT` |
   153: | `evidence:xtplib_c:constant-index-directory-prefix` | `Includes/xtp_const.h:7` | code-header | `INDEX_DIRECTORY_PREFIX` |
   154: | `evidence:xtplib_c:constant-indexes-file-name` | `Includes/xtp_const.h:20` | code-header | `INDEXES_FILE_NAME` |
   155: | `evidence:xtplib_c:constant-indexes-file-path-format` | `Includes/xtp_const.h:23` | code-header | `INDEXES_FILE_PATH_FORMAT` |
   156: | `evidence:xtplib_c:constant-number-of-traces-prop` | `Includes/xtp_const.h:32` | code-header | `NUMBER_OF_TRACES_PROP` |
   157: | `evidence:xtplib_c:constant-number-of-words-prop` | `Includes/xtp_const.h:29` | code-header | `NUMBER_OF_WORDS_PROP` |
   158: | `evidence:xtplib_c:constant-partition-name-prop` | `Includes/xtp_const.h:38` | code-header | `PARTITION_NAME_PROP` |
   159: | `evidence:xtplib_c:constant-values-file-name` | `Includes/xtp_const.h:19` | code-header | `VALUES_FILE_NAME` |
   160: | `evidence:xtplib_c:constant-values-file-path-format` | `Includes/xtp_const.h:22` | code-header | `VALUES_FILE_PATH_FORMAT` |
   161: | `evidence:xtplib_c:constant-version-prop` | `Includes/xtp_const.h:26` | code-header | `VERSION_PROP` |
   162: | `evidence:xtplib_c:constant-word-name-prop` | `Includes/xtp_const.h:35` | code-header | `WORD_NAME_PROP` |
   163: | `evidence:xtplib_c:constant-xtp-err-cannot-create-dir` | `Includes/xtp_ret_codes.h:15` | code-header | `XTP_ERR_CANNOT_CREATE_DIR` |
   164: | `evidence:xtplib_c:constant-xtp-err-invalid-argument` | `Includes/xtp_ret_codes.h:20` | code-header | `XTP_ERR_INVALID_ARGUMENT` |
   165: | `evidence:xtplib_c:constant-xtp-err-invalid-descriptor` | `Includes/xtp_ret_codes.h:19` | code-header | `XTP_ERR_INVALID_DESCRIPTOR` |
   166: | `evidence:xtplib_c:constant-xtp-err-io` | `Includes/xtp_ret_codes.h:14` | code-header | `XTP_ERR_IO` |
   167: | `evidence:xtplib_c:constant-xtp-err-malloc` | `Includes/xtp_ret_codes.h:11` | code-header | `XTP_ERR_MALLOC` |
   168: | `evidence:xtplib_c:constant-xtp-err-parallel-for` | `Includes/xtp_ret_codes.h:29` | code-header | `XTP_ERR_PARALLEL_FOR` |
   169: | `evidence:xtplib_c:constant-xtp-err-spill-corrupt` | `Includes/xtp_ret_codes.h:25` | code-header | `XTP_ERR_SPILL_CORRUPT` |
   170: | `evidence:xtplib_c:constant-xtp-err-spill-dir` | `Includes/xtp_ret_codes.h:23` | code-header | `XTP_ERR_SPILL_DIR` |
   171: | `evidence:xtplib_c:constant-xtp-err-spill-fd-limit` | `Includes/xtp_ret_codes.h:28` | code-header | `XTP_ERR_SPILL_FD_LIMIT` |
   172: | `evidence:xtplib_c:constant-xtp-err-spill-io` | `Includes/xtp_ret_codes.h:24` | code-header | `XTP_ERR_SPILL_IO` |
   173: | `evidence:xtplib_c:constant-xtp-err-spill-p1-violation` | `Includes/xtp_ret_codes.h:26` | code-header | `XTP_ERR_SPILL_P1_VIOLATION` |
   174: | `evidence:xtplib_c:constant-xtp-err-spill-unsupported` | `Includes/xtp_ret_codes.h:27` | code-header | `XTP_ERR_SPILL_UNSUPPORTED` |
   175: | `evidence:xtplib_c:constant-xtp-err-trace-count` | `Includes/xtp_ret_codes.h:17` | code-header | `XTP_ERR_TRACE_COUNT` |
   176: | `evidence:xtplib_c:constant-xtp-err-unsup-version` | `Includes/xtp_ret_codes.h:18` | code-header | `XTP_ERR_UNSUP_VERSION` |
   177: | `evidence:xtplib_c:constant-xtp-err-value-not-found` | `Includes/xtp_ret_codes.h:12` | code-header | `XTP_ERR_VALUE_NOT_FOUND` |
   178: | `evidence:xtplib_c:constant-xtp-err-word-count` | `Includes/xtp_ret_codes.h:16` | code-header | `XTP_ERR_WORD_COUNT` |
   179: | `evidence:xtplib_c:constant-xtp-err-word-not-found` | `Includes/xtp_ret_codes.h:13` | code-header | `XTP_ERR_WORD_NOT_FOUND` |
   180: | `evidence:xtplib_c:constant-xtp-max-path-length` | `Includes/xtp_const.h:40` | code-header | `XTP_MAX_PATH_LENGTH` |
   181: | `evidence:xtplib_c:constant-xtp-max-word-desc-size` | `Includes/xtp_const.h:42` | code-header | `XTP_MAX_WORD_DESC_SIZE` |
   182: | `evidence:xtplib_c:constant-xtp-success` | `Includes/xtp_ret_codes.h:10` | code-header | `XTP_SUCCESS` |
   183: | `evidence:xtplib_c:constant-xtp-version` | `Includes/xtp_const.h:4` | code-header | `XTP_VERSION` |
   184: | `evidence:xtplib_c:dyn-array` | `Fontes/dyn_array.c:19` | code-source | `append` |
   185: | `evidence:xtplib_c:format-bytes` | `Fontes/byte_ops.c:16` | code-source | `double_to_byte_array` |
   186: | `evidence:xtplib_c:format-constants` | `Includes/xtp_const.h:11` | code-header | `INDEX_DIRECTORY_FORMAT` |
   187: | `evidence:xtplib_c:format-descriptor` | `Fontes/xtp_io_utils.c:125` | code-source | `xtp_io_parse_descriptor_metadata` |
   188: | `evidence:xtplib_c:format-writer` | `Fontes/xtp_writer.c:2459` | code-source | `create_descriptor` |
   189: | `evidence:xtplib_c:io-mmap` | `Fontes/xtp_io_utils.c:293` | code-source | `xtp_map_whole` |
   190: | `evidence:xtplib_c:io-utils` | `Fontes/xtp_io_utils.c:189` | code-source | `xtp_io_decode_indexes_buffered` |
   191: | `evidence:xtplib_c:legacy-open` | `Fontes/xtp_reader.c:88` | code-source | `xtp_open` |
   192: | `evidence:xtplib_c:legacy-part` | `Fontes/xtp_part_reader.c:283` | code-source | `xtp_part_open` |
   193: | `evidence:xtplib_c:legacy-tree` | `Fontes/xtp_find.c:43` | code-source | `SGLIB_DEFINE_RBTREE_FUNCTIONS` |
   194: | `evidence:xtplib_c:logging` | `Fontes/dbg.h:20` | code-header | `log_err` |
   195: | `evidence:xtplib_c:properties` | `Fontes/properties.h:14` | code-header | `properties` |
   196: | `evidence:xtplib_c:read-cache` | `Fontes/xtp_read_loader.c:680` | code-source | `xtp_read_ensure_word_loaded` |
   197: | `evidence:xtplib_c:read-common` | `Fontes/xtp_read_common.c:21` | code-source | `lower_bound_values` |
   198: | `evidence:xtplib_c:read-global` | `Fontes/xtp_read_loader.c:586` | code-source | `g_cache_limit_memo` |
   199: | `evidence:xtplib_c:read-merge` | `Fontes/xtp_read_loader.c:51` | code-source | `merge_bucket_counts` |
   200: | `evidence:xtplib_c:read-open` | `Fontes/xtp_read_loader.c:1113` | code-source | `xtp_read_open` |
   201: | `evidence:xtplib_c:read-query` | `Fontes/xtp_read_query.c:383` | code-source | `query_positions` |
   202: | `evidence:xtplib_c:read-radix` | `Fontes/xtp_read_query.c:296` | code-source | `sort_candidate_positions_by_words` |
   203: | `evidence:xtplib_c:read-range` | `Fontes/xtp_read_range.c:559` | code-source | `xtp_read_range_direct` |
   204: | `evidence:xtplib_c:read-types` | `Fontes/xtp_read_internal.h:11` | code-header | `XTP_Read_Word` |
   205: | `evidence:xtplib_c:read-wordmap` | `Fontes/xtp_read_wordmap.c:140` | code-source | `xtp_bucket_iter_next` |
   206: | `evidence:xtplib_c:read-wordmap-types` | `Fontes/xtp_read_wordmap.h:79` | code-header | `XTP_Bucket_Iter` |
   207: | `evidence:xtplib_c:sglib` | `Fontes/sglib.h:1890` | code-header | `SGLIB_DEFINE_RBTREE_PROTOTYPES` |
   208: | `evidence:xtplib_c:type-bucket-node` | `Includes/xtp_types.h:22` | code-header | `Bucket_Node` |
   209: | `evidence:xtplib_c:type-xtp-bucket` | `Includes/xtp_types.h:12` | code-header | `XTP_Bucket` |
   210: | `evidence:xtplib_c:type-xtp-data` | `Includes/XTP.h:42` | code-header | `XTP_Data` |
   211: | `evidence:xtplib_c:type-xtp-index` | `Includes/XTP.h:63` | code-header | `XTP_Index` |
   212: | `evidence:xtplib_c:type-xtp-openmp-team-report` | `Includes/XTP_write_omp.h:27` | code-header | `XTP_OpenMP_Team_Report` |
   213: | `evidence:xtplib_c:type-xtp-parallel-body` | `Includes/XTP_write.h:55` | code-header | `XTP_Parallel_Body` |
   214: | `evidence:xtplib_c:type-xtp-parallel-for` | `Includes/XTP_write.h:116` | code-header | `XTP_Parallel_For` |
   215: | `evidence:xtplib_c:type-xtp-part` | `Includes/XTP.h:32` | code-header | `XTP_Part` |
   216: | `evidence:xtplib_c:type-xtp-part-writer` | `Includes/XTP_write.h:29` | code-header | `XTP_Part_Writer` |
   217: | `evidence:xtplib_c:type-xtp-raw-data` | `Includes/xtp_types.h:33` | code-header | `XTP_Raw_Data` |
   218: | `evidence:xtplib_c:type-xtp-read-data` | `Includes/XTP_read.h:14` | code-header | `XTP_Read_Data` |
   219: | `evidence:xtplib_c:type-xtp-read-filter` | `Includes/XTP_read.h:17` | code-header | `XTP_Read_Filter` |
   220: | `evidence:xtplib_c:type-xtp-read-part` | `Includes/XTP_read.h:15` | code-header | `XTP_Read_Part` |
   221: | `evidence:xtplib_c:type-xtp-ret-code` | `Includes/xtp_ret_codes.h:8` | code-header | `XTP_RET_CODE` |
   222: | `evidence:xtplib_c:type-xtp-word-forward-declaration` | `Includes/XTP.h:23` | code-header | `XTP_Word` |
   223: | `evidence:xtplib_c:type-xtp-word-definition` | `Includes/xtp_types.h:40` | code-header | `XTP_Word` |
   224: | `evidence:xtplib_c:type-xtp-word-list` | `Includes/XTP.h:25` | code-header | `XTP_Word_List` |
   225: | `evidence:xtplib_c:type-xtp-write-plan` | `Includes/XTP.h:385` | code-header | `XTP_Write_Plan` |
   226: | `evidence:xtplib_c:word-lifecycle` | `Fontes/xtp_word.c:160` | code-source | `xtp_word_list_destroy` |
   227: | `evidence:xtplib_c:writer-async` | `Fontes/xtp_writer.c:1320` | code-source | `spill_run_writer_main` |
   228: | `evidence:xtplib_c:writer-commit` | `Fontes/xtp_writer.c:2293` | code-source | `part_write` |
   229: | `evidence:xtplib_c:writer-lifecycle` | `Fontes/xtp_writer.c:3039` | code-source | `xtp_part_writer_destroy` |
   230: | `evidence:xtplib_c:writer-openmp` | `Fontes/xtp_writer_omp.c:146` | code-source | `xtp_openmp_parallel_for` |
   231: | `evidence:xtplib_c:writer-parallel` | `Fontes/xtp_writer.c:674` | code-source | `spill_run_units` |
   232: | `evidence:xtplib_c:writer-plan` | `Fontes/xtp_writer.c:3377` | code-source | `XTP_Write_Plan` |
   233: | `evidence:xtplib_c:writer-spill` | `Fontes/xtp_writer.c:487` | code-source | `XTP_Spill_State` |
   234: | `evidence:xtplib_c:zones-read` | `Fontes/xtp_zones.c:233` | code-source | `xtp_zones_open` |
   235: | `evidence:xtplib_c:zones-types` | `Fontes/xtp_zones.h:138` | code-header | `XTP_Zones` |
   236: | `evidence:xtplib_c:zones-write` | `Fontes/xtp_zones.c:127` | code-source | `xtp_zones_write` |
````


## Relatório de produção/correção — evidence-verifier.md

**FONTE INTEGRAL:** `/tgdesenv/src/proj0/u4w7/home2/tmp/mapeamento-arquitetural/evidence-verifier.md`  
**SHA-256:** `19914bbcdc551fc2905eab20ef121a671a87071823c96ff88c37cd6027aa8ee1`  
Prefixos `linha:` acrescentados; nenhuma linha da fonte foi omitida.

````markdown
     1: # Relatório — evidence-verifier
     2: 
     3: ## Veredito
     4: 
     5: As três gates atribuídas foram medidas integralmente e estão **`fail`**. Não houve
     6: alteração de mapa, canon, artifact graph, layout ou checkout, nem criação dos
     7: resultados `dependency-evidence`, `diagram-consistency` ou `review-findings`.
     8: O validator confirmou contratos e hashes frescos dos três resultados; não há
     9: `stale domain result` nem bloqueio de instrumento remanescente.
    10: 
    11: ## Artefatos produzidos
    12: 
    13: - Checker: [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/production-cell-mapeamento/08-validator/check_mapping.py](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/production-cell-mapeamento/08-validator/check_mapping.py)
    14: - Testes do checker: [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/production-cell-mapeamento/08-validator/test_check_mapping.py](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/production-cell-mapeamento/08-validator/test_check_mapping.py)
    15: - Registro integral: [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v1/evidencias/evidence-report.json](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v1/evidencias/evidence-report.json), SHA-256 `ebec452b2a46984dfb99a5dce8b68cc7613c3ace8de0053c7b41cc389405b69a`
    16: - Guia de evidências: [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v1/evidencias/README.md](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v1/evidencias/README.md)
    17: - Hashes das 365 fontes/paths efetivamente lidos: [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v1/evidencias/source-snapshots.json](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v1/evidencias/source-snapshots.json)
    18: - Resultado de citações: [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v1/checks/citation-resolution.json](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v1/checks/citation-resolution.json), 33 inputs, SHA-256 `26a485d90718cd381c901da13549cac812531178e8cdb3dbf87d74f83950c68f`
    19: - Resultado de schemas: [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v1/checks/schema-validation.json](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v1/checks/schema-validation.json), 20 inputs, SHA-256 `fddfde55fa018008c69310fa787b66d079635700f61b7ba9f456926d67ad756e`
    20: - Resultado de cobertura: [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v1/checks/coverage.json](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v1/checks/coverage.json), 15 inputs, SHA-256 `e5d5c996b88a524b3aca1165961d5172214249bdbec245ac786362a70daeda5c`
    21: - Notas roteadas: [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/production-cell-mapeamento/open-notes.json](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/production-cell-mapeamento/open-notes.json), 19 notas altas agregadas por gate/artefato/library e 19 estados `open` encadeados no ledger.
    22: 
    23: ## Resolução de citações
    24: 
    25: **2.389 evidências únicas inspecionadas, sem amostragem: 2.360 verificadas e 29
    26: falhas (98,79 %).** Há 2.719 claims: 2.690 verificadas, 29 falhas e zero
    27: pendentes. Não houve referência desconhecida nem claim estruturada sem
    28: `evidence_refs`. As evidências congeladas em HEAD foram lidas por `git show`;
    29: a working tree foi lida somente para o inventário e para
    30: `evidence:tupi:working-itpheader-minmax`, exceção explicitamente declarada.
    31: 
    32: | Library/project identity | Verificadas | Falhas |
    33: | --- | ---: | ---: |
    34: | docs | 1 | 0 |
    35: | ent_geovation_sai_geovation | 60 | 0 |
    36: | ent_itp | 90 | 0 |
    37: | itp | 473 | 29 |
    38: | itp-cli-tools | 2 | 0 |
    39: | itp-external | 579 | 0 |
    40: | makeover | 1 | 0 |
    41: | pyitp | 112 | 0 |
    42: | sai_itp | 57 | 0 |
    43: | templates | 294 | 0 |
    44: | tupi | 329 | 0 |
    45: | uitp_indexer | 152 | 0 |
    46: | xtplib_c | 210 | 0 |
    47: 
    48: As 29 falhas de `itp` são referências a arquivos gerados ausentes no HEAD
    49: contratado: 19 em `Includes/itp/itp_word.f90` e 10 em
    50: `Includes/itp/itp_descriptor.f90`. O checker não aceitou os arquivos presentes
    51: somente on-disk como substitutos do HEAD. Além disso, faltam os guias contratados
    52: `tupi.md`, `uitp_indexer.md` e `xtplib_c.md`; seus catálogos auxiliares declarados
    53: foram usados para medir as citações, sem esconder as três ausências.
    54: 
    55: ## Schemas e referências cruzadas
    56: 
    57: - 14 documentos medidos contra os schemas fechados: zero violações JSON Schema e
    58:   zero campos desconhecidos.
    59: - Três falhas relacionais adicionais: 1 `api_id` duplicado em `xtplib_c`
    60:   (`type-xtp-word`), 1.250 public APIs dos mapas ausentes/divergentes em
    61:   `public-apis.json` e 89 objetos de state ausentes em `state-ownership.json`.
    62: - Os catálogos consolidados atuais cobrem `itp-external`; a cobertura integral dos
    63:   demais mapas não foi presumida.
    64: - Módulos referenciados pelas camadas, paths de origem, `evidence_refs`, APIs e
    65:   objetos compartilhados foram confrontados com os mapas. Não houve reescrita dos
    66:   dados para obter verde.
    67: 
    68: Resultado: **3 invalid documents/relationships em 14 schema documents; 0 unknown
    69: fields; `d-schema-validation = fail`.**
    70: 
    71: ## Cobertura
    72: 
    73: - Denominador deduplicado: 10 project identities elegíveis e 10 mapas reais.
    74: - Exclusões automáticas: 3 projetos `not-library`; exclusões de owner: 0.
    75: - Contabilizados: 0/10 (0,00 %), pois os dez projetos continuam com
    76:   `coverage_status = pending` apesar dos mapas reais.
    77: - Não contabilizados/inexplicados: 10; statuses stale: 10.
    78: 
    79: Resultado: **`d-coverage = fail`**. A existência mecânica dos dez mapas não foi
    80: convertida em aceite enquanto o inventário contradiz o estado declarado.
    81: 
    82: ## Comandos e exit codes finais
    83: 
    84: 1. Checker e emissão dos resultados, executado em
    85:    `/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/production-cell-mapeamento/08-validator`:
    86:    `/u/u4w7/.venv/bin/python check_mapping.py --emit-results --summary-json /tgdesenv/src/proj0/u4w7/home2/tmp/mapeamento-arquitetural/check-mapping-final-3.json`
    87:    — **exit 1**, esperado pelas três gates falhas. Saída:
    88:    [/tgdesenv/src/proj0/u4w7/home2/tmp/mapeamento-arquitetural/check-mapping-final-3.txt](/tgdesenv/src/proj0/u4w7/home2/tmp/mapeamento-arquitetural/check-mapping-final-3.txt).
    89: 2. Testes:
    90:    `/u/u4w7/.venv/bin/python -m pytest test_check_inventory.py test_contracts.py test_check_mapping.py test_sensitivity_notes.py -q`
    91:    — **exit 0, 79 passed**. Evidência:
    92:    [/tgdesenv/src/proj0/u4w7/home2/tmp/mapeamento-arquitetural/test-evidence-verifier-final.txt](/tgdesenv/src/proj0/u4w7/home2/tmp/mapeamento-arquitetural/test-evidence-verifier-final.txt).
    93: 3. Enforcer completo (`PARSE`, `FUNC`, `NAME`, `IMPORT`, `TEST`, `DIP`) em
    94:    `check_mapping.py`, `test_check_mapping.py`, `sensitivity.py` e
    95:    `test_sensitivity_notes.py` — **zero violações nos quatro arquivos**.
    96: 4. Sensibilidade:
    97:    `/u/u4w7/.venv/bin/python sensitivity.py --folder /tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/production-cell-mapeamento --layout /tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/production-cell-mapeamento/layout.json --rubric-hash /tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/production-cell-mapeamento/07-rubric.sha256 --notes /tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/production-cell-mapeamento/open-notes.json --work /tgdesenv/src/proj0/u4w7/home2/tmp/mapeamento-arquitetural/sensitivity-evidence-final-3`
    98:    — **exit 0, 32/32 caught, 0 noisy, 32/97 pairs (32 %)**. Relatório:
    99:    [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/production-cell-mapeamento/08-validator/sensitivity.md](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/production-cell-mapeamento/08-validator/sensitivity.md).
   100: 5. Validator integral com layout e rubrica explícitos — **exit 1**, somente três
   101:    notas altas de domínio, zero blocking; `p-sensitivity = pass`, sem mismatch de
   102:    hash ou inputs ausentes nos três resultados. Relatório:
   103:    [/tgdesenv/src/proj0/u4w7/home2/tmp/mapeamento-arquitetural/validator-evidence-final-clean.md](/tgdesenv/src/proj0/u4w7/home2/tmp/mapeamento-arquitetural/validator-evidence-final-clean.md).
   104: 
   105: ## Pendências para o integrador
   106: 
   107: 1. Corrigir/regerar as 29 evidências Fortran de `itp` com proveniência rastreável
   108:    no HEAD ou explicitar um formato contratado para evidências geradas.
   109: 2. Produzir os três guias contratados ausentes sem apagar seus catálogos auxiliares.
   110: 3. Consolidar 1.250 APIs e 89 objetos de state nos catálogos globais e resolver o
   111:    `api_id` duplicado de `xtplib_c`.
   112: 4. Atualizar os dez estados de cobertura no inventário somente após os mapas serem
   113:    aceitos; o checker atual não está verde e não conta os arquivos como cobertura.
   114: 5. Permanecem pendentes, fora deste papel: `d-dependency-evidence`,
   115:    `d-diagram-consistency` e `d-review-findings`; também permanecem pendências
   116:    documentais preexistentes (`p-anonymity` e `p-declared`). Não foram emitidos
   117:    resultados artificiais para essas gates.
   118: 
   119: Resumo agregado legível por máquina:
   120: [/tgdesenv/src/proj0/u4w7/home2/tmp/mapeamento-arquitetural/check-mapping-final-3.json](/tgdesenv/src/proj0/u4w7/home2/tmp/mapeamento-arquitetural/check-mapping-final-3.json).
   121: 
   122: # Segunda rodada — baseline integrado v1 / onda 3
   123: 
   124: ## Veredito oficial reexecutado
   125: 
   126: Os três resultados deste papel foram integralmente recalculados sobre os artefatos
   127: persistidos e passaram. A execução incluiu os dez mapas/guias, inventário, catálogos
   128: com 1.755 APIs e 101 states, grafo, consolidado e assembly manifest. Não foram
   129: reutilizados vereditos locais dos mappers ou do integrator como prova.
   130: 
   131: | Gate | Magnitude medida | Limite | Resultado |
   132: | --- | --- | --- | --- |
   133: | `d-citation-resolution` | 2.422/2.422 evidências (100,00 %); 4.460/4.460 claims verificadas; 0 unknown refs; 0 unreferenced claims; 0 missing guides | 100 % resolvido; 0 claims sem evidência | **pass** |
   134: | `d-schema-validation` | 16 documentos; 0 documentos/relações inválidas; 0 unknown fields | 0 documentos inválidos; 0 unknown fields | **pass** |
   135: | `d-coverage` | 10/10 identidades elegíveis mapeadas (100 %); 3 exclusões automáticas `not-library`; 0 unexplained; 0 stale statuses | 100 % accounted; 0 eligible sem explicação | **pass** |
   136: | `p-sensitivity` | 32/32 mutantes capturados; 0 noisy; 32/101 pares (31 %) | ≥25 %; 0 missed; 0 noisy | **pass** |
   137: | `m-determinism` | sha256 igual em duas execuções | equal | **pass** |
   138: 
   139: As 2.422 evidências incluem 2.390 dos mapas/inventário e 32 referências adicionais
   140: usadas pelo grafo/consolidado. As 4.460 claims incluem objetos estruturados e as
   141: referências do consolidado. O `dependency-evidence.json` existente foi lido, não
   142: reescrito; nenhum resultado de `d-review-findings` foi criado.
   143: 
   144: ## Proveniência e integridade
   145: 
   146: - Todos os HEADs internos permanecem iguais aos commits registrados. Evidências
   147:   congeladas foram reabertas com `git show`, inclusive para os providers up21;
   148:   nenhuma evidência de HEAD foi validada pela working tree.
   149: - A exceção explícita `evidence:tupi:working-itpheader-minmax` foi lida na working
   150:   tree. Para `sai_itp`, o conteúdo permaneceu ancorado no HEAD apesar da worktree
   151:   divergente. Comandos Git externos usaram `safe.directory` por invocação, sem
   152:   alterar configuração ou checkout.
   153: - Foram registrados os hashes de 370 fontes/paths efetivamente lidos em
   154:   [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v1/evidencias/source-snapshots.json](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v1/evidencias/source-snapshots.json),
   155:   SHA-256 `6240b20cc48cef4f005cda137a301195f4a48752b470ade5d5270f0ba90f80e1`.
   156: - O registro completo contém 2.422 evidências e 4.460 claims, todas verificadas:
   157:   [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v1/evidencias/evidence-report.json](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v1/evidencias/evidence-report.json),
   158:   SHA-256 `28b3574e18bafe16019a40244c15834cbbcf61d8985ed96b24814bac654ee96f`.
   159: - `open-notes.json` não foi reescrito; SHA-256 preservado:
   160:   `040cd94430ae39b6474f7229a0dd05ec703a78755755cccf473e4c702ad06d16`.
   161: 
   162: ## Resultados oficiais e hashes
   163: 
   164: - [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v1/checks/citation-resolution.json](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v1/checks/citation-resolution.json):
   165:   **pass**, 40 inputs, SHA-256 `480749ddcd63cbf68a9053cc63280c45a4dfd66808b23de00cf02b2240c306d9`.
   166: - [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v1/checks/schema-validation.json](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v1/checks/schema-validation.json):
   167:   **pass**, 23 inputs, SHA-256 `f11fdd5a83ab03f1fa18204046b47ece1e3e91fec909ddce087c33c1d02129ba`.
   168: - [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v1/checks/coverage.json](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v1/checks/coverage.json):
   169:   **pass**, 15 inputs, SHA-256 `7acde7d08cbc3f1416661fa9000e75dff84a3ca8e9aafd665c3acf9a9141207f`.
   170: 
   171: ## `notes:1`
   172: 
   173: A abreviação não existe mais no guia Geovation, todas as suas evidências resolvem
   174: nos HEADs declarados e não há finding de citação para essa identidade. Foi anexada
   175: somente a linha 38 do ledger com `status=fixed`, `closed_in=v1` e o `prev` calculado
   176: sobre as 37 linhas anteriores. O status mais recente das 19 notas agora é `fixed`.
   177: Ledger: [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/production-cell-mapeamento/state/notes-status.jsonl](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/production-cell-mapeamento/state/notes-status.jsonl),
   178: SHA-256 `445654fd84d067c490d2f747d10e2e4c4969497cde330416fa13f3030765a6d4`.
   179: 
   180: ## Testes, enforcer, sensitivity e validator integral
   181: 
   182: 1. Checker oficial:
   183:    `/u/u4w7/.venv/bin/python check_mapping.py --emit-results --summary-json /tgdesenv/src/proj0/u4w7/home2/tmp/mapeamento-arquitetural/check-mapping-round2-official-final.json`
   184:    — **exit 0**; três gates `pass`. Saída:
   185:    [/tgdesenv/src/proj0/u4w7/home2/tmp/mapeamento-arquitetural/check-mapping-round2-official-final.txt](/tgdesenv/src/proj0/u4w7/home2/tmp/mapeamento-arquitetural/check-mapping-round2-official-final.txt).
   186: 2. Suíte completa:
   187:    `/u/u4w7/.venv/bin/python -m pytest test_check_inventory.py test_contracts.py test_check_mapping.py test_sensitivity_notes.py -q`
   188:    — **exit 0, 86 passed**. Evidência:
   189:    [/tgdesenv/src/proj0/u4w7/home2/tmp/mapeamento-arquitetural/test-evidence-verifier-round2-final.txt](/tgdesenv/src/proj0/u4w7/home2/tmp/mapeamento-arquitetural/test-evidence-verifier-round2-final.txt).
   190: 3. Enforcer completo em `check_mapping.py`, `test_check_mapping.py`,
   191:    `sensitivity.py` e `test_sensitivity_notes.py` — **zero violações**.
   192: 4. Sensitivity final — **exit 0, 32 caught, 0 noisy, 32/101 pairs (31 %)**:
   193:    [/tgdesenv/src/proj0/u4w7/home2/tmp/mapeamento-arquitetural/sensitivity-evidence-round2-zero-noise-2.txt](/tgdesenv/src/proj0/u4w7/home2/tmp/mapeamento-arquitetural/sensitivity-evidence-round2-zero-noise-2.txt).
   194:    A cópia agora rebasing somente dos resultados copiados para inputs externos
   195:    preserva hashes sem tocar os resultados oficiais.
   196: 5. Validator completo com rubric hash, open-notes e `--determinism` —
   197:    **exit 1**. Resultado no console: **2 blocking, 2 high**;
   198:    `p-sensitivity=pass`, `m-determinism=pass`; pendências não aceitas:
   199:    `d-review-findings`, `p-anonymity` e cinco grupos de `p-declared`.
   200:    Não há `stale domain result` nos três resultados deste papel. Relatório:
   201:    [/tgdesenv/src/proj0/u4w7/home2/tmp/mapeamento-arquitetural/validator-round2-final.md](/tgdesenv/src/proj0/u4w7/home2/tmp/mapeamento-arquitetural/validator-round2-final.md).
   202: 
   203: ## Pendências reais e blockers, sem esconder
   204: 
   205: 1. **Dois blockers de magnitude nos arquivos de outros papéis.** O JSON de
   206:    `d-dependency-evidence` declara `pass` (99/99 arestas, 108 evidências), e o de
   207:    `d-diagram-consistency` declara `pass` (27 nós, 99 arestas), mas seus textos de
   208:    magnitude começam por contagens positivas enquanto seus limites começam por zero.
   209:    O `contradiction_hits` do validator classifica ambos como contraditórios. Estes
   210:    arquivos não foram alterados pelo evidence-verifier.
   211: 2. **Duas ocorrências `p-form` no consolidado** (`<WORD>`), agrupadas de forma high:
   212:    `/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v1/consolidado/acoplamento.md`.
   213:    O consolidado não foi editado pelo verificador.
   214: 3. **Manifest:** 32 entradas `stale`, 5 `current` e 3 `pending`. As duas entradas
   215:    correntes do diagrama acumulam drift de integração nos hashes de
   216:    `evidencias/README.md` e `evidencias/evidence-report.json` após a reemissão.
   217:    Isso fica registrado no resumo oficial e não foi convertido em campo inválido
   218:    de schema. Manifest:
   219:    [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v1/assembly-manifest.json](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v1/assembly-manifest.json).
   220: 4. **Pendentes do validator:** `d-review-findings` aguardando a revisão D/high;
   221:    `p-anonymity` sem forbidden list; e cinco grupos `p-declared`: padrões de
   222:    mapas, padrões de guias, `revisao/independente.md`, `checks/review-findings.json`
   223:    e `owner/acceptance.json`. O determinismo já está verde.
   224: 5. As entradas `pending` atuais do manifest são `checks/dependency-evidence.json`
   225:    (embora o arquivo agora exista, o manifest não o atualizou),
   226:    `revisao/independente.md` e `checks/review-findings.json`.
   227: 
   228: O fechamento consolidado desta onda está em
   229: [/tgdesenv/src/proj0/u4w7/home2/tmp/mapeamento-arquitetural/onda-3-relatorio.md](/tgdesenv/src/proj0/u4w7/home2/tmp/mapeamento-arquitetural/onda-3-relatorio.md).
````


## Relatório de produção/correção — integrator.md

**FONTE INTEGRAL:** `/tgdesenv/src/proj0/u4w7/home2/tmp/mapeamento-arquitetural/integrator.md`  
**SHA-256:** `2ba8e7f5b7143efabc6560497bd02ddf11a32d564934111b1c5973acdbd31ab0`  
Prefixos `linha:` acrescentados; nenhuma linha da fonte foi omitida.

````markdown
     1: # Integrator — montagem v1
     2: 
     3: ## Resultado da etapa
     4: 
     5: A saída v1 foi consolidada sem aceite independente, sem revisão e sem reemitir resultados de outros owners. Os 10 mapas e guias reais foram validados localmente; nenhum mapa de biblioteca foi alterado pelo integrator.
     6: 
     7: - **1.755 public APIs** e **101 objetos de state/ownership** consolidados.
     8: - **27 nodes / 99 edges** preservados nos dois Mermaid e nos dois SVG.
     9: - Cobertura estrutural: **10 `mapped`**, **3 `excluded-by-not-library`** e zero `pending` no inventário.
    10: - Exclusões mantidas em `docs`, `itp-cli-tools` e `makeover`; `production-exclusions` não foi alterada.
    11: - `XTP_Word` continua desdobrado em `xtplib_c:type-xtp-word-forward-declaration` e `xtplib_c:type-xtp-word-definition`, com assinaturas e evidências diferentes.
    12: - Namespaces e proveniência de `itp-external` foram preservados; nenhum snapshot externo foi unido por nome a `itp`, `tupi`, `uitp_indexer` ou `xtplib_c`.
    13: 
    14: ## Artefatos produzidos ou atualizados
    15: 
    16: ### Catálogos globais
    17: 
    18: - [public-apis.json](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v1/apis/public-apis.json)
    19: - [state-ownership.json](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v1/estado/state-ownership.json)
    20: 
    21: | Project identity | APIs | States |
    22: | --- | ---: | ---: |
    23: | `ent_geovation_sai_geovation` | 2 | 9 |
    24: | `ent_itp` | 35 | 9 |
    25: | `itp` | 419 | 17 |
    26: | `itp-external` | 505 | 12 |
    27: | `pyitp` | 70 | 8 |
    28: | `sai_itp` | 11 | 6 |
    29: | `templates` | 211 | 10 |
    30: | `tupi` | 260 | 10 |
    31: | `uitp_indexer` | 79 | 8 |
    32: | `xtplib_c` | 163 | 12 |
    33: | **Total** | **1.755** | **101** |
    34: 
    35: ### Mapa consolidado
    36: 
    37: - [index.md](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v1/consolidado/index.md): inventário, navegação dos 10 mapas, camadas locais e do grafo, fan-in/fan-out, catálogos, checks e limitações de cada projeto.
    38: - [acoplamento.md](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v1/consolidado/acoplamento.md): as 99 relações client↔provider com kind/scope/evidência e os 150 claims de acoplamento dos mapas.
    39: 
    40: ### Diagramas
    41: 
    42: - [camadas.mmd](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v1/diagramas/camadas.mmd)
    43: - [camadas.svg](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v1/diagramas/camadas.svg)
    44: - [dependencias.mmd](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v1/diagramas/dependencias.mmd)
    45: - [dependencias.svg](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v1/diagramas/dependencias.svg)
    46: - [diagram-consistency.json](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v1/checks/diagram-consistency.json): `pass`, zero divergências/stale, com sha256 do grafo e dos quatro artefatos.
    47: 
    48: Os IDs Mermaid são os `node_id`/`edge_id` originais. Os SVG foram gerados do mesmo grafo, sem coordenadas manuais, e contêm metadados com os IDs, arestas e hashes de origem.
    49: 
    50: ### Engine e manifest
    51: 
    52: - [assembly.py](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/production-cell-mapeamento/09-engine/assembly.py)
    53: - [check_diagrams.py](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/production-cell-mapeamento/09-engine/check_diagrams.py)
    54: - [test_assembly.py](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/production-cell-mapeamento/09-engine/test_assembly.py)
    55: - [test_check_diagrams.py](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/production-cell-mapeamento/09-engine/test_check_diagrams.py)
    56: - [09-engine/README.md](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/production-cell-mapeamento/09-engine/README.md)
    57: - [assembly-manifest.json](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v1/assembly-manifest.json): 40 entradas — **5 `current`**, **32 `stale`**, **3 `pending`**.
    58: 
    59: `current` cobre somente os quatro diagramas e `d-diagram-consistency`. Os `pending` são `checks/dependency-evidence.json`, `revisao/independente.md` e `checks/review-findings.json`. Resultados antigos, falhos ou com hashes divergentes permanecem `stale`.
    60: 
    61: A montagem real subsequente terminou com `rewritten: 0`; somente artefatos cujos hashes mudaram são reconstruídos.
    62: 
    63: ### Inventário
    64: 
    65: - [bibliotecas.json](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v1/inventario/bibliotecas.json)
    66: - [inventario/README.md](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v1/inventario/README.md)
    67: 
    68: ## Estado append-only
    69: 
    70: - [notes-status.jsonl](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/production-cell-mapeamento/state/notes-status.jsonl): 37 linhas; 18 notas passaram a `fixed` em `v1` (`notes:2`–`notes:19`), `notes:1` permanece `open`.
    71: - [owner-decisions.jsonl](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/production-cell-mapeamento/state/owner-decisions.jsonl): `reviewer-family` está `decided`; produção S/high e revisor planejado D/high (`deepseek-v4-pro`), de família diferente da dos autores. Nenhuma revisão foi executada. `final-round-budget` e `production-exclusions` continuam `open`.
    72: - [round-record.jsonl](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/production-cell-mapeamento/state/round-record.jsonl): uma única linha nova registra 14 execuções S/high — inventory-cartographer, dez library-mappers por alvo, dependency-analyst, evidence-verifier e integrator — com `prev` e hash chain.
    73: 
    74: Os três ledgers passaram validação local de schema e chain; `round_line_hits=0`.
    75: 
    76: ## Checks locais e exit codes
    77: 
    78: | Check | Resultado | Exit |
    79: | --- | --- | ---: |
    80: | `assembly.py` após a última mudança de input | manifest reescrito somente quando necessário | 0 |
    81: | `assembly.py` imediatamente depois | `rewritten: 0` | 0 |
    82: | `pytest test_assembly.py test_check_diagrams.py` | **11 passed** — positivo, negativo, stale e no-op | 0 |
    83: | Enforcer completo nos quatro scripts | **0 violações** | n/a |
    84: | `check_diagrams.py` sem emissão | `d-diagram-consistency: pass`; 27/99; zero divergências | 0 |
    85: | `check_mapping.py` sem `--emit-results` | schema `pass`, coverage `pass`, citação `fail` por uma relação documental | **1**, preservado |
    86: | Ledgers: schema + chain + round rules | `owner-decisions`: 4 linhas; `notes-status`: 37; `round-record`: 2 | 0 |
    87: | Markdown: termos proibidos + links locais | zero termos e zero links não resolvidos nos três documentos verificados | 0 |
    88: 
    89: Medições do último `check_mapping.py` local:
    90: 
    91: - **2.390/2.390 citações resolvidas**, zero evidências desconhecidas e zero claims sem referência.
    92: - **0 documentos/relações inválidos em 16 documentos de schema**, zero campos desconhecidos.
    93: - **100% das 10 identidades elegíveis accounted**, zero exclusões pelo owner e zero status `pending`.
    94: - Uma ocorrência mantém `d-citation-resolution` em `fail`: o guia de `ent_geovation_sai_geovation` contém a referência textual `evidence:geovation`, ausente no `evidence_refs` da raiz do mapa. O mapa não foi reescrito pelo integrator.
    95: 
    96: Logs locais:
    97: 
    98: - [check-mapping-local-final.log](/tgdesenv/src/proj0/u4w7/home2/tmp/mapeamento-arquitetural/check-mapping-local-final.log)
    99: - [check-diagrams-local-final.log](/tgdesenv/src/proj0/u4w7/home2/tmp/mapeamento-arquitetural/check-diagrams-local-final.log)
   100: - [ledger-contracts-local.log](/tgdesenv/src/proj0/u4w7/home2/tmp/mapeamento-arquitetural/ledger-contracts-local.log)
   101: - [integrator-final-noop.log](/tgdesenv/src/proj0/u4w7/home2/tmp/mapeamento-arquitetural/integrator-final-noop.log)
   102: - [markdown-local.log](/tgdesenv/src/proj0/u4w7/home2/tmp/mapeamento-arquitetural/markdown-local.log)
   103: 
   104: ## Pendências para os próximos owners
   105: 
   106: 1. **library-mapper de `ent_geovation_sai_geovation`:** reconciliar `evidence:geovation` entre guia e raiz do mapa. `notes:1` foi deliberadamente mantida aberta.
   107: 2. **evidence-verifier:** reemitir oficialmente `d-citation-resolution`, `d-schema-validation` e `d-coverage` após esta integração; os resultados anteriores continuam `stale` no manifest. Não emitir verde enquanto a divergência documental acima permanecer.
   108: 3. **dependency-analyst:** emitir `d-dependency-evidence`; ainda não existe resultado oficial desse domínio.
   109: 4. **independent-reviewer / owner:** somente após as verificações cruzadas, executar a revisão D/high planejada e produzir os resultados de revisão. Esta etapa não emitiu `d-review-findings`, revisão, aceite ou `acceptance-record`.
   110: 
   111: Não houve commit, push, comando `gh` ou acesso de rede.
   112: 
   113: ## Correção após o validator integral
   114: 
   115: ### Defeitos corrigidos
   116: 
   117: 1. [diagram-consistency.json](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v1/checks/diagram-consistency.json) agora mede primeiro as falhas: **0 divergent IDs; 0 divergent edges; 0 stale images**. O escopo **27 nodes/99 edges across 4 artifacts** ficou separado, e o limite não foi alterado. O validator integral confirmou `pass` coerente.
   118: 2. Os dois placeholders literais `<WORD>` dos campos provenientes dos mapas foram serializados como `&lt;WORD&gt;` por `html.escape` na geração do consolidado. O conteúdo `.valores`/`.indices` foi preservado. O validator integral mediu `p-form: 0 — pass` tanto em [index.md](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v1/consolidado/index.md) quanto em [acoplamento.md](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v1/consolidado/acoplamento.md).
   119: 
   120: A checagem de freshness foi alinhada ao `content_digest` efetivo do validator: texto UTF-8 normalizado e bytes crus para fontes não UTF-8. Isso evitou reclassificar hashes corretos do dependency-analyst como divergências.
   121: 
   122: ### Manifest e proveniência atuais
   123: 
   124: Depois da remontagem e de um no-op posterior (`rewritten: 0`), [assembly-manifest.json](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v1/assembly-manifest.json) registra:
   125: 
   126: - **7 `current`:** os quatro diagramas, `checks/coverage.json`, `checks/dependency-evidence.json` e `checks/diagram-consistency.json`.
   127: - **31 `stale`:** entradas cujos resultados ou inputs ainda não estão frescos.
   128: - **2 `pending`:** somente `revisao/independente.md` e `checks/review-findings.json`.
   129: 
   130: [dependency-evidence.json](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v1/checks/dependency-evidence.json) não está mais `pending`. Seu `result: pass` foi preservado e seus **87 inputs** foram reabertos com o algoritmo do validator: **0 missing, 0 hash mismatches**. Nenhum resultado de outro papel foi alterado.
   131: 
   132: ### Validação desta correção
   133: 
   134: | Check | Resultado | Exit |
   135: | --- | --- | ---: |
   136: | Engine final | somente manifest reescrito quando necessário | 0 |
   137: | No-op final | `rewritten: 0` | 0 |
   138: | 11 testes | **11 passed**, incluindo magnitude pass/fail e bytes não UTF-8 | 0 |
   139: | Checker de diagramas sem emissão | zeros nas três unidades de falha; escopo 27/99 | 0 |
   140: | `p-form` direto nos dois consolidados | zero ocorrências em cada documento | 0 |
   141: | `check_mapping.py` local | citation/schema/coverage `pass`; 2.422/2.422 citações; zero findings | 0 |
   142: | Freshness de dependency com o validator | 87 inputs; 0 missing; 0 mismatches | 0 |
   143: | Enforcer completo nos quatro scripts | 0 violações | n/a |
   144: | Validator integral | as duas falhas corrigidas; 3 notas blocking de resultados stale | **1**, preservado |
   145: 
   146: ### Blockers remanescentes atribuídos
   147: 
   148: - **evidence-verifier:** reemitir `d-citation-resolution` e `d-schema-validation`. O validator integral registra 3 blockers de freshness: citation tem `assembly-manifest.json` e `consolidado/acoplamento.md` alterados; schema tem `assembly-manifest.json` alterado.
   149: - **independent-reviewer / owner:** revisão e `d-review-findings` continuam pendentes, assim como as pendências preexistentes de `p-anonymity`, `p-declared` e `p-frozen-rubric`. Não houve revisão nem aceite final.
   150: 
   151: O estado lido após a verificação cruzada contém **19 notas fixed e zero open**; `notes:1` foi fechada pelo fluxo responsável pela divergência Geovation, não pelo integrator.
   152: 
   153: Logs da correção:
   154: 
   155: - [validator-after-correction.md](/tgdesenv/src/proj0/u4w7/home2/tmp/mapeamento-arquitetural/validator-after-correction.md)
   156: - [check-diagrams-correction.log](/tgdesenv/src/proj0/u4w7/home2/tmp/mapeamento-arquitetural/check-diagrams-correction.log)
   157: - [check-mapping-correction.log](/tgdesenv/src/proj0/u4w7/home2/tmp/mapeamento-arquitetural/check-mapping-correction.log)
   158: - [dependency-freshness-final.log](/tgdesenv/src/proj0/u4w7/home2/tmp/mapeamento-arquitetural/dependency-freshness-final.log)
   159: - [form-correction.log](/tgdesenv/src/proj0/u4w7/home2/tmp/mapeamento-arquitetural/form-correction.log)
   160: - [integrator-correction-final-noop.log](/tgdesenv/src/proj0/u4w7/home2/tmp/mapeamento-arquitetural/integrator-correction-final-noop.log)
````


## Relatório de produção/correção — dependency-analyst.md

**FONTE INTEGRAL:** `/tgdesenv/src/proj0/u4w7/home2/tmp/mapeamento-arquitetural/dependency-analyst.md`  
**SHA-256:** `d2ae4c085611dc9e3e6b2045f984fe28fd032160056462017b12b0ca5caa8da9`  
Prefixos `linha:` acrescentados; nenhuma linha da fonte foi omitida.

````markdown
     1: # Relatório auxiliar — dependency-analyst
     2: 
     3: ## Entrega e fronteira
     4: 
     5: Artefato contratado produzido:
     6: [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v1/dependencias/dependency-graph.json](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v1/dependencias/dependency-graph.json).
     7: 
     8: - SHA-256: `1f30f1fd13e106ef6c378a7da4921451f21a59d2b46f0e64c98880ce9e0d9000`.
     9: - 27 nós e 99 arestas consumer → provider.
    10: - 108 referências de evidência distintas, todas usadas e resolvidas no checkout/provedor medido.
    11: - Grafo de código: zero ciclos. O artifact graph da célula não foi alterado e permaneceu fora do escopo de escrita.
    12: - Fan-in/fan-out contam incidências por `kind`: `include`, `link` e `symbol` do mesmo par consumer/provider permanecem arestas distintas.
    13: - `layers` está em ordem consumer-first, com cinco níveis de 9, 8, 4, 4 e 2 nós.
    14: - Nenhum mapa por biblioteca, canon, schema, layout, estado ou `round-record.jsonl` foi alterado. Entre os resultados do evidence-verifier, somente `d-dependency-evidence` foi emitido posteriormente, dentro da pendência explícita deste papel. Não houve rede, `gh`, commit ou push. Não foi criado mapa final nem diagrama, pois estes não pertencem a este papel.
    15: 
    16: Resultado local completo, sem escrita em `v1/checks`:
    17: [/tgdesenv/src/proj0/u4w7/home2/tmp/mapeamento-arquitetural/dependency-analyst/dependency-validation.json](/tgdesenv/src/proj0/u4w7/home2/tmp/mapeamento-arquitetural/dependency-analyst/dependency-validation.json).
    18: 
    19: ## Contagens estruturais
    20: 
    21: ### Por evidência e scope
    22: 
    23: | Kind | Internal | External | Total |
    24: | --- | ---: | ---: | ---: |
    25: | `include` | 2 | 34 | 36 |
    26: | `link` | 2 | 35 | 37 |
    27: | `symbol` | 2 | 24 | 26 |
    28: | **Total** | **50** | **49** | **99** |
    29: 
    30: `Internal` identifica providers entre os projetos internos do inventário corrente. `External` identifica providers externos ao inventário, snapshots vendored e terceiros incorporados; homonímia não altera essa classificação.
    31: 
    32: ### Por domínio e natureza
    33: 
    34: | Domínio | C | C++ | Build | Python específico | Fortran específico | Total |
    35: | --- | ---: | ---: | ---: | ---: | ---: | ---: |
    36: | Produção | 44 | 15 | 30 | 0 | 0 | 89 |
    37: | Exemplo/documentação | 3 | 0 | 6 | 0 | 0 | 9 |
    38: | Teste | 0 | 0 | 1 | 0 | 0 | 1 |
    39: | **Total** | **47** | **15** | **37** | **0** | **0** | **99** |
    40: 
    41: C/C++ descreve a natureza da evidência de include/símbolo; `build` descreve evidência de link. Não foi inventada aresta independente para bindings Fortran ou Python. O nó `tupi` conserva a natureza agregada C/Fortran/Python, mas suas arestas ao projeto `itp` são comprovadas por headers/código C e build. `pyitp` não tem aresta de binding no grafo porque o provider nativo não tem identidade local verificável.
    42: 
    43: Os 27 nós se decompõem em: 10 nós internos, incluindo os dois perfis Geovation; quatro snapshots vendored; dois exemplos vendored; um nó exclusivamente de teste; cinco providers TG externos; três terceiros vendored nos projetos atuais; e dois terceiros vendored dentro dos snapshots.
    44: 
    45: Por proveniência das arestas: 76 relações entre artefatos internos correntes, 17 dentro da distribuição vendored, cinco para terceiros vendored e uma exclusivamente de teste.
    46: 
    47: ### Separações preservadas
    48: 
    49: - `tupi → itp`: evidências `include`, `link` e `symbol`.
    50: - `uitp_indexer → itp`, `uitp_indexer → tupi` e `uitp_indexer → xtplib_c`: cada uma com evidências `include`, `link` e `symbol`.
    51: - `ent_geovation` e `sai_geovation` são nós separados da mesma project identity. Somente a entrada tem dependências extras de `grid`, `grid`-adjacentes e `xtplib_c`; a saída não herdou essas arestas.
    52: - `itp-external:libitp`, `libtupi`, `libuitp_indexer`, `libxtplib_c` e os dois exemplos são nós namespaced. Não existe aresta de projetos internos atuais para esses snapshots. Similaridade de headers, símbolos ou nomes não foi promovida a aresta.
    53: - Os archives dos snapshots não ganharam arestas `link` por `CFLAGS`: suas relações de biblioteca estão evidenciadas por include/símbolo; os links finais ficam nos exemplos. Não se confundiu regra de build com aresta transitiva.
    54: - `templates → xtplib_c` permanece somente `symbol`, com o uso `XTP_Data/xtp_open` e definição `Fontes/xtp_reader.c:88`; não foi criada aresta include/link inexistente nesse consumer.
    55: - O vínculo `uitp_indexer:legacy-tests → external:basegeof` existe apenas no nó `legacy-tests`, como aresta `link`; ele não contamina a fan-in/out da biblioteca de produção.
    56: 
    57: ## Fan-in/fan-out
    58: 
    59: Valores na forma fan-in/fan-out, isto é, quantidade de arestas tipadas recebidas/emitidas.
    60: 
    61: | Nó | Fan-in/out | Observação |
    62: | --- | ---: | --- |
    63: | `tupi` | 17/3 | Maior fan-in dos projetos atuais |
    64: | `itp` | 13/1 | Provider central; uma aresta vendored própria |
    65: | `xtplib_c` | 11/1 | Provider de índices, sem arestas atuais para itp/tupi |
    66: | `external:grid` | 11/0 | Maior fan-in entre providers TG externos |
    67: | `uitp_indexer` | 9/9 | Depende dos três providers por três tipos cada |
    68: | `itp-external:libtupi` | 6/2 | Não fundido com `tupi` |
    69: | `itp-external:libitp` | 6/1 | Não fundido com `itp` |
    70: | `external:basegeof` | 6/0 | Cinco arestas de produção e uma exclusiva de teste |
    71: | `external:adaptador_itp` | 5/0 | Links e includes/símbolos medidos |
    72: | `itp-external:libxtplib_c` | 3/1 | Não fundido com `xtplib_c` |
    73: | `external:libengine` | 3/0 | Include, símbolo e link de `templates` |
    74: | `itp-external:libuitp_indexer` | 2/6 | Três providers por include/símbolo |
    75: | `external:cctools-workqueue` | 2/0 | Include e símbolo de `templates` |
    76: | `templates` | 0/20 | Maior fan-out |
    77: | `sai_itp` | 0/17 | Duas famílias de frontend mantidas nas evidências |
    78: | `ent_itp` | 0/14 | I/O e indexação separados por tipo |
    79: | `ent_geovation_sai_geovation:ent` | 0/9 | Perfil com dependências ampliadas |
    80: | `itp-external:sample-index` | 0/6 | Exemplo, não nova biblioteca |
    81: | `ent_geovation_sai_geovation:sai` | 0/5 | Perfil sem dependências extras da entrada |
    82: | `pyitp` | 0/0 | Binding nativo permanece abertura explícita |
    83: 
    84: Os cinco níveis consumer-first contêm: frontends/exemplos/testes no nível 0; indexer e providers TG no nível 1; `tupi`, `xtplib_c` e snapshots intermediários no nível 2; `itp` e suporte imediato no nível 3; khash vendored no nível 4. A ordem é determinística e recalculada pelo checker.
    85: 
    86: ## Ciclos e checks
    87: 
    88: - Ciclos de código detectados: **nenhum** (`cycles: []`). A busca é parte do checker e um teste com duas arestas opostas comprova que um ciclo real é reportado.
    89: - Schema `dependency-graph.schema.json`: válido; cada aresta também respeita os campos de `dependency-edge.schema.json`.
    90: - Referências de evidência usadas: 108; erros de schema/path/linha/símbolo: zero.
    91: - Direção: cada evidência primária pertence ao consumer declarado; inversão mutada é rejeitada por teste.
    92: - Não há nós com root commit fictício para providers cuja identidade não foi medida.
    93: - Enforcer completo (`PARSE-01`, `FUNC-01`, `NAME-01`, `IMPORT-01`, `TEST-01`, `DIP-01`): zero violações nos módulos e testes criados.
    94: 
    95: ## Ambiguidades, aberturas e exclusões explícitas
    96: 
    97: 1. **`pyitp`: binding nativo ausente.** O wrapper consome `itp_bindings` e o módulo nanobind `itp`, mas não há implementação nativa/wheel/publicação no checkout. A fronteira Python é evidenciada, porém não há root commit do provider para criar um nó válido. Por isso `pyitp` ficou isolado, sem aresta para `itp`, snapshot homônimo ou binding inexistente. Isso é abertura de identidade, não alegação de ausência da dependência Python.
    98: 
    99: 2. **Headers privados instalados em `tupi`.** `tupi_cleanup.h` se declara privativo e três helpers de metadata se declaram internos, mas o `FILE_SET` os instala. O grafo usa a exportação efetiva; a contradição intenção/exportação não foi convertida em aresta adicional nem apagada.
   100: 
   101: 3. **Proveniência dos snapshots.** `libitp` e `libtupi` têm correspondência medida com R1_5_5/R1_6_3 após a normalização restrita do handoff, sem fusão com projetos atuais. `libuitp_indexer` tem 19 commits candidatos e `libxtplib_c` tem dois; nenhum commit-fonte único foi inferido. A proveniência local dos checkouts externos foi medida para os cinco providers TG incluídos no grafo, sem reescrever configuração global de safe.directory.
   102: 
   103: 4. **Dependências de frontends sem identidade de nó.** `itp_geovation`, `itp_header_summary_lib`, `CONVPROJCOOR`, `mod_GeradorGrid`, `mod_Define_proj_coord`, runtimes WebSintesi/TG e demais flags são evidenciados nos mapas, mas não receberam nós sem root commit local compatível com o schema fechado. O mesmo corte se aplica a NumPy, OpenMP, SWIG, Boost, POSIX libc/threads/shell e outros runtimes de sistema. Suas evidências não foram negadas: ficam como aberturas de identidade/cobertura, não como arestas com identidade falsificada. `itp-cli-tools`, excluído do inventário como não-biblioteca, não foi expandido por esta entrega.
   104: 
   105: 5. **BaseGeof.** A simples menção em README de `itp` não gerou aresta. Há arestas de produção quando Geovation, `ent_itp`, `sai_itp` ou `templates` têm link direto. A referência do `uitp_indexer` é somente o link de testes e ficou no nó separado `legacy-tests`.
   106: 
   107: 6. **Citação substituída sem alterar o mapa.** A referência candidata `evidence:ent_itp:index:layout` aponta `xtp_open` para a linha 864, mas o símbolo está na linha 865. O mapa não foi editado e nenhum arquivo do evidence-verifier foi disputado. O grafo usa a referência própria `evidence:dependency:ent_itp:layout-symbol` em 865, acrescida da configuração de spill em 776 e da definição `xtp_open` no provider; a aresta mantém evidência válida em vez de reutilizar a citação desalinhada.
   108: 
   109: 7. **Escopo dinâmico.** Não houve build, execução ou `nm` das bibliotecas para esta tarefa. As arestas descrevem código e build estáticos, não frequência de execução, resolução dinâmica ou compatibilidade binária medida.
   110: 
   111: ## Comandos e exit codes
   112: 
   113: Execuções finais:
   114: 
   115: 1. `PYTHONPATH=/tgdesenv/src/proj0/u4w7/home2/tmp/mapeamento-arquitetural/dependency-analyst /u/u4w7/.venv/bin/python -m pytest /tgdesenv/src/proj0/u4w7/home2/tmp/mapeamento-arquitetural/dependency-analyst/tests -q` — **exit 0**, 17 testes aprovados. Inclui testes positivos e negativos para schema, include errado, referência ausente, direção invertida, símbolo ausente, fan mismatch, snapshots, citações reais e identificação de ciclo. Saída: [/tgdesenv/src/proj0/u4w7/home2/tmp/mapeamento-arquitetural/dependency-analyst/test-final.txt](/tgdesenv/src/proj0/u4w7/home2/tmp/mapeamento-arquitetural/dependency-analyst/test-final.txt).
   116: 2. `PYTHONPATH=/tgdesenv/src/proj0/u4w7/home2/tmp/mapeamento-arquitetural/dependency-analyst /u/u4w7/.venv/bin/python /tgdesenv/src/proj0/u4w7/home2/tmp/mapeamento-arquitetural/dependency-analyst/validate_dependency_artifact.py` — **exit 0**, `PASS: 27 nodes, 99 edges`. Saída: [/tgdesenv/src/proj0/u4w7/home2/tmp/mapeamento-arquitetural/dependency-analyst/validation-final.txt](/tgdesenv/src/proj0/u4w7/home2/tmp/mapeamento-arquitetural/dependency-analyst/validation-final.txt).
   117: 3. `sha256sum /tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v1/dependencias/dependency-graph.json /tgdesenv/src/proj0/u4w7/home2/tmp/mapeamento-arquitetural/dependency-analyst/dependency-validation.json /tgdesenv/src/proj0/u4w7/home2/tmp/mapeamento-arquitetural/dependency-analyst/test-final.txt` — **exit 0**.
   118: 4. `git -C /tgdesenv/src/proj0/u4w7 status --short -- src/itp/docs/arquitetura/mapeamento/v1/dependencias src/itp/docs/arquitetura/production-cell-mapeamento src/itp/docs/arquitetura/mapeamento/v1/checks` — **exit 0**; nenhuma alteração proibida listada.
   119: 5. `enforcer_check_file` via MCP sobre os três módulos/três arquivos de teste locais — objeto retornado com `status: checked` e `total: 0` para todos; essa ferramenta MCP não expõe um process exit code e nenhum foi inventado.
   120: 
   121: Durante o TDD, a coleta sem módulo retornou exit 2 e o scaffold deliberadamente incompleto retornou exit 1 com nove falhas antes da implementação; a suíte final substitui esses resultados intermediários.
   122: 
   123: ## Emissão oficial `d-dependency-evidence`
   124: 
   125: O resultado oficial exigido pelo `domain-results` do layout foi emitido em:
   126: [/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v1/checks/dependency-evidence.json](/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v1/checks/dependency-evidence.json).
   127: 
   128: - SHA-256: `57806383c9b91a58358ae27c82f1130d1a54959fbe88590fdc663fe1fac960e4`.
   129: - **Magnitude final:** `0 unsupported edges; 0 reversed edges; 0 fan-in/fan-out mismatches; 0 cycles; scope: 99/99 edges supported by 108 resolved evidence references (36 include, 37 link, 26 symbol); 27 nodes`. As falhas exigidas pelo limite vêm primeiro; a cobertura fica explicitamente separada por `scope:`.
   130: - **Limite:** `0 unsupported edges; 0 reversed edges`.
   131: - **Result:** `pass`.
   132: - **Entradas:** 87 arquivos, incluindo grafo, inventário, quatro schemas, guias/catalogs, especificação adicional e todos os arquivos-fonte usados pelas 108 referências. Todos têm caminho relativo à célula e SHA-256, conforme `domain-result.schema.json`.
   133: - O diagrama `dependencies` não foi usado como entrada; o grafo persistido foi a fonte da medida. Não houve alteração do grafo após a emissão: seu hash permaneceu `1f30f1fd13e106ef6c378a7da4921451f21a59d2b46f0e64c98880ce9e0d9000`.
   134: 
   135: Verificações complementares da emissão:
   136: 
   137: 1. Validação integral do grafo persistido e emissão condicionada a zero erros — **exit 0**. Log: [/tgdesenv/src/proj0/u4w7/home2/tmp/mapeamento-arquitetural/dependency-analyst/domain-validation-final.txt](/tgdesenv/src/proj0/u4w7/home2/tmp/mapeamento-arquitetural/dependency-analyst/domain-validation-final.txt).
   138: 2. Revalidação do `domain-result.schema.json` e recomputação independente dos 87/87 inputs, além da identidade do grafo antes/depois — **exit 0**, `PASS domain-result schema + 87/87 recomputed hashes + graph unchanged`.
   139: 3. Nova execução dos 17 testes — **exit 0**, `17 passed`. Log: [/tgdesenv/src/proj0/u4w7/home2/tmp/mapeamento-arquitetural/dependency-analyst/domain-tests-final.txt](/tgdesenv/src/proj0/u4w7/home2/tmp/mapeamento-arquitetural/dependency-analyst/domain-tests-final.txt).
   140: 4. `sha256sum` do resultado — **exit 0**, hash indicado acima.
   141: 
   142: ### Correção da unidade da magnitude
   143: 
   144: O validator integral bloqueou a primeira emissão porque a magnitude começava por `99/99`, enquanto o limite mecânico lê o primeiro número como a contagem associada ao limite zero. Corrigi apenas a unidade textual, sem alterar o limite, o grafo, os inputs ou os demais domain-results. A magnitude final começa por `0 unsupported edges; 0 reversed edges`, inclui também zero fan mismatch e zero ciclos, e mantém `99/99 edges supported`, 108 evidências e 27 nós após `scope:`.
   145: 
   146: A verificação posterior obteve:
   147: 
   148: 1. `domain-result.schema.json`, recomputação dos 87/87 inputs e `contradiction_hits == []` — **exit 0**. Log: [/tgdesenv/src/proj0/u4w7/home2/tmp/mapeamento-arquitetural/dependency-analyst/domain-magnitude-fix.txt](/tgdesenv/src/proj0/u4w7/home2/tmp/mapeamento-arquitetural/dependency-analyst/domain-magnitude-fix.txt).
   149: 2. Nova execução dos 17 testes — **exit 0**, `17 passed`. Log: [/tgdesenv/src/proj0/u4w7/home2/tmp/mapeamento-arquitetural/dependency-analyst/domain-tests-magnitude-fix.txt](/tgdesenv/src/proj0/u4w7/home2/tmp/mapeamento-arquitetural/dependency-analyst/domain-tests-magnitude-fix.txt).
   150: 3. Validator integral, com relatório direcionado para arquivo auxiliar — **exit 1**, causado por um blocker independente de `d-dependency-evidence`: input stale de `consolidado/acoplamento.md` em `d-citation-resolution`, além de pendências fora deste papel. A linha de `d-dependency-evidence` aparece como `pass`, e a linha de `p-contract-shape` do resultado também passa. O blocker específico de magnitude desapareceu. Relatório: [/tgdesenv/src/proj0/u4w7/home2/tmp/mapeamento-arquitetural/dependency-analyst/validator-integral-magnitude-fix.md](/tgdesenv/src/proj0/u4w7/home2/tmp/mapeamento-arquitetural/dependency-analyst/validator-integral-magnitude-fix.md).
   151: 4. `sha256sum` do resultado corrigido — **exit 0**, `57806383c9b91a58358ae27c82f1130d1a54959fbe88590fdc663fe1fac960e4`.
   152: 
   153: Não resta pendência para `d-dependency-evidence`. Os resultados de `d-citation-resolution`, `d-coverage`, `d-schema-validation` e `d-diagram-consistency`, assim como notas e handles de revisão, não foram reescritos nem tiveram seus estados alterados por esta emissão.
   154: 
   155: ## Arquivos auxiliares
   156: 
   157: - [/tgdesenv/src/proj0/u4w7/home2/tmp/mapeamento-arquitetural/dependency-analyst/dependency_graph_data.py](/tgdesenv/src/proj0/u4w7/home2/tmp/mapeamento-arquitetural/dependency-analyst/dependency_graph_data.py): especificação revisada de nós/arestas e evidências adicionais.
   158: - [/tgdesenv/src/proj0/u4w7/home2/tmp/mapeamento-arquitetural/dependency-analyst/dependency_graph_tool.py](/tgdesenv/src/proj0/u4w7/home2/tmp/mapeamento-arquitetural/dependency-analyst/dependency_graph_tool.py): cálculo de fan, camadas, ciclos e regras estruturais.
   159: - [/tgdesenv/src/proj0/u4w7/home2/tmp/mapeamento-arquitetural/dependency-analyst/validate_dependency_artifact.py](/tgdesenv/src/proj0/u4w7/home2/tmp/mapeamento-arquitetural/dependency-analyst/validate_dependency_artifact.py): resolução de citações, validação e publicação condicionada a zero erros.
   160: - [/tgdesenv/src/proj0/u4w7/home2/tmp/mapeamento-arquitetural/dependency-analyst/tests/test_dependency_graph_tool.py](/tgdesenv/src/proj0/u4w7/home2/tmp/mapeamento-arquitetural/dependency-analyst/tests/test_dependency_graph_tool.py): testes unitários positivos/negativos.
   161: - [/tgdesenv/src/proj0/u4w7/home2/tmp/mapeamento-arquitetural/dependency-analyst/tests/test_dependency_graph_data.py](/tgdesenv/src/proj0/u4w7/home2/tmp/mapeamento-arquitetural/dependency-analyst/tests/test_dependency_graph_data.py): fronteiras do grafo e contagens.
   162: - [/tgdesenv/src/proj0/u4w7/home2/tmp/mapeamento-arquitetural/dependency-analyst/tests/test_validate_dependency_artifact.py](/tgdesenv/src/proj0/u4w7/home2/tmp/mapeamento-arquitetural/dependency-analyst/tests/test_validate_dependency_artifact.py): resolução end-to-end e mutação de evidência ausente.
   163: 
   164: Nenhum processo em background foi deixado ativo por estas operações.
````


## Validação/correção final — final-validation.txt

**FONTE INTEGRAL:** `/tgdesenv/src/proj0/u4w7/home2/tmp/mapeamento-arquitetural/final-validation.txt`  
**SHA-256:** `de627f89fb54383fe7f83e86d247d883bcbc1c1677bc76fe6e51e78b8dc994b8`  
Prefixos `linha:` acrescentados; nenhuma linha da fonte foi omitida.

````text
     1: PASS persisted JSON schema
     2: PASS 151 unique evidence refs, all claims referenced, one report row each
     3: PASS no absolute workspace paths in durable map
     4: layers 5
     5: modules 13
     6: public_apis 79 {'type': 11, 'constant': 19, 'function': 35, 'binding': 14}
     7: bindings {'C': 65, 'Fortran': 14}
     8: states 8
     9: couplings 23
    10: limitations 6
````


## Validação/correção final — check-mapping-local-final.log

**FONTE INTEGRAL:** `/tgdesenv/src/proj0/u4w7/home2/tmp/mapeamento-arquitetural/check-mapping-local-final.log`  
**SHA-256:** `067a785ab76a42018b33e203c347c879a882717139b4272ee636e5ac1b1f01f5`  
Prefixos `linha:` acrescentados; nenhuma linha da fonte foi omitida.

````text
     1: d-citation-resolution: fail
     2: d-schema-validation: pass
     3: d-coverage: pass
     4: 100.00% of 2390 citations resolved (2390 verified, 0 failed); 0 unknown evidence references; 0 unreferenced structural claims; 0 failed claims; 0 missing guides
     5: 0 invalid documents/relationships across 16 schema documents; 0 unknown fields
     6: 100.00% of 10 eligible identities accounted (10 real maps, 0 owner exclusions); 0 unexplained; 3 automatic not-library exclusions; 0 stale pending statuses
     7: finding-groups: 1; occurrences: 1
````


## Validação/correção final — check-diagrams-local-final.log

**FONTE INTEGRAL:** `/tgdesenv/src/proj0/u4w7/home2/tmp/mapeamento-arquitetural/check-diagrams-local-final.log`  
**SHA-256:** `ca7b74f051b40e4532394d5d466fce6ecb330ddddc78fbbc52e51de5b82acde1`  
Prefixos `linha:` acrescentados; nenhuma linha da fonte foi omitida.

````text
     1: 27 graph nodes/99 edges across 4 artifacts; 0 divergent or stale findings
     2: d-diagram-consistency: pass
````


## Validação/correção final — dependency-freshness-final.log

**FONTE INTEGRAL:** `/tgdesenv/src/proj0/u4w7/home2/tmp/mapeamento-arquitetural/dependency-freshness-final.log`  
**SHA-256:** `f0d5658b328471d0c51b394bd004acb0a7664d69d8e9bc78ca1b563c598cf005`  
Prefixos `linha:` acrescentados; nenhuma linha da fonte foi omitida.

````text
     1: dependency_result pass inputs 87 missing 0 hash_mismatches 0
     2: manifest {'stale': 31, 'current': 7, 'pending': 2}
     3: current [('architecture-diagrams', 'diagramas/camadas.mmd'), ('architecture-diagrams', 'diagramas/dependencias.mmd'), ('architecture-diagrams', 'diagramas/camadas.svg'), ('architecture-diagrams', 'diagramas/dependencias.svg'), ('evidence-results', 'checks/coverage.json'), ('evidence-results', 'checks/dependency-evidence.json'), ('evidence-results', 'checks/diagram-consistency.json')]
     4: pending [('independent-review', 'revisao/independente.md'), ('review-result', 'checks/review-findings.json')]
````


## Validação/correção final — form-correction.log

**FONTE INTEGRAL:** `/tgdesenv/src/proj0/u4w7/home2/tmp/mapeamento-arquitetural/form-correction.log`  
**SHA-256:** `04e95b51826987eb2746bc5f081de6a2fc2135aa0fd7d2bea57c23ef5de3adfa`  
Prefixos `linha:` acrescentados; nenhuma linha da fonte foi omitida.

````text
     1: index.md: p-form hits=0
     2: acoplamento.md: p-form hits=0
````


## Validação/correção final — integrator-correction-final-noop.log

**FONTE INTEGRAL:** `/tgdesenv/src/proj0/u4w7/home2/tmp/mapeamento-arquitetural/integrator-correction-final-noop.log`  
**SHA-256:** `4224bd13cd42d1ddc6d692d9114d8f30dbf803ab3a893bede3fcc24770856086`  
Prefixos `linha:` acrescentados; nenhuma linha da fonte foi omitida.

````text
     1: rewritten: 0
````


## Validação/correção final — test-evidence-verifier-round3.txt

**FONTE INTEGRAL:** `/tgdesenv/src/proj0/u4w7/home2/tmp/mapeamento-arquitetural/test-evidence-verifier-round3.txt`  
**SHA-256:** `b190f19093c7d89c71ab6cc2a03b18a77afba6d635e9d92df3cda782f99f2781`  
Prefixos `linha:` acrescentados; nenhuma linha da fonte foi omitida.

````text
     1: ........................................................................ [ 82%]
     2: ...............                                                          [100%]
     3: 87 passed in 2.23s
````


## Validação/correção final — sensitivity-evidence-round3-final.txt

**FONTE INTEGRAL:** `/tgdesenv/src/proj0/u4w7/home2/tmp/mapeamento-arquitetural/sensitivity-evidence-round3-final.txt`  
**SHA-256:** `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`  
Prefixos `linha:` acrescentados; nenhuma linha da fonte foi omitida.

````text

````


## Validação/correção final — local-validation.json

**FONTE INTEGRAL:** `/tgdesenv/src/proj0/u4w7/home2/tmp/mapeamento-arquitetural/local-validation.json`  
**SHA-256:** `93292f6cc94b547929e862784237ed2b2445af85f832a6a94904d8d1d15d73e9`  
Prefixos `linha:` acrescentados; nenhuma linha da fonte foi omitida.

````json
     1: {
     2:   "ent_itp": {
     3:     "schema": "valid",
     4:     "evidence_schema": "valid",
     5:     "evidence_count": 89,
     6:     "citations": "all paths/lines/symbols present",
     7:     "layers": 4,
     8:     "modules": 8,
     9:     "apis": 35,
    10:     "api_kinds": {
    11:       "type": 6,
    12:       "constant": 6,
    13:       "function": 22,
    14:       "binding": 1
    15:     },
    16:     "states": 9,
    17:     "coupling": 11,
    18:     "limitations": 5,
    19:     "canon_link": "resolved",
    20:     "terms": "clean",
    21:     "absolute_paths": 0,
    22:     "guide_bytes": 18353,
    23:     "map_bytes": 32288
    24:   },
    25:   "sai_itp": {
    26:     "schema": "valid",
    27:     "evidence_schema": "valid",
    28:     "evidence_count": 56,
    29:     "citations": "all paths/lines/symbols present",
    30:     "layers": 4,
    31:     "modules": 7,
    32:     "apis": 11,
    33:     "api_kinds": {
    34:       "constant": 1,
    35:       "function": 7,
    36:       "type": 1,
    37:       "binding": 2
    38:     },
    39:     "states": 6,
    40:     "coupling": 11,
    41:     "limitations": 6,
    42:     "canon_link": "resolved",
    43:     "terms": "clean",
    44:     "absolute_paths": 0,
    45:     "guide_bytes": 14676,
    46:     "map_bytes": 20567
    47:   }
    48: }
````


## Validação/correção final — mapping-correction-summary.json

**FONTE INTEGRAL:** `/tgdesenv/src/proj0/u4w7/home2/tmp/mapeamento-arquitetural/mapping-correction-summary.json`  
**SHA-256:** `9a69705a7e4ae67f32c2291b4c4480b245ff6c01fc42dabcea7fb3ad1aef1a0b`  
Prefixos `linha:` acrescentados; nenhuma linha da fonte foi omitida.

````json
     1: {
     2:   "citation_magnitude": "100.00% of 2422 citations resolved (2422 verified, 0 failed); 0 unknown evidence references; 0 unreferenced structural claims; 0 failed claims; 0 missing guides",
     3:   "schema_magnitude": "0 invalid documents/relationships across 16 schema documents; 0 unknown fields",
     4:   "coverage_magnitude": "100.00% of 10 eligible identities accounted (10 real maps, 0 owner exclusions); 0 unexplained; 3 automatic not-library exclusions; 0 stale pending statuses",
     5:   "citation_by_library": {
     6:     "LibEngine": {
     7:       "verified": 1
     8:     },
     9:     "adaptador_itp": {
    10:       "verified": 1
    11:     },
    12:     "cctools-7.4": {
    13:       "verified": 1
    14:     },
    15:     "docs": {
    16:       "verified": 1
    17:     },
    18:     "ent_geovation_sai_geovation": {
    19:       "verified": 62
    20:     },
    21:     "ent_itp": {
    22:       "verified": 94
    23:     },
    24:     "grid": {
    25:       "verified": 3
    26:     },
    27:     "itp": {
    28:       "verified": 505
    29:     },
    30:     "itp-cli-tools": {
    31:       "verified": 2
    32:     },
    33:     "itp-external": {
    34:       "verified": 580
    35:     },
    36:     "makeover": {
    37:       "verified": 1
    38:     },
    39:     "pyitp": {
    40:       "verified": 112
    41:     },
    42:     "sai_itp": {
    43:       "verified": 61
    44:     },
    45:     "templates": {
    46:       "verified": 295
    47:     },
    48:     "tupi": {
    49:       "verified": 331
    50:     },
    51:     "uitp_indexer": {
    52:       "verified": 158
    53:     },
    54:     "xtplib_c": {
    55:       "verified": 214
    56:     }
    57:   },
    58:   "coverage": {
    59:     "eligible_total": 10,
    60:     "mapped_total": 10,
    61:     "declared_mapped_total": 10,
    62:     "owner_excluded_total": 0,
    63:     "not_library_total": 3,
    64:     "pending_total": 0,
    65:     "accounted_total": 10,
    66:     "unexplained_total": 0,
    67:     "mapped_ids": [
    68:       "ent_geovation_sai_geovation",
    69:       "ent_itp",
    70:       "itp",
    71:       "itp-external",
    72:       "pyitp",
    73:       "sai_itp",
    74:       "templates",
    75:       "tupi",
    76:       "uitp_indexer",
    77:       "xtplib_c"
    78:     ],
    79:     "pending_ids": [],
    80:     "mapping_root": "/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v1"
    81:   },
    82:   "manifest": {
    83:     "current": 6,
    84:     "stale": 32,
    85:     "pending": 2,
    86:     "stale_entries": [
    87:       "inventario/bibliotecas.json",
    88:       "inventario/README.md",
    89:       "bibliotecas/ent_geovation_sai_geovation.map.json",
    90:       "bibliotecas/ent_itp.map.json",
    91:       "bibliotecas/itp-external.map.json",
    92:       "bibliotecas/itp.map.json",
    93:       "bibliotecas/pyitp.map.json",
    94:       "bibliotecas/sai_itp.map.json",
    95:       "bibliotecas/templates.map.json",
    96:       "bibliotecas/tupi.map.json",
    97:       "bibliotecas/uitp_indexer.map.json",
    98:       "bibliotecas/xtplib_c.map.json",
    99:       "bibliotecas/ent_geovation_sai_geovation.md",
   100:       "bibliotecas/ent_itp.md",
   101:       "bibliotecas/itp-external.md",
   102:       "bibliotecas/itp.md",
   103:       "bibliotecas/pyitp.md",
   104:       "bibliotecas/sai_itp.md",
   105:       "bibliotecas/templates.md",
   106:       "bibliotecas/tupi.md",
   107:       "bibliotecas/uitp_indexer.md",
   108:       "bibliotecas/xtplib_c.md",
   109:       "apis/public-apis.json",
   110:       "estado/state-ownership.json",
   111:       "dependencias/dependency-graph.json",
   112:       "consolidado/index.md",
   113:       "consolidado/acoplamento.md",
   114:       "evidencias/evidence-report.json",
   115:       "evidencias/README.md",
   116:       "checks/citation-resolution.json",
   117:       "checks/dependency-evidence.json",
   118:       "checks/schema-validation.json"
   119:     ],
   120:     "pending_entries": [
   121:       "revisao/independente.md",
   122:       "checks/review-findings.json"
   123:     ],
   124:     "false_current_mismatches": []
   125:   },
   126:   "finding_groups": [],
   127:   "finding_examples": [],
   128:   "findings_total": 0
   129: }
````


## Validação/correção final — validator-round3-final.txt

**FONTE INTEGRAL:** `/tgdesenv/src/proj0/u4w7/home2/tmp/mapeamento-arquitetural/validator-round3-final.txt`  
**SHA-256:** `d68243f5d671380d5e6c69cee50193e5fc0317a9ca6bd99422d0a38a5671b85c`  
Prefixos `linha:` acrescentados; nenhuma linha da fonte foi omitida.

````text
     1: validator: exit 4; notes: 0 blocking, 0 high, 0 medium, 0 low; pending not accepted: `d-review-findings` (1 row), `p-anonymity` (1 row), `p-declared` (5 rows)
````


## Validação/correção final — validator-round3-final.md

**FONTE INTEGRAL:** `/tgdesenv/src/proj0/u4w7/home2/tmp/mapeamento-arquitetural/validator-round3-final.md`  
**SHA-256:** `73d3c18ddd4165ee73d64e4af84445c476a3ac473073d6ffe00f6c96c5423918`  
Prefixos `linha:` acrescentados; nenhuma linha da fonte foi omitida.

````text
     1: # Validator report
     2: 
     3: Generated by `08-validator/validator.py`. Deterministic: no date, relative paths,
     4: sorted by document and gate. The prior method document and the list of forbidden
     5: identifiers are passed as arguments and are not quoted here. A pending gate was not
     6: measured, because its input was not provided; it is neither a pass nor a fail.
     7: 
     8: ## Measurements
     9: 
    10: | Document | Gate | Magnitude | Limit | Result |
    11: | --- | --- | --- | --- | --- |
    12: | `../mapeamento/v1/assembly-manifest.json` | `p-contract-shape` | 0 violations | 0 | pass |
    13: | `../mapeamento/v1/bibliotecas/*.map.json` | `p-declared` | proposed, not yet produced | exists | pending |
    14: | `../mapeamento/v1/bibliotecas/*.md` | `p-declared` | proposed, not yet produced | exists | pending |
    15: | `../mapeamento/v1/checks/citation-resolution.json` | `d-citation-resolution` | 100.00% of 2422 citations resolved (2422 verified, 0 failed); 0 unknown evidence references; 0 unreferenced structural claims; 0 failed claims; 0 missing guides | 100% resolved; 0 unreferenced structural claims | pass |
    16: | `../mapeamento/v1/checks/citation-resolution.json` | `p-contract-shape` | 0 violations | 0 | pass |
    17: | `../mapeamento/v1/checks/coverage.json` | `d-coverage` | 100.00% of 10 eligible identities accounted (10 real maps, 0 owner exclusions); 0 unexplained; 3 automatic not-library exclusions; 0 stale pending statuses | 100% accounted; 0 unexplained eligible target | pass |
    18: | `../mapeamento/v1/checks/coverage.json` | `p-contract-shape` | 0 violations | 0 | pass |
    19: | `../mapeamento/v1/checks/dependency-evidence.json` | `d-dependency-evidence` | 0 unsupported edges; 0 reversed edges; 0 fan-in/fan-out mismatches; 0 cycles; scope: 99/99 edges supported by 108 resolved evidence references (36 include, 37 link, 26 symbol); 27 nodes | 0 unsupported edges; 0 reversed edges | pass |
    20: | `../mapeamento/v1/checks/dependency-evidence.json` | `p-contract-shape` | 0 violations | 0 | pass |
    21: | `../mapeamento/v1/checks/diagram-consistency.json` | `d-diagram-consistency` | 0 divergent IDs; 0 divergent edges; 0 stale images; scope: 27 nodes/99 edges across 4 artifacts | 0 divergent ids or edges; 0 stale images | pass |
    22: | `../mapeamento/v1/checks/diagram-consistency.json` | `p-contract-shape` | 0 violations | 0 | pass |
    23: | `../mapeamento/v1/checks/review-findings.json` | `p-declared` | proposed, not yet produced | exists | pending |
    24: | `../mapeamento/v1/checks/schema-validation.json` | `d-schema-validation` | 0 invalid documents/relationships across 16 schema documents; 0 unknown fields | 0 invalid documents; 0 unknown fields | pass |
    25: | `../mapeamento/v1/checks/schema-validation.json` | `p-contract-shape` | 0 violations | 0 | pass |
    26: | `../mapeamento/v1/consolidado/acoplamento.md` | `p-canon-link` | 1 resolved, 0 unresolved | ≥ 1 resolved, 0 unresolved | pass |
    27: | `../mapeamento/v1/consolidado/acoplamento.md` | `p-form` | 0 | 0 | pass |
    28: | `../mapeamento/v1/consolidado/acoplamento.md` | `p-terms` | 0 | 0 | pass |
    29: | `../mapeamento/v1/consolidado/index.md` | `p-canon-link` | 1 resolved, 0 unresolved | ≥ 1 resolved, 0 unresolved | pass |
    30: | `../mapeamento/v1/consolidado/index.md` | `p-form` | 0 | 0 | pass |
    31: | `../mapeamento/v1/consolidado/index.md` | `p-terms` | 0 | 0 | pass |
    32: | `../mapeamento/v1/evidencias/README.md` | `p-canon-link` | 1 resolved, 0 unresolved | ≥ 1 resolved, 0 unresolved | pass |
    33: | `../mapeamento/v1/evidencias/README.md` | `p-form` | 0 | 0 | pass |
    34: | `../mapeamento/v1/evidencias/README.md` | `p-terms` | 0 | 0 | pass |
    35: | `../mapeamento/v1/inventario/README.md` | `p-canon-link` | 1 resolved, 0 unresolved | ≥ 1 resolved, 0 unresolved | pass |
    36: | `../mapeamento/v1/inventario/README.md` | `p-form` | 0 | 0 | pass |
    37: | `../mapeamento/v1/inventario/README.md` | `p-terms` | 0 | 0 | pass |
    38: | `../mapeamento/v1/owner/acceptance.json` | `p-declared` | proposed, not yet produced | exists | pending |
    39: | `../mapeamento/v1/revisao/independente.md` | `p-declared` | proposed, not yet produced | exists | pending |
    40: | `00-brief.md` | `p-anonymity` | 0 paths and dates; identifiers not measured (no list) | 0 | pending |
    41: | `00-brief.md` | `p-canon-link` | 1 resolved, 0 unresolved | ≥ 1 resolved, 0 unresolved | pass |
    42: | `00-brief.md` | `p-efficacy-mark` | 0 | 0 | pass |
    43: | `00-brief.md` | `p-form` | 0 | 0 | pass |
    44: | `00-brief.md` | `p-terms` | 0 | 0 | pass |
    45: | `02-canon.json` | `p-contract-shape` | 0 violations | 0 | pass |
    46: | `03-artifacts.json` | `p-contract-shape` | 16 schema cells, 0 broken | 0 broken | pass |
    47: | `03-artifacts.json` | `p-declared` | 55 files in 29 artifacts, 0 unmapped, shared or unmeasured | 0 | pass |
    48: | `03-artifacts.json` | `p-references` | 0 | 0 | pass |
    49: | `04-roles/dependency-analyst.md` | `p-canon-link` | 1 resolved, 0 unresolved | ≥ 1 resolved, 0 unresolved | pass |
    50: | `04-roles/dependency-analyst.md` | `p-card` | 0 fields missing, 0 placeholders | 0 | pass |
    51: | `04-roles/dependency-analyst.md` | `p-form` | 0 | 0 | pass |
    52: | `04-roles/dependency-analyst.md` | `p-references` | 0 | 0 | pass |
    53: | `04-roles/dependency-analyst.md` | `p-terms` | 0 | 0 | pass |
    54: | `04-roles/evidence-verifier.md` | `p-canon-link` | 1 resolved, 0 unresolved | ≥ 1 resolved, 0 unresolved | pass |
    55: | `04-roles/evidence-verifier.md` | `p-card` | 0 fields missing, 0 placeholders | 0 | pass |
    56: | `04-roles/evidence-verifier.md` | `p-form` | 0 | 0 | pass |
    57: | `04-roles/evidence-verifier.md` | `p-references` | 0 | 0 | pass |
    58: | `04-roles/evidence-verifier.md` | `p-terms` | 0 | 0 | pass |
    59: | `04-roles/independent-reviewer.md` | `p-canon-link` | 1 resolved, 0 unresolved | ≥ 1 resolved, 0 unresolved | pass |
    60: | `04-roles/independent-reviewer.md` | `p-card` | 0 fields missing, 0 placeholders | 0 | pass |
    61: | `04-roles/independent-reviewer.md` | `p-form` | 0 | 0 | pass |
    62: | `04-roles/independent-reviewer.md` | `p-references` | 0 | 0 | pass |
    63: | `04-roles/independent-reviewer.md` | `p-terms` | 0 | 0 | pass |
    64: | `04-roles/integrator.md` | `p-canon-link` | 1 resolved, 0 unresolved | ≥ 1 resolved, 0 unresolved | pass |
    65: | `04-roles/integrator.md` | `p-card` | 0 fields missing, 0 placeholders | 0 | pass |
    66: | `04-roles/integrator.md` | `p-form` | 0 | 0 | pass |
    67: | `04-roles/integrator.md` | `p-references` | 0 | 0 | pass |
    68: | `04-roles/integrator.md` | `p-terms` | 0 | 0 | pass |
    69: | `04-roles/inventory-cartographer.md` | `p-canon-link` | 1 resolved, 0 unresolved | ≥ 1 resolved, 0 unresolved | pass |
    70: | `04-roles/inventory-cartographer.md` | `p-card` | 0 fields missing, 0 placeholders | 0 | pass |
    71: | `04-roles/inventory-cartographer.md` | `p-form` | 0 | 0 | pass |
    72: | `04-roles/inventory-cartographer.md` | `p-references` | 0 | 0 | pass |
    73: | `04-roles/inventory-cartographer.md` | `p-terms` | 0 | 0 | pass |
    74: | `04-roles/library-mapper.md` | `p-canon-link` | 1 resolved, 0 unresolved | ≥ 1 resolved, 0 unresolved | pass |
    75: | `04-roles/library-mapper.md` | `p-card` | 0 fields missing, 0 placeholders | 0 | pass |
    76: | `04-roles/library-mapper.md` | `p-form` | 0 | 0 | pass |
    77: | `04-roles/library-mapper.md` | `p-references` | 0 | 0 | pass |
    78: | `04-roles/library-mapper.md` | `p-terms` | 0 | 0 | pass |
    79: | `05-contracts/02-canon.schema.json` | `p-contract-shape` | 10 keywords, 0 unsupported | 0 unsupported | pass |
    80: | `05-contracts/acceptance-record.schema.json` | `p-contract-shape` | 12 keywords, 0 unsupported | 0 unsupported | pass |
    81: | `05-contracts/assembly-manifest.schema.json` | `p-contract-shape` | 12 keywords, 0 unsupported | 0 unsupported | pass |
    82: | `05-contracts/dependency-edge.schema.json` | `p-contract-shape` | 12 keywords, 0 unsupported | 0 unsupported | pass |
    83: | `05-contracts/dependency-graph.schema.json` | `p-contract-shape` | 13 keywords, 0 unsupported | 0 unsupported | pass |
    84: | `05-contracts/domain-result.schema.json` | `p-contract-shape` | 12 keywords, 0 unsupported | 0 unsupported | pass |
    85: | `05-contracts/evidence-report.schema.json` | `p-contract-shape` | 13 keywords, 0 unsupported | 0 unsupported | pass |
    86: | `05-contracts/evidence.schema.json` | `p-contract-shape` | 11 keywords, 0 unsupported | 0 unsupported | pass |
    87: | `05-contracts/library-inventory.schema.json` | `p-contract-shape` | 12 keywords, 0 unsupported | 0 unsupported | pass |
    88: | `05-contracts/library-map.schema.json` | `p-contract-shape` | 12 keywords, 0 unsupported | 0 unsupported | pass |
    89: | `05-contracts/notes-status.schema.json` | `p-contract-shape` | 12 keywords, 0 unsupported | 0 unsupported | pass |
    90: | `05-contracts/notes.schema.json` | `p-contract-shape` | 12 keywords, 0 unsupported | 0 unsupported | pass |
    91: | `05-contracts/owner-decisions.schema.json` | `p-contract-shape` | 12 keywords, 0 unsupported | 0 unsupported | pass |
    92: | `05-contracts/public-api-catalog.schema.json` | `p-contract-shape` | 12 keywords, 0 unsupported | 0 unsupported | pass |
    93: | `05-contracts/registry.schema.json` | `p-contract-shape` | 12 keywords, 0 unsupported | 0 unsupported | pass |
    94: | `05-contracts/round-record.schema.json` | `p-contract-shape` | 13 keywords, 0 unsupported | 0 unsupported | pass |
    95: | `05-contracts/state-ownership.schema.json` | `p-contract-shape` | 12 keywords, 0 unsupported | 0 unsupported | pass |
    96: | `06-gates.md` | `d-review-findings` | not measured (no domain result for this gate under the layout key domain-results) | a result file | pending |
    97: | `06-gates.md` | `p-canon-link` | 1 resolved, 0 unresolved | ≥ 1 resolved, 0 unresolved | pass |
    98: | `06-gates.md` | `p-form` | 0 | 0 | pass |
    99: | `06-gates.md` | `p-limit` | 0 | 0 | pass |
   100: | `06-gates.md` | `p-references` | 0 | 0 | pass |
   101: | `06-gates.md` | `p-terms` | 0 | 0 | pass |
   102: | `07-rubric.md` | `p-frozen-rubric` | equal | equal | pass |
   103: | `08-validator/sensitivity.md` | `p-sensitivity` | 12 of 12 gates covered, 32 of 101 pairs (31 %), 0 missed of 32, 0 noisy | every gate covered, ≥ 25 % of pairs, 0 missed, 0 noisy | pass |
   104: | `09-engine/README.md` | `p-canon-link` | 1 resolved, 0 unresolved | ≥ 1 resolved, 0 unresolved | pass |
   105: | `09-engine/README.md` | `p-form` | 0 | 0 | pass |
   106: | `09-engine/README.md` | `p-terms` | 0 | 0 | pass |
   107: | `open-notes.json` | `p-contract-shape` | 0 violations | 0 | pass |
   108: | `open-notes.json` | `p-notes` | 19 notes, 0 invalid | 0 invalid | pass |
   109: | `priors.json` | `p-contract-shape` | 0 violations | 0 | pass |
   110: | `state/notes-status.jsonl` | `p-contract-shape` | 38 lines, 0 violations | 0 | pass |
   111: | `state/notes-status.jsonl` | `p-notes` | 0 open, 19 fixed, 0 disputed, 0 out of scope; 0 invalid | every note tracked, 0 invalid | pass |
   112: | `state/owner-decisions.jsonl` | `p-contract-shape` | 4 lines, 0 violations | 0 | pass |
   113: | `state/round-record.jsonl` | `p-contract-shape` | 2 lines, 0 violations | 0 | pass |
   114: 
   115: Pending accepted by the caller (--allow-pending): none.
   116: Pending not accepted: `d-review-findings` (1 row), `p-anonymity` (1 row), `p-declared` (5 rows); the run exits 4 unless a note exits 1.
   117: 
   118: ## Instrument measurement
   119: 
   120: `m-determinism` measures the instrument (this validator: two runs
   121: on the same input produce the same report), not an artifact of the
   122: corpus; it is a measurement, not a gate, and it is not measured
   123: unless --determinism was passed.
   124: 
   125: | Measurement | Artifact | Magnitude | Expected | Result |
   126: | --- | --- | --- | --- | --- |
   127: | `m-determinism` | `08-validator/report.md` | sha256 equal in 2 runs | equal | pass |
   128: 
   129: Self-test: 185 checks passed. Test suite sha256: no test suite next to the validator.
   130: 
   131: ## Notes
   132: 
   133: Count: 0 blocking, 0 high, 0 medium, 0 low.
   134: 
   135: No notes.
````


## Lacunas e cortes desta edição compactada

- `06-gate-semantics.md` não existe no snapshot. Não foi criado conteúdo substituto: o excerto de `validator.py` linhas 190–280 documenta a convenção e o layout padrão; `06-gates.md`, `03-artifacts.json` e `layout.json` ficam integrais.
- A implementação completa de `validator.py` foi substituída pelos intervalos literais [(190, 280), (2284, 2336), (2620, 2860), (3727, 3787), (3999, 4025), (4645, 4710)]; o validator final, seu exit record e o teste de determinismo continuam disponíveis nos relatórios integrais.
- Os dados genéricos do corpus em `perturbation_set.py` foram removidos. As 32 perturbações efetivas desta célula, o motor de sensibilidade e o relatório medido permanecem integrais; seleção/parsing do arquivo da célula ficam em excerto literal.
- Seis arquivos de teste foram retirados: seus códigos não estão neste dossiê. Os checkers de produção, relatórios de execução e contagens de testes registradas nos relatórios permanecem.
- Nove schemas/exemplos redundantes foram retirados; round record, domain result, evidence, evidence report, notes, notes status, owner decisions, assembly manifest e acceptance record continuam integrais.
- Não existem no snapshot revisão independente, review findings ou aceite. Não foi criado material para preencher essas ausências.
- Geradores auxiliares de mappers, caches, SVGs e logs intermediários redundantes já estavam fora da edição anterior e continuam fora. Guias e catálogos massivos pertencem à rodada 1 e não foram reintroduzidos.

Essas restrições limitam revisão linha a linha das partes omitidas; não autorizam concluir que elas contenham ou não contenham um defeito.


---

# ANÁLISE REVISTA DA RODADA 1

# TRIGEM REVISTA — rodada 1 (resultados v1)

Critica original: 12 achados. Cinco pontos foram verificados em código/schema/engine por subagent independente. Não há edição do baseline durante a análise.

| Finding | Destino da orquestração | Fatos que sustentam/alteram a crítica |
|---|---|---|
| F01 — baseline não autoauditável | **ACEITO, com escopo** | `source-snapshots.json` contém checkout/revision/mode/path/sha256, sem blobs. Execução isolada falha por auxiliares/checkouts/ausência de /up21. Isso não falsifica o pass histórico; mostra que a reauditoria depende de estado externo não congelado. Problema do desenho v1, agravado pela relocação cell/+map do pacote da red team. |
| F02 + F03 — pyitp isolado | **PARCIAL, fundir em uma causa** | Dependências reais (`import itp`, `import numpy`). fan_out=0 inadequado para blast radius, MAS a ausência foi divulgada no consolidado. O schema exige root_commit de 40 hex em cada node, portanto não admite provider externo sem identidade git sem falsificar hashes. Modelagem incompleta apesar da intenção: são potenciais arestas `pyitp→external:itp-bindings` e `pyitp→external:numpy`, ainda sem versão inventada. |
| F04 — coverage pass apesar de 31 stale | **REJEITAR causalidade** | stale em assembly não prova mapa desatualizado: decorre de domínio ausente/pass/input hash divergente. O manifest na cópia não foi remontado após a última reemissão. A cobertura de presença é medida distinta de frescura. |
| F05 — elegibilidade templates | **PARCIAL** | Elegibilidade está correta: há implementação C++ real e contratos consumíveis. A justificativa resumida no inventário (project.type=lib/-ltemplates) é fraca se lida sozinha, mas o guia provê evidência funcional suficiente. Não é um erro de classificação. |
| F06 — exclusão itp-cli-tools | **ACEITO quanto à justificativa, sem reclassificação automática** | Existem static libraries internas reais, porém apenas executáveis são instalados/exportados. Dizer “não há library target” é falso; a exclusão só se sustenta como política de cobertura para bibliotecas instaladas/exportadas, devendo declarar melhor essa fronteira. |
| F07 — fan-in/fan-out | **PARCIAL** | Consolidado já diz que essas métricas não medem criticidade. Ainda assim, o grafo omite provider externo de pyitp, então a leitura deve ser explicitamente parcial e não autônoma para blast radius. |
| F08 — tupi HEAD+working | **PARCIAL, apresentação** | 258 APIs HEAD +2 working em tupi; catálogo global 1.753 HEAD +2 working. Total publicado 260/1.755 e delta documentado, mas a headline deve separar baseline de delta e não depender de convenção de IDs para calcular provenience. |
| F09 — identity itp-external | **REJEITAR** | Os quatro snapshots já estão distinguidos em nodes/layers/contagens e namespace. Uma identity deduplicada não foi apresentada como quatro bibliotecas internas independentes nem obscureceu riscos. |
| F10 — zero notes vs pendings/stale | **PARCIAL, visibilidade** | Exit 4 e pendings estão explícitos; zero notes não equivale a aceite. É legítimo exigir resumo mais evidente, mas não há ocultação factual dos pendings no validator. |
| F11 — consolidado substituindo guias | **REJEITAR** | O próprio consolidado diz que não substitui os mapas e expõe limitações/aberturas. |
| F12 — elegível vs exportada | **REJEITAR** | O inventário já distingue elegibilidade para mapeamento de exportação de public library headers. |

## Causas materiais confirmadas para análise da equipe

1. Cobertura de identidades/projetos não significa completude de dependências externas: o modelo de nodes exige identidade git e o grafo fica parcial para pacotes externos não versionados localmente.
2. Reauditoria não é reproduzível a partir dos artefatos entregues sozinho: os snapshots de fonte são somente hashes/metadados e os auxiliares/checkouts continuam externos.
3. Status de montagem, cobertura, resultados de gates e estados `proposed/stale/current/pending` não têm uma leitura final unificada. Houve necessidade de reemissões e remontagens sequenciais para convergir freshness.
4. A fronteira de cobertura não é suficientemente explícita: projetos com static libraries internas mas sem instalação/exportação podem ser excluídos, desde que a justificativa/use scope seja registrado corretamente.
5. Métricas por proveniência HEAD versus working são documentadas em prosa, mas não estruturadas o bastante para totais automáticos separados.
6. Classificações fortes da red team foram desqualificadas em parte: F04/F09/F11/F12 rejeitadas; F02+F03 fundidas; várias outras permanecem apenas como parciais. Não concluir que a red team é prova de falha sem verificação.

## Limites desta análise

Não foi feita re-leitura integral de cada catálogo massivo nem consumer census de produção. As conclusões acima se restringem a modelagem e evidência disponíveis no snapshot e às cinco sondas read-only; não comprovam correção de todas as alegações substantivas dos 10 mapas.
