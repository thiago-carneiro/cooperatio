# Revisão independente D/high — recomendação técnica P8

Canon: [02-canon.json](../../../production-cell-mapeamento-v2/02-canon.json)

## Identidade, proveniência e limites da materialização

- **Revisor independente:** `orquestra-reviewer-deepseek-v4-pro-high`.
- **Rota e esforço:** `hub-text/deepseek-v4-pro#high`, revisão D/high executada em sessão separada, somente leitura e sem participação na produção.
- **Fonte do veredito:** `review.json` da onda 7. O orquestrador persistiu o conteúdo em substância a partir da revisão inline porque o revisor não tinha permissão de escrita.
- **Rubrica congelada:** `07-rubric.md`, sha256 `f5b50d2dcce5bbf2a25c6fae43a166778da0f68f97f6ee860342c91142119c5f`; `rubric_author: producer`.
- **Relação do revisor:** `reviewer_relation: independent non-producer, separate read-only session`; `family/effort: D/high`.

Esta materialização atende somente ao F7 de embalagem. Ela não é uma segunda revisão, não atribui ao empacotador o papel de revisor independente e não altera o veredito registrado. A redação preserva os fatos e os limites da fonte; campos não registrados permanecem desconhecidos.

## Veredito e recomendação

**Veredito da revisão independente: `approved`. Recomendação técnica para P8: `GO`.**

O revisor concluiu que F1 foi refutado por evidência direta, F2 e F3 foram efetivamente fechados, os invariantes e as cinco execuções atuais foram verificados independentemente e não restam achados `CRITICAL` ou `IMPORTANT` sem resolução. F6 e F7 permanecem classificados como `SUGGESTION` na taxonomia da revisão.

Esse `GO` é uma recomendação técnica para P8, não `A4_allowed`, não aceite do owner e não validação do pacote Cooperatio. O antigo `NO-GO` da onda 5 e o veredito histórico bloqueado não foram substituídos.

### Scores da rubrica

A fonte estruturada da onda 7 não persistiu scores individuais D1–D7. Eles permanecem **`unknown`**: esta materialização não inventa valores inteiros nem deriva um veredito mecânico de aceite a partir do `GO` técnico.

| Dimensão | Score persistido | Evidência independente registrada |
| --- | --- | --- |
| D1 Evidência e verificabilidade | `unknown` | 183/183 citações; 16 schemas válidos; zero fallback externo no replay |
| D2 Cobertura e deduplicação | `unknown` | 10/10 elegíveis cobertos; observação anterior 1/1 e recálculo 5/5 separados do histórico |
| D3 Dependências e direção | `unknown` | Evidência própria de dependência preservada; zero aresta falsa `pyitp` → `itp` |
| D4 Clareza e canon | `unknown` | Rubrica, answer-key e veredito histórico preservados por sha256 |
| D5 Consistência interna | `unknown` | Mapper 34/34; digest 370/370, incluindo 8/8 non-UTF-8; APIs 78 HEAD + 0 working |
| D6 Acoplamento e diagramas | `unknown` | Diagrama verificado por evidência própria, fora do escopo do replay |
| D7 Revisão e reprodução | `unknown` | Revisor não produtor; cinco runs atuais; 76 testes; 18 arquivos enforcer-clean |

## Achados e disposições

| Finding | Severidade na revisão | Disposição independente | Evidência e fronteira |
| --- | --- | --- | --- |
| F1 | anteriormente `CRITICAL` | **REFUTED** | Os três auxiliares working já estavam registrados por sha256 com `origin_equals_frozen=true`. `unique_source_blobs=69` conta somente `kind=source` e exclui instrumentos. As sondas de drift em `domain_mutations.py` e `check_mapping.py` retornam exit 2, `commands=[]` e `bundle byte count differs` antes da execução. O revisor retirou a conflação entre contadores de fontes e manifesto. |
| F2 | anteriormente `IMPORTANT` | **CLOSED** | `scoped-replay-coverage.json` declara executadas citation/coverage/schema e não executadas dependency/diagram/review. A comparação canônica corrigida contém a mesma cláusula de escopo. |
| F3 | anteriormente `IMPORTANT` | **CLOSED** | O resultado separa observação anterior 1/1, recálculo atual 5/5 e piloto histórico 0/5. As cinco runs `s2-r01-new` a `s2-r05-new` têm oito PIDs distintos cada, 40 no total, `run_pass=true`, `prediction_failures.P8=[]` e `inputs_unchanged=true`, com 16/16 mutantes de domínio por run. |
| F6 | `SUGGESTION` | recomendação de embalagem preservada | Dependency, diagram e review continuam fora do replay. Seus artefatos próprios devem ser consumidos sem alegar que foram replayed. |
| F7 | `SUGGESTION` | pendente na fonte; materialização operacional executada aqui | Os artefatos `revisao/independente.md` e `checks/review-findings.json` eram os dois pendings do manifesto de entrada. A criação destes artefatos fecha o trabalho de embalagem, sem criar uma nova adjudicação do revisor. |

