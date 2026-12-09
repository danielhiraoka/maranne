---
name: ordem-de-corte
description: Analisa a produção da Maranne (corte e costura) e monta a ordem de corte e a prioridade de costura para não faltar produto da curva A — cruza vendas com kits desmembrados e estoque dos 2 Blings (NFE DAH) com o status de cada folha na API de produção, sempre trazendo folha e pedido de compra do Bling. Use quando pedirem ordem de corte, "o que cortar primeiro", prioridade de costura, "o que está cortado / falta cortar", fila de produção, ruptura ou cobertura de estoque para produção, mesmo sem dizer "skill".
---

# Ordem de corte e prioridade de costura

Faça a análise inteira **direto, sem pedir confirmação a cada passo**: é só leitura.
A única coisa que precisa de pedido/OK do usuário é **enviar a reordenação dos cortes**
para a API de produção (passo 5). Costura nunca se mexe por esta skill.

## Fontes (só estas)
- **NFE DAH** (vendas e estoque dos 2 Blings, site + marketplaces, kits já desmembrados em peças):
  - `producao_triagem` (`ordenar_por: receita_risco`, `limite: 40`) — vendas 7d/30d, estoque, cobertura, curva, tendência, receita em risco por modelo.
  - `producao_modelo` (`codigo` = pai, `incluir_depositos: false`) — grade cor × tamanho dos modelos urgentes.
  - `pedidos_compra` (`modo: lista`, `limite: 50`) — pedidos de compra abertos com folha (`observacoes_internas` "FOLHA: … REF: …").
  - `vendas_periodo` (`periodo: 30`, `visao: pai`) — conferir ranking/curva se precisar.
- **API de produção** (status da folha): `.agents/producao.py` — guia em `guias/api-producao-emori.md`.

## Passos
1. **Vendas e estoque** — `producao_triagem`. Para cada modelo calcule *dias que o estoque dura* = estoque físico ÷ (vendas 7d ÷ 7). Se a venda da semana despencou contra a do mês (ex.: regata 45 × 787), provavelmente é grade quebrada: use `demanda_preditiva_dia`. Para os 3–5 mais urgentes, `producao_modelo` e aponte cor × tamanho com estoque perto de 0.
2. **Pedidos do Bling** — `pedidos_compra`; salve a resposta (ou só folha/numero/pecas_pedidas) em `analises/dados/<data>_pedidos-compra.json`, e os dias de cada ref em `analises/dados/<data>_dias-estoque.json` (`{"25343": 7, …}`, ref do Bling sem `Un`).
3. **Cruzamento** — rode:
   `python3 .agents/skills/ordem-de-corte/scripts/situacao_producao.py --pedidos analises/dados/<data>_pedidos-compra.json --cobertura analises/dados/<data>_dias-estoque.json`
   (Windows: `py .agents\skills\ordem-de-corte\scripts\situacao_producao.py ...`). Sai em Markdown: A) já cortado, B) a cortar (ordem atual × sugestão) e divergências produção × Bling.
4. **Decidir e entregar** ao usuário, sempre com **folha + pedido Bling + datas** (já cortado: data do corte, entrada na oficina e dias na oficina — destaque 14+ dias; a cortar: criação da folha, início/fim do corte programado e entrega prevista). Data estranha (futura, anterior ao corte) → apontar para conferir:
   - **A) Já cortado — prioridade de costura**: abra os itens de cada pedido (`pedidos_compra` `modo: detalhe`, `id_pedido_compra`) e veja quais cor × tamanho zerados ou com poucos dias cada folha repõe — é isso que define a ordem, não o total do modelo. estoque que acaba antes vem primeiro; folhas "aguardando costura" de produto urgente → mandar para oficina. Dê a ordem **por oficina** (ex.: Geralda 111602 → 111524 → …).
   - **B) Falta cortar — ordem de corte**: critérios abaixo. Mostre também a programação atual.
   - **Divergências**: folha sem pedido no Bling, pedido aberto sem folha aberta (entregue sem entrada), quantidade pedida × cortada com diferença > 10%.
   - Candidatos sem nenhuma folha (curva A/B ou lançamento vendendo, com < 45 dias de estoque) — sugerir criar folha.
5. **Enviar a ordem (só quando o usuário pedir)** — grave o corpo em `analises/dados/<data>_ordenar-cortes.json`:
   `{"acao":"ordenar_cortes","modo":"substituir","folhas":[...],"data_inicio_base":"<próximo dia útil> 08:00:00","ignorar_invalidas":false}`
   e rode `python3 .agents/producao.py --post analises/dados/<data>_ordenar-cortes.json`. Depois confira com `recurso=cortes` e confirme que `recurso=costura` não mudou.

## Critérios de prioridade
- **≤ 7 dias de estoque = urgente**; curva A sem estoque (inclusive lançamento com pouca venda e sem estoque) vem antes de tudo.
- Prazo real: a folha fica **2–4 semanas na costura**. Se estoque + o que está na costura cobre menos de ~25 dias, cortar já.
- Com **40–45 dias** de cobertura dá para intercalar produto novo ou de outra curva.
- **Grade quebrada pesa mais que o total**: se a cor/tamanho que mais vende está zerada, a venda de 7 dias cai e o produto parece "sem pressa". Olhe a grade (`producao_modelo`) e use a venda de 30 dias. Folha pequena (≈2 h de corte) que repõe a cor principal entra cedo — atrasar uma camiseta 2 h não muda nada.
- **Não amontoar a mesma referência no fim**: intercale as folhas de camiseta com as de outros produtos, para os menores não ficarem para o fim da fila.
- Empate: maior **receita em risco** primeiro; tendência "acelerando" sobe.
- Folha programada com data passada (ex.: programada 08/12 e ainda aberta): perguntar se já foi cortada — se sim, é `concluir_corte` (também só com OK).

## Cuidados
- **Códigos da produção ≠ Bling**: 2007133 → 2007113 (camiseta; no Bling 2007133 é outro produto), 250141 → 2501141, 20111805kit → 20111805, 19750 → 48705557 (pantacourt preta). O script já converte; código novo diferente → acrescente em `REF_BLING`.
- A previsão IA do NFE é de um horário fixo (veja `frescor`): pedido de compra criado depois não entra em `compras_em_aberto` — some pela lista de `pedidos_compra`.
- A fila semanal do NFE (`producao_fila_semanal`) trata todo pedido aberto como "a produzir"; o status real (cortado/costura) vem da API de produção.
- Estoque = soma Bling 1 + MRN II (regra do `AGENTS.md`).

## Imagem para compartilhar
Se pedirem imagem da tabela: PNG com Pillow do `.venv` (modelo: `analises/dados/2026-12-09_tabela-costura.py`), com as mesmas colunas e datas, salva em `analises/<data>_prioridade-costura.png`; envie ao usuário.

## Registrar
Tabelas em `analises/<data>_ordem-corte-costura.md`; log `#tema/producao #tema/estoque` + `#sku/` dos modelos; divergências e envio pendente em `pendencias.md`. Envio da ordem = log `alteração` com a fila aplicada.
