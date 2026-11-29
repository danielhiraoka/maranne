# Atributos da Amazon — 29/11/2026

Fonte: Emori `get_problemas_anuncios` (marketplace amazon, active + paused), aviso 18448 "Faltam alguns atributos principais". O ML já estava zerado desde 26/11 (ver `analises/2026-11-26_atributos-ml.md`).

- 519 ASINs com atributo faltando; 497 são SHIRT (gênero, gola, estilo, caimento). Aprovado por daniel em 29/11 ("pode gravar tudo"). Só os campos vazios.
- Valores por modelo: gênero Feminino em todos. Gola: Quadrada (2501141), Em V (25764, 2007113), Alta (2605086, tule 1911283), Com colarinho (26072702, 26072204), Redonda (25343, 202122, 2605084, 195466A), Decote redondo (alcinha 231747, palpite). Caimento: Ajustado (poliamida, manga 3/4, suplex, tule), Regular (camiseta e camisas), Oversized (2605084). Estilo: Camiseta (2007113), Moderno (2605084, tule), Clássico (o resto).
- `fila.txt`: um ASIN por linha com o que gravar. `fila-ok.txt`: a mesma, sem os 36 recusados. `progresso.txt`: até onde foi.
- **Recusados (36, em `sem-list-price.txt`):** anúncios antigos da camiseta 2007113 (B0D5…/B0D6…). A Amazon não aceita nada nesses enquanto faltar o "Preço sugerido sem impostos" (list_price, erro 99022). Resolver isso é mexer em preço: decidir antes.
- Fora desta rodada: 16 kits 2007113 com categoria ANTENNA (pede antena, canais…; precisa trocar categoria), 3 da pantacourt 1975003 (bottoms_size), 2 do pijama 20102010 e 1 TUNIC.
- Conferido: B0HT1GP5F2 saiu da lista de faltando 15 min depois de gravar.
- **Concluído em 29/11 15:25:** os 461 aceitos foram gravados (nenhuma recusa nova). Pantacourt 1975003 recusada: a Emori envia bottoms_size com campos extras (height_type/body_type) que a Amazon não aceita. Pijama 20102010 e túnica 2007113Kit23P têm o mesmo bloqueio de list_price dos 36.
