# Ordem de corte e costura — 09/12/2026

Objetivo: sequenciar corte e costura para perder o mínimo de vendas por ruptura, priorizando curva A
sem estoque. Proposta **não aplicada** na API de produção (aguarda OK).

## Fontes e método
- **Produção:** API do Admin Emori (`.agents/producao.py recurso=tudo`, 09/12 ~16h) — `dados/2026-12-09_producao.json`.
- **Estoque real:** Bling 1 + MRN II pelo NFE DAH, por cor × tamanho, negativo = 0 — `dados/2026-12-09_estoque-real.json`.
- **Vendas em peças** (kit 2 = 2 peças, kit 5 = 5): site pelo Clent (curva ABC por unidades) + marketplaces pela Emori
  (previsão de estoque por anúncio). O Bling não dá venda por SKU em lote (listagem de pedidos sem itens), por isso
  a venda veio de Clent/Emori.
- **Velocidade:** dezembro (01–08/12) ou 80% dos 30 dias (09/11–08/12, com Black Friday), o maior.
- **Prazo de produção observado:** folhas ficam 2–4 semanas na costura (tule desde 11/11, regata desde 24/11).
  Logo, o que se corta hoje só vira estoque em ~3 semanas: **cobertura com o que já está na costura abaixo de ~25 dias = cortar já**.
- Cálculo: `dados/2026-12-09_cobertura.py` → `dados/2026-12-09_cobertura.json`.

## Cobertura por referência (dias de venda)

| Ref | Produto | Peças/dia | Estoque real | Só estoque | + costura | + cortes na fila | Curva (site 30d) |
|---|---|---|---|---|---|---|---|
| 25343 | Blusa manga 3/4 | 30 | 231 | **8** | **22** | 43 | A |
| 2605084 | Blusa renda na barra | 58 | 585 | **10** | **23** | 60 | A (nº 1) |
| 2007113 | Camiseta gola V | 212 | 2.429 | **11** | **27** | 45 | A (nº 2) |
| 2501141 | Regata decote quadrado | 20 | 239 | 12 | 41 | 58 | A |
| 25128 | Calça pantalona lisa | 21 | 455 | 22 | 69 | 69 | A |
| 2605085 | Macacão um ombro | 4 | 118 | 29 | 61 | 110 | A |
| 231472 | Vestido 3 Marias | 2 | 91 | 38 | 38 | 72 | A |
| 2610161 | Calça pantalona poá | 7 | 297 | 42 | 42 | 42 | A — **nada em produção** |
| 26072702 | Camisa acetinada | 7 | 312 | 44 | 44 | 44 | A — **nada em produção** |
| 25764 | Regata poliamida decote V | 5 | 331 | 63 | 63 | 120 | A |
| 2605086 | Regata gola alta franzida | 4 | 282 | 73 | 138 | 138 | A |
| 20102010 | Pijama MC | 0,5 | 3 | 6 | 6 | 646 | B |
| 26101301 | Camiseta de tule (nova) | — | 0 | — | — | — | sem venda ainda |
| 19750 | Calça pantacourt | 2–3 | ? (código do Bling difere) | — | — | — | B |

Velocidade da camiseta em dezembro (212/dia) está bem acima dos 30 dias (144/dia): puxada pelo site (621 un. em 8 dias,
Monte seu kit + Meta). Se a campanha esfriar, a cobertura melhora.

**Variações zeradas (estoque real = 0) em curva A:**
- Camiseta 2007113: Vermelho (todos), Caqui Machiato (todos), Mescla M/G/GG, Amarelo Manteiga G, Verde Salsa G.
- Blusa 3/4 25343: Verde Salsa (todos), Preto G.
- Regata decote quadrado 2501141: Branco (todos), Preto P/G, Verde Musgo G/GG, Marrom G.
- Pantalona 25128: Caqui (todos), Vinho (todos), Marrom M.
- Camisa acetinada 26072702: **Azul M/G/GG** (a cor mais vendida), Rosa M/G, Bege M/G, Verde GG, Marrom G.
- Macacão 2605085: Marinho (todos), Preto M/G, Vermelho P/GG, Vinho M.
- Regata poliamida 25764: Café (todos), Branco (todos).
- Blusa renda 2605084: Offwhite P.

