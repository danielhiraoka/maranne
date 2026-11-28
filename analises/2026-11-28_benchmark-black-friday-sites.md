# Benchmark: como sites de moda comunicam a Black Friday (28/11/2026)

Visita em 28/11/2026 (sábado da Black), na home e numa categoria de cada site, no navegador. Pergunta do daniel: como deixar mais claro para a cliente que estamos em Black Friday e como funciona a nossa promoção.

## O que cada um faz

| Site | Topo | Banner | Regra da promoção | Categoria / rodapé |
|---|---|---|---|---|
| **Hering** | Tarja preta "ÚLTIMAS HORAS! Tudo com 60% OFF + 15% extra", **contagem regressiva**, cupom com botão de copiar e link **"Ver regras"**. Topo inteiro preto | "Black Friday · TUDO com 60% OFF + 15% OFF extra · cupom EXTRA15" | Link "Ver regras" na tarja | **Faixa achatada da Black no topo da categoria** ("TUDO com 60% OFF"). Rodapé continua branco |
| **Renner** | Menu preto, **"Black Friday" como primeiro item do menu** | "Black Friday todo o site · até 80% off · 30% extra cupom MAISBLACK" | Faixa de benefícios abaixo do banner (frete grátis com cupom, 7x sem juros, cupons, 15% no app) e "consulte condições" | — |
| **Hope** | Topo preto; tarja em carrossel com "**Leve 3 peças de FITNESS e pague 2**" | "ÚLTIMA CHANCE · Best Friday · até 60% OFF + extra" | Tarja diz a mecânica em uma frase | — |
| **Puket** (pijamas) | Faixa "Mês de ofertas" com **contagem regressiva** logo abaixo do menu | **Desconto em degraus desenhado no banner**: "1 peça 30% · 2 peças 40% · 3 ou mais 50%" | O banner é a explicação | Faixa de benefícios (6x, cashback, frete) |

## O que se repete

1. **Topo preto** (Hering, Renner, Hope): a cor sozinha já diz "Black" em qualquer página.
2. **Contagem regressiva no topo** (Hering, Puket) e "Últimas horas" / "Última chance" (Hering, Hope) no fim de semana.
3. **A regra em uma frase e um link "Ver regras"** (Hering). Quem tem promoção por quantidade escreve a mecânica sem conta (Hope: "Leve 3 e pague 2"; Puket: desenha os degraus).
4. **Banner achatado no topo da categoria** (Hering), igual ao que fizemos.
5. O **rodapé quase nunca muda**. Os sites que vimos mudam o topo, não o rodapé.

## O que aplicamos no site (script `site/2026-11-28_script-black-friday.html`)

- Topo e rodapé pretos com detalhes rosa (`MODO_BLACK = true`; `false` volta às cores normais sem tirar o resto).
- "Como funciona" na tarja e na caixa da página de produto: janela com os 3 passos.
- Já existiam: tarja com contagem, banner achatado nas categorias, selo nas vitrines e caixa "cada um sai por R$ X" no produto.

**Regra conferida no carrinho em 28/11** (3 pijamas de R$ 99,90 + 1 baby doll de R$ 59,90, carrinho esvaziado depois): o desconto entra sozinho, sem cupom; a peça de **menor valor** sai "Grátis". Com 3 pijamas: total R$ 199,80. Com 4 peças, só 1 sai grátis (o baby doll). Não testado: 6 peças (2 grátis?) e se soma com o cupom BEMVINDAMRN.

## Ideias que não fizemos

- "Black Friday" como primeiro item do menu, levando para uma página com todos os produtos da promoção (Renner).
- Trocar "TERMINA EM" por "ÚLTIMAS HORAS" no domingo e na segunda (Hering, Hope).
