# Preparo da red team sequencial v1

Status: **DONE — contexto da rodada 2 compactado; nenhuma rodada de red team foi executada.**

## Escopo desta revisão

Somente o contexto da rodada 2, o manifest de validação e este relatório foram alterados.
Rodada 1, prompts, personas, baseline, mapa e célula permaneceram inalterados.

O objetivo era reduzir o contexto da rodada 2 para no máximo aproximadamente 780.000 bytes,
evitando o limite de payload do APIM sem perder as fontes necessárias para atacar equipe e método.

## Baseline congelado

- Mapa: cópia integral com 40 arquivos; índice em
  [/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/baseline-v1/map/consolidado/index.md](/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/baseline-v1/map/consolidado/index.md).
- Célula com resultados de produção: cópia integral com 78 arquivos; entrada em
  [/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/baseline-v1/cell/00-brief.md](/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/baseline-v1/cell/00-brief.md).
- Origem do mapa: `/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/mapeamento/v1`.
- Origem da célula:
  `/tgdesenv/src/proj0/u4w7/src/itp/docs/arquitetura/production-cell-mapeamento`.
- A cópia contém a célula **e os resultados produzidos**; não é uma cópia de
  `production-cells`, que é um objeto diferente.

`diff -qr` foi executado na cópia e repetido ao final para mapa e célula. As duas comparações
não emitiram diferenças. O snapshot SHA-256 contém 118 entradas, uma por arquivo das duas
árvores copiadas. Nenhuma fonte, célula ou mapa original foi editado pelo preparo ou compactação.

## Arquivos e bytes

Tamanhos obtidos por `wc -c`.

| Arquivo | Bytes |
| --- | ---: |
| [/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/baseline-v1/metrics.json](/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/baseline-v1/metrics.json) | 10623 |
| [/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/baseline-v1/snapshot-sha256.txt](/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/baseline-v1/snapshot-sha256.txt) | 12237 |
| [/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/redteam-v1/round1-results-context.md](/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/redteam-v1/round1-results-context.md) | 849451 |
| [/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/redteam-v1/round1-prompt.md](/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/redteam-v1/round1-prompt.md) | 2792 |
| [/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/redteam-v1/round2-cell-context-base.md](/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/redteam-v1/round2-cell-context-base.md) | 752983 |
| [/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/redteam-v1/round2-prompt.md](/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/redteam-v1/round2-prompt.md) | 3075 |
| [/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/redteam-v1/persona-documental.md](/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/redteam-v1/persona-documental.md) | 717 |
| [/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/redteam-v1/persona-conceitual.md](/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/redteam-v1/persona-conceitual.md) | 615 |
| [/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/package-validation.json](/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/package-validation.json) | 40804 |
| [/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/preparo.md](/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/preparo.md) | 000000008777 |

A rodada 1 permanece com 849.451 bytes. A rodada 2 passou de 1.106.152 para
**752.983 bytes**, ficando 27.017 bytes abaixo do teto de 780.000 bytes.

## Contagens verificadas do snapshot imutável

| Magnitude | Valor |
| --- | ---: |
| Mapas estruturados / guias completos | 10 / 10 |
| Identidades elegíveis cobertas | 10 / 10 |
| Citações resolvidas | 2.422 / 2.422 |
| Claims verificadas | 4.460 / 4.460 |
| Public APIs | 1.755 |
| Objetos de state/ownership | 101 |
| Nodes / edges | 27 / 99 |
| Referências de evidência das arestas | 108 |
| Paths de fonte com SHA-256 registrado | 370 |
| Manifest `current` / `stale` / `pending` | 7 / 31 / 2 |
| Validator `pass` / `pending` / `fail` | 95 / 7 / 0 |
| Exit code do último validator | 4 |
| Notas blocking / high / medium / low | 0 / 0 / 0 / 0 |

As sete pendências são cinco ocorrências de `p-declared`, uma de `p-anonymity` sem forbidden
list e `d-review-findings` sem resultado. `m-determinism` está `pass`, fora das 102 linhas
de gates; o self-test registra 185 checks.

