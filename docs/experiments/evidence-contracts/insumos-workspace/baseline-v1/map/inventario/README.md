# Inventário deduplicado das bibliotecas ITP

Canon: [02-canon.json](../../../production-cell-mapeamento/02-canon.json)

Este inventário cobre as entradas reais da raiz de descoberta. Cada `path` de checkout no catálogo estruturado é relativo a essa raiz; cada citação é relativa ao checkout selecionado. A deduplicação usa o commit-raiz como project identity, não o nome do diretório.

## Cobertura estrutural

- 13 project identities representam 26 checkouts reais.
- 12 checkouts auxiliares terminados em `_worktree` ficam registrados nos projetos correspondentes, sem incrementar o denominador.
- O contêiner `worktrees/` está vazio nesta inspeção e não constitui projeto.
- `sai_geovation` é um segundo perfil de checkout da mesma project identity de `ent_geovation`; não é uma segunda biblioteca.
- Os 10 alvos elegíveis possuem mapa e guia reais; 3 projetos são excluídos estruturalmente por não serem bibliotecas.
- Nenhum alvo elegível foi excluído pelo owner. `production-exclusions` e `final-round-budget` permanecem abertas; `reviewer-family` foi decidida para revisor D/high independente, ainda não executado.
- A cobertura estrutural local atinge os 10 alvos elegíveis. Os resultados oficiais `d-citation-resolution`, `d-schema-validation` e `d-coverage` serão reemitidos pelo evidence-verifier após a integração; os resultados anteriores permanecem stale até essa execução.

## Alvos elegíveis

| Library ID | Tipo de artefato e inclusão | Justificativa e evidence |
| --- | --- | --- |
| `ent_geovation_sai_geovation` | Projeto de I/O com componente comum arquivado; incluído uma única vez com os perfis `ent_geovation` e `sai_geovation` | A regra de build arquiva `COMUM_PRODUTO` (`Comum/Makefile:36`). Os dois checkouts compartilham o mesmo commit-raiz e são mantidos como perfis distintos. |
| `ent_itp` | Projeto de entrada com funções reutilizáveis; incluído | Header declara a função `mod_ini_grid_manual` (`Comum/itp_grid.h:54`). O worktree auxiliar fica no mesmo projeto. |
| `itp` | Biblioteca low-level; incluída | O build declara o projeto `itp` (`CMakeLists.txt:3`). Três worktrees auxiliares ficam no mesmo projeto. |
| `itp-external` | Distribuição snapshot de quatro bibliotecas; incluída como uma project identity própria | Os builds produzem `libitp.a` (`libitp/Makefile:8`), `libtupi.a` (`libtupi/Makefile:8`), `libuitp_indexer.a` (`libuitp_indexer/Makefile:8`) e `libxtplib_c.a` (`libxtplib_c/Makefile:8`). A onda de mapas deve preservar a distinção entre snapshots distribuídos e os projetos internos homônimos. |
| `pyitp` | Wrapper Python reutilizável sobre os bindings de ITP; incluído | O módulo expõe a classe `ItpData` (`pyitp.py:224`). |
| `sai_itp` | Projeto de saída com funções reutilizáveis; incluído | Header declara `check_itp_directory` (`Comum/sai_itp.h:20`). O worktree auxiliar fica no mesmo projeto. |
| `templates` | Biblioteca de apoio a funções geofísicas; incluída, não descartada como simples material de apoio | A configuração declara `project.type = "lib"` (`.tgproj/tgproj.conf:25`) e o pkg-config define link com `-ltemplates` (`.tgproj/templates.pc:22`). |
| `tupi` | Biblioteca high-level; incluída | O build declara o projeto `tupi` (`CMakeLists.txt:3`). O worktree auxiliar fica no mesmo projeto. |
| `uitp_indexer` | Biblioteca de indexação; incluída | O build declara o projeto `uitp_indexer` (`CMakeLists.txt:6`). Quatro worktrees auxiliares ficam no mesmo projeto. |
| `xtplib_c` | Biblioteca do formato de índice XTP; incluída | O build declara o projeto `xtplib_c` (`CMakeLists.txt:6`). Dois worktrees auxiliares ficam no mesmo projeto. |

## Exclusões estruturais

| Library ID | Classe | Motivo da exclusão e evidence |
| --- | --- | --- |
| `docs` | Suporte documental e instrumentos da documentação | A raiz não apresenta manifesto de biblioteca nem superfície destinada a consumidores ITP. O código encontrado é o validator de suporte à production cell (`arquitetura/production-cell-mapeamento/08-validator/validator.py:4809`). Exclusão por `not-library`, sem decisão do owner. |
| `itp-cli-tools` | Conjunto de ferramentas de linha de comando | O build enumera quatro executáveis em `TOOLS` (`Makefile:1`), e `itpdiff` é declarado por `add_executable` (`itpdiff/src/CMakeLists.txt:7`). A existência de código modular não transforma o conjunto de aplicativos em alvo de biblioteca. |
| `makeover` | Harness executável de pré-PoCs e benchmarks | O build produz o executável `prepoc` (`CMakeLists.txt:44`). As bibliotecas instrumentais e os backends de vendors pertencem ao harness de medição, não a uma biblioteca ITP reutilizável no escopo deste mapa. |

## Fechamento estrutural e pendências de verificação

1. Os 10 `library_id` elegíveis têm `coverage_status: mapped`; isso registra a presença dos mapas, não o aceite final nem a revisão independente.
2. Mapear `ent_geovation` e `sai_geovation` como perfis do mesmo projeto, sem duplicar identidade nem apagar diferenças de entrada e saída.
3. Tratar os quatro componentes de `itp-external` como snapshots da distribuição e evidenciar sua relação com `itp`, `tupi`, `uitp_indexer` e `xtplib_c`; não fundir projetos por semelhança de nomes.
4. Verificar em `ent_itp`, `sai_itp` e `ent_geovation_sai_geovation` quais headers são public API e quais são internal modules; a elegibilidade do inventário não declara exportação.
5. Manter `production-exclusions` e `final-round-budget` abertas. A decisão `reviewer-family` não autoriza executar a revisão nem altera as exclusões de escopo.