## Proposta — ordem de corte

Jornada seg–sex 8h–16h, começando 10/12 8h (tempos da própria API):

| # | Folha | Produto | Peças | Início → fim | Por quê |
|---|---|---|---|---|---|
| 1 | 111601 | Blusa renda na barra | 900 | 10/12 08:00 → 12:15 | A nº 1, 23 dias com costura |
| 2 | 111614 | Blusa manga 3/4 | 620 | 10/12 12:15 → 15:34 | **sai do backlog para o topo**: 8 dias de estoque, 22 com costura |
| 3 | 111606 | Camiseta gola V | 800 | 10/12 → 11/12 11:29 | 212/dia, 27 dias com costura |
| 4 | 111526 | Blusa MC gola V | 240 | 11/12 → 13:32 | idem (folha de 16/11, atrasada) |
| 5 | 111610 | Blusa renda na barra | 1.200 | 11/12 → 14/12 10:47 | sai do backlog: leva a blusa de 23 → 60 dias |
| 6 | 111612 | Camiseta gola V | 1.200 | 14/12 → 15/12 08:02 | |
| 7 | 111603 | Regata decote quadrado | 340 | 15/12 → 10:25 | 41 dias com costura; Branco zerado |
| 8 | 111613 | Camiseta gola V | 1.000 | 15/12 → 15:00 | |
| 9 | 111615 | Vestido 3 Marias | 80 | 15/12 → 16/12 08:31 | intercalado (pequeno, 38 dias) |
| 10 | 111611 | Camiseta gola V | 640 | 16/12 → 11:54 | |
| 11 | 111604 | Macacão | 200 | 16/12 → 13:49 | 61 dias com o que já está cortado |
| 12 | 111616 | Regata poliamida | 300 | 16/12 → 17/12 08:04 | 63 dias de estoque |
| 13 | 111507 | Pijama MC | 320 | 17/12 → 10:23 | vende 0,5/dia; 320 peças = ~2 anos de venda no ritmo atual |

Mudanças em relação à fila atual: blusa 3/4 (111614) e o 2º corte da blusa renda (111610) entram no topo; o pijama
(hoje 2º) vai para o fim; as camisetas do backlog entram intercaladas. Tudo cortado até 17/12.

**Folhas 111601 e 111507** estavam programadas para 08/12: se já foram cortadas, falta lançar `concluir_corte` na API.

## Proposta — costura

**Mandar para a costura (já cortado, parado):**
1. 111605 Calça pantalona lisa — 410 peças (cortada 07/12). Curva A, 21/dia, Caqui e Vinho zerados.
2. 111527 Macacão um ombro — 132 peças, **parada desde 19/11**. 29 dias de estoque, Marinho zerado.
3. 111508 Kit baby doll — 84 peças. Estoque 0, mas sem venda registrada.

**Prioridade dentro de cada oficina:**
- **GERALDA** (4 folhas): 1º 111524 blusa renda (774) e 111602 blusa 3/4 (440) → 2º 111525 e 111607 camisetas (1.099 + 864)
  → por último 111516 regata franzida (252; 73 dias de estoque).
- **DANIELA (Americana)**: 1º 111514 camiseta (826) → 2º 111522 regata decote quadrado (560) → por último 111506 camiseta de tule (212; produto novo, sem venda ainda — mas está lá desde 11/11).
- **CRISTINA** 111608 camiseta (504) · **ELZA** 111517 pantalona (556) · **IVANDA** 111609 pantacourt (120): uma folha cada, sem conflito.

## Alertas
1. **Poá (2610161) e camisa acetinada (26072702)** são curva A no site e não têm nada em produção. Com ~42–44 dias de
   cobertura e ~3 semanas de prazo, o corte precisa entrar na fila até ~20/12. A camisa já está sem Azul M/G/GG.
2. **Cor importa:** a API não diz as cores de cada folha. Conferir se as folhas de camiseta trazem Vermelho, Caqui
   Machiato e Mescla, e se a blusa 3/4 traz Verde Salsa: são as variações zeradas.
3. **Referência 2007133** na produção = camiseta gola V (2007113 no Bling). No Bling, 2007133 é outro produto
   ("Tshirts Gola V Levity"). Mesmo caso: 250141 → 2501141. Vale corrigir na produção para cruzar automático.