## Rodada 1 — inalterada

O contexto continua com brief/canon, inventário, dez guias completos, consolidados, grafo,
manifest, cinco resultados de domínio e último validator. Suas 26 fontes textuais integrais
foram novamente reconstruídas e comparadas byte a byte nesta validação, sem edição do contexto.

Catálogos massivos continuam como sumários derivados, contagens e amostras rotuladas. Fontes
Mermaid e SVG continuam fora do dossiê. Essas decisões anteriores não foram alteradas.

## Rodada 2 — edição compactada

A nova edição tem 76 seções de dados: **73 fontes textuais integrais, duas fontes em excertos
literais e um manifest JSON integral com whitespace compactado**.

Permanecem integrais:

- brief, sources of truth, canon, `03-artifacts.json`, gates, rubric e layout;
- seis role cards e os contratos de round record, domain result, evidence, evidence report,
  notes, notes status, owner decisions, assembly manifest e acceptance record;
- checkers de inventário e mapeamento, sensibilidade e dados efetivos das 32 perturbações;
- engine README, `assembly.py`, `check_diagrams.py`;
- open notes, três ledgers, manifest e cinco resultados finais;
- `onda-1-relatorio.md`, `onda-3-relatorio.md` e 13 relatórios de mappers/correções;
- relatórios completos de evidence-verifier, integrator e dependency-analyst;
- logs finais de mapeamento, diagramas, dependências, correções, testes e validator.

O contexto começa com um índice que dá origem e tratamento de cada seção e lista todas as
exclusões/compactações, sem substituir fatos por interpretações novas.

### Excertos literais preservados

- `validator.py`: 539 linhas originais em seis intervalos — 190–280, 2284–2336, 2620–2860,
  3727–3787, 3999–4025 e 4645–4710. Cobrem gate/layout semantics, gate-semantics padrão,
  proveniência, ledgers, domain results, freshness, contradição, pendências e exit codes.
- `perturbation_set.py`: linhas 285–336, com seleção e validação dos dados efetivos da célula.

Cada um dos sete intervalos foi comparado literalmente à fonte congelada. Linhas fora dos
intervalos são explicitamente marcadas como ausentes, não reescritas ou sumarizadas.

### Exclusões principais

- Implementação restante de `validator.py`; o validator final e seu exit record ficam integrais.
- Dados genéricos do corpus em `perturbation_set.py`; dados efetivos da célula ficam integrais.
- Seis implementações de testes. Os checkers, sensibilidade e relatórios de execução e contagens
  permanecem, mas análise linha a linha desses testes exigiria suplemento.
- Nove schemas/exemplos redundantes: contratos não prioritários de catálogo, inventário, grafo,
  canon, registry e exemplos genéricos. Os contratos prioritários continuam integrais.
- `06-gate-semantics.md` não existe no snapshot. O gap está explícito e a convenção aparece no
  excerto literal de `validator.py`; nenhum substituto foi inventado.

Revisão independente, review findings e aceite não existem no snapshot. Guias e catálogos
massivos pertencem à rodada 1 e não foram reintroduzidos. Geradores auxiliares, caches, SVGs
e logs intermediários redundantes continuam fora.

## Validação

- 73 fontes integrais da rodada 2 reconstruídas byte a byte e SHA-256 conferidos.
- Sete intervalos de excertos comparados linha a linha às fontes originais.
- Manifests compactados das duas rodadas comparados como dados JSON aos originais.
- 26 fontes integrais da rodada 1 reconstruídas novamente; bytes inalterados.
- Prioridades da rodada 2 e todos os relatórios de produção exigidos presentes.
- Rodada 2: 752.983 bytes ≤ 780.000; rodada 1: 849.451 bytes ≤ 850.000.
- Personas continuam cópias byte-idênticas das fontes reais de
  `/tgdesenv/src/proj0/u4w7/orquestra_opencode/.opencode/personas/`.

Detalhes por fonte, hashes, contagens e cortes estão em [/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/package-validation.json](/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/package-validation.json).
Nenhum dossiê foi colado no retorno e nenhuma crítica foi produzida.
