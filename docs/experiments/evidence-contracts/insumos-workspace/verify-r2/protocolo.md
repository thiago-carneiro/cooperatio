# Protocolo de verificação — red team, rodada 2

Data: 2026-11-28. Escopo: snapshot `baseline-v1/cell`, sem alteração de baseline ou fontes.

## Perguntas falsificáveis e critérios

1. CR1: os três componentes executam a mesma implementação de hash? Para bytes UTF-8 com BOM/CRLF e bytes Latin-1 inválidos em UTF-8, cada caminho importável produz o mesmo digest ou falha? Confirmar somente por inspeção integral das funções e execução; prosa não basta.
2. IM1: `measure_coverage` aceita target `excluded-by-owner` sem decisão `decided` e sem `covers`? Separar o controle sem exclusões e `production-exclusions: open`. Veredito conforme o código executado e o contrato documentado; avaliar separadamente se o bloqueio proposto é necessário ou excessivo.
3. IM3: localizar `CUSTOM_EVIDENCE` e seus inputs; verificar path real, declaração em artefatos/layout/domain inputs, hash, existência e reconciliação por schema. Distinguir presença/hash de cobertura semântica.
4. IM4: reproduzir a pendência e localizar sua origem: path, campo `proposed` ou promoção. Não usar `p-declared` como sinônimo de outra falha.
5. CR2: ler o schema integral de magnitude e executar o contraditor em reordenações controladas. Confirmar se extrai primeiro número ou entidades nomeadas; comparar mudança mínima retrocompatível com array de medições nomeadas.
6. IM2: inventariar exatamente as perturbações padrão por categoria, verificar execução de d-checkers e separar claims explícitos de inferência. Propor o menor gate que exija mutantes de domínio por d-checker.

## Controles e evidência

- Controle de hash: SHA-256 independente sobre bytes conhecidos, incluindo digest esperado calculado sem os componentes auditados.
- Fixtures em `/tgdesenv/src/proj0/u4w7/home2/tmp/cooperatio-melhoria/verify-r2/`; comandos e saídas brutas preservados no mesmo diretório.
- Classificação: `confirmada` = alegação central reproduzida; `parcial` = só parte ou com alcance menor; `refutada` = comportamento contrário; `não estabelecida` = evidência insuficiente.
- Fechamento: cada item recebe `Aceitar`, `Parcial` ou `Rejeitar`, escopo recomendado e limites de cobertura. Nenhuma passagem de teste será promovida a garantia fora do cenário medido.
