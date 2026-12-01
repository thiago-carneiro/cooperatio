# Lessons: mapeamento profundo de arquitetura

Canon: [02-canon.json](02-canon.json)

Nenhuma rodada de produção ou revisão foi executada. Novas ocorrências entram aqui somente appended, com o defeito observado, a causa e a regra de código, contrato ou gate que o passa a impedir.

## Design notes

- A deduplicação usa project identity e não apenas o sufixo do diretório, porque checkouts distintos podem compartilhar o commit-raiz sem serem nomeados como worktree.
- Resultados `d-*` não são simulados: enquanto o mapeamento não existe, seus resultados permanecem pendentes.
- Revisor S/high em sessão separada é descrito como separação fraca; a família externa permanece uma decisão do owner.
