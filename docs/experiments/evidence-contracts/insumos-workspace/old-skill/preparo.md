# Preparo do snapshot OLD-SKILL

**Limitação:** congelamento estrutural concluído; nenhum experimento old/new, suíte de testes ou produção de célula foi executado. A origem Cooperatio não foi alterada.

## Destino e escopo

O destino [/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/old-skill/](/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/old-skill/) estava ausente antes da cópia. Não houve sobrescrita, merge nem necessidade de subdiretório versionado.

Raiz congelada: [/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/old-skill/cooperatio/](/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/old-skill/cooperatio/).

| Componente | Arquivos | Verificação |
| --- | ---: | --- |
| `skills/cooperatio-teamwork/` | 7 | `diff -qr`: exit 0, sem diferenças |
| `02-reflexive-application/` | 36 | `diff -qr`: exit 0, sem diferenças |
| `01-principle.md` | 1 | `cmp`: exit 0 |
| **Total copiado** | **44** | SHA-256: 44/44 OK |

Nenhum arquivo adicional foi necessário para o scaffold copiar validator, sensitivity, perturbation set e contracts. `benchmark/`, `docs/`, `instances/`, `README.md`, `CHANGELOG.md`, `LICENSE` e `VERSION` ficaram fora por não serem necessários a esse fluxo. Os testes existentes dentro das duas árvores explicitamente solicitadas foram preservados como parte delas, mas não executados.

## Proveniência

- Repositório real: [/tgdesenv/src/proj0/u4w7/src/cooperatio/](/tgdesenv/src/proj0/u4w7/src/cooperatio/).
- HEAD: `6353e5d3d27862dd8a1f297e849f5d7b836fcb94`.
- Versão declarada pela origem: `0.7.2`.
- Estado dirty da origem antes e depois: uma entrada não rastreada, `?? docs/specs/2026-11-28-evidence-contracts-design.md`.
- Todos os paths efetivamente copiados estavam limpos no Git; a entrada dirty não faz parte do snapshot.
- Não houve commit, push, publicação ou alteração de código.

Registro completo: [/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/old-skill/source-info.json](/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/old-skill/source-info.json).

## Integridade e hashes globais

Manifesto por arquivo: [/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/old-skill/snapshot-sha256.txt](/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/old-skill/snapshot-sha256.txt). Seu escopo são os 44 arquivos copiados sob `cooperatio/`; os metadados administrativos desta preparação não integram esse manifesto.

O hash global é o SHA-256 do conteúdo textual do manifesto ordenado, que também é o SHA-256 do próprio arquivo de manifesto:

`69799ba8350803a496f0b0776d2aae9f99527bd51a666b89ed1cfc2e67ef473f`

| Componente | SHA-256 global determinístico |
| --- | --- |
| `skills/cooperatio-teamwork/` | `1c155089dd460ce3513d3a8b9a15f8fec5ef431419813bca22f0073c8658227d` |
| `02-reflexive-application/` | `945c0a0ac8ba3e4f0ac830d866f3760281051596d36f08527d0c1018a3495540` |
| `01-principle.md` | `0f9d3a3b44eb6fc0052fae635d78ab21f7b0478f7a85cfdbadf00338190fd337` |

A verificação com `sha256sum -c` terminou com 44/44 arquivos OK. Resultado bruto: [/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/old-skill/sha256-check.txt](/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/old-skill/sha256-check.txt).

## Execução estrutural mínima

- `scaffold.py --help`, com `python3 -B`: exit 0; saída em [/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/old-skill/scaffold-help.txt](/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/old-skill/scaffold-help.txt).
- Importação isolada do scaffold congelado: `CORPUS_APPLICATION` resolveu para [/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/old-skill/cooperatio/02-reflexive-application/](/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/old-skill/cooperatio/02-reflexive-application/), dentro do snapshot.
- Os 7 itens de `CORPUS_COPIES` existem, permanecem dentro do snapshot e são legíveis como UTF-8: `validator.py`, `sensitivity.py`, `perturbation_set.py` e quatro schemas.
- Quatro referências documentais `../../...`, incluindo cânone, experimentos e princípio, resolveram dentro do snapshot.
- `validator.py` e `sensitivity.py` compilaram em memória via `compile()`; nenhum `__pycache__` foi criado.
- Nenhuma célula de produção foi criada e nenhum experimento foi executado.

Evidência estruturada: [/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/old-skill/structural-check.json](/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/old-skill/structural-check.json).

## Autocontenção e gaps

**A skill está autocontida para a avaliação old/new do scaffold e dos instrumentos copiados.** Os caminhos `../../02-reflexive-application/` e `../../01-principle.md` funcionam sem consultar a origem, e os sete insumos exigidos por `CORPUS_COPIES` estão presentes.

Gaps deliberados:

- não é um clone do repositório nem contém documentação, benchmarks, instâncias ou diretórios de teste externos às árvores solicitadas;
- não incorpora o baseline v1, suas 118 evidências ou as fixtures do futuro experimento;
- não executa a suíte e não estabelece resultados comportamentais além da descoberta estrutural e da legibilidade/compilação mínima dos instrumentos;
- a avaliação experimental ainda precisa trazer seus fixtures, answer keys e baseline separadamente, como previsto na especificação.
