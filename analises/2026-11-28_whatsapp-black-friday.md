# WhatsApp da Black Friday (site) — públicos, mensagens e cronograma (28/11/2026)

Pedido do daniel: disparo de WhatsApp para a Black do site (Compre 2 Leve 3, até **seg 30/11 23:59**). Fonte: MCP Clent, consultado em 28/11 às ~18h.

## O que os dados mostram

**Base (segmentos RFM da Clent, 52.154 clientes):**

| Segmento | Clientes | Ticket médio | Gasto médio | Dias desde a última compra | Compras |
|---|---|---|---|---|---|
| Campeões | 7.208 | 171,68 | 319,32 | 126 | 2,0 |
| Leais | 9.678 | 154,42 | 192,39 | 260 | 1,3 |
| Em Risco | 2.108 | 150,98 | 341,91 | 594 | 2,3 |
| Novos | 594 | 121,37 | 136,68 | 22 | 1,1 |
| Potenciais | 13.962 | 100,95 | 101,19 | 217 | 1,0 |
| Perdidos | 18.604 | 145,18 | 145,18 | 638 | 1,0 |

- Grupo **VIPs / Campeões (alto LTV)**: 1.560 clientes, 4 compras em média, R$ 772 gastos cada.
- **Saudáveis** (compraram recentemente, média de 41 dias sem comprar): 6.144 clientes (11,9% da base). 87,7% da base está "perdida" (mais de 90 dias sem comprar).
- Recompra de 15,6%. 30% de quem volta, volta em até 30 dias.

**WhatsApp até hoje:**
- Campanhas manuais quase não foram usadas: **936 mensagens em 90 dias**, 15% lidas, R$ 2.540 atribuídos (janela de 10 dias). O grupo de controle ainda não diz se as campanhas causaram as vendas.
- O modelo que melhor funcionou foi o **atacado de pijama (28/09)**: 243 enviados, **58% lidos e 28% responderam**. Era uma pergunta ("Quer que eu te mande o catálogo antes?"), não um anúncio. Os modelos de "Lançamento: …", com foto e preço, ficaram entre 6% e 20% de leitura.
- **Recuperação de carrinho (automática)** é o que mais vende: 587 pedidos e R$ 82.031 em 90 dias. Nos últimos 7 dias foram 272 carrinhos abandonados (R$ 31.663), com 5,9% recuperados.
- **Pix pendente está desligado**: há 6 pedidos em aberto (R$ 691) sem lembrete. O modelo `pix_pendente` já está aprovado.
- Não há modelo de Black aprovado. Os que já estão aprovados e servem: `4horas` ("Encerra hoje nossa promoção Compre 2 leve 3…", **sem link nem botão**) e `compre2leve3fim` (fala de live, está desatualizado).
- O pixel da Clent não registrava visitas em 28/11 à tarde; à noite passou a mostrar o dia 27/11 (ver log 2026-11-28, nota sobre navegação). A janela de 7 dias ainda vinha vazia. Para medir o disparo, o link precisa de UTM (`utm_source=whatsapp&utm_campaign=bf26-<onda>`) e o resultado sai no GA4.

**Contexto da semana:** o site faturou R$ 67.727 em 22–28/11, contra R$ 80.705 na semana anterior (−16%). A meta de novembro já foi batida (100,7%). Os melhores horários de venda são **domingo às 11h e às 14h** e **segunda às 8h–10h e às 20h**.

**Estoque de pijamas no site (Clent):** é pouco além dos baby dolls (Buble 143, Cotton 108), do Pijama Luiza Preto (71) e do Pandora (38). Vários estão com 1 a 9 unidades ou esgotados. Por isso a mensagem deve levar para **Novidades + Pijamas**, não só para pijamas. *(O estoque da Clent é o que o site mostra; o estoque real é a soma das duas contas do Bling.)*

## Conta de custo (a regra que decide quem recebe)

Cada mensagem de marketing custa cerca de **R$ 0,35–0,40** (valor de referência da Meta para o Brasil; confira no painel da Clent/Meta). Com ticket de ~R$ 200 no "leve 3" e margem de ~20% depois da 3ª peça grátis (estimada, sem conta de CMV), cada pedido deixa uns R$ 40. **Para pagar o envio, o público precisa converter perto de 1%.**
- Cliente recente, campeã ou VIP: provável que passe de 1%. **Mandar.**
- Leais (260 dias, 1,3 compra): perto do limite. Mandar numa onda só.
- Perdidos (638 dias) e Potenciais de 1 compra: provavelmente abaixo de 1%. Com 32 mil contatos, seriam R$ 11–13 mil de custo. **Não mandar nesta Black.**

## Públicos e ondas

Uma mensagem por pessoa, duas no máximo (enviar mais derruba a nota de qualidade do número na Meta). Separe 10% de cada público como grupo de controle (não recebe) para saber se o disparo vendeu de verdade.

