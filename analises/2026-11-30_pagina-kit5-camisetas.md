# Página do Kit 5 camisetas gola V no site: plano de melhorias com o Clent (30/11/2026)

Página: `maranne.com.br/kit-5-camisetas-de-malha-de-viscose-e-elastano-gola-v-2/kit6` (Kit6 = preta, pink, mostarda, branca, azul).
IDs no Clent (para os blocos): produto **887** (kit, R$ 119,90, de R$ 179,90); camiseta avulsa **611** (preço cheio R$ 35,90, remarcada para R$ 29,90). Bagy product_id 5922630.
Mesmo método do Kit23: `analises/2026-11-29_conversao-pagina-kit.md`. O Clent já tem a melhoria nº 1 (Kit23: `kit_vantagem` + `mais_vendido`) no ar.

## Números
- 3º mais vendido do site em 31/10–29/11: **274 kits** (= 1.370 camisetas), R$ 31,4 mil. No mês anterior: 354 kits (−23%).
- Entrada → compra 2,83% (12/10–29/11), média do site 2,47%. Antes da Black, o Meta tinha ROAS 6,2 no "Kit 5 camiseta".
- Conta do kit (correção do daniel em 30/11: a avulsa é R$ 35,90, está remarcada a R$ 29,90): 5 × R$ 35,90 = R$ 179,50 → kit R$ 119,90 = **R$ 23,98 cada camiseta, economia de R$ 59,60**. Com a avulsa remarcada, a economia real hoje é R$ 29,60 (5 × 29,90 = 149,50).

## O que a página tem hoje (celular, 30/11 19h)
- Título em CAIXA ALTA com o código: "KIT - 5 CAMISETAS … GOLA V **Kit6**". "Outras cores" = Kit1, Kit2, Kit3, Kit6…Kit10 (só miniatura e código).
- Preço: "33% OFF", R$ 179,90 → R$ 119,90, 6× sem juros. Não diz quanto sai cada camiseta.
- 17 fotos + tabela de medidas com croqui já na galeria e no "Guia de tamanhos". Sem vídeo.
- **Estoque do site (Clent): G e GG esgotados em quase todos os kits.** Kit6 P 74 / M 124 / G 0 / GG 0; Kit7–Kit10 e Kit1 iguais (G e GG 0); só Kit2 (5 pretas) tem G (31) e Kit3 (5 brancas) tem GG (28). A cliente G/GG que chega pelo anúncio do Kit6 vê o tamanho riscado e não tem para onde ir. (Conferir no Bling 1 + MRN II antes de concluir que falta produção.)
- Descrição: texto corrido com erros ("Viscolyra", "podrinha", "Altura: 1.55cm", "Deste forma", Kit 7–10 sem o "1" antes de "Camiseta Rosa Chiclete"). Medidas e sugestão de tamanho só no meio da descrição.
- Sem selo de mais vendido, sem avaliações.

## Plano: o que o Clent resolve (melhoria nova no produto 887)

