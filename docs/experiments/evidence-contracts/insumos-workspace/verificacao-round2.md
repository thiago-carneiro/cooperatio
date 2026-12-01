# Verificação read-only — red team, rodada 2

Status: **DONE**. Nenhum baseline, fonte, checkout ou artefato de produção foi alterado.
Todas as fixtures e saídas novas ficaram sob o diretório autorizado de verificação.

## Síntese executiva

| ID | Classe da alegação | Veredito para virar requisito | Escopo recomendado |
| --- | --- | --- | --- |
| CR1 | **confirmada** | **Aceitar** | cell v2 |
| CR2 | **confirmada** | **Aceitar** | core Cooperatio |
| IM1 | **confirmada** no núcleo | **Parcial**: excluir o bloqueio universal de decisão `open` | cell v2 |
| IM2 | **parcial** | **Parcial**: falta sensibilidade de domínio, mas não há claim de cobertura | cell v2 |
| IM3 | **parcial** | **Parcial**: há handoff lateral, porém também hash e verificação | cell v2 |
| IM4 | **refutada** quanto à causa atribuída | **Rejeitar como formulado**; substituir pela falha de glob externo | core Cooperatio |

`confirmada`/`parcial`/`refutada` acima são os rótulos factuais pedidos. Fatos de execução
foram obtidos por script (`script_verified`); recomendações de desenho são inferências delimitadas.
Nenhum item ficou como `não estabelecida`; os limites fora dos cenários são declarados no fechamento.

## Método e evidência preservada

- Protocolo anterior às sondas:
  [/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/verify-r2/protocolo.md](/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/verify-r2/protocolo.md).
- Sonda principal, executada com Python 3.12.1 e `exit=0`:
  [/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/verify-r2/verify_round2.py](/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/verify-r2/verify_round2.py),
  [log](/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/verify-r2/run.log),
  [resultados brutos](/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/verify-r2/results.json).
- Sonda das 370 fontes registradas, também `exit=0`:
  [/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/verify-r2/corpus_hash_probe.py](/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/verify-r2/corpus_hash_probe.py),
  [resultados brutos](/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/verify-r2/corpus-hashes.json).
- Enforcer nas duas sondas (`FUNC-01,NAME-01,IMPORT-01,DIP-01`): zero violações.
- Integridade final do baseline: `sha256sum -c` verificou **118/118** arquivos, zero falhas:
  [/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/verify-r2/baseline-check.log](/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/verify-r2/baseline-check.log).

Comandos reproduzíveis, sem escrita fora da área autorizada:

```bash
/u/u4w7/.venv/bin/python -B /tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/verify-r2/verify_round2.py
/u/u4w7/.venv/bin/python -B /tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/verify-r2/corpus_hash_probe.py
```

## CR1 — hashes: divergência real, mas o assembly está alinhado

### Evidência

As três funções são implementações separadas, sem identidade de função ou import compartilhado:

- `content_digest`: UTF-8 sem BOM, newlines normalizados e **bytes crus** se UTF-8 falha
  ([validator.py:2792-2801](/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/baseline-v1/cell/08-validator/validator.py)).
- `source_digest`: fallback Latin-1 seguido de nova codificação UTF-8
  ([check_mapping.py:256-266](/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/baseline-v1/cell/08-validator/check_mapping.py)).
- `file_sha256`: repete a política do validator, inclusive bytes crus no fallback
  ([assembly.py:73-90](/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/baseline-v1/cell/09-engine/assembly.py)).

Os `domain-result` produzidos por `check_mapping` não usam `source_digest` para freshness:
`input_records` delega ao `content_digest` do validator
([check_mapping.py:1066-1069](/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/baseline-v1/cell/08-validator/check_mapping.py),
[check_inventory.py:336-340](/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/baseline-v1/cell/08-validator/check_inventory.py)).

| Amostra | validator | mapping | assembly |
| --- | --- | --- | --- |
| UTF-8 + BOM + CRLF/CR | `e49c81e2…0d78ee` | igual | igual |
| Latin-1 inválido em UTF-8 + CRLF/CR | `326ad655…535d` | `2077978d…f7a4` | `326ad655…535d` |

A sonda do corpus foi além da fixture: **370/370** fontes foram relidas nas revisões registradas,
**oito** eram não UTF-8 e todas as oito apresentaram digest distinto entre as duas políticas.
Houve **zero erros de leitura** e **zero divergências** entre o digest histórico do mapper e o
`source_digest` recalculado. Entre os casos estão fontes de LibEngine, ent_itp, itp-external e
sai_itp, com bytes e hashes nos
[resultados do corpus](/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/verify-r2/corpus-hashes.json).

