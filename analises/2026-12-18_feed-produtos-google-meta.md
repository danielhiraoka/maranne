# Feed de produtos do site × Google Merchant Center × catálogo Meta — 18/12/2026

Fonte: XML "Todos os produtos" da Bagy (Marketing → Google Shopping), Merchant Center 221089678 e Gerenciador de Comércio do Meta (catálogo "Bagy Catálogo" 1170122377343248), lidos no Chrome em 18/12 ~00:15. Nada foi alterado.

## Resumo
- **Os "56% reprovados" do Merchant Center não são o catálogo atual.** São 1.677 produtos antigos que entraram por uma fonte "Content API" (provavelmente a integração da Nuvemshop, de antes da Bagy). Esgotados, última atualização 30/11, todos reprovados por "URL da loja on-line não correspondente". O feed da Bagy ("PRODUCTS SOURCE 4", 1.279 itens) está praticamente todo aprovado (1,3 mil aprovados).
- **Não é falta de estoque no feed**: o XML só traz variações com estoque (1.266 itens, 153 produtos, 23.113 peças, todas `in_stock`). O efeito colateral é que a variação que zera **some** do feed em vez de ficar "esgotada" — no Meta isso aparece como "276 produtos com interação foram excluídos do catálogo".
- O que mais limita cobertura e ROAS é **qualidade dos atributos** (cor "Kit22", categoria do Google vazia, tipo de produto bagunçado) e, no Meta, **taxa de correspondência do pixel com o catálogo em 83,3%** (compras só 69,5%).

## Feed da Bagy (XML)
| Ponto | Situação | Impacto |
|---|---|---|
| Cor | **700 de 1.266 itens (55%) com cor "Kit21", "Kit34"…** em vez de cor real | Google/Meta não casam buscas por cor ("blusa preta"); filtro de cor no Shopping mostra "Kit22" |
| `google_product_category` | **vazia em 1.220 (96%)**; só 46 têm (1604, 2580) | Google adivinha a categoria; pior cobertura e lances menos precisos |
| `product_type` | "Kit Básicos" 631, "Novidades" 168, **vazio 164**, e o título SEO "Pijamas Femininos - Manga Curta… \| Maranne" usado como tipo | Grupos de produtos e relatórios por tipo na PMax ficam inúteis |
| Gênero | 47 itens sem `gender` (Blusa Cacharrel, Kit 2 Calças Pantalona, Kit 2 Blusas Tomara que Caia, Calça Wide Leg Offwhite/Azul) | Aviso "Gênero ausente" |
| Marca | 1 item sem marca (Pantufa de pelinhos Rosa) | — |
| GTIN | 993 com GTIN, 273 com `identifier_exists=no`; **6 GTINs repetidos entre variações** (Calça pantalona Caramelo P/M/GG; Regata Americana Branco P/M/G/GG; Kit 4 Regatas Alça Larga Kit42 P–GG; Legging Fusô P Preto/Verde/Marinho; Wide Leg Offwhite 44/46 e Azul 44/46) | Cada variação precisa de GTIN próprio; risco de reprovação/agrupamento errado |
| GTIN — prefixo | todos começam com 779/780 (faixas GS1 da Argentina/Chile) | Hoje sem reprovação; se o Google cruzar GTIN × marca, pode dar "GTIN incorreto" |
| Títulos | média 50 caracteres; 20 com menos de 30 | Títulos curtos e sem cor perdem buscas longas |
| Preço/promo | 586 com `sale_price`, nenhum maior que o preço | OK |
| Imagens | todas com imagem e adicionais | OK; Merchant avisa 12 imagens < 500×500 (obrigatório a partir de 31/01/2027) |

## Google Merchant Center
- Fontes: **Content API** 1.677 (antigos, reprovados) · **maranne.com.br** (arquivo URL) 0 produtos, falha "Authentication failed" (feed morto) · **PRODUCTS SOURCE 4** 1.279 (é o da Bagy, atualiza 00:00) · "Encontrado pelo Google" 44.
- Problemas (8): URL não correspondente 1.677 (os antigos) · disponibilidade divergente 6 · conteúdo adulto 8 + "interesses sexuais" 8 (provavelmente baby doll/camisola — conferir fotos) · gênero ausente 231 · idade ausente.
- Qualidade da loja "Ótima", avaliação 4,8. Cliques grátis+pagos 6,86 mil em 28 dias (+42%).
- **Correção da conclusão de 17–18/12:** a PMax não está "trabalhando com menos da metade do catálogo"; o catálogo atual está aprovado. O que pesa nela é a qualidade dos atributos acima e a grade furada.

## Meta (Gerenciador de Comércio)
- Catálogo "Bagy Catálogo": 153 produtos, 1.271 itens sincronizados, **sem erros**. Só um aviso: 38 dos produtos mais clicados sem vídeo.
- Existem também os catálogos **"Maranne.store - Nuvemshop"** (532975104260392, antigo) e "WhatsApp Product Catalog". O pixel está ligado a **2 catálogos (2,8 mil produtos)**, o que divide a taxa de correspondência.
- Taxa de correspondência do catálogo (17/11–14/12): **83,3%** (abaixo de 90% limita produtos no direcionamento). Visualizações 83,1% · carrinho 90,5% · **compras 69,5%**.
- Avisos: 179 interações sem content_id · **276 produtos com interação excluídos do catálogo** (variações que zeraram estoque e saíram do feed) · content_ids que não batem com nenhum catálogo.

## O que fazer (por ordem de retorno × esforço)
1. **Cor real nas variações de kit** (Bagy): trocar "Kit22" por algo como "Preto + Marrom" no atributo cor (ou mandar a composição no título da variação). Maior ganho de cobertura no Google e no Meta.
2. **Categoria do Google e tipo de produto** (Bagy, categorias/catálogo XML): mapear cada categoria da loja para a categoria do Google (blusas, calças, pijamas…) e acabar com "Novidades"/vazio/título SEO no `product_type`.
3. **Manter variação esgotada no feed como `out_of_stock`** em vez de sumir (ver se a Bagy tem a opção no catálogo XML/Meta). Recupera a correspondência do Meta (276 itens) e o histórico no Google.
4. ~~Merchant Center — limpar~~ feito em 18/12 00:42 (Content API e maranne.com.br excluídas).
5. **Meta — catálogo "Maranne.store - Nuvemshop"**: não é antigo (recebe o feed da Bagy e é usado nas marcações do Instagram). Decidir se continua ligado ao pixel.
6. GTIN: dar GTIN próprio às variações repetidas (6 casos); gênero nos 5 produtos e marca na pantufa.
7. Conferir os 8 itens "conteúdo adulto" (fotos de baby doll/lingerie) e trocar a foto principal se for o caso; trocar as 12 imagens pequenas até 31/01/2027.
8. Vídeo nos 38 produtos mais clicados do catálogo do Meta.