| # | Bloco Clent | Lugar | O que mostra | Por quê |
|---|---|---|---|---|
| 1 | `kit_vantagem` | abaixo do preço | "Kit com 5 peças · cada peça sai por R$ 23,98 · você economiza R$ 59,60" (pecas 5, unitario_preco 35,90 — não usar unitario_produto_id 611, que pega os 29,90 da remarcação) | Argumento nº 1 do kit; igual ao Kit23 |
| 2 | `mais_vendido` | selo na foto (inferior direito) | modo real (top 10, mínimo 20) → "⭐️ Mais vendido da loja · 274 vendidos"; ou modo texto "+1.300 camisetas vendidas no mês" | Prova social; é o 3º do site. Mesmo visual do Kit23 |
| 3 | `resgate_estoque` | perto dos tamanhos | Quando G/GG acaba na cor aberta: mostra as outras cores que têm o tamanho (Kit2 G, Kit3 GG) e a camiseta avulsa 611 | Recupera a cliente G/GG que hoje sai |
| 4 | `aviso_reposicao` | abaixo do Comprar | "Me avise quando chegar o {tamanho}" → WhatsApp (Laura registra) | Cadastra a demanda de G/GG; "aviseme" converteu 14% |
| 5 | `guia_tamanho` | (galeria já tem a tabela) — usar só se quiser a tabela junto do seletor | Tabela P–GG (busto/comprimento/cintura/manga), "a Caro tem 1,55 m e veste P", dica "encolhe até 10% na 1ª lavagem" | Dúvida de tamanho; hoje a medida está no meio do texto |
| 6 | `lista_destaques` | abaixo do Comprar | 4–5 checks: 96% viscose + 4% elastano · leve, fresca e macia · 5 cores, todas do mesmo tamanho · do básico ao blazer · lava na máquina (sem secadora) | Resumo para quem não lê a descrição |
| 7 | `titulo_pagina` (substituir_trecho) | título | "Kit6" → "Preta, Pink, Mostarda, Branca e Azul" (uma melhoria por kit, com `alvo_variacoes`) | Tira o código; alternativa melhor: renomear as cores na Bagy |
| 8 | `degraus_kit` (modo look) | abaixo do Comprar | "Complete o look": Pantalona de poá (2º do site) e Kit 2 pantalona lisa | Sobe o ticket |

Atenção: cada lugar da página aceita uma melhoria só (prioridade: endereço exato > produto com variação > produto). Se o título for por variação (#7), os outros blocos continuam na melhoria do produto, em lugares diferentes.

**Ordem sugerida:** 1, 2 e 3/4 juntos (mesmo pacote do Kit23, já testado); depois 6; 7 e 8 numa segunda rodada, para medir separado.

## Fora do Clent
- Estoque G/GG dos kits (Bling): repor ou tirar os kits sem G/GG do anúncio do Meta. Está na pendência "corrigir a grade furada".
- Bagy: nome das cores (Kit6 → nomes), título sem caixa alta, corrigir a descrição.
- Vídeo curto das 5 cores; avaliações de clientes.

## Como medir
Clent `navegacao_resumo` 7d, entrada `/kit-5-camisetas-de-malha-de-viscose-e-elastano-gola-v-2/kit6` (base: 2,83% compra em 12/10–29/11) + `produtos_mais_vendidos` (base: 274 kits em 30 dias). Comparar 2 semanas cheias depois, sem evento.

## Rodada 1 no Clent (30/11)
Melhoria **nº 2** "Kit 5 Camisetas Gola V — preço por peça, mais vendido e tamanho esgotado", produto 887, **rascunho** (não publicada). Blocos: `kit_vantagem` abaixo do preço (5 peças, unitário R$ 35,90), `mais_vendido` na foto (inferior direito, modo real, cores do Kit23), `resgate_estoque` perto dos tamanhos (outras cores + avulsa 611), `aviso_reposicao` abaixo do Comprar (WhatsApp).

Prévia conferida no computador:
- Caixa de preço aparece: "Kit com 5 peças · Cada peça sai por R$ 23,98 · Você economiza R$ 59,60 em relação a comprar 5 separadas".
- Selo aparece: "Mais vendido da loja · 273 vendidos nos últimos 30 dias".
- G e GG riscados (esgotados) no Kit6. Ao clicar no G, a Bagy mostra o "Avise-me quando chegar" dela (e-mail). Os blocos do Clent de tamanho esgotado **não apareceram**: `resgate_estoque` deu "seletor não encontrado" e o `aviso_reposicao` diz "encaixado" mas não aparece (a Bagy esconde o Comprar quando o tamanho acaba). A prévia do Clent também dizia "nenhum tamanho esgotado agora". Reportar ao Clent.

**Ajuste (30/11, decisão do daniel):** a caixa de preço compara com o preço **atual** da avulsa (`unitario_produto_id` 611), não com o cheio de R$ 35,90, para não anunciar economia sobre preço que não está valendo. Hoje mostra "economiza R$ 29,60"; volta a R$ 59,60 sozinha quando a avulsa voltar a R$ 35,90.

**Publicada em 30/11 à noite** (melhoria nº 2 ativa). Medir a partir da semana 07–13/12, sem evento.
