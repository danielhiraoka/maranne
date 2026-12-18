# Cupom × Monte seu kit (site Bagy) — 15/12/2026

Fonte: API da Bagy (pedidos pagos ou aguardando, 30/11 a 15/12 13h), só número do pedido, itens e descontos. Script: `analises/dados/cupom_x_monte_seu_kit.py` (só leitura, ~35 s); detalhe em `analises/dados/cupom_x_monte_seu_kit_2026-12-15.json`.

Na Bagy cupom e promoção não somam: com cupom no carrinho, a promoção sai. O pedido guarda o tipo do desconto (`coupon` ou `buy_and_get`), então dá para medir pedido a pedido.

| Kit | Pedidos com peças p/ promoção | Com a promoção | Com cupom no lugar | Efeito para a cliente |
|---|---|---|---|---|
| Camisetas gola V 5926631 (leve 5 pague 4, desde 02/12) | 230 | 178 | **51 (22%)** | pagou **R$ 724,51 a mais** (R$ 14,95 por kit: perde 29,90, ganha 14,95) |
| Blusas manga 3/4 8405336 (3 por 109,90, desde 07/12) | 23 | 11 | 12 (52%) | com cupom pagou R$ 2,17 **a menos** — porque a promoção está errada (abaixo) |
| Regatas decote quadrado 8008496 | — | — | — | promoção e landing ainda não criadas |

Última semana (08–15/12): camiseta 30 de 132 com cupom (23%) — ritmo de ~4 por dia, sem melhora.

## Problema 2: promoção da blusa 3/4 errada
A promoção "Kit 3 blusas manga 3/4" está como **valor fixo R$ 3,27** (por pedido). A landing promete 3 por **R$ 109,90 (economize R$ 9,80)**, mas o carrinho cobra **R$ 116,43**. 11 pedidos pagaram R$ 6,53 a mais que o prometido (R$ 71,83). Correção: desconto de R$ 9,80 por kit de 3 (ou R$ 3,27 por peça, se a Bagy aplicar por item) e testar no carrinho = 109,90.

## Leitura
- O BEMVINDAMRN é de 1º pedido: quem cai nisso é cliente nova, na primeira compra.
- Não é perda de faturamento (a cliente paga mais), é risco de experiência: preço diferente do anúncio, reclamação, chargeback, avaliação.

## Monitorar é leve
O script só lê pedidos pela API, fora do site — não muda nada na experiência de compra. Pode rodar 1×/dia ou 1×/semana (agendado) e avisar quando aparecer pedido com cupom no lugar da promoção.
