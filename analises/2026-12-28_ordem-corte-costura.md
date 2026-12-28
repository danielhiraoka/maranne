# Ordem de corte e prioridade de costura · 28/12/2026 16:40

Skill `ordem-de-corte`. Vendas e estoque (soma dos 2 Blings) pelo NFE DAH, previsão das 15:00; pedidos de compra das 10:02; folhas pela API de produção às 16:34. Dados em `analises/dados/2026-12-28_*`. **Ordem de corte aplicada em 28/12 às 16:48, com OK do Daniel; costura e Bling não foram alterados.**

## Cobertura
Dias = estoque físico ÷ venda dos últimos 7 dias (semana do Natal) e ÷ demanda prevista pela IA.

| Modelo | Venda 7d | Venda 30d | Estoque | Dias (7d) | Dias (IA) |
|---|---|---|---|---|---|
| Blusa tule manga curta 26101301 | 81 | 173 | 28 | 2 | 3 |
| Regata decote quadrado 2501141Un | 428 | 791 | 479 | 8 | 12 |
| Camiseta gola V 2007113Un | 1.258 | 6.669 | 1.761 | 10 | 7 |
| Pantacourt preta 48705557 | 39 | 124 | 54 | 10 | 12 |
| Blusa 3/4 25343Un | 214 | 945 | 440 | 14 | 12 |
| Macacão 2605085 | 59 | 170 | 124 | 15 | 17 |
| Blusa renda 2605084 | 150 | 1.408 | 687 | 32 | 16 |
| Pantalona lisa 25128 | 107 | 626 | 487 | 32 | 24 |
| Vestido 3 Marias 231472 | 9 | 79 | 48 | 37 | 22 |
| Regata poliamida 25764Un | 23 | 180 | 250 | 76 | 45 |
| Regata franzida 2605086Un | 16 | 156 | 185 | 81 | 37 |

### Grade no limite (dias pela IA)
- Camiseta: Branco M 2 un (0 dia), Preto GG 26 (1), Preto M 28 (2), Branco GG 68 (4), Pink M 28 (4), Marinho GG 70 (5); Amarelo M/G, Verde M/G/GG e Rosa G com 1 a 3 dias.
- Regata decote quadrado: Preto GG 0, Branco GG 0, Marrom GG 1, Verde Salsa GG 2, Verde Musgo GG 8.
- 3/4: Marrom G 2, Verde Salsa GG 2, Preto G 10 (2 dias).
- Tule 26101301: só sobrou P (Marrom 12, Preto 16); M/G/GG zerados.
- Macacão: Preto G, Marrom M, Vinho M/G, Vermelho G/GG zerados. Pantacourt: GG zerada.

## B) Falta cortar — ordem sugerida
Simulação: início 29/12 08:00, jornada 08–16h, 22h49 de corte no total. Se não houver corte em 31/12, o que está nesse dia passa para janeiro.

| Sugestão | Atual | Folha | Pedido | Produto | Peças | Criada | Programação atual | Novo corte | Entrega prevista | Por quê |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 6 | 111612 | 1338 | Camiseta Preto/Branco P–GG | 1.200 | 08/12 | 15/12 08:47–14:02 (vencida) | 29/12 08:00–13:15 | 18/12 | Branco M e Preto M acabando e fora das folhas confirmadas na costura |
| 2 | 5 | 111603 | 1325 | Regata dec. quadrado Preto/Branco/Musgo M e GG | 340 | 02/12 | 14/12 14:24–15/12 08:47 (vencida) | 29/12 13:15–15:38 | 10/12 | Preto e Branco GG zerados; venda acelerando |
| 3 | sem ordem | 111619 | 1354 | Camiseta Marinho/Mostarda/Verde M–GG | 1.000 | 15/12 | — | 29/12 15:38–30/12 12:13 | 28/12 | Verde 1–3 dias, Marinho 5–9 |
| 4 | 7 | 111615 | 1341 | Vestido 3 Marias Preto/Marrom | 80 | 08/12 | 15/12 14:02–15:33 (vencida) | 30/12 12:13–13:44 | 18/12 | Marrom todo e Preto M–GG zerados; 1h30 de corte |
| 5 | sem ordem | 111618 | 1353 | Blusa 3/4 (3 cores) | 400 | 15/12 | — | 30/12 13:44–31/12 08:19 | 28/12 | estoque + costura cobrem ~21 dias (IA) |
| 6 | 9 | 111616 | 1342 | Regata poliamida | 300 | 08/12 | 16/12 12:08–14:23 (vencida) | 31/12 08:19–10:34 | 18/12 | 45 dias; só Preto M/G em falta |
| 7 | sem ordem | 111617 | 1352 | Blusa renda Preto/Marrom M–GG | 900 | 15/12 | — | 31/12 10:34–14:49 | 28/12 | estoque + 1.116 na costura = ~41 dias (IA) |

## A) Já cortado — prioridade de costura
"Falta chegar" = cortado − entradas já feitas no Bling para a folha (estimativa; os cortes têm perda normal).