A correção relatada pelo integrator é tecnicamente verdadeira: o freshness do assembly foi alinhado
ao validator ([integrator.md:113-130](/tgdesenv/src/proj0/u4w7/home2/tmp/mapeamento-arquitetural/integrator.md)),
e a fixture confirma essa igualdade nos dois regimes. O teste existente também cobre bytes não UTF-8
([test_assembly.py:274-276](/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/baseline-v1/cell/09-engine/test_assembly.py)).

### Decisão

**Aceitar.** A duplicação produz valores diferentes hoje; não é apenas risco futuro. O que não foi
reproduzido é um falso `stale` causado por essa diferença: domain inputs e assembly já seguem o
validator. O defeito confirmado é a coexistência de duas identidades de conteúdo em snapshots de
fonte e domain inputs, sem contrato de equivalência.

**Escopo: cell v2.** Usar uma única função/hash policy versionada para `source_digest`, manifest e
validator; manter testes BOM/CRLF/Latin-1 e reexecutar as oito fontes reais. Uma gate que apenas
recalcule o domain input com a mesma função do validator não resolve a divergência do snapshot.

## CR2 — magnitude textual: ordem altera o veredito mecânico

### Evidência

O schema aceita `magnitude` somente como string e não contém campos numéricos estruturados
([domain-result.schema.json:9-41](/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/baseline-v1/cell/05-contracts/domain-result.schema.json)).
`contradiction_hits` lê o limite inicial e utiliza `FIRST_NUMBER.search`, ou seja, o **primeiro
número**, não uma entidade nomeada
([validator.py:2821-2847](/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/baseline-v1/cell/08-validator/validator.py)).

Com `result: pass` e limite `0 unsupported edges; 0 reversed edges`, a sonda obteve:

| Magnitude | Resultado mecânico |
| --- | --- |
| `scope: 99/99 …; 0 unsupported; 0 reversed` | contradição, apesar das falhas zeradas |
| `0 unsupported; 0 reversed; scope: 99/99` | nenhuma contradição |
| `0 unsupported; 7 reversed; scope: 99/99` | nenhuma contradição; a segunda métrica não é lida |

Portanto, há tanto falso positivo por ordem textual quanto uma fronteira estreita da checagem: ela
não interpreta todas as métricas mencionadas no limite.

### Decisão

**Aceitar.** `magnitude_grammar` reduziria a ambiguidade de redação, mas ainda criaria um segundo
parser e preservaria dados textuais como contrato de máquina. Um array de medições nomeadas é mais
direto e elimina a dependência da ordem.

**Escopo: core Cooperatio.** Evoluir o contrato genérico preservando `magnitude` e `limit` para
leitura humana, com campos estruturados opcionais para compatibilidade com células antigas:

- `measurements: [{name, value, unit}]`;
- `limit_assertions: [{name, operator, value}]`.

Na presença desses campos, comparar por `name`; na ausência, manter explicitamente o comportamento
legado. Resultados novos que adotem o modo estruturado devem falhar como `tool-failure` quando a
métrica exigida estiver ausente, nunca retornar silenciosamente ao primeiro número.

## IM1 — owner exclusions: bypass confirmado; veto universal é excessivo

### Evidência executada

`measure_coverage` recebe inventário, mapas e root, mas **não recebe o ledger de owner decisions**.
Todo elegível marcado `excluded-by-owner` entra diretamente em `account`
([check_mapping.py:949-983](/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/baseline-v1/cell/08-validator/check_mapping.py)).
A presença de `owner-decisions.jsonl` entre os inputs hasheados não implica leitura semântica
([check_mapping.py:1389-1398](/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/baseline-v1/cell/08-validator/check_mapping.py)).

| Fixture | `d-coverage` | Findings |
| --- | --- | --- |
| `excluded-by-owner`, sem mapa, decision `open` | `pass` | 0 |
| Mesmo target, decision `decided`, sem `covers` correspondente | `pass` | 0 |
| Target realmente mapeado, zero exclusões, `production-exclusions: open` | `pass` | 0 |

O auxiliar `check_eligible_project` só exige que o campo seja a string `production-exclusions`;
também não valida status ou cobertura da exclusão
([check_inventory.py:217-230](/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/baseline-v1/cell/08-validator/check_inventory.py)).
Isso contradiz a regra escrita de que exclusão elegível exige decisão e referência correspondente
([06-gates.md:35-37](/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/baseline-v1/cell/06-gates.md)).

### Decisão

