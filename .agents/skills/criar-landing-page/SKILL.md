---
name: criar-landing-page
description: Cria landing pages para o site da Maranne na Bagy como um bloco de HTML (estilo + script) pronto para colar numa landing page ou no campo Scripts — página de oferta, "monte seu kit" (a cliente escolhe cor e tamanho de cada peça e o botão põe tudo no carrinho), página de campanha ou de coleção — com estoque, preço e fotos lidos ao vivo do site, testada no site de verdade antes de colar. Use quando pedirem para criar, montar, refazer ou melhorar uma landing page, página de campanha, página de oferta, "monte seu kit", "página para o anúncio do Meta", "bloco de HTML para a Bagy", mesmo sem dizer "skill". Não é para a página de produto em si (melhorias de produto vão pelo Clent) nem para banners (peças visuais vão para o Canva).
---

# Criar landing page (Bagy)

A Bagy deixa criar uma landing page vazia e pôr nela um **bloco de HTML**. Este
fluxo faz esse bloco: um arquivo `.html` com `<style>` e `<script>` dentro de um
só `<div>`, que o daniel cola na Bagy. O agente **não tem acesso ao painel da
Bagy**: ele prepara, testa no site e entrega; quem cola e cria promoção é o
usuário.

Modelo pronto: `site/2026-12-04_monte-seu-kit-blusas-manga-34.html` (kit de 3
com preço fixo de kit, v1.1). **Comece copiando e adaptando esse arquivo**:
ele já resolve leitura de estoque, fila contra o erro 429, cores novas que
entram sozinhas, carrinho, celular e seções de conteúdo. Para "leve X, pague Y"
(vaga grátis no kit), veja `site/2026-11-30_monte-seu-kit-camisetas.html`.

## 1. Entender o pedido (antes de escrever)

Leia `pendencias.md` e, se houver preço/promoção, `regras-comerciais.md`.
Confirme com o usuário, numa mensagem curta:

- **Objetivo e de onde vem o tráfego** (campanha do Meta, banner da home,
  WhatsApp). Isso decide o título e a UTM para medir.
- **Produto(s)**: link da página do produto no site.
- **Oferta e preço final**, e **como a Bagy vai cobrar esse preço**. O bloco
  **não dá desconto**: só mostra e põe no carrinho. O preço tem de vir de uma
  promoção da Bagy (compre X leve Y, desconto progressivo, desconto por
  quantidade) que o usuário cria no painel, limitada ao produto certo.
- **A conta tem de fechar.** Ex.: "leve 5, pague 4" com avulsa a R$ 29,90 é
  R$ 119,60, não R$ 119,90. Mostre o preço calculado a partir do preço lido
  ao vivo (`4 × avulsa`), nunca um número fixo no texto.
- Atenção a promoções que já existem no site: o produto pode estar em categoria
  de outra promoção (na Black, a camiseta entrou no "Compre 2 Leve 3" e uma saiu
  grátis). Confira no teste do carrinho (passo 4).

## 2. Ler o produto

O site barra leitura por Python/curl (403). Leia pelo **navegador embutido**:
abra `https://www.maranne.com.br/` e rode no `javascript_tool` o conteúdo de
`scripts/ler_produto.js`, trocando `SLUG` (a parte da URL antes da cor).
Volta, por cor: nome, hex, URL, fotos e, por tamanho, id da variação, estoque,
preço e SKU do Bling.

Como o site guarda o produto: cada página de produto/cor tem uma linha
`product: {...},` dentro de `window.dooca` com `variations` (id, `balance` =
estoque, `price`, `images`, `attribute.name` = tamanho) e `colors` (com `url`
de cada cor). Cada página só traz as variações da **sua** cor.

Regras que já custaram tempo:
- **Uma página por vez**, com pausa: em paralelo a Bagy devolve **429**.
- Cada página pesa ~850 KB. No bloco, ponha os **ids e a primeira foto fixos**
  (tirados do passo 2) para a página abrir na hora, e leia estoque e fotos ao
  vivo em fila, começando pela cor que a cliente está vendo.
- **Cores novas entram sozinhas**: a lista fixa é só para abrir rápido. Ao ler
  cada página, o bloco compara `product.colors` com a lista e põe na fila as
  cores que faltam (nome, bolinha, fotos, ids e estoque saem da página da cor).
  Cor nova só aparece depois de carregar e se tiver estoque. Assim, cadastrar
  uma cor na Bagy não exige mexer no bloco. Teste: tire uma cor da lista fixa
  e veja se ela aparece com os ids certos e entra no kit.
- **Cor sem estoque nenhum fica escondida** e volta sozinha quando repor. Se o
  usuário disser "faltou a cor X", confira o estoque real (Bling 1 + MRN II,
  regra do `AGENTS.md`) antes de mexer: na blusa 3/4 Verde Salsa o Bling 1
  tinha centenas e o MRN II o mesmo negativo, soma 0, igual ao site.
- **Não use a API GraphQL da loja** (`shop_ctx.api_url`): o acesso foi barrado
  como não autorizado. Fique nas páginas públicas e nas rotas do carrinho abaixo.

## 3. Escrever o bloco

Salve em `site/<AAAA-MM-DD>_<nome-da-pagina>.html`. Estrutura obrigatória:

1. **Comentário no topo**: o que faz, URL da landing, de que promoção da Bagy
   depende, como desligar, versão e data.
