# Pendências

Lista única do que está em aberto. **Leia no começo de cada conversa de trabalho.**

- Uma linha por item: `- AAAA-MM-DD · quem · o que falta → log de origem`.
- Resolveu: **apague a linha** e registre no log o que foi feito. Mudou: edite a linha.
- Item com prazo vai em "Com data", em ordem de data.
- Nunca aponte para arquivo temporário de conversa (scratchpad); o que for preciso para continuar fica nesta pasta.

Migrada do log em 2026-11-12. Os itens abaixo estavam abertos **segundo o log**; o que já foi resolvido fora das conversas pode ser apagado.

## Com data

- 2026-11-28 · daniel · Regata decote quadrado 2501141: repor (estoque real 321 peças, G = 17 no total, Branco = 1, Preto P = 0). Sem isso o conjunto "3 Decote QD" do Meta (ROAS 4,6) fica parado → log 2026-11-27 21:29 e 21:45
- 2026-11-28 · daniel · Site Bagy: scripts da Black e do aviso no ar (conferidos em 28/11); ver no celular se a caixa pulsa e se a barra some ao fechar; promoção Compre 2 Leve 3 na Bagy: 6 kits em Novidades estão saindo grátis (aponta para Pijamas, Pijamas manga longa e Novidades) — tirar os kits de Novidades ou ajustar a regra; trocar o banner da home ("SAVE THE DATE 26/11"; versão A pronta: 1580×450 e 820×1000 em `site/banners-black-friday/`); confirmar a data de fim (30/11?); conferir a conversão no GA4 (base 4,8% em 27/11); apagar os dois scripts depois da campanha → log 2026-11-28
- 2026-11-29 · daniel · WhatsApp da Black: lotes 73 e 74 ligados às 9h56 (conferir no painel se o intervalo está zerado e se o botão "Ver novidades" está no modelo); texto do carrinho com a Black; medir em 01/12 (controle × envio, GA4 utm bf26); segunda onda (121–365 dias) a decidir → log 2026-11-29 09:56 e analises/2026-11-28_whatsapp-black-friday.md
- 2026-11-30 · daniel · Ver o resultado dos 3 conjuntos religados em 27/11 (Kit 2 alça poliamida, regata poliamida kit23, Kit 3 blusa 3/4, R$ 100/dia cada); pausar os que ficarem com ROAS abaixo de ~3 → log 2026-11-27 21:36
- 2026-11-30 · daniel · Meta do site até a Cyber Monday: subir o "Kit 5 camiseta" (ROAS 6,2), fazer uma live, corrigir a grade furada (camiseta renda M, 2 calças P/M, macacão, kit um ombro) → log 2026-11-27 21:29
- 2026-11-30 · daniel · Cyber Monday: decidir oferta do site (modelo do 11.11), Meta de volta a ≥ R$ 3.400/dia e ACOS da Em Alta (Lilih e Lilih2) a ~15% até 30/11, voltando em 01/12 → log 2026-11-27 20:50
- 2026-11-24 · daniel · Rever a automação de promoções do ML com 4 dias completos (vendas dos itens que entraram, margem, Kit 2/camiseta/Kit 3 da Lilih que pararam em 20/11) → log 2026-11-20 22:52 e analises/2026-11-20_automacao-promocoes-ml.md
- 2026-12-01 · daniel · Laura (Clent): tirar o bloco [BLACK FRIDAY] das Políticas adicionais (ela já foi instruída a não oferecer depois de 30/11 23h59); decidir se "promoção não tem troca" vale para o pedido inteiro do leve 3 ou só para a peça grátis → log 2026-11-28 18:41
- 2026-12-01 · daniel · Acaba a Moda Nov26 no ML (Pantalona 64,00; Kit 3 68,00; Kit 5 119,90; Tule segunda pele 30,00) e a Black Friday 2026: decidir o que vem depois → log 2026-11-03 12:47
- 2026-12-03 · daniel · Acaba o desconto "11.11 Kits Maranne" da Shopee (id 521834793742377); decidir se termina antes → log 2026-11-03 12:47 e 2026-11-04 20:13
- 2026-12-07 · daniel · Kit23 no site: lançar a semana 30/11–06/12 em `analises/acompanhamento-pagina-kit23.md` (toda segunda, Clent 7d). No ar desde 30/11: tabela de medidas, caixa "cada peça sai por R$ 34,95" e selo "mais vendido"; falta tirar "Kit23" do título → log 2026-11-30 13:23
- 2026-12-09 · daniel · Monte seu kit × Kit6: rever o ROAS da campanha Meta DEZEMBRO 26 (landing) depois do aprendizado (em 02–03/12: 5,2 × 6,6 do Kit6, CPC 1,35 × 0,96); disparar o evento de carrinho no botão do bloco; renomear o anúncio "KIT 5 119,90" → log 2026-12-04 10:24 e analises/2026-12-04_monte-seu-kit-vs-kit6.md
- 2026-12-14 · daniel · Kit 5 camisetas (Kit6) no site: melhoria Clent nº 2 no ar desde 30/11 (preço por peça + selo mais vendido) — medir 2 semanas cheias (Clent navegacao_resumo, entrada /kit-5-camisetas-de-malha-de-viscose-e-elastano-gola-v-2/kit6; base 2,83% compra e 274 kits/30d); reportar ao Clent que os blocos de tamanho esgotado não aparecem; conferir no Bling o G/GG dos kits (riscados no site); 2ª rodada (destaques, título sem "Kit6", complete o look) → log 2026-11-30 e analises/2026-11-30_pagina-kit5-camisetas.md

