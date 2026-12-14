# Ordem de corte e prioridade de costura · 14/12/2026 10:30

Skill `ordem-de-corte`. Vendas e estoque (2 Blings) pelo NFE DAH (`producao_triagem`, `producao_modelo`, previsão das 09:00, pedidos de compra das 10:02); status das folhas pela API de produção (10:15). Imagem: `analises/2026-12-14_prioridade-costura.png` (script `analises/dados/2026-12-14_tabela-costura.py`).

## Cobertura dos modelos (estoque físico ÷ venda/dia)
| Modelo | Venda 7d | Estoque | Dias | Em produção (Bling) |
|---|---|---|---|---|
| Camiseta gola V 2007113Un | 1.864 | 1.249 | 6,1 | 6.298 |
| Blusa renda 2605084 | 443 | 368 | 5,6 | 2.127 |
| Blusa 3/4 25343Un | 229 | 105 | 2,8 | 1.395 |
| Pantalona lisa 25128 | 161 | 363 | 12,9 | 1.040 |
| Pantacourt preta 48705557 | 21 | 2 | 0,6 | 120 |
| Regata decote quadrado 2501141Un | 39 | 212 | 13,6 | 1.305 |
| Macacão 2605085 | 25 | 216 | 43 | 210 |
| Camisa acetinada 26072702 | 50 | 278 | 26,7 | 0 |
| Pantalona poá 2610161 | 45 | 260 | 35,8 | 0 |
| Blusa um ombro poá 2605087 | 9 | 19 | 8,5 | 0 |
| Short saia 26111704 | 14 | 41 | 13,9 | 0 |
| Vestido 3 Marias 231472 | 36 | 69 | 22,3 | 84 |

## A) Já cortado — prioridade de costura
| # | Folha | Pedido | Produto | Peças | Oficina | Entrada | Dias | O que repõe |
|---|---|---|---|---|---|---|---|---|
| 1 | 111607 | 1329 | Camiseta (só GG) | 864 | Geralda | 08/12 | 6 | Preto/Branco/Pink GG zerados |
| 2 | 111601 | 1323 | Blusa renda | 816 | Evaldo | 10/12 | 4 | Offwhite P/M e Preto GG zerados |
| 3 | 111602 | 1324 | Blusa 3/4 | 440 | Geralda | 10/12 | 4 | Preto G/GG, Offwhite GG, Marrom GG, Verde zerados |
| 4 | 111608 | 1330 | Camiseta (só G) | 504 | Cristina | 08/12 | 6 | Branco G zerado, Preto G ~7 dias |
| 5 | 111525 | 1305 | Camiseta (5 cores) | 1.099 | Geralda | 04/12 | 10 | Marinho G zerado, GG <1 dia |
| 6 | 111517 | 1285 | Pantalona lisa | 556 | Elza | 09/12 | 5 | Marrom P/M zerados |
| 7 | 111605 | 1327 | Pantalona lisa | 410 | Daniela | 09/12 | 5 | Preto e Marrom |
| 8 | 111609 | 1331 | Pantacourt preta | 120 | Ivanda | 09/12 | 5 | M/G/GG zerados |
| 9 | 111526 | 1306 | Camiseta (3 cores) | 273 | Cristina | 11/12 | 3 | Amarelo M/G/GG, Verde G/GG zerados |
| 10 | 111522 | 1302 | Regata decote quadrado | 560 | Daniela | 24/11 | 20 | Branco todo zerado, Preto P/G |
| 11 | 111514 | sem pedido | Camiseta | 826 | Daniela | 30/11 | 14 | cores a confirmar |
| 12 | 111516 | sem pedido | Regata franzida | 252 | Geralda | 25/11 | 19 | sem falta (36 dias) |
| 13 | 111508 | sem pedido | Kit baby doll | 84 | Ivanda | 08/12 | 6 | sem urgência |
| A1 | 111606 | 1328 | Camiseta (5 cores) | 656 | aguardando (corte 11/12) | — | 3 | Amarelo/Verde zerados |
| A2 | 111507 | 1265 | Pijama americano | 340 | aguardando (corte 10/12) | — | 4 | sem urgência |

Por oficina: Geralda 111607 → 111602 → 111525 → 111516 · Evaldo 111601 · Elza 111517 · Cristina 111608 → 111526 · Daniela 111605 → 111522 → 111514 · Ivanda 111609 → 111508 · mandar para oficina 111606 → 111507.

Entregues desde 09/12: 111506, 111524, 111527 (macacão: estoque 113 → 216).

## B) Falta cortar — fila anterior × nova ordem (aplicada 10:12)
| Atual | Folha | Pedido | Produto | Peças | Programado | Sugestão |
|---|---|---|---|---|---|---|
| 2 | 111614 | 1340 | Blusa 3/4 | 620 | 10/12 12:15 (atrasado) | 1 |
| 5 | 111604 | 1326 | Macacão | 200 | 11/12 13:32 (atrasado) | 5 |
| 6 | 111610 | 1336 | Blusa renda | 1.200 | 11/12 15:27 (atrasado) | 2 |
| 7 | 111603 | 1325 | Regata decote quadrado | 340 | 14/12 12:42 | 8 |
| 8 | 111612 | 1338 | Camiseta Preto/Branco | 1.200 | 14/12 15:05 | 3 |
| 9 | 111615 | 1341 | Vestido 3 Marias | 80 | 15/12 12:20 | 6 |
| 10 | 111613 | 1339 | Camiseta Pink/Marinho/Mostarda | 1.000 | 15/12 13:51 | 4 |
| 11 | 111616 | 1342 | Regata poliamida | 300 | 16/12 10:26 | 9 |
| 12 | 111611 | 1337 | Camiseta Verde/Rosa/Amarelo | 640 | 16/12 12:41 | 7 |

Por quê: 3/4 e renda têm menos de 6 dias e são as maiores receitas em risco depois da camiseta; camiseta vende ~200/dia e as faltas de GG/G voltam antes das folhas chegarem; o macacão recebeu a 111527 (43 dias) e pode ir depois; a regata decote quadrado já tem 900 peças na costura e a venda caiu. Vestido 3 Marias acelerando (36 em 7 dias), folha pequena.

Sem folha nenhuma e precisando entrar no corte: camisa acetinada 26072702 (27 dias), blusa um ombro poá 2605087 (19 peças, 8 dias), short saia 26111704 (14 dias, acelerando), pantalona poá 2610161 (36 dias).

## Divergências
- Folhas sem pedido no Bling: 111508, 111514, 111516.
- Pedidos abertos sem folha aberta: 1292 (111423), 1295 (111520).
- Quantidade pedida × cortada (>10%): 111602 740 × 440 · 111522 680 × 560 · 111606 800 × 656 · 111507 240 × 340 · 111601 912 × 816.
- 111614, 111604 e 111610 continuam na fila de corte com data já passada: se já foram cortadas, falta `concluir_corte`.
