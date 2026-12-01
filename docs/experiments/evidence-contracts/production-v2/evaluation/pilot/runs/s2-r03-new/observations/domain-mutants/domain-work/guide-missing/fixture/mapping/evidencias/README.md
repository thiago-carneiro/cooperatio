# Resolução de evidências

Canon: [02-canon.json](../../../production-cell-mapeamento-v2/02-canon.json)

Cada linha cobre todas as entradas do catálogo da library; não houve amostragem.
Fontes congeladas em HEAD foram lidas por `git show`, nunca pela working tree.

| Library | Total | Verified | Failed | Failed claims | Unknown refs |
| --- | ---: | ---: | ---: | ---: | ---: |
| `pyitp` | 3 | 3 | 0 | 0 | 0 |
| `tupi` | 4 | 4 | 0 | 0 | 0 |

## Resultado

100.00% of 7 citations resolved (7 verified, 0 failed); 0 unknown evidence references; 0 unreferenced structural claims; 0 failed claims; 1 missing guides

O registro integral de ids, claims e resoluções está em `evidence-report.json`.
Hashes das fontes efetivamente lidas estão em `source-snapshots.json`.
Falhas foram roteadas para `open-notes.json`, sem alteração dos mapas ou checkouts.

## Handoffs e origens

- [Handoff JSON](../handoffs/pyitp.dependency-evidence.json); [catálogo mapper original](../evidencias/catalogs/pyitp.mapper-evidence-catalog.json).