| # | Folha | Pedido | Produto | Cortado | Já entrou | Falta chegar | Onde | Entrada na oficina | Dias |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 111607 | 1329 | Camiseta GG Preto/Branco/Pink | 864 | 0 | 864 | Geralda | 08/12 | **20** |
| 2 | 111614 | 1340 | Blusa 3/4 | 570 | 220 | ~350 | Geralda | 17/12 | 11 |
| 3 | 111611 | 1337 | Camiseta Amarelo/Verde/Rosa | 560 | 0 | 560 | aguardando (corte 28/12) | — | 0 |
| 4 | 111522 | 1302, 1344, 1346, 1356 | Regata dec. quadrado | 560 | 468 | ~92 | Daniela | 24/11 | **34** |
| 5 | 111604 | 1326 | Macacão | 189 | 0 | 189 | Ivanilda | 18/12 | 10 |
| 6 | 111613 | 1339, 1355 | Camiseta Pink/Marinho/Mostarda | 854 | 712 | ~142 | Geralda | 17/12 | 11 |
| 7 | 111517 | 1285, 1357 | Pantalona lisa | 556 | 310 | ~246 | Elza | 09/12 | **19** |
| 8 | 111605 | 1327 | Pantalona lisa Preto/Marrom | 410 | 0 | 410 | Daniela | 09/12 | **19** |
| 9 | 111610 | 1336 | Blusa renda | 1.116 | 0 | 1.116 | Geralda | 22/12 | 6 |
| 10 | 111516 | 1284 | Regata franzida | 252 | 198 | ~54 | Geralda | 25/11 | **33** |
| 11 | 111507 | 1265 | Pijama americano | 340 | 0 | 340 | Geralda | 14/12 | **14** |
| 12 | 111508 | sem pedido | Kit baby doll | 84 | ? | 84 | Ivanda | 08/12 | **20** |
| ? | 111514 | 1282, 1345 | Camiseta | 826 | 991 | 0 (parece entregue) | Daniela | 30/11 | **28** |

Por oficina: **Geralda** 111607 → 111614 → 111613 → 111610 → 111516 → 111507 · **Daniela** 111522 → 111605 · **Elza** 111517 · **Ivanilda** 111604 · **Ivanda** 111508 · **111611**: mandar já, de preferência para oficina sem folha aberta (Cristina ou Evaldo), porque a Geralda já tem ~2.870 peças.

## Camisetas sem paradeiro no sistema (~1.440 peças)
- **111525 / pedido 1305 — 988 peças.** Saiu da produção, mas o pedido segue em aberto no Bling (conferido ao vivo). Em 17/12 o pedido foi reduzido de 1.211 para 988, com quantidades quebradas, o que sugere contagem na chegada. O histórico de estoque de Preto M, Preto P, Marinho P, Pink P e Mostarda P não mostra entrada correspondente depois de 14/12. Preto G e Preto GG subiram em 17/12, mas houve entrada de outra folha no mesmo dia (111502, pedido 1349), então uma entrada parcial não está descartada. O pedido tem Preto M 75, Preto GG 72, Branco M 53, Branco GG 58.
- **111606 / pedido 1328 — ~456 peças.** Cortadas 656; entraram 200 (10 de cada cor × tamanho, marcado "parcial"). Saiu da produção e não há pedido aberto para o restante.

## Sem folha — sugerir criar
| Modelo | Situação | Sugestão IA (30 dias) |
|---|---|---|
| Tule manga curta 26101301 | M/G/GG zerados; 201 peças entraram em 11/12 e quase acabaram | ~430 (Preto e Marrom, foco M/G/GG) |
| Regata decote quadrado 2501141 | a 111603 não traz G, Marrom nem Verde Salsa | ~1.030 além da 111603 (G de todas as cores, Marrom, Verde Salsa) |
| Pantacourt preta 48705557 | GG zerada, 10–12 dias | ~185 |
| Blusa 3/4 Verde Salsa | fora das folhas 111614 e 111618; GG com 2 | ~230 |
| Macacão Marrom/Marinho | Marrom M zerado; a 111604 não traz essas cores | ~110 |

Saíram da urgência: camisa acetinada 26072702 (65 dias), pantalona poá 2610161 (44), short saia 26111704 (37; 3 vendas em 7 dias). Blusa um ombro poá 2605087: 13 peças, mas só 2 vendas em 7 dias.

Camiseta: estoque + folhas confirmadas (sem as ~1.440 acima) = ~5.530 peças, 21 dias pela IA ou 31 no ritmo da última semana. Precisa de folha nova no começo de janeiro.

## Divergências produção × Bling
- Pedidos abertos maiores que o real, inflando o "a receber": 1285 (600 abertas, 310 já entraram pelo 1357) e 1340 (620 abertas, 220 já entraram pelo 1359).
- Quantidade pedido × produção acima de 10%: 111617 600 × 900 · 111611 483 × 560 · 111507 240 × 340.
- Pedido aberto sem folha aberta: 1292 (111423, 35 peças) e 1305 (111525).
- 111508 sem pedido no Bling; 111514 parece entregue e continua "em costura".
- 111603, 111612, 111615 e 111616 com programação vencida (14 a 16/12): confirmar que não foram cortadas.