4. A velocidade dos marketplaces vem da Emori por anúncio; se "Vendas" lá for nº de pedidos e não unidades, a demanda real
   é um pouco maior — o que só reforça a ordem.

## Revisão 16:13 — vendas desmembradas do NFE DAH (2 Blings, site + marketplaces)
Fonte: `vendas_periodo`, `producao_triagem`, `producao_modelo` e `producao_fila_semanal` do NFE DAH (previsão IA de 09/12 15:00, pedidos de compra 16:09). Kits já vêm desmembrados em peças.

| Ref | Produto | Peças 7d | Peças 30d | Estoque | Dias só estoque (ritmo 7d) | Em produção (pedidos de compra) | Leitura |
|---|---|---|---|---|---|---|---|
| 25343 | blusa 3/4 | 226 | 897 | 233 | **7** | 1.395 (111423, 111602, 111614) | mais urgente; Preto G = 0, Preto GG 4, Offwhite GG 6, Verde Salsa zerada; acelerando |
| 2605084 | blusa renda | 414 | 1.911 | 601 | **10** | 2.127 (111601, 111610) | Offwhite P = 1, Offwhite G 11, Preto GG 16 |
| 2007113 | camiseta | 1.609 | 4.706 | 2.494 | **11** | 5.128 | acelerando (230/dia na última semana) |
| 2501141 | regata decote quadrado | 45 | 787 | 232 | 11 (pela demanda IA 21/dia) | 1.305 | venda da semana caiu — provável falta de tamanho, não de procura |
| 48705557 | pantacourt preta | 22 | 102 | 36 | **12** | 120 (111609) | |
| 25128 | pantalona lisa | 174 | 798 | 459 | 18 | 1.040 | |
| 2605085 | macacão | 14 | 166 | 113 | 29 | 370 | |
| 26072702 | camisa acetinada | 43 | 272 | 313 | 36 | 0 | planejar corte até 20/12 |
| 25764 | regata poliamida decote V | 38 | 214 | 326 | 39 | 315 (111616) | |
| 231472 | vestido 3 Marias | 16 | 49 | 95 | 41 | 84 (111615) | acelerando |
| 2610161 | pantalona poá | 29 | 270 | 297 | 50+ | 0 | planejar corte |
| 2605087 | blusa um ombro poá (nova) | 5 | 107 | 26 | 8–10 | 0 | curva B, sem produção |
| 26111704 | short saia (lançamento) | 8 | 43 | 50 | 22 | 0 | produto novo vendendo 2,3/dia |
| 20102010Rock | pijama Rock Star | 0 | 32 | 5 | — | 0 | quase sem estoque |

**O que muda na ordem de corte:** a sequência proposta se mantém — os 4 primeiros são os mesmos (blusa renda, blusa 3/4, camisetas). Os números do NFE reforçam que **a blusa 3/4 (111614) é tão urgente quanto a blusa renda (111601)**: 7 dias de estoque e grade quebrada em Preto G/GG. Se der para cortar as duas em paralelo, fazer; se não, renda primeiro (receita em risco R$ 44,8 mil contra R$ 28,5 mil).
**Entram como candidatos para intercalar:** blusa um ombro poá 2605087 (26 peças) e short saia 26111704 (lançamento, 50 peças), além de camisa acetinada e pantalona poá já apontadas.

**Cuidados com os números do NFE:** a previsão IA é das 15:00, antes de criadas 111610 e 111614; por isso `compras_em_aberto` da blusa 3/4 aparece 775 (são 1.395) e a da renda 912 (são 2.127). A fila semanal trata todo pedido aberto como "a produzir" — não sabe o que já está cortado ou na costura.

## Lista de trabalho 16:16 — cortado × a cortar, com folha e pedido de compra no Bling
Fontes: API de produção (status da folha, 16:15) e `pedidos_compra` do NFE DAH (pedidos abertos no Bling 1). "—" = folha sem pedido de compra aberto no Bling.