| Onda | Quando | Público (filtro na Clent) | Tamanho aprox. | Custo aprox. | Mensagem |
|---|---|---|---|---|---|
| 1 | **Dom 29/11, 10h** | VIPs (1.560) + Campeões (7.208) + Novos (594); sem duplicar | ~8–9 mil | ~R$ 3.000–3.500 | A ("cliente da casa") |
| 2 | **Seg 30/11, 9h** | Leais (9.678) + Em Risco (2.108) | ~11–12 mil | ~R$ 4.000–4.500 | B ("faz tempo") |
| 3 | **Seg 30/11, 19h** | Só quem recebeu a onda 1, **leu ou clicou e não comprou** (se a Clent filtrar por isso); se não filtrar, só VIPs | 1–3 mil | ~R$ 400–1.000 | C ("últimas horas") |

Faturamento esperado (estimativa, não promessa): com 1% a 3% de conversão e ticket de ~R$ 180–200, a onda 1 traria R$ 15–50 mil; a onda 2, R$ 10–30 mil. A onda 2 é a de maior risco de não se pagar. Se a onda 1 tiver menos de 1% de conversão até segunda de manhã, corte a onda 2 para só "Em Risco".

## Mensagens (modelos de MARKETING para aprovar na Meta)

Imagem do topo: banner da Black já pronto, `site/banners-black-friday/opcao-a-celular-bagy-820x1000.png`. Botões: **[Ver as peças]** (link com UTM para Novidades), **[Me ajuda a escolher]** (resposta rápida, cai na Laura) e o botão de descadastro (já ligado nos modelos).

**A · Clientes da casa (onda 1)**
> Oi, {{1}}! Você já é cliente Maranne, então vem em primeira mão 💗
> Nossa Black é **leve 3, pague 2**: você escolhe 3 peças e a de menor valor sai grátis no carrinho, sem cupom. Pode misturar modelos, cores e tamanhos.
> Vale para pijamas e novidades até **segunda (30/11) às 23h59**.
> Quer que eu te mande as peças que mais estão saindo?

**B · Faz tempo (onda 2)**
> Oi, {{1}}! Faz um tempinho que você não passa por aqui, e a nossa Black é uma boa hora para voltar: **compre 2 e leve 3**. A peça de menor valor sai grátis, direto no carrinho.
> Tem pijama, blusa e calça novas, e você pode misturar tudo.
> Só até **hoje, 23h59**. Quer ver o que chegou?

**C · Últimas horas (onda 3)**
> {{1}}, é hoje: a Black da Maranne termina às **23h59**. Escolha 3 peças e uma sai grátis, sem cupom.
> Se ficou alguma no carrinho, ainda dá tempo 👇

Por que assim: copia o formato do único modelo que funcionou (pergunta no final, que dá motivo para responder) e explica a regra em uma frase, como os sites que vimos no benchmark (`analises/2026-11-28_benchmark-black-friday-sites.md`). Plano B se a Meta não aprovar a tempo: o `4horas`, que já está aprovado, só na segunda e só para a onda 1, mas ele não tem link.

## Antes de disparar (checklist)
1. **Criar e enviar os 3 modelos para a Meta hoje à noite.** A aprovação costuma levar de minutos a 24 h, e a campanha é montada no painel da Clent (o MCP só aprova propostas e liga campanhas que já existem).
2. **Corrigir o vazamento do Compre 2 Leve 3** (os 6 kits de Novidades que saem grátis, ver `pendencias.md`) antes de mandar gente para Novidades.
3. **Laura:** conferir se ela sabe a regra da Black (3ª peça grátis, sem cupom, categorias, fim às 23h59) e se tem as peças que mais vendem para sugerir. É ela que responde o "Me ajuda a escolher".
4. **Ligar o Pix pendente** (o modelo já está aprovado; agora são R$ 691 em aberto, e o número cresce com o disparo).
5. **Carrinho abandonado:** até segunda, trocar o texto do lembrete para citar a Black ("e a 3ª peça sai grátis até segunda").
6. UTM em todos os links e 10% de grupo de controle.

## Medir (terça, 01/12)
Tudo pela Clent (decisão do daniel em 29/11: **não usar o GA4**). `desempenho_campanhas` de 29–30/11 (conversão de quem recebeu × grupo de controle) e o pixel da Clent (`navegacao_resumo`, período "ontem"): visitas da origem whatsapp/bf26, sacola, compra e a página de entrada /news. O pixel só mostra dias fechados, então o dia 29/11 aparece a partir da madrugada de 30/11. Base para comparar (pixel, 22–28/11): /news com 354 entradas, 18,1% de sacola e 1,41% de compra; domingo 22/11 com 4.467 visitas, 103 pedidos e 2,31% de conversão. Registrar no log se a conversão de cada onda passou de 1%, o que vira regra para a 12.12 e para o Natal.
