# Checker de mapeamento — plano iterativo

## L0 — Escopo

Medir `d-citation-resolution`, `d-schema-validation` e a cobertura final dos dez
mapas. Não alterar mapas, checkouts, canon, contratos nem resultados de outros
papéis. Consolidar o evidence report e roteiar defeitos em notas agregadas.

## L1 — Modelo conceitual

- Evidence: id, checkout, project root, `path:line`, símbolo e procedência HEAD
  ou working tree. HEAD nunca é lido da working tree.
- Claim: objeto estrutural com `evidence_refs`; referência desconhecida ou lista
  vazia impede verificação.
- Coverage: project identities elegíveis, exclusões automáticas e mapas reais.
- Document relation: ids de módulos, APIs e objetos compartilhados entre mapas e
  projeções globais.
- Result: magnitude, limite, veredito e hashes de todos os artefatos medidos.

## L2 — Decomposição

1. Leitura fechada de JSON, schemas e catálogos Markdown/auxiliares.
2. `SourceReader` com identidade e HEAD verificados, cache e resolução por
   `git show`; exceção working-tree somente por id declarado.
3. Checks de citações, claims, schemas, relações e cobertura.
4. Emissão atômica do evidence report, snapshots de fonte, domain results e
   notas agregadas por artefato/biblioteca.
5. Testes de aceite, linha/símbolo inválidos, referência desconhecida, schema,
   cobertura e HEAD errado/working tree contaminada.

## L3 — Contratos operacionais

- JSON inválido ou evidência ilegível aumenta falhas; nunca vira zero medido.
- Todo id usado precisa estar no catálogo e todo catálogo precisa ser alcançável
  pelo mapa/inventário correspondente.
- O HEAD atual precisa coincidir com o HEAD registrado; divergência é stale,
  mesmo que o objeto antigo ainda exista no banco Git.
- Resultados `fail` conservam magnitude e inputs; `tool-failure` fica restrito à
  impossibilidade de executar o instrumento.
- Notas são agregadas para não duplicar milhares de ocorrências do mesmo defeito.

## L4 — Execução

Implementar o checker e testes nesta pasta, rodar pytest e enforcer, executar o
checker real sem opção de escrita nos checkouts, validar os JSON produzidos e
registrar comandos/exit codes no relatório externo da sessão.

## Revisão L4 #1 — Baseline integrado

- Incluir os `evidence_refs` do grafo e do consolidado na mesma gate de citações,
  sem emitir nem reescrever `d-dependency-evidence`.
- Resolver os 32 registros adicionais do dependency analyst em HEAD; providers TG
  externos têm raízes up21 explícitas e `safe.directory` é passado por comando,
  sem alterar configuração ou checkout.
- Ignorar somente prosa de namespace (`evidence:...:*`), não ids completos.
- Manifest: entradas stale/pending e hashes divergentes ficam visíveis no resumo
  como drift de integração, sem convertê-los em campo desconhecido de schema.
- O modo de emissão não reescreve `open-notes.json`; o fechamento de `notes:1`
  é uma operação independente, idempotente e estritamente append-only.
