# Fluxo Clent nº 5 (oferta + cupom 15 dias após a entrega): por que só 3 clientes

Análise de 08/12/2026 (daniel). Fonte: MCP Clent (listar_fluxos, detalhar_fluxo, desempenho_fluxo, listar_pedidos, pedidos_por_situacao, cesta_de_compras, recompra). Desenho original: `analises/2026-11-30_fluxo-oferta-pos-entrega.md`.

## Situação em 08/12
- Ligado em 01/12 00h16, versão 5. Configuração gravada certa: reentrada 30 dias, prefixo VOLTA, oferta automática 60 dias, cupom 10% (15 dias), modelo `mcp_oferta_pos_entrega_cupom` aprovado, foto da oferta no cabeçalho, grupo de controle 10%, 9h–20h.
- **Entradas: 3. As 3 estão no passo "esperar 15 dias".** Nenhuma mensagem enviada, nenhum cupom criado, nenhum erro.
- No mesmo período o site teve ~90 pedidos pagos/dia (3.464 de 01/11 a 08/12). Pedidos de novembro já deveriam estar sendo entregues às centenas desde 01/12.

## Causa
1. **O gatilho "Pedido entregue" quase nunca dispara.** Ele depende de a Bagy marcar o pedido como entregue. Numa amostra de 100 pedidos pagos de 10–11/11 (um mês atrás), todos estão com situação `open` ou `archived` na Bagy — nenhum chega ao Clent como entregue. O status de entrega não volta da transportadora/Bling para a Bagy (ou volta só para poucos pedidos). Os 3 que entraram são exceção.
   - Prova de que o Clent recebe os outros eventos: o fluxo de Pix pendente (gatilho de pagamento) teve 20 entradas quando estava ligado.
2. **Mesmo corrigindo, ninguém recebe antes de ~16/12**: são 15 dias de espera depois do gatilho, e o fluxo não pega pedidos antigos (só eventos depois de ligado).

## Correção proposta (não aplicada — precisa do OK)
Usar o desenho do modelo pronto do Clent "Compre junto depois da entrega", que já prevê isso:
- Gatilho: **Pedido pago** (esse dispara sempre).
- Passo 1: **esperar até o pedido ser entregue, no máximo 10 dias** (`esperar modo entregue, max_dias 10`): se a Bagy marcar entregue, segue na hora; se não, segue no 10º dia (prazo típico de entrega).
- Passo 2: esperar 15 dias (ou 12, para cair nos primeiros 30 dias — ver recompra abaixo).
- Resto igual (não comprou → oferta → cupom → WhatsApp).
- A confirmar com o Clent: se o "esperar entregue" com prazo segue pelo caminho normal quando o prazo vence.
- Volume esperado: ~2.000 mensagens/mês (≈ 2.700 pedidos − reentrada 30 dias − controle 10% − quem recomprou). Conferir o custo das mensagens de marketing da Meta antes.
- Em paralelo: ver com a Bagy/Bling se dá para a situação "entregue" voltar para a loja (serve também a pós-venda e avaliações).

## Recompra (base inteira do site)
- 52.477 clientes; **15,6% compraram de novo** (8.212), e elas fazem 33,6% do faturamento.
- Dias até a 2ª compra: **29,8% em até 30 dias**, 14,7% em 31–60, 8,9% em 61–90, 17,8% em 91–180, 28,8% depois de 180.
- Leitura: a janela boa é cedo. 15 dias após a entrega ≈ 22–25 dias após a compra: está bem posicionado. Há um segundo pico depois de 90–180 dias que nenhum fluxo cobre hoje.

## Comprou X, também comprou Y (180 dias, pedidos pagos do site)
| Comprou | Também levou | Pedidos juntos | % | Lift |
|---|---|---|---|---|
| Regata alcinha poliamida | Blusa de tule gola alta | 75 | 33% de quem compra a regata | 7,0 |
| Regata cavada americana viscose | Regata decote quadrado alça larga | 17 | 22% | 17,0 |
| Segunda pele gola V manga comprida | Blusa decote quadrado manga longa | 16 | 18% (e 16% no sentido inverso) | 26,0 |
| Regata decote quadrado | Regata decote V poliamida | 22 | 12% / 16% | 12,5 |
| Regata decote V poliamida | Regata alcinha poliamida | 18 | 13% | 8,5 |
| Pantalona moletinho mesclado | Pantalona com bolsos e elástico | 19 | 18% | 2,1 |
| Kit 2 alcinha poliamida | Blusa de tule gola alta | 20 | 14% | 2,9 |
| Cacharrel térmica pelúciada | Calça couro PU forrada | 25 | 14% | 2,3 |
| Kit 2 regatas decote quadrado | Kit 2 blusas manga 3/4 | 28 | 9% | 1,2 |

(Lift > 1 = saem juntos mais que o acaso.) Três famílias fortes:
- **Regatas básicas** (alcinha, decote V, decote quadrado, cavada): quem leva uma leva outra — combina com a landing "Monte seu kit regatas" (leve 5, pague 4).
- **Tule + regata por baixo**: a tule pede a regata alcinha (segunda pele).
- **Inverno** (segunda pele, cacharrel, calça PU, decote quadrado manga longa): forte, mas fora de estação em dezembro.

## Fluxos por produto (sugestão, em ordem)
1. **Corrigir o gatilho do nº 5** (acima). É o que destrava tudo.
2. **Ramos por produto dentro do nº 5** (condição "Produtos do pedido"), oferta fixa em vez de automática:
   - comprou regata (qualquer das 4) → landing Monte seu kit regatas / regata que ela não levou;
   - comprou blusa de tule → regata alcinha poliamida ("a regata que vai por baixo");
   - resto → oferta automática como hoje.
   Dá para fazer como teste A/B (oferta fixa × automática) para medir.
3. **Lembrete 2 dias antes de o cupom vencer** (condição cupom não usado) — precisa de um 2º modelo na Meta.
4. **Reativação 90 dias** (modelo pronto do Clent): cobre o pico de 91–180 dias; hoje nenhum fluxo de reativação está ligado.
5. Inverno (segunda pele, cacharrel, PU): guardar para abril/maio.

Hoje só 1 fluxo está ligado (o nº 5); Pix pendente (fluxo) está desligado, com a automação antiga ligada. Avisos de pedido pago/enviado estão desligados.