## Promoções e ads

- 2026-12-04 · daniel · Sistema 360 de modelo virtual + try-on + vídeo + voz para tráfego pago: pesquisar/comparar FASHN API × Nano Banana Pro × Kling 3.0 / Veo 3.1, fazer teste cego de voz em PT-BR (Qwen3-TTS 1.7B local × ElevenLabs v3 × MiniMax/Fish) e decidir piloto com 10 SKUs (5 lisos + 5 estampados) → log 2026-12-04 23:40 e 23:46 e analises/2026-12-04_sistema-360-modelo-virtual-video.md
- 2026-12-04 · daniel · Landing Monte seu kit 3 blusas manga 3/4 (`site/2026-12-04_monte-seu-kit-blusas-manga-34.html`): criar a promoção na Bagy (3 blusas 8405336 = R$ 109,90; se outro valor, mudar DESCONTO_KIT), criar a landing e colar o bloco; depois testar o carrinho (total 109,90) e esvaziar; link com UTM no anúncio do Meta (conjunto "Kit 3 blusa 3/4"); Kit 3 fixo 8405345 está com estoque 0 no site → log 2026-12-04 10:49
- 2026-12-02 · daniel · Análise 360 pós-Black — decidir as ações: reforçar nos marketplaces (já anunciados, vendem pouco) pantalona poá 2610161, camisa acetinada 26072702 e Kit 2 renda 2605084Kit2; levar ao ML/Shopee o Kit 2 pantalona 25128Kit2; pausar/baixar alvo de [DAH] CAMISETA RENDA BARRA (ACOS 27%) e VARIADOS na Lilih; subir alvo da Campanha Mercado Livre da Lilih2 (6,3%); subir GMV Max do TikTok; destino do botão "Ver novidades" (/news converte 0,85%); checkout e carrinho do site (recuperação 6,4%); pôr Kit 2/Kit 3 camiseta no site; conferir na Emori os Ads do ML de 01/12 (vieram zerados) → log 2026-12-02 10:26 e analises/2026-12-02_analise-360-pos-black.md
- 2026-12-02 · daniel · Lançamentos do site fora dos marketplaces — clonar para ML (Lilih/Lilih2), Shopee, TikTok e Amazon (antes, conferir estoque real de cada um): Kit 2 um ombro poá 2605087Kit2 e unitária 2605087 (sem estoque real em 02/12 — só depois de repor; rascunho ML Emori 157a761f9dc44ff6 pronto para o Kit21M, log 12:16), short saia 26111704, Kit 2 peplum 2601101Kit2 e unitária 2601101; levar ao ML e à Shopee a calça crepe 26072205 e a camisa social crepe 26072204 (e pôr o custo delas na Emori, hoje 0); levar ao ML e ao TikTok a regata gola alta 2605086Un → log 2026-12-02 12:10