**Parcial.** Aceitar a correção central: um target realmente `excluded-by-owner` deve falhar sem
uma decisão final `production-exclusions: decided` que cubra explicitamente sua `library_id`.

Rejeitar a extensão proposta: **zero targets excluídos + decision `open` pode e deve continuar
`pass` em `d-coverage`**, pois todos os elegíveis estão accounted e não há exclusão aguardando
autorização. O aceite final pode exigir separadamente que o owner encerre a decisão; transformar
todo ledger `open` em veto de cobertura mediria outra coisa e bloquearia até inventários sem nenhum
pedido de exclusão.

**Escopo: cell v2.** Passar as últimas decisões por nome a `measure_coverage`, validar cada
`excluded-by-owner` e adicionar os dois casos de teste acima como comportamentos distintos.

## IM3 — handoff lateral: externo ao contrato, mas não livre de auditoria

### Evidência

O generator existe fora da célula e fora do baseline, em tmp:
[/tgdesenv/src/proj0/u4w7/home2/tmp/mapeamento-arquitetural/dependency-analyst/dependency_graph_data.py](/tgdesenv/src/proj0/u4w7/home2/tmp/mapeamento-arquitetural/dependency-analyst/dependency_graph_data.py).

- Não aparece em `03-artifacts.json`, no layout nem nos inputs do dependency-graph no manifest.
- Aparece, com path relativo e SHA-256, nos domain inputs de citation e dependency
  ([dependency-evidence.json:25-27](/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/baseline-v1/map/checks/dependency-evidence.json)).
- O validator recalcula existência e digest de domain inputs
  ([validator.py:2850-2860](/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/baseline-v1/cell/08-validator/validator.py)).
  Para **esse auxiliar**, a sonda não encontrou stale hit nem divergência de hash.
- `CUSTOM_EVIDENCE` contém **32** entradas; as 32 são usadas pelo grafo, nenhuma aparece na raiz
  `evidence_refs` dos mapas. Não existe schema de handoff.

A execução integral do freshness no snapshot relocado encontrou 68 paths internos ausentes pela
relocação, **zero hash mismatches** e nenhum problema específico do auxiliar. Esses 68 casos não
foram convertidos em prova sobre o valor histórico dos resultados.

Há verificação positiva das evidências realmente usadas: o checker importa somente entradas
referenciadas pelo grafo e depois resolve suas citações
([check_mapping.py:588-648](/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/baseline-v1/cell/08-validator/check_mapping.py)).
A ausência delas na raiz dos mapas é admitida por teste, não tratada automaticamente como defeito
([test_check_mapping.py:307-321](/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/baseline-v1/cell/08-validator/test_check_mapping.py)).

### Decisão

**Parcial.** É correto exigir contrato de handoff e reconciliação; é incorreto descrever a evidência
extra como destituída de hash, existência ou verificação. Também não foi demonstrada uma exigência
semântica de que toda evidência auxiliar pertença ao `evidence_refs` da raiz de um mapa.

**Escopo: cell v2.** Introduzir um artefato de handoff dentro do material, com cada evidência,
`library_id`/checkout e referências consumidas pelo grafo; incluí-lo como input declarado e validar
os conjuntos usados versus declarados. Não bloquear automaticamente todo `CUSTOM_EVIDENCE` ausente
da raiz do mapa: exigir atribuição e reconciliação explícitas, sem confundir os dois catálogos.

## IM4 — `p-declared`: sintoma real, causalidade da red team refutada

### Evidência executada

`check_declared_artifacts` primeiro calcula paths ausentes. Se não há ausentes, termina sem avaliar
`proposed`; o ramo `proposed, not yet produced` só ocorre **depois** de `missing` não vazio
([validator.py:3465-3489](/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/baseline-v1/cell/08-validator/validator.py)).

A sonda confirmou:

| Declaração | Arquivos reais | `resolve_patterns` | Medição |
| --- | --- | --- | --- |
| glob `../map/bibliotecas/*.map.json`, `proposed=true` | 10 mapas | vazio | pending |
| literal existente, `proposed=true` | 1 API catalog | path encontrado | nenhuma pendência |
| literal inexistente, `proposed=true` | 0 | vazio | pending |

A causa é específica: `resolve_patterns` trata **todo** path começado por `../` como literal e não
expande wildcard, mesmo quando contém `*.map.json`
([validator.py:2309-2322](/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/baseline-v1/cell/08-validator/validator.py)).
Assim, os mapas e guias pendentes no relatório final decorrem de path não resolvido, não de ausência
de promoção e não de uma regra que ignore a existência de arquivos `proposed`.

### Decisão