### A) Já cortado — prioridade de costura
| # | Folha | Pedido Bling | Produto | Peças cortadas | Onde está | Estoque dura |
|---|---|---|---|---|---|---|
| 1 | 111602 | 1324 | blusa 3/4 (25343) | 440 | costura · Geralda | 7 dias |
| 2 | 111524 | — | blusa renda (2605084) | 774 | costura · Geralda | 10 dias |
| 3 | 111514 | — | camiseta (2007113) | 826 | costura · Daniela | 11 dias |
| 4 | 111525 | 1305 | camiseta | 1.099 | costura · Geralda | 11 dias |
| 5 | 111607 | 1329 | camiseta | 864 | costura · Geralda | 11 dias |
| 6 | 111608 | 1330 | camiseta | 504 | costura · Cristina | 11 dias |
| 7 | 111522 | 1302 | regata decote quadrado (2501141) | 560 | costura · Daniela | 11 dias |
| 8 | 111609 | 1331 | pantacourt preta (19750) | 120 | costura · Ivanda | 12 dias |
| 9 | 111517 | 1285 | pantalona lisa (25128) | 556 | costura · Elza | 18 dias |
| 10 | 111605 | 1327 | pantalona lisa | 410 | **aguardando costura** (desde 07/12) | 18 dias |
| 11 | 111527 | 1307 | macacão (2605085) | 132 | **aguardando costura** (desde 19/11) | 29 dias |
| 12 | 111508 | — | kit baby doll (20111805) | 84 | **aguardando costura** (desde 03/12) | — |
| 13 | 111506 | — | camiseta de tule (26101301) | 212 | costura · Daniela | — |
| 14 | 111516 | — | regata franzida (2605086) | 252 | costura · Geralda | 58 dias |

Ordem por oficina: **Geralda** 111602 → 111524 → 111525 → 111607 → 111516 · **Daniela** 111514 → 111522 → 111506 · **mandar para oficina** 111605 → 111527 → 111508.

### B) Falta cortar — ordem de corte a seguir
| # | Folha | Pedido Bling | Produto | Peças | Situação na produção |
|---|---|---|---|---|---|
| 1 | 111601 | 1323 | blusa renda | 900 | programada desde 08/12 (confirmar se já cortou) |
| 2 | 111614 | 1340 | blusa 3/4 | 620 | sem programação |
| 3 | 111606 | 1328 | camiseta | 800 | programada 10/12 |
| 4 | 111526 | 1306 | camiseta | 240 | programada 09/12 |
| 5 | 111610 | 1336 | blusa renda | 1.200 | sem programação |
| 6 | 111612 | 1338 | camiseta | 1.200 | sem programação |
| 7 | 111603 | 1325 | regata decote quadrado | 340 | programada 11/12 |
| 8 | 111613 | 1339 | camiseta | 1.000 | sem programação |
| 9 | 111615 | 1341 | vestido 3 Marias | 80 | sem programação |
| 10 | 111611 | 1337 | camiseta | 640 | sem programação |
| 11 | 111604 | 1326 | macacão | 200 | programada 11/12 |
| 12 | 111616 | 1342 | regata poliamida decote V | 300 | sem programação |
| 13 | 111507 | 1265 | pijama | 320 | programada 08/12 (confirmar se já cortou) |

Corpo para aplicar: `analises/dados/2026-12-09_ordenar-cortes.json` (mesma sequência).

### Divergências entre produção e Bling
- Folhas sem pedido de compra aberto no Bling: 111506, 111508, 111514, 111516, 111524 (somam 2.148 peças que o NFE não conta como "em produção").
- Pedidos abertos no Bling sem folha aberta na produção: 1292 (folha 111423, blusa 3/4, 35 peças) e 1295 (folha 111520, regata, 285 peças) — provavelmente já entregues; dar entrada/baixar no Bling.
- Quantidade pedida × cortada: 111602 740 → 440; 111522 680 → 560; 111525 1.211 → 1.099; 111611 pedido 483, folha 640.

