# Queda de conversão do tráfego pago — 14/12/2026 (14:25)

Fontes: DAH (Meta, inventário do catálogo), Clent (navegação, vendas), site ao vivo, notícias sobre a Meta.

## Números
| | Seg 30/11 | Seg 07/12 | Sáb 12/12 (12.12) | Dom 13/12 | Hoje até 14:25 |
|---|---|---|---|---|---|
| Pedidos site (Clent) | 89 | 87 | 145 | 77 | 24 |
| Conversão site (Clent) | — | 2,19% | 2,66% | **1,17%** | ~0,8% |
| Meta investido | 2.817 | 2.643 | 3.309 | **4.370** (recorde) | 1.004 |
| ROAS Meta | 3,96 | 4,08 | 5,82 | 2,71 | 1,45 |

A queda começou em **13/12**, logo depois do fim da Promoção 12.12 (preços voltaram em 13/12 01:31), e não hoje. No domingo o gasto foi o maior do mês (visitas +27%), mas os pedidos caíram para 74. Os cliques estão mais baratos e com CTR mais alto (CPC 0,50 e CTR 4,45% hoje), mas quase ninguém compra.

## Causas, em ordem de peso
1. **Estoque: anúncios levando para página sem tamanho.** O 12.12 esvaziou a grade.
   - **Kit 2 blusas renda Kit23** (`/kit23`): é a entrada nº 1 do site (5.575 visitas/semana) e o anúncio "CAMISETA RENDA" tem R$ 800/dia na OUTUBRO 26. Estão sem **P e M**, e o site mostra "estoque deste item acabou". Na semana, o produto 31074460 teve 4.503 visitas e **2 sacolas (0%)**. O Kit22 (31074461) tem 3,6%.
   - **Kit 5 camisetas Kit6** (VÍDEO JULIANA, NOVEMBRO 26, R$ 600/dia): sem G e GG; ROAS 0,92 hoje.
   - **Kit 2 calças Kit21** (MARÇO 2024, R$ 350/dia): sem P e M.
   - **Kit 2 blusas 3/4 Kit21** (JULHO 26): sem G e GG.
   - **Vestido 3 Marias preto** (NOVEMBRO 2025): só tem P.
   - **Landing Monte seu kit camisetas**: Preto GG, Branco G, Marinho G, Pink GG, Verde G/GG e Amarelo M/G/GG indisponíveis. O ROAS da DEZEMBRO 26 caiu de 4,49 (07–13/12) para 1,80; hoje foi 1 pedido em 565 visitas.
2. **Ressaca do 12.12.** Quem ia comprar antecipou a compra no sábado, e os preços subiram de novo. O público de remarketing está "gasto".
3. **Instabilidade da Meta (00:50–04:38 de 14/12, horário de SP).** Afetou relatórios, criação/edição de anúncios e a Marketing API. A Meta diz que a **entrega não foi afetada** e marcou tudo como resolvido às 04:38. Não explica a queda, mas pode deixar os números da madrugada atrasados.
4. **Contagem de compras do pixel inflada desde 11/12.** A Meta conta 301, 477, 339 e 74 "vendas" nesses dias, contra 101, 145, 77 e 24 pedidos reais, e o ticket "Meta" hoje sai R$ 19,73. Antes de 11/12 os dois números batiam (10/12: 112 × 106). Se o evento Purchase estiver duplicado ou contando item, o algoritmo otimiza com sinal errado. Conferir no Gerenciador de Eventos (deduplicação pixel × API, evento disparado por item/quantidade).

## O que fazer (nada aplicado)
- Pausar o anúncio "AD1 - CAMISETA RENDA" (Kit23) ou trocar o destino para um kit de renda com P/M (o Kit22 converte), e voltar com ele quando a folha de renda sair da costura (111601 Evaldo, corte 111610).
- Pausar ou reduzir: VÍDEO JULIANA (Kit6 sem G/GG), 2 CALÇAS 119, KIT 2 BLUSAS 3/4 e VESTIDO 3 MARIAS. O DAH sugere pausar os de grade >50% furada.
- Voltar o orçamento total para o nível de antes do 12.12 (~R$ 2.600–3.000/dia) até a grade voltar.
- Landing Monte seu kit: as cores sem G/GG continuam aparecendo. Avaliar esconder as cores sem tamanho e priorizar a camiseta GG na costura (folha 111607 já é a 1ª).
- Investigar o Purchase duplicado no pixel.