2. **Um só `<div id="<prefixo>-root">`** envolvendo tudo. Todas as classes e ids
   com o prefixo (`mk-`, `bf-`…) para não brigar com o tema da Bagy.
3. `<style>` dentro da raiz, regras sempre começando por `#<prefixo>-root`.
4. `<script>` dentro da raiz, numa função que se executa sozinha, com trava:
   `if (root.getAttribute("data-on")) return; root.setAttribute("data-on","1");`
5. Sem crase nem `${}` no script (atrapalha o teste) e sem bibliotecas externas.

Carrinho (rotas que funcionam, testadas):
- **Adicionar:** `POST /action/cart/add` com corpo
  `variation_id=<id>&quantity=<n>` (form-urlencoded, `credentials: "same-origin"`).
  Para várias peças, uma chamada por variação, **em sequência**; depois
  `location.href = "/carrinho"`.
- **Ler:** `GET <shop_ctx.api_checkout_url>/carts/<token>/simple` com cabeçalho
  `shopid: 117607`; o token está no cookie `_dc_cart`. Sem `/simple`, o carrinho
  completo mostra os descontos aplicados (`discount_buy_and_get`,
  `discount_progressive`).

Layout e conteúdo (o que funcionou no Monte seu kit):
- Visual do site: fundo claro, tipografia do tema (`font-family: inherit`), uma
  cor de destaque só. Título grande com a oferta ("Leve 5, pague 4"), preço "de
  / por" e preço por peça.
- Tamanho sem estoque **riscado**; não deixar escolher mais do que o estoque.
- Progresso visível ("Faltam 2 para ganhar…") e botão que muda de texto.
- No celular (375 px): sem rolagem lateral; barra fixa com o botão quando ele
  sai da tela, subindo o WhatsApp e o selo do Google para não cobrir.
- Seções de apoio: destaques do tecido, como funciona (3 passos), medidas com
  "veste do 36 ao 46", cuidados, dúvidas com link de trocas. Medidas e tecido
  saem da descrição do produto (`guias/descricao-produto.md`).
- Vídeo só se existir: deixe a seção escondida e ligada a uma variável.
- **Medição:** o bloco precisa avisar os pixels, senão a Meta não vê produto nem
  carrinho. Dispare os eventos internos da Bagy com `document.dispatchEvent`:
  `tracker.viewProduct` (1 vez por cor vista) e `tracker.addToCart` (1 vez por
  kit, depois de pôr no carrinho, esperando 0,9 s antes de ir ao `/carrinho`).
  Eles mandam para Meta (navegador + API de Conversões) e GA4 sem contar em
  dobro; **não chame `fbq` direto**. Veja `track` e `trackView` nos modelos
  `site/*monte-seu-kit*.html`. O `variation_id` é o id do catálogo. Use também
  a UTM da campanha.

Banner ou arte para divulgar a página: segue a regra do `AGENTS.md`
(editável no Canva, PNG e molde nesta pasta).

## 4. Testar no site de verdade (sem mexer na loja)

1. Prepare: `python3 .agents/skills/criar-landing-page/scripts/preparar_bloco.py site/<arquivo>.html --teste <scratchpad>/teste.js`
   (Windows: `py`). Ele troca acentos por código ASCII (a Bagy já estragou
   acento colado), aponta o que falta na estrutura e grava um `.js` que
   injeta o bloco numa página.
2. No navegador embutido, abra `https://www.maranne.com.br/` e rode o conteúdo
   do `teste.js` no `javascript_tool`. (O navegador não carrega arquivo de
   `localhost` dentro do site: o conteúdo tem de ir colado.) Nada muda na loja:
   só a sua aba vê o bloco.
3. Confira: todas as cores carregam com estoque (nenhum 429 sem nova tentativa),
   preço certo, tamanho esgotado riscado, montar o kit inteiro, foto da tela.
4. **Carrinho de teste:** clique em comprar, leia o `/carrinho` e confira o
   **total com a promoção da Bagy**. Se o total não for o prometido, pare e
   avise: a promoção não está certa. Depois **esvazie o carrinho** (botões
   "remover" do /carrinho) e diga que nada foi comprado. Nunca finalize compra.
5. Celular: `resize_window` com `preset: "mobile"`, injete de novo, confira sem
   rolagem lateral e a barra fixa; volte com `preset: "desktop"`.

## 5. Entregar

Diga ao usuário, em passos:
1. Criar/conferir a promoção na Bagy (regra exata, só no produto).
2. Criar a landing page (ou abrir a existente) e colar o arquivo inteiro num
   bloco de HTML, no lugar do anterior se for nova versão. Se o bloco não rodar
   script, usar o campo Scripts da loja limitado à URL da página.
3. Avisar quando estiver no ar: aí confira a página publicada (computador e
   celular) e repita o teste de carrinho.
4. Link para a página nos lugares de entrada (banner, página do produto
   parecido, anúncio com UTM).

## 6. Registrar

Marco `#tema/site` (e `#tema/promocoes` se houver oferta) no log do dia, com
`#sku/` e `#loja/site-bagy`: arquivo, URL, o que a página faz, de que promoção
depende, o que foi testado (e o que não foi), carrinho esvaziado. Em
`pendencias.md`: colar na Bagy, promoção, teste no ar, medição (data para rever
a conversão). Nova versão de uma página: atualize o comentário do topo e use o
mesmo arquivo.