Não há finding `CRITICAL` ou `IMPORTANT` aberto na revisão materializada.

## Verified and correct

O revisor registrou como verificados independentemente:

- o bloqueio de drift por sha256 antes da execução e a distinção entre blobs de fonte e instrumentos;
- o escopo explícito das três gates de replay no resultado, na cobertura e na comparação;
- as cinco runs atuais, com 40 PIDs distintos, sem flags P8 e com inputs inalterados;
- replay com exit 0, 6.317 payloads, 183/183 citações, 10/10 cobertura, 16 schemas e `external_fallback_detected=false`;
- 16/16 mutantes por run e 6/6 gates cobertas pelas evidências próprias;
- mapper 34/34, digest 370/370 incluindo 8/8 non-UTF-8, APIs 78 HEAD + 0 working e zero aresta falsa `pyitp` → `itp`;
- preservação do answer-key `842fdeb37aa9beacebeb1193d1bebaf251f0f8237ebc086806f5c8543bb68122`, do veredito histórico `fb92ba088da7434efa62b33e0cf79485cbceaba5141fe2dc4d0a103a07b2cd76` e da rubrica `f5b50d2dcce5bbf2a25c6fae43a166778da0f68f97f6ee860342c91142119c5f`;
- 76 testes aprovados com exit 0 e 18 arquivos Python sem violações no enforcer;
- congelamento por sha256 de `test_check_mapping.py`, `test_audit_bundle.py` e `test_replay.py`.

## P8: três evidências separadas

| Evidência | Resultado | Significado preservado |
| --- | --- | --- |
| Piloto histórico, cenário 2, arm new | **0/5**, `status=blocked`, `A4_allowed=false` | Resultado histórico mantido verbatim; não é reescrito pelo trabalho atual |
| Observação atual anterior | **1/1** | Uma observação de candidato atual, não um recálculo de cinco runs |
| Recálculo atual, cenário 2, arm new | **5/5** | Cinco novas repetições com flags P8 vazias; sem old-arm e sem cenário 1 |

O recálculo atual não produziu `final_GO_produced=true` por si só e não substituiu o veredito histórico. O `GO` acima é exclusivamente a recomendação da revisão independente posterior.

## Escopo do replay e evidência canônica

O replay executou somente `d-citation-resolution`, `d-coverage` e `d-schema-validation`. A equivalência semântica cobre somente os campos do mapping-summary dessas três gates, com normalização apenas de `coverage.mapping_root` e zero `false_current_mismatches` nas duas direções.

`d-dependency-evidence`, `d-diagram-consistency` e `d-review-findings` **não foram executadas no replay**. Elas continuam cobertas por artefatos e execuções próprios; nenhuma é marcada neste documento como replayed. O manifesto de entrada da revisão tinha 68 artefatos `current`, zero `stale` e os dois `pending` de revisão tratados pelo F7.

## Not verified e fronteira do owner

- Scores D1–D7 individuais não foram persistidos na fonte e permanecem `unknown`.
- O replay não cobre checkouts completos nem arquivos não citados.
- Old-arm e cenário 1 estão fora do recálculo atual.
- A validação do pacote Cooperatio não pertence a esta recomendação.
- **Owner acceptance não foi declarado.** Não existe nesta fonte aceite do usuário, `acceptance-record` ou alteração legítima de `A4_allowed`.

## Out of scope

Comparação v1×v2, atualização do pacote Cooperatio, integração, commit e push não pertencem a esta materialização. Nenhuma produção, mutante, replay ou revisão D/high foi repetido para criar este documento.

## Notes as JSON

```text
[]
```

Não há nota `high` ou `blocking` aberta. F6 e F7 são sugestões de embalagem e não exigem cobertura de owner sob `d-review-findings`.