**Rejeitar como formulado.** O literal `not yet produced` é enganoso e o sintoma existe, mas a
explicação “`proposed` é pendente independentemente da existência” é falsa. Não há evidência de que
separar `p-declared-existence` de `p-proposed-accepted` resolva este caso.

**Escopo: core Cooperatio.** Corrigir a expansão segura de globs fora da pasta, mantendo contenção
contra escapes, e testar literal/glob externos existentes e ausentes. Depois disso, decidir
separadamente se a apresentação de aceite de `proposed` merece outra medição; não misturar o bug de
resolução com a máquina de promoção.

## IM2 — sensibilidade: 32 mutantes documentais, zero de domínio

### Inventário atual

Todos os dados estão em
[/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/baseline-v1/cell/08-validator/perturbations.json](/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/baseline-v1/cell/08-validator/perturbations.json).

| Gate/categoria | Qtde. | Perturbações |
| --- | ---: | --- |
| `p-terms` | 2 | forbidden-word inserted; engine-forbidden-word inserted |
| `p-anonymity` | 1 | absolute-path inserted |
| `p-form` | 8 | html-comment inserted; inventory/mapper/dependency/verifier/integrator/reviewer-html; engine-html |
| `p-efficacy-mark` | 1 | unbacked-efficacy inserted |
| `p-canon-link` | 7 | brief-canon-link; inventory/mapper/dependency/verifier/integrator/reviewer-canon broken |
| `p-card` | 6 | inventory/mapper/dependency/verifier/integrator/reviewer-decides deleted |
| `p-references` | 2 | missing-command-path inserted; gate-map-divergence inserted |
| `p-limit` | 1 | unjustified-limit inserted |
| `p-contract-shape` | 1 | schema-version broken |
| `p-declared` | 1 | artifact-ownership duplicated |
| `p-frozen-rubric` | 1 | rubric-changed after-freeze |
| `p-notes` | 1 | untracked-note-state inserted |
| **Total** | **32** | **0 entradas `d-*`** |

Por natureza da mutação: 2 termos proibidos, 1 path absoluto, 8 HTML, 1 eficácia, 7 links, 6 cards,
2 referências/grafo, 1 limite, 1 schema, 1 ownership, 1 rubrica e 1 estado de nota.

`sensitivity.check_gates` rejeita explicitamente uma perturbação `d-coverage` como tool failure e
informa que sensibilidade de domínio pertence ao código da célula
([sensitivity.py:79-95](/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/baseline-v1/cell/08-validator/sensitivity.py)).
A sonda confirmou essa exceção. O runner chama o validator sobre documentos; não executa
`check_mapping`, `check_diagrams` ou outro d-checker para recalcular domínio.

Os documentos não prometem cobertura de domínio. Pelo contrário, declaram mutantes planejados,
ausência de cobertura e bloqueio para a parada
([06-gates.md:29-57](/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/baseline-v1/cell/06-gates.md)).
Assim, “`p-sensitivity: pass` cobre domínio” é leitura excessiva; “as 32 provam defeitos semânticos”
também está fora do escopo. No escopo documental medido, 32/32 foram capturadas, portanto não são
tautológicas.

### Decisão

**Parcial.** Aceitar a pendência técnica de mutantes de domínio, já reconhecida pela própria célula;
não aceitar uma alegação de que o documento atual afirme cobertura que ele expressamente nega.

**Escopo: cell v2.** O menor mecanismo executável é um `domain-sensitivity.json` produzido pelos
checkers, sem forçar mutantes de dados reais no formato textual de `perturbations.json`:

1. uma entrada obrigatória para cada gate `d-*` declarada;
2. cada entrada identifica mutante, checker/comando, defeito esperado, resultado observado `fail` e
   hashes dos inputs/evidências;
3. o aceite final falha se alguma gate não tiver pelo menos um mutante **executado e capturado**;
4. os testes do checker demonstram que o baseline válido passa antes da mutação.

Para esta célula, os primeiros casos devem cobrir exclusão sem owner decision, magnitude/limite,
citação com símbolo ausente, aresta sem evidência/direção invertida e diagrama sem nó.

## Limites desta verificação

- As sondas estabelecem comportamento mecânico no snapshot e nos cenários executados; não medem
  completude semântica das dependências, qualidade arquitetural ou independência de revisão.
- A presença e o freshness do generator foram medidos no estado atual byte a byte. Não houve prova
  de falsidade dos resultados históricos nem de falso `stale` causado por CR1.
- As recomendações de schema/gates são propostas, não implementações. Nenhum arquivo de contrato ou
  código de produção foi modificado.
