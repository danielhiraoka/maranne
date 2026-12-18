# Site 17/12/2026 × média de dezembro: análise 360 (às 23:46)

Fontes: Clent (vendas, navegação, produtos), DAH (Meta por dia e por campanha, GA4, Google Ads, orçamentos, alertas de estoque). Cálculo: `analises/dados/2026-12-17_site-hoje-x-media.py`. A média do mês é de 01 a 16/12 (16 dias fechados, inclui o 12.12).

## Resumo
- **Hoje 52 pedidos e R$ 6.485**, contra a média de **95,7 pedidos e R$ 11.619/dia**: −46% em pedidos e −44% em faturamento. O ticket ficou igual (124,70 × 121,43).
- **O problema não é visita.** Hoje entraram 5.215 visitas, **20% acima da média** do mês. O que caiu foi a **conversão: 1,00% hoje × 2,19% na média** (2,65% de 01 a 12/12).
- **Dois fatores se somaram hoje:**
  1. a conversão, que está na metade desde 13/12. É a maior parte da queda;
  2. **28% menos verba no Meta**: R$ 2.159 hoje × R$ 3.008 na média. Os orçamentos ativos agora somam ~R$ 2.282/dia (eram ~R$ 3.030 em 14/12). Não há registro dessa redução no log.
- **ROAS:** o Meta mostra 2,79. O ROAS real (faturamento do site ÷ verba do Meta) é **3,00 hoje × 3,86 na média** e 4,23 de 01 a 12/12.

## Números: hoje × média do mês
| | Média 01–16/12 | 01–12/12 | 13–16/12 | **Hoje** |
|---|---|---|---|---|
| Pedidos/dia | 95,7 | 100,1 | 82,5 | **52** |
| Visitas/dia (Clent) | 4.363 | 3.782 | 6.103 | **5.215** |
| Conversão do site | 2,19% | 2,65% | 1,35% | **1,00%** |
| Investido Meta/dia | 3.008 | 2.860 | 3.452 | **2.159** |
| CPM | 23,51 | — | — | **20,78** |
| CTR | 3,06% | 2,79% | 3,65% | **4,73%** |
| CPC | 0,77 | 0,88 | 0,59 | **0,44** |
| ROAS real (site ÷ Meta) | 3,86 | 4,23 | 2,96 | **3,00** |

Os cliques nunca foram tão baratos (CPC 0,44, CTR 4,73%), mas quem chega não compra. **88% dos navegadores de hoje vieram pela primeira vez** (4.113 de 4.650), e só 78 foram reconhecidos como clientes. O tráfego é frio.

## Por que a conversão caiu (em ordem de peso)

### 1. Sinal de compra do pixel inflado desde 11/12. Hipótese principal, já levantada em 14/12 e ainda não resolvida
- Hoje o Meta conta **229 "vendas"** contra **52 pedidos reais**. Antes de 11/12 os dois números batiam (10/12: 112 × 106).
- O Meta passou a otimizar com um sinal errado e acha gente barata que clica e não compra. Por isso o CTR sobe, o CPC cai e a conversão afunda. A queda começou junto com a inflação (11–13/12).
- Até isso ser corrigido no Gerenciador de Eventos (deduplicação pixel × API, Purchase disparado por item), **o ROAS do Meta não é confiável**. Use o ROAS real: faturamento do site ÷ verba.

### 2. Estoque: os anúncios de maior verba levam a grades furadas
- **Kit 2 blusas renda (Kit23)**, a página nº 1 de entrada do site (20 mil visitas em 30 dias), está **sem P e M**. O produto 31074460 tem 17.484 visualizações e só **0,6% vão à sacola**, enquanto o Kit22 tem 4,5%. Hoje foram 8 unidades contra uma média de 23/dia.
- **Camiseta gola V / Monte seu kit**: hoje 36 unidades × média de 82/dia (−56%). O radar do Clent mostra a camiseta como o produto que mais caiu na semana (−27%).
- **Kit 5 camisetas**: 6 × 14/dia. **Kit 2 calças**: 4 × 6/dia. **Kit 2 blusas 3/4**: sem GG.
- Também com grade furada: calça poá Marrom (sem GG), Kit 2 e Kit 3 alça poliamida (sem M).

### 3. Calendário: ressaca do 12.12 e reta final antes do Natal
- O 12.12 antecipou compras (145 pedidos em 12/12) e os preços voltaram em 13/12. Quem ia comprar já comprou.
- Em 17/12 começa a dúvida se a entrega chega antes do Natal. Os guias de frete recomendam postar até ~23/12 e não existe data única, porque depende do CEP e da modalidade. Para presente, o risco de atraso pesa. Para compra para si (o caso da Maranne), pesa menos. Vale um aviso de prazo no site até ~20/12.
- 17/12 é quinta. Nas outras quintas do mês foram 83 (03/12) e 106 (10/12) pedidos, então o dia da semana não explica a queda.