## Revisão 16:23 — macacão 111604 e camisetas espalhadas (aplicada às 16:25)
Macacão 2605085: 113 peças, mas **Preto M = 0 e Preto G = −1** (a cor que mais vende: 32 peças/30d nesses 2 tamanhos), Vinho M −1, Vermelho P/GG 0. A venda caiu de 166 (30d) para 14 (7d) por falta de grade, não de procura. 111604 (pedido 1326, 200 peças) repõe Preto/Vinho/Vermelho — R$ 2,8 mil de receita recuperável — e leva ~2 h de corte. Camiseta tem 2.494 em estoque + 3.293 na costura (~25 dias): atrasar as camisetas 2 h não muda nada.
Proposta: 111601 → 111614 → 111606 → 111526 → **111604** → 111610 → 111603 → 111612 → 111615 → 111613 → 111616 → 111611 → 111507 (camisetas intercaladas com regata, vestido e regata poliamida). Corpo: `analises/dados/2026-12-09_ordenar-cortes-v2.json`. Mandar 111527 (pedido 1307, aguardando desde 19/11) para a costura também repõe Preto.

## Prioridade de costura por grade — 16:29
Cruzamento: itens de cada pedido de compra (cor × tamanho, `pedidos_compra` modo detalhe) × grade de estoque (`producao_modelo`). "Dias" = estoque ÷ venda/dia dos últimos 30 dias. Folhas sem pedido no Bling: cores inferidas do padrão da referência.

| # | Folha | Pedido Bling | Produto | Peças | Onde | O que repõe que está acabando |
|---|---|---|---|---|---|---|
| 1 | 111602 | 1324 | blusa 3/4 | 440 | Geralda | Preto G **0**, Preto GG 4 (~1 dia), Verde Salsa **toda zerada**, Offwhite GG 6, Marrom G 9 |
| 2 | 111522 | 1302 | regata decote quadrado | 560 | Daniela | **Branco zerado em todos os tamanhos**, Preto P 0 e G −3, Verde Musgo G/GG 0, Marrom G 0 — venda caiu de 26/dia para 6/dia |
| 3 | 111524 | — | blusa renda | 774 | Geralda | Offwhite G 11 (~2 dias), Offwhite P 1, Preto GG 16 (~3 dias), Offwhite M 40 (~6 dias) |
| 4 | 111607 | 1329 | camiseta (só GG) | 864 | Geralda | Preto GG 504 pç (estoque 89 = ~5 dias, o SKU que mais vende), Pink GG 144 (~5 dias), Branco GG 204 (~7 dias) |
| 5 | 111525 | 1305 | camiseta (grade toda) | 1.099 | Geralda | Marinho G/GG (~7–8 dias) — só esta folha repõe Marinho —, Mostarda G, Branco M/G |
| 6 | 111517 | 1285 | pantalona lisa | 556 | Elza | Marrom M **0**, Marrom P 5 (~2 dias), Marrom G 19, Preto G 43 (~11 dias) |
| 7 | 111605 | 1327 | pantalona lisa | 410 | **aguardando** | Preto e Marrom, mais M (Marrom M zerado) |
| 8 | 111609 | 1331 | pantacourt preta | 120 | Ivanda | G 5 (~7 dias), GG 9 (~10 dias) |
| 9 | 111527 | 1307 | macacão | 132 | **aguardando** | Preto M **0** e G −1 (metade da folha é Marinho, que quase não vende) |
| 10 | 111608 | 1330 | camiseta (só G) | 504 | Cristina | Branco G (~12 dias), Preto G (~17 dias), Pink G |
| 11 | 111514 | — | camiseta | 826 | Daniela | sem pedido no Bling — confirmar cores (Amarelo Manteiga G e Verde Salsa G estão zerados) |
| 12 | 111506 | — | camiseta de tule | 212 | Daniela | sem dados de venda urgentes |
| 13 | 111508 | — | kit baby doll | 84 | **aguardando** | sem urgência |
| 14 | 111516 | — | regata franzida | 252 | Geralda | só Poá Branco M (1 peça); resto com 30+ dias |

Por oficina: **Geralda** 111602 → 111524 → 111607 → 111525 → 111516 · **Daniela** 111522 → 111514 → 111506 · **Elza** 111517 · **Ivanda** 111609 · **Cristina** 111608 · **Aguardando, mandar nesta ordem** 111605 → 111527 → 111508.
Mudanças contra a lista anterior: 111607 (camiseta GG) passa à frente da 111525; regata 111522 passa à frente da camiseta 111514 na Daniela.

## Para aplicar
Com OK: `ordenar_cortes` com `modo: "substituir"` e a lista de folhas acima (corpo em
`dados/2026-12-09_ordenar-cortes.json`), depois `GET ?recurso=ordem_corte` para conferir.
