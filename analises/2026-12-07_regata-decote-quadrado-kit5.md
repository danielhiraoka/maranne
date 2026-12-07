# Regata decote quadrado 2501141: criar Kit 5 ("ganha 1")? Kits fixos × Monte seu kit (07/12/2026)

Pergunta do daniel: criar um kit de 5 com uma peça de brinde; e decidir entre kits fixos (2, 3, 4, 5), só um "monte seu kit de 5" ou uma página em que o desconto sobe a cada peça e empurra para a 5ª.

## 1. Como está hoje no site (lido em 07/12)

| | Preço | "De" | Por peça | Desconto sobre a avulsa | Custo (12,50/peça, Bling) | Sobra sobre o custo |
|---|---|---|---|---|---|---|
| Avulsa | 34,90 | — | 34,90 | — | 12,50 | 22,40 |
| Kit 2 | 59,90 | 69,80 | 29,95 | 14% | 25,00 | 34,90 |
| Kit 3 | 89,90 | 104,70 | 29,97 | 14% | 37,50 | 52,40 |
| Kit 4 | 119,90 | 139,60 | 29,98 | 14% | 50,00 | 69,90 |
| **Kit 5 "ganha 1" (proposta)** | **119,90** | 174,50 | **23,98** | **31%** | 62,50 | **57,40** |

"Sobra" = preço − custo das peças; ainda saem frete, taxa de pagamento, imposto e Ads.

**Achado principal:** a escada atual é plana. Kit 2, 3 e 4 dão o mesmo desconto (~R$ 29,95/peça). Não tem motivo para a cliente subir de 2 para 3 ou de 3 para 4, só "quero mais peças". O Kit 3 vende porque é a âncora dos anúncios (top 10 do site em 90 dias: 337 kits, R$ 29.424; ROAS 4,6 no conjunto "3 Decote QD" do Meta), não porque o preço dele é melhor.

## 2. O Kit 5 "ganha 1" na conta

- Kit 5 a 119,90 = **mesmo preço do Kit 4**. Ninguém compra o Kit 4 sabendo disso: ele vira o "degrau" que mostra que a 5ª sai de graça.
- Por pedido, o Kit 5 deixa **R$ 12,50 a menos que o Kit 4** (a peça dada), mas **R$ 5 a mais que o Kit 3**.
- O custo do Meta é por pedido (~R$ 22–26 por venda no site, ver `2026-12-04_monte-seu-kit-vs-kit6.md`). Quanto maior o pedido, mais esse custo se dilui. Depois de ~R$ 24 de Ads: Kit 3 ≈ R$ 28, Kit 5 ≈ R$ 33, Kit 4 ≈ R$ 46.
- Vale se o Kit 5 tirar clientes do Kit 2/Kit 3 (pedido maior). Perde se tirar do Kit 4, mas o Kit 4 quase não vende (fora do top 10).

## 3. Referência: o que já testamos com a camiseta (Kit6 × Monte seu kit "leve 5, pague 4")

- Monte seu kit converteu **um pouco mais** por clique (5,1% × 4,4%), com o clique mais caro (campanha em aprendizado).
- **Não canibalizou** o kit fixo: os dois subiram (Kit6 55 kits e avulsa ~19 kits em 01–03/12).
- Pixel do Clent não mede a landing direito (só pela UTM da campanha).
- Conclusão daquele teste: os dois convivem. O kit fixo é a porta de entrada do anúncio e dos marketplaces; o monte seu kit pega quem quer escolher.

Benchmark de mercado (lojas de básicos e moda íntima: "leve 3 pague 2", "compre 4 leve 5", barra de progresso no carrinho): a mecânica que funciona é **uma oferta só, fácil de explicar**, com uma barra mostrando quanto falta para o prêmio. Escadas com 4 descontos diferentes confundem e não dão a sensação de "ganhei".

## 4. Recomendação

