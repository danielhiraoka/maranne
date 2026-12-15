# Estoque por cor × tamanho × queda de conversão — 04 a 14/12/2026

Pergunta do Daniel: a queda de 13–14/12 foi mesmo por falta de tamanho, ou já houve faltas antes e a venda continuou?

**Fontes:**
- **Estoque real (Bling 1 + MRN II, NFE DAH):** foto de 09/12 por volta das 16h (`dados/2026-12-09_estoque-real.json`) e `producao_modelo` de 14/12 entre 18h e 20h, antes da correção que o Daniel fez à noite.
- **Vendas por SKU com kits desmembrados:** `vendas_periodo` do NFE DAH nas janelas 04–08, 09–11, 12 e 13–14/12.
- **Meta:** DAH, por conjunto e por dia.
- **Site:** Clent.
- **Conta:** `dados/2026-12-14_reconstrucao-estoque.py`.

**Limite:** o NFE DAH não tem histórico de movimentação por SKU. O estoque de cada dia foi reconstruído assim: foto de 09/12 − vendas. Entradas de produção no meio do caminho não aparecem, então o valor reconstruído é um teto. Se ele dá ≤ 0, o SKU com certeza zerou. Na camiseta houve entradas entre 12 e 14/12 (Preto GG voltou a 27), então as datas exatas dela são aproximadas.

## 1. Faltas que já existiam e não derrubaram a venda
Em 09/12, o melhor dia antes do 12.12 (conversão do site de 2,66%), já faltavam:
| Produto | Falta em 09/12 | Anúncio rodando | Resultado do anúncio na época |
|---|---|---|---|
| Blusa renda 2605084 | **Offwhite P = 0** (zerado desde antes de 04/12) → o Kit23 (Offwhite + Marrom) já estava **sem P** | CAMISETA RENDA, R$ 550–650/dia | ROAS 3,5–3,9 (07–12/12) |
| Blusa 3/4 25343 | **Preto G = 0, Preto GG = 2** | KIT 2 BLUSAS 3/4 | ROAS 2,0–4,0, a média de sempre |
| Calça 25128 | **Marrom M = 0** (Marrom P = 5) | 2 CALÇAS 119 | ROAS 5,5–6,8 (08–09/12) |
| Vestido 231472 | **Preto só P** (M 0, G 1, GG 2) | VESTIDO 3 MARIAS | igual a hoje |
| Camiseta 2007113 | Amarelo G e Verde Salsa G = 0 (cores pequenas) | — | — |

**Conclusão:** falta de **um** tamanho menos vendido, ou de uma cor secundária, já existia e a venda continuou. Sozinha, ela não explica a queda.

## 2. O que mudou entre 11 e 13/12: zeraram os tamanhos que mais vendem dos 2 produtos principais
**Blusa renda (14% das peças do período)**
- Offwhite M: 38 em 09/12 → no máximo 17 no fim de 11/12 → vendeu 18 no 12.12 → **zerado a partir de 13/12**. O Kit23 passou a não ter P nem M.
- Preto GG: 16 → **zerado já em 11/12**.
- Offwhite G: zerou por volta de 10/12, mas entrou produção (45 em 14/12).

**Camiseta gola V (55% das peças do período)**
- Preto GG: 84 → **zerado por volta de 11/12**; voltou a ter 27 em 14/12 com entrada da produção.
- Pink GG: 30 → **zerado por volta de 11/12**.
- Marinho G: 52 → **zerado em 12/12**.
- Verde Salsa GG: zerado em 12/12.
- Branco GG: 88 → cerca de 3 no fim de 12/12 (5 em 14/12).
- Com isso, o Kit 5 camisetas (Kit6) ficou sem G/GG, e a landing Monte seu kit sem GG justamente nas cores principais.

**Os anúncios desses produtos caíram exatamente quando esses tamanhos zeraram:**
| Conjunto (Meta) | ROAS 04–11/12 | 12/12 | 13/12 | 14/12 |
|---|---|---|---|---|
| CAMISETA RENDA (Kit23) | 3,5–5,8 (média ~4,1) | 3,65 | **2,41** | **2,57** |
| KIT 5 CAMISETA (Kit6) | 3,0–5,4 (08–11: 4,1–5,4) | **2,21** | **1,63** | **1,38** |
| DEZEMBRO 26 (landing Monte seu kit) | 3,0–12,7 (10–11: 3,0–3,6) | 5,45 | 2,88 | 3,17 |
| KIT 2 BLUSAS 3/4 (grade igual desde antes) | 0,6–4,0 (média ~2,4) | 8,10 | 3,12 | 2,30 |
| 2 CALÇAS (Marrom M já zerado) | 1,3–7,8 | 4,39 | 1,84 | 0 |

A blusa 3/4 funciona como **grupo de controle**: a grade dela não mudou e o ROAS ficou na média dela. O Kit6 caiu já no dia 12, quando o GG zerou, mesmo sendo o dia da promoção. A renda caiu no dia 13, quando o Offwhite M zerou.

## 3. Resposta
**Sim, a falta de tamanho é a causa principal, mas não é qualquer falta.** Faltas de um tamanho pequeno ou de uma cor secundária já existiam e a venda seguiu. O que derrubou foi zerar, ao mesmo tempo, **o M da blusa renda e o G/GG da camiseta**. São os tamanhos de maior giro dos 2 produtos que recebem quase metade da verba do Meta (renda + Kit6 = R$ 1.577 de R$ 4.370 em 13/12).

Dois fatores pioraram o efeito:
- **Fim do 12.12:** os preços voltaram em 13/12 01:31.
- **Verba:** subiu 32% em 13/12 (3.309 → 4.370) e o CAMISETA RENDA foi a R$ 909, empurrando tráfego para páginas sem o tamanho.

Isso explica por que **todos** os conjuntos caíram um pouco em 13/12, e não só os dos produtos com grade furada.

## 4. Regra prática proposta
- **Pausar ou reduzir** o anúncio quando o **tamanho de maior giro** do produto (normalmente M ou G; na camiseta, G/GG) ou **2 ou mais tamanhos** estiverem zerados. Um P ou GG isolado de um produto que vende pouco nesse tamanho pode continuar.
- **Kits de cores fixas (Kit23, Kit6, Kit21):** basta 1 cor zerar no tamanho para o kit inteiro sair do ar naquele tamanho. Conferir cor por cor, não o total do modelo.
- **Antes de subir verba**, conferir se o estoque do anúncio cobre 3 dias da venda do tamanho principal.

## 5. Atenção à correção feita em 14/12 à noite
Depois do ajuste do Daniel, o Bling passou a mostrar, por exemplo, camiseta Pink GG em 83 (antes −1), Preto GG em 115 (antes 27) e renda Offwhite M em 9 (antes 1). Se for entrada de peças prontas da costura, ótimo. Se for só ajuste de saldo sem peça física, as lojas vão vender o que não existe. Confirmar.