- 2026-12-01 · daniel · Banner Novidades da home (1920×650 e 650×900, `site/banners-novidades/novidades-home-*`; editáveis no Canva: https://www.canva.com/d/U3cyb2phVrQNJcn e https://www.canva.com/d/wtd1qk561NNivma): subir na Bagy no lugar do banner da Black, com link para a categoria Novidades; conferir no celular → log 2026-12-01 00:05 e 00:08
- 2026-12-01 · daniel · Banner Kits essenciais da home (1920×650 e 650×900, `site/banners-kits-essenciais/`; Canva https://www.canva.com/d/U2KpHZ30svGoXln e https://www.canva.com/d/gTn1BMZsSGldskM): subir na Bagy com link para Kit Básicos; mostra preços (69,90 / 99,90 / 119,90) — trocar o banner se o preço mudar → log 2026-12-01

- 2026-12-01 · daniel · Página "Monte seu kit" (no ar com o bloco v1; promoção leve 5 pague 4 criada na Bagy pelo daniel): testar no carrinho se 5 camisetas dão R$ 119,60; colar o bloco v2 "Leve 5, pague 4" (`site/2026-11-30_monte-seu-kit-camisetas.html`) no lugar do atual e conferir no celular; subir o banner da home (`site/banners-monte-seu-kit/`, 1920×650 e 650×900; versão 2 com modelos sem fundo; editável no Canva: https://www.canva.com/d/dDq08DSAfY97d5S e https://www.canva.com/d/95E2oZyjR_BwTqw) com link para a página; decidir se o Kit6 fixo (R$ 119,90) acompanha os 119,60; gravar um vídeo curto das cores e pôr em `VIDEO_URL`; pôr link na página do Kit6 → log 2026-11-30 19:50 e 2026-12-01 11:33, 12:03, 12:09 e 17:39

- 2026-11-30 · daniel · Fluxo Clent nº 5 (oferta + cupom 10% 15 dias após a entrega) criado desligado, modelo aprovado. Antes de ligar, no painel: reentrada 30 dias, imagem do cabeçalho = foto da oferta, conferir se as respostas no 4246 oficial ("só disparos") chegam ao atendimento, ver se o cupom soma com promoções da Bagy; decidir compra mínima, lembrete de vencimento e categorias → log 2026-11-30 17:10 e analises/2026-11-30_fluxo-oferta-pos-entrega.md
- 2026-11-29 · daniel · Página do Kit 2 blusas renda (Kit23, entrada nº 1 do site): repor Offwhite 2605084 (M = 0; P 17, GG 20) ou apontar o anúncio do Meta para o Kit22 até repor; decidir os passos 2–7 do plano (título sem "Kit23", caixa "cada blusa sai por R$ 34,95", guia de tamanho, descrição, avaliações, selo mais vendido); conferir se o kit entra no Compre 2 Leve 3 → log 2026-11-29 16:06 e analises/2026-11-29_conversao-pagina-kit.md
- 2026-11-27 · daniel · Megaeventos (12.12, Natal, 2027): decidir se cria regra de margem de evento (~8–10% em 3 a 5 produtos-âncora por 3–4 dias), verba reservada de Meta/Ads e calendário 11.11 × BF → log 2026-11-27 20:50 e analises/2026-11-27_black-friday.md

- 2026-11-15 · daniel · Bagy: decidir se tira a categoria Blusas R$19 (1298822) do site, já que os preços voltaram → log 2026-11-15 23:47

- 2026-11-03 · daniel · Baixar o ACOS alvo do Combo 3 (Em Alta, Lilih2) e da camiseta gola V (Em Alta, Lilih) para a margem voltar acima de 15% → log 2026-11-03 14:50
- 2026-11-03 · daniel · Ads da Lilih: decidir se religa (subir ACOS alvo da Em Alta; não religar a QUEIMA TULE como estava); definir qual conta do ML anuncia cada kit → log 2026-11-03 12:14
- 2026-11-03 · daniel · 2605084 no ML: tentar de novo Premium → Clássico na lilih → log 2026-11-03 20:20
- 2026-11-04 · daniel · Conferir no painel da Shopee se as 34 variações estão a 65,16 e 34,71 (a Emori contava 33) → log 2026-11-04 20:13
- 2026-11-04 · daniel · TikTok: conferir preço, estoque e GMV Max (a queda de 06/11 passou: R$ 123/dia em 03–12/11) → log 2026-11-04 18:44 e 2026-11-13 12:17
- 2026-11-13 · daniel · Pantalona Lilih MLB3999624839 e Tule segunda pele Lilih2 MLB3286413799: decidir saída da Moda Nov26 (desconto sem volume; tule com 10%) → log 2026-11-13 12:17
- 2026-11-19 · daniel · Shopee com margem de 6,5% (lucro −20% com vendas +78%): conferir no Seller Center por que a taxa subiu de 29% para 34% (~R$ 55/dia); simular preço da camiseta unitária 16988614733 (4,8%, R$ 1,41/peça); baixar para ~3–5% ou encerrar o desconto "11.11 Kits Maranne" (Kits 2 e 5 a ~5–8% com o Ads de grupo) → log 2026-11-13 12:17 e 2026-11-19 16:45
- 2026-11-19 · daniel · Ads Shopee: decidir a campanha de grupo "Kit 2 camisetas básicas" junto com o desconto 11.11 Kits (as duas juntas deixam ~8%); simular a camiseta unitária 16988614733 a R$ 31,90–32,90 (leva metade da GMV Max da loja com R$ 1,58/peça); conferir o estoque da pantacourt 3969027920 antes do Ads → log 2026-11-19 17:53 e analises/2026-11-19_shopee-ads.md
- 2026-11-19 · daniel · Ads ML: tirar o Kit 2 Lilih MLB2895199720 da Em Alta ou baixar o alvo (ACOS 26%); tirar a manga 3/4 Lilih MLB5353470708 da VARIADOS (ACOS 21%, margem 9,9%) → log 2026-11-19 16:45
- 2026-11-13 · daniel · Lilih2 abaixo de 15%: Combo 5 MLB3272093035 (12,0%; Impulsione até 20/02/2027 — considerar sair depois de 01/12) e Kit 2 MLB3375267590 (13,3%) → log 2026-11-13 12:17 e 2026-11-19 16:45
- 2026-11-13 · daniel · Estoque: repor a Pantacourt Shopee 3969027920 (zerada); conferir no Bling a Pantalona 25128 (em 25/11: 22 un no anúncio da Lilih MLB3999624839, ~10 dias) → log 2026-11-13 12:17
- 2026-11-25 · daniel · Lilih2 caiu 25% (18–24/11): ver no painel do ML se o Combo 5 MLB3272093035 e o Kit 2 MLB3375267590 saíram da Black Friday em 19/11 (conversão caiu à metade com o mesmo preço); se sim, reentrar com 3% → log 2026-11-25 19:27 e analises/2026-11-25_vendas-oportunidades.md
- 2026-11-25 · daniel · Ads: pausar a GMV Max da blusa renda unitária Shopee 119754000 (ACOS 39%, margem −12%); tirar a pantacourt Shopee 3969027920 (estoque 0) e a Lilih2 MLB3287257291 (ACOS 15%) do Ads; pôr a manga 3/4 Lilih2 MLB4106330791 (21%) e a camisa crepe 26072702 (21–23%) em Ads; religar "CALÇA PANTALONA 25128" na Lilih2 depois de repor; subir o orçamento da GMV Max do TikTok (ROAS 12, margem 22%); revisar a VARIADOS da Lilih (lucro R$ 13 com R$ 95) → log 2026-11-25 19:27
- 2026-11-25 · daniel · Conjunto cardigan + shorts 2309181 (MLB3524499381 reativado em 25/11): conferir no ML se o estoque das variações bate com o Bling (Sahara 42, Nômade 17, Miragem 15, Duna 9); trocar título e foto principal (Folhagem Tropical está zerada; quem tem estoque é Sahara/Nômade/Miragem); incluir a cor Raízes (9 un no Bling, fora do anúncio); decidir o preço (ML 94,38 × Bling/TikTok 99,90); acrescentar as cores novas no MLB4243960166 da Lilih2; clonar para a Shopee → log 2026-11-25 19:42
- 2026-11-25 · daniel · Produtos sazonais: Réveillon (peças Offwhite, kit branco), pijamas para o Natal (conferir estoque), Kit 2 pantalona 25128 (só no TikTok, 38%) para ML e Shopee → log 2026-11-25 19:27
- 2026-11-03 · juliana · Conferir a alíquota de imposto por loja na Emori → log 2026-11-03 11:38
- 2026-11-03 · aline · Conferir o CMV de 25343 e 25764 na Emori → log 2026-11-03 11:38
- 2026-11-06 · daniel · Informar promoções e mudanças de Ads de junho a outubro, se houver registro → log 2026-11-06 15:21

## Amazon

- 2026-11-29 · daniel · Atributos Amazon: os 461 de blusa/camisa foram gravados. Falta: preço sugerido (list_price) em 36 anúncios antigos da 2007113 + pijama 20102010 + túnica 2007113Kit23P (sem ele a Amazon recusa qualquer mudança) — decidir o valor; pantacourt 1975003 (bottoms_size P/M/G): a Emori manda campos que a Amazon recusa, reportar à Emori ou fazer no Seller Central; 16 kits 2007113 na categoria ANTENNA; conferir a gola da alcinha 231747 (gravei Decote redondo) → log 2026-11-29 15:25
- 2026-11-04 · daniel · 2605084: decidir o preço (vínculo 44,90 × Amazon 39,90) e ver se sai de inactive/estoque 0 → log 2026-11-04 20:07
- 2026-11-04 · daniel · 25343Kit3: estoque chegou? Origem dos R$ 103,21; quais 4 SKUs vinculados não estão no anúncio; corrigir a imagem → log 2026-11-04 20:27 e 2026-11-05 13:02
- 2026-11-04 · daniel · Tule 1911283ZebraPreta: título saiu "Camisa" e pode faltar o aviso de top não incluído; conferir variações (SKUs com ç), preço e estoque → log 2026-11-04 20:34
- 2026-11-05 · daniel · Kits 2007113: Kit 5 e Kit 2 com categoria ANTENNA e taxa de 28,76% (testar troca no ASIN B0D5K16C95; falta o formato de list_price); decidir se Kit314 a Kit318 entram → log 2026-11-05 11:34, 12:26 e 13:13
- 2026-11-05 · daniel · Pantalona 25128: conferir estoque e status; confirmar composição e país de origem; conferir se o vínculo solto do pai (id 1017062057) foi removido → log 2026-11-05 11:34 e 13:13
- 2026-11-05 · daniel · Lote de 12 clones: ASIN do 25764Kit3; preço e estoque que o Bling mandou; descrição do 231747Kit2 (cita só 2 opções de cor) e do 25764Kit2; fotos principais em dúvida (macacão Vermelho e Marinho com a mesma imagem); preços de 2610161, 2605086Un, 2605086Kit2 e 26072702 → log 2026-11-05 18:04
- 2026-11-05 · daniel, aline · GTIN: 12 GTINs do macacão 2605085 batem com ASINs de terceiros; descobrir a origem na planilha; conferir a isenção de GTIN no Seller Central → log 2026-11-05 16:24 e 18:04
- 2026-11-06 · daniel · 26072205 e 26072204: conferir ASINs, preço e estoque; cadastrar custo (0 no Bling e na Emori); ver por que 26072702 está fora de venda; escolher entre os 10 próximos → log 2026-11-06 00:16
- 2026-11-15 · daniel · Clone da camiseta 2007113Un (MLB3286347431): conferir se o estoque do Bling chegou às 24 variações e se o preço ficou 33,65; Vermelho está paused. O anúncio antigo (ASINs B0D6…, SKUs `2007113Un…`) não tem vínculo no Bling 1: decidir se vincula ou encerra (os dois juntos competem) → log 2026-11-15 23:43
- 2026-11-25 · daniel · Saldo negativo no Bling MRN II (ex.: 2605084OffwhiteM −213, 25343UnOffwhiteP −209, 2007113UnPretoG −862) puxa para baixo o estoque multiempresa que vai a todas as lojas: entender de onde vem (vendas baixando no MRN II sem entrada?); o estoque válido é a soma das duas contas. A taxa da Amazon quase não aparece na Emori (R$ 1,97 em 18–24/11) → log 2026-11-25 23:52
- 2026-11-26 · daniel · Regata decote quadrado na Amazon (B0HT1MJH1P un. 39,90 / B0HT1DZWN1 Kit 2 59,90, vinculados no Bling 1): conferir no Seller Central as fotos principais e se todas as 72 variações têm ASIN e estoque; resolver o saldo do MRN II (Branco e G zerados na soma) → log 2026-11-26 17:41 e 22:37
- 2026-11-05 · daniel · Entender por que a Amazon vende pouco (R$ 334 em 90 dias) → log 2026-11-05 10:50

## Cadastro
- 2026-11-30 · daniel · Tabela de medidas com croqui da camiseta gola V (kits de 5) pronta em `site/tabelas-medidas/` e no Canva (DAHcbWf3UhA): subir no site/marketplaces; confirmar se a barra é medida deitada (metade) e a cintura é a volta inteira → log 2026-11-30 18:41
- 2026-11-30 · daniel · Tabela de medidas com croqui da blusa oversized com renda (Kit21/22/23): já está no site (Kit23, galeria e Guia de tamanhos); falta subir nos marketplaces e conferir Kit21/Kit22 no site → log 2026-11-30 11:55

- 2026-11-26 · daniel · Atributos ML que a descrição não resolve: fechamento das calças couro PU (6 anúncios, "estilo legging"); cintura e caimento do shorts MLB5783582112 e do conjunto colete MLB5904099438; composição do conjunto cardigan Duna MLB5904073144 (descrição copiada do conjunto colete — corrigir); GTIN repetido da manga 3/4 MLB5353470708; peso/medidas 0 em vários kits; conferir se sobrou anúncio fora das listas e se a nota de qualidade subiu → log 2026-11-26 16:52
- 2026-11-03 · daniel, aline · 26101301 (blusa de tule manga curta): medidas, fotos (Drive e Bling) e publicar nos canais → log 2026-11-03 15:31
- 2026-11-17 · daniel, aline · Short saia 26111704: descrição (daniel manda), composição/tecido, conferir NCM 6104.63.00 (copiado do shorts 2589), estoque e publicar nos canais → log 2026-11-17 17:58
- 2026-11-17 · daniel, aline · Calças wide leg 26111701/02/03: conferir o NCM 6104.69.00 (copiado de jeans de malha), preencher composição/tecido, descrição, estoque e publicar nos canais → log 2026-11-17 16:40
- 2026-11-03 · daniel · 2601101 e 2601101Kit2: enviar medidas; confirmar a composição do suplex do peplum (cadastrado 98/2) → log 2026-11-03 11:05

## Equipe e sistema

- 2026-11-02 · daniel · `pessoas.md`: definir o que juliana e carol aprovam → log 2026-11-02
- 2026-11-03 · daniel · Registrar a resposta da Emori à lista `analises/2026-11-03_melhorias-emori.md` → log 2026-11-03 16:48
- 2026-11-12 · daniel · Decidir se as fotos de `combos/` saem do git (30 MB) e se criamos uma revisão mensal da wiki → log 2026-11-11 14:11