### 4. Clima: não confirmado
Não achei registro de temporal ou evento climático em SP em 17/12. Não dá para atribuir a queda ao tempo. Além disso, as visitas subiram, o que contradiz um efeito de clima reduzindo navegação.

### 5. Tipo de produto: confirma o item 2
O mix continua o mesmo (camiseta, renda, Kit 5, regata) e o ticket não mudou. O que caiu foram exatamente os produtos com grade furada e os mais anunciados. A **regata decote quadrado** subiu (Kit 2: 10 un × 4 ontem; unitária 11 × 10). O **macacão um ombro** vendeu 4 × 0 ontem.

## Campanhas Meta: hoje × média/dia de 01–16/12
ROAS do Meta, inflado pelo pixel: serve só para comparar uma campanha com outra. "Visitas" vêm do Clent, hoje × ontem no mesmo horário.

| Campanha | Investido hoje × média/dia | ROAS hoje × mês | Visitas × ontem | Pedidos (Clent) |
|---|---|---|---|---|
| DEZEMBRO 26 (Monte seu kit, tules, regatas, 3/4) | 759 × 607 | **2,76 × 4,62** | −18% | 13 |
| NOVEMBRO 26 (Kit 5, camisa acetinada) | 481 × 682 | **1,99 × 3,84** | −25% | 5 |
| OUTUBRO 26 (renda, calça poá) | 318 × 807 | 2,83 × 3,69 | −36% | 10 |
| ADVANTAGE CATÁLOGO | 231 × 294 | 4,39 × 5,22 | −22% | 4 |
| MARÇO 2024 (2 calças) | 173 × 192 | 2,03 × 3,35 | −7% | **0** |
| ABRIL 2025 | 103 × 22 | **5,37** × 2,67 | −25% | 7 (2,93%) |
| JULHO 26 (Kit 2 blusas 3/4) | 29 × 186 | 3,10 × 3,18 | **−50%** | 2 |
| RMKT SETEMBRO 26 | 43 × 52 | 1,59 × 3,96 | −40% | 1 |
| AGOSTO 26 (alça poliamida) | 23 × 50 | 0 × 3,13 | **−79%** | 0 |

**Campanhas com menos acessos:** AGOSTO 26 (−79%), JULHO 26 (−50%), RMKT (−40%), OUTUBRO 26 (−36%). Todas tiveram verba cortada ou pausada. Pelo canal, o Facebook caiu 42% e o Instagram 23%.
**Melhores hoje:** ABRIL 2025 (conversão 2,93%) e CATÁLOGO.
**Piores:** NOVEMBRO 26 e MARÇO 2024 (0 pedidos no Clent com 418 visitas).

## Google Ads
- **PMax "Conversão - Vendas"**: hoje R$ 203, 2 vendas, **ROAS 0,92**. No mês: R$ 3.205, ROAS 1,65 e CPA de R$ 30,53, abaixo do ponto de equilíbrio.
- **Marca (Search)**: ROAS 20,8 hoje e 10,5 no mês. Funciona bem.

## Benchmark
- **Moda no Meta, Brasil:** o comum é CTR de 1–2% e CPM de R$ 15–30. Hoje: CTR 4,73% (muito alto) e CPM 20,78 (normal). Um CTR tão alto com conversão de 1% confirma clique de baixa intenção.
- **Conversão de e-commerce de moda:** costuma ficar em 1–2%. A Maranne vinha em 2,2–2,7% e agora está na faixa baixa.
- **Histórico da própria loja:** ROAS real de 4,2 antes do 12.12 e 3,0 agora. Na Black Friday (17–30/11) o Meta reportava 3,0–5,1.
- **Meta do mês (Clent):** 60,1% de R$ 320 mil com 55% do mês passado. Ainda está acima do ritmo, mas daqui em diante precisa de **R$ 8.507/dia**, e hoje fez 6.485.

Os números de mercado são referências gerais, não uma fonte medida.

## O que fazer (nada aplicado)
1. **Pixel:** conferir hoje no Gerenciador de Eventos por que o Purchase conta 3 a 4 vezes o real (deduplicação, evento por item). É o que mais pesa no ROAS e na qualidade do tráfego.
2. **Verba:** confirmar quem baixou os orçamentos para ~R$ 2.282/dia e se foi de propósito. Se foi, manter até o pixel ser corrigido. Não subir com o sinal quebrado.
3. **Renda Kit23 sem P/M** (R$ 300/dia ainda ativo): pausar ou apontar para o Kit22 até a folha sair da costura.
4. **MARÇO 2024 (2 calças) e AGOSTO 26 (alça poliamida, sem M):** pausar ou reduzir. **ABRIL 2025:** dá para subir um pouco, mas antes ver o que ela anuncia.
5. **Google PMax** com ROAS 1,65 no mês: reduzir ou focar nos produtos com estoque. Manter a Marca.
6. **Natal:** pôr no site e nos anúncios um aviso de "compre até X/12 para receber antes do Natal" (definir a data com o frete por região).
