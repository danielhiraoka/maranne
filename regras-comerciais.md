# Regras comerciais

Decisões **em vigor** sobre preço, promoção, ads e Amazon. Leia antes de propor ou executar qualquer uma dessas ações.

- Regra nova ou mudada: edite aqui e registre no log (`#tema/<assunto>`, tipo `decisão`). Cada regra aponta para o log onde nasceu.
- Aqui só entra o que vale daqui para frente. Decisão pontual (um anúncio, uma data) fica só no log.
- Regras de cadastro, título e descrição ficam em `guias/descricao-produto.md` e nas skills.

## Preço

- Mudança de preço em qualquer loja só com aprovação do **daniel** (ver `pessoas.md`).
- Mudança em lote: antes de alterar, salvar os preços atuais em `precos/<data>_<loja>-<tema>-antes.csv` e registrar no log o caminho do CSV. → log 2026-11-11 09:57
- Desconto com prazo: anotar a data de fim em `pendencias.md` ("Com data"). Sem prazo definido: anotar em "Descontos ativos sem data de fim".
- Bagy: o preço fica nas variações e no produto pai. Para a vitrine mostrar "de X por Y", o pai precisa do preço novo e do preço "de". → log 2026-11-11 11:16
- Bagy, categorias de desconto (ex.: "Desconto de 30%"): o % é calculado sobre o **preço cheio** (o preço "de", quando existe; senão o preço atual), arredondado para baixo na dezena (37% → 30%), teto na maior faixa. Desconto vale para **todas as cores**. Entra na categoria-mãe da ação e na faixa, sem tirar as categorias atuais. → log 2026-12-12
- Bagy, cupom × promoção (compre X leve Y): não acumulam e o cupom **substitui** a promoção mesmo quando dá menos desconto (Monte seu kit: 119,60 → 134,55 com BEMVINDAMRN). Anúncios de landing com promoção não devem oferecer cupom. → log 2026-12-14 11:55

## Promoções (ML e Shopee)

- Só aderir se a **margem depois do desconto, já com o Ads da última semana, ficar em 15% ou mais** (alvo perto de 20%). Mostrar a simulação antes de aderir. → log 2026-11-03 12:47 e 2026-11-04 19:58
- ML, ofertas DEAL (11.11, Black Friday): os 13% são sugestão; o desconto pode ser editado até cerca de 3%. Quando 13% não fecha a margem, usar o mínimo (3%). Nas Smart (Moda, Impulsione) o desconto é fixo. → log 2026-11-03 14:41
- Kits no ML: entrar com 3% nas DEAL. → log 2026-11-03 14:50 e 20:20
- Se a margem cai abaixo de 15% por causa do Ads, o caminho é baixar o ACOS alvo da campanha, não sair da promoção. → log 2026-11-03 14:50
- Shopee: o desconto criado pela Emori dura 30 dias por padrão; campanhas da plataforma só pelo Seller Center. → log 2026-11-03 12:47

## Tipo de anúncio no ML

- Premium paga 19% e Clássico 14%. Preferir Clássico quando a margem está apertada. → log 2026-11-03 14:41
- A Emori não troca o tipo; a troca é no painel do ML, e o ML pode recusar. → log 2026-11-03 14:50 e 20:08

## Ads
- **Google Ads: só uma compra principal** ("Website purchases", tag do Google). A compra importada do GA4 fica como secundária; com as duas principais, cada venda contava 2× e inflava o ROAS e o lance (log 2026-12-18 00:08).
- **Google Ads: estrutura (23/12/2026), até R$ 200/dia no fim do ano (decisão do Daniel; antes R$ 300).** Marca ("TRÁFEGO - MARCA") R$ 50, só Pesquisa; "SHOPPING - TODOS OS PRODUTOS" R$ 100, Shopping padrão com a marca negativada; "PESQUISA - CALÇAS" R$ 50, palavras de frase/exata. Performance Max pausada: gastava 81% no Discover sem vender. Todas: Brasil, meta só Compras, IA Max desligada (log 2026-12-18 10:12 e 10:30; 2026-12-23 20:52).
- **Merchant Center: frete = taxa fixa R$ 15, prazo 1–4 dias úteis** (sem frete grátis hoje). Se a loja mudar o frete (frete grátis acima de X, novo valor médio), atualizar a política "Frete de Maranne" no mesmo dia. Atualizações automáticas de preço e disponibilidade ligadas; frete automático desligado (log 2026-12-18 15:20 e seguinte).
- **Pixel da Meta: "Eventos automáticos" desligado** (pixel 257293695419988). Em 11/12/2026 a IA da Meta criou uma Compra no clique de "FINALIZAR COMPRA" do carrinho e inflou as vendas ~5×, derrubando a conversão. A Compra vem só da integração Bagy + API de Conversões; não religar nem aceitar eventos sugeridos pela Meta (log 2026-12-17 23:54).

- Ads na Emori é só leitura: mudanças de campanha, orçamento e ACOS são feitas no painel de cada plataforma e contadas aqui para registro. → log 2026-11-06 15:09

## Amazon

- Anúncios novos entram por clone (Emori) de um anúncio do ML, Shopee ou TikTok; depois, vínculo no Bling pela skill `vincular-amazon-bling`.
- **Preço = o do Mercado Livre**, não a sugestão da Emori. Sem anúncio no ML: preço do canal de origem, igual ao do Bling. → log 2026-11-05 15:47 e 2026-11-06 00:01
- Grade completa: subir todas as variações do Bling. Se o anúncio do ML não tem a grade inteira, clonar do anúncio da Shopee que tem, com o preço do ML. → log 2026-11-26 17:41
- Atributos padrão: faixa etária Adulto; cuidados Lavagem à máquina; tamanho especial Padrão; cores pela composição do Bling. → log 2026-11-04 20:27 e 2026-11-05 15:47
- GTIN: enviar **sem GTIN** (isenção). Nunca aceitar troca de model_number que ligue a peça a um ASIN de terceiro. A isenção ainda precisa ser conferida no Seller Central (ver `pendencias.md`). → log 2026-11-05 16:24
- Envio que demora ou dá timeout: **não reenviar**; conferir antes no Seller Central ou na Emori se o anúncio foi criado. → log 2026-11-05 11:24