1. **Não criar Kit 5 fixo** com combinações de cor (5 cores → dezenas de Kit5x no Bling, grade difícil de manter, e o estoque da regata já está furado). O Kit 5 vira **"Monte seu kit: leve 5, pague 4"** numa landing, igual à das camisetas (bloco pronto da skill `criar-landing-page`).
2. **Manter Kit 2 e Kit 3 fixos** como estão: são a entrada do Meta e dos marketplaces e o Kit 3 vende bem. Não mexer em preço que funciona.
3. **Kit 4 fixo: tirar do site** (ou deixar fora da vitrine). Com o Kit 5 a 119,90 ele só confunde e concorre com a oferta.
4. **Na landing, uma barra de progresso simples** até 5 peças, sem desconto diferente a cada peça: "Escolhida 3 de 5 — faltam 2, e a 5ª é presente". O botão só libera com 5 (119,90). Quem quer 2 ou 3 tem o Kit 2/Kit 3 fixo, com link na própria landing. Atalho "mesmo tamanho para todas" para escolher só as cores (menos cliques no celular).
5. **Nas páginas do Kit 3 e do Kit 2:** faixa "Leve 5, pague 4 — monte o seu" com link para a landing (pega quem já está decidida e quer mais).
6. **Escada progressiva (2 = x%, 3 = y%, 4 = z%)**: não recomendo agora. Dá mais trabalho na Bagy (várias regras de promoção ao mesmo tempo, a conferir se ela aceita), mais chance de erro no carrinho, e baixaria o preço do Kit 3, que é quem mais vende. Se quiser testar depois, a escada que faz sentido é 59,90 / 84,90 / 109,90 / 119,90 (5ª grátis), mas ela custa ~R$ 5 por Kit 3 vendido (~R$ 1.700 em 90 dias no ritmo atual) sem garantia de subir o pedido.

## 5. Antes de lançar

- **Estoque**: em 27/11 a regata estava com G = 17 no total, Branco = 1, Preto P = 0 (Bling 1 + MRN II). Kit de 5 consome grade rápido: repor antes (já é pendência).
- **Custo no Bling**: Marrom (todos) e Preto GG com custo 0; Kit 2 e Kit 3 com custo 0. Corrigir para a margem da Emori/Bling sair certa.
- **Bagy**: criar a promoção "Compre 4, leve 5" na regata avulsa (como a das camisetas) e testar no carrinho: 4 peças = 119,90? 5 peças = 119,90? Com a promoção na avulsa, 1 a 4 peças saem a 34,90 cada no carrinho; por isso a landing só fecha com 5.
- **Meta**: novo anúncio para a landing com UTM própria; comparar com o conjunto "3 Decote QD" depois de ~7 dias.

---

## 6. Revisão (07/12 11:32): Kit 5 a R$ 139,60 (daniel)

O daniel definiu o Kit 5 a **139,60 = 4 × 34,90** (paga 4 pelo preço da avulsa, leva 5). Isso muda as seções 2 e 4.

| | Preço | Por peça | Desconto sobre a avulsa | Sobra sobre o custo | Depois de ~R$ 24 de Meta |
|---|---|---|---|---|---|
| Kit 3 | 89,90 | 29,97 | 14% | 52,40 | 28,40 |
| Kit 4 | 119,90 | 29,98 | 14% | 69,90 | 45,90 |
| **Kit 5** | **139,60** | **27,92** | **20%** | **77,10** | **53,10** |

- O Kit 5 passa a ser o **pedido que mais deixa dinheiro** (R$ 7,20 a mais que o Kit 4, R$ 24,70 a mais que o Kit 3) e é o único degrau com desconto maior por peça.
- **Do Kit 4 para o Kit 5, a 5ª peça custa só R$ 19,70** (contra 34,90 avulsa). É esse o empurrão: "por mais R$ 19,70, leve a 5ª".
- "Leve 5, pague 4" é verdadeiro sobre o preço da avulsa (de 174,50 por 139,60). Não dizer "a 5ª é grátis" na página do Kit 4, porque lá ela custa 19,70.
- Na Bagy fica simples: a promoção nativa **Compre 4, leve 5 na avulsa** dá exatamente 139,60, igual à das camisetas (5 × 29,90 → 119,60).

Recomendação revista:
1. Kit 5 = landing "Monte seu kit: leve 5, pague 4" por 139,60 (promoção na avulsa). Sem Kit 5 fixo no Bling.
2. **Manter o Kit 4** (agora ele não concorre: vira o degrau "faltou 1"). Na página do Kit 4 e do Kit 3, faixa "Leve 5 por R$ 139,60 — monte o seu".
3. Kit 2 e Kit 3 fixos sem mudança.
4. Escada progressiva continua fora: com o Kit 5 a 139,60, a escada atual (14% em 2/3/4 e 20% no 5) já tem o degrau no final, que é onde se quer puxar.
5. Ponto de atenção: na landing, 1 a 4 peças saem a 34,90 no carrinho (pior que o Kit 2/3/4 fixo). Por isso a landing fecha só com 5 e mostra links para os kits fixos.
