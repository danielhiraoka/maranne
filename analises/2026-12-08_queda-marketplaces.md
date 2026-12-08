# Queda de vendas nos marketplaces — diagnóstico 08/12/2026

Feita em 08/12/2026 17h47 (Emori). Semanas comparadas: **17–23/11** (pré-Black) × **24–30/11** (Black) × **01–07/12**. 08/12 é parcial.

## 1. Números por loja (Total vendido)

| Loja | 17–23/11 | 24–30/11 | 01–07/12 | Var. × pré-Black | Var. × Black | Ads 01–07/12 |
|---|---|---|---|---|---|---|
| ML Lilih | 5.954 | 5.738 | 6.020 | +1% | +5% | R$ 224 |
| ML Lilih2 | 5.408 | 6.640 | 5.778 | +7% | −13% | R$ 188 |
| **Shopee** | **9.922** | 7.445 | **6.562** | **−34%** | −12% | R$ 260 (só até 03/12) |
| TikTok | 1.193 | 2.537 | 2.164 | +81% | −15% | R$ 184 |
| Amazon | 232 | 758 | 354 | — | — | — |
| **Total** | **22.710** | **23.119** | **20.877** | **−8%** | **−10%** | |

- **Lucro subiu mesmo vendendo menos:** margem de contribuição 01–07/12 ≈ R$ 3.310 (15,9%) × R$ 3.084 (13,3%) na Black. A queda é de volume, não de rentabilidade.
- Fim de semana 05–06/12 fraco (R$ 2.237 e R$ 1.662, o pior dia desde 14/11); segunda 07/12 voltou a R$ 3.379.
- Hoje 08/12 até 17h47: R$ 872 (Shopee 466, Lilih 181, Lilih2 160, Amazon 40, TikTok 25) — parcial; pode haver atraso de sincronização.

## 2. Onde está o problema

### Shopee — causa principal (≈ R$ 870/dia a menos)
Média diária: **01–03/12 R$ 1.434 → 04–07/12 R$ 565** (−61%). Duas coisas aconteceram no mesmo dia (03→04/12):
1. **Ads da Shopee pararam.** Investimento 0 em todas as campanhas desde 04/12. Impressões do GMV Max da loja: **71.882 em 01–07/12, só 582 em 04–08/12**; grupo "Kit 2 camisetas básicas": 321 impressões e 0 cliques. Eram as melhores campanhas da empresa (ROAS 21 e 17). Hipótese mais provável: **saldo de Ads acabou ou campanhas pausadas** — conferir no Seller Center (Anúncios Shopee → saldo/recarga).
2. **Acabou o desconto "11.11 Kits Maranne"** (expirou 03/12, decisão já tomada pela margem). Kit 5 camisetas: 29 un (17–23/11) → 13 un (01–07/12); Kit 2 camisetas: 40 → 24.
- A camiseta gola V unitária 16988614733 continua líder (51 un na semana), mas fez 19 + 13 vendas em 01–02/12 e só 2–5/dia depois de 04/12.
- Separar os dois efeitos: religar o Ads sem voltar o desconto e olhar 3–4 dias. Se a venda voltar a ~R$ 1.200/dia, o problema era o Ads.

### ML Lilih2 — Ads encolheu (−13% × Black)
- Ads por dia: ~R$ 45 (24/11–01/12) → **R$ 21, 8, 16, 15, 3** em 04–08/12.
- Combo 3 camisetas MLB3375318744: visitas ~70/dia → **~40/dia** desde 04/12 (vendas 4/dia → 1/dia).
- Campanhas: "Campanha Mercado Livre" (alvo ACOS 6,67%, real 14%, R$ 122 na semana, lucro R$ 52) e "Em Alta" (alvo 10%, real 15,8%, lucro R$ 11,58). Com o alvo baixo, o ML corta a entrega. Margem sem Ads dessas campanhas: ~19–20% → há espaço para alvo ~9–10% na Campanha Mercado Livre e ficar acima de 15% de margem (regra comercial).

### ML Lilih — estável
- +5% × Black, margem ~17%. Kit 2 camiseta MLB2895199720 com visitas estáveis (~100/dia) e 28 vendas na semana (1º do ML).
- Ads melhoraram: Em Alta ACOS 13% (lucro R$ 109), VARIADOS 8,7% (lucro R$ 46), [DAH] CAMISETA RENDA BARRA 6,3% (lucro R$ 21). As pendências de pausar VARIADOS e DAH renda (ACOS 19% e 27% na Black) **não valem mais**.

### TikTok — normal pós-Black
- R$ 2.164 (−15% × Black, +81% × pré-Black), GMV Max ROAS 11,8, margem ~18%. 03–04/12 fracos (1 venda/dia) e recuperou em 06–07/12.

### Amazon
- Volume pequeno (~R$ 40/dia). 166 anúncios ativos com problema na SP-API (já nas pendências da Amazon).

## 3. Visitas
- A Emori **não devolve visitas por loja** (relatório vazio de novo). Por anúncio, as visitas da Shopee vêm suavizadas (sobem 5–10 por dia, parece média móvel) — não servem para ver a queda dia a dia; os dados do ML parecem diários.
- Conclusão: no ML Lilih o tráfego está estável; a queda de visitas aparece onde o Ads caiu (Lilih2 e, pelas impressões, Shopee).

## 4. Promoções
- ML: 619 anúncios em promoção, 0 agendados, 176 só com convite (aproveitamento 78%; era 89%).
- Shopee: só "Regata suplex" ativa.

## 5. O que fazer (ordem de impacto)
1. **Shopee: conferir saldo/status dos Ads hoje** e religar GMV Max da loja + grupo Kit 2 camisetas (≈ R$ 25–30/dia de Ads trazia ~R$ 870/dia de venda).
2. **Lilih2: subir o alvo de ACOS da "Campanha Mercado Livre"** de 6,67% para ~9–10% (Ads ML é feito no painel do ML; registrar depois).
3. Shopee: não voltar o desconto 11.11 Kits por enquanto (margem); se depois de religar o Ads os kits seguirem fracos, testar desconto pequeno só no Kit 5 com simulação de margem ≥ 15%.
4. 12.12 (sexta): decidir se entra com 3–5 produtos-âncora (pendência de megaeventos de 27/11).

Fonte: MCP Emori (DRE por dia e loja, Product Ads, mais vendidos, conversão por anúncio, promoções, problemas de anúncios).
