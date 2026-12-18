# Conferência Meta + Merchant + Google Ads e estratégia Google — 18/12/2026 ~00:55

Tudo lido no Chrome e no DAH (GA4); **nada alterado**. Período padrão: 18/11–17/12 (GA4) e 1–18/12 (Google Ads).

## 1. Conferência — o que está certo e o que falta

### Meta
| Item | Situação |
|---|---|
| Eventos automáticos | desligados e excluídos (17/12 23:53) ✅ |
| Compra (Purchase) | vem da Bagy + API de Conversões; qualidade de correspondência **8,3/10** ✅ |
| PageView / Ver conteúdo / Carrinho | qualidade **6,1–6,2/10**; o servidor manda esses eventos sem dados do cliente (41% dos eventos) ⚠️ — é configuração da integração Bagy/CAPI, pedir à Bagy |
| "Corresponda mais eventos" (cookie de 90 dias com dados que o evento já tem) | **desligado** — a Meta oferece ativar no Gerenciador de Eventos ⚠️ |
| Catálogo "Xml Bagy" | "Enviar produtos sem estoque" ligado (00:49); o arquivo ainda não tinha sido regerado às 00:52 (1.271 itens, todos em estoque) — conferir de manhã |
| Campanha de catálogo | "[DAH] ADVANTAGE CATÁLOGO" usa o Bagy Catálogo ✅ |
| Outros pixels | "www.maranne.com.br (DAH)" sem nenhuma atividade — não interfere ✅ |
| Domínio | aviso de domínio novo enviando dados (diagnóstico) — conferir em Configurações da empresa → Domínios |

### Google Merchant Center
| Item | Situação |
|---|---|
| Fontes | só "PRODUCTS SOURCE 4" (XML Bagy) + 44 encontrados pelo Google ✅ (antigas excluídas 00:42) |
| Reprovados | relatório ainda é de 00:00 e mostra os 1.677 antigos; somem em até 24 h. Os 8 "conteúdo adulto" (blusas de tule) também são da fonte antiga ✅ |
| Frete | política "Frete de Maranne", Brasil, 1 a 4 dias ✅ (conferir se 1–4 dias é realista; prazo errado vira reprovação) |
| Catálogo XML do Google na Bagy ("Todos os produtos") | **"Enviar produtos sem estoque" desligado** — mesma situação que havia no Meta ⚠️ |
| Qualidade dos atributos | cor "Kit22" em 55%, sem categoria do Google em 96% etc. (ver analises/2026-12-18_feed-produtos-google-meta.md) ⚠️ |

### Google Ads — conversões
| Item | Situação |
|---|---|
| Compra | "Website purchases" (tag) principal; GA4 purchase secundária desde 00:08 ✅. Meta Compra ainda "Requer atenção" pelas 3 ações zeradas (2 "Backend purchases" pendentes, 1 "Website purchases" com configuração incorreta) ⚠️ |
| Metas da conta (padrão) | além de Compra, estão como padrão **Iniciar finalização de compra, Lead telefônico, Contato e Download** ⚠️ |
| PMax | usa meta **específica: só Compras** ✅ |
| Marca | usa **padrão da conta: Compras, Contatos e mais 2** ⚠️ — otimiza também para checkout/contato |
| Aquisição de clientes | "Novos clientes" com 2 segmentos, mas valor não definido; as duas campanhas dão lance igual para novos e atuais |

## 2. Google Ads — como está

| Campanha | Gasto 30d | Faturamento GA4 (último clique) | ROAS GA4 | Obs. |
|---|---|---|---|---|
| PMax "Conversão - Vendas" | R$ 5.129 | R$ 8.876 | 1,73 | ticket médio R$ 46 |
| Pesquisa "TRÁFEGO - MARCA" | R$ 1.096 | R$ 14.797 | 13,5 | CPC R$ 0,92 |

Contexto GA4 (18/11–17/12): Social orgânico (Instagram) **R$ 314 mil**, Direto R$ 21,8 mil, Paid Search R$ 14,8 mil, Cross-network (PMax) R$ 9 mil, Orgânico Google R$ 3,9 mil, Shopping orgânico R$ 362. O Google hoje é **~8% do faturamento do site**, quase tudo de quem já busca "Maranne".

### Problemas encontrados
1. **PMax só mostra anúncios no estado de São Paulo** (Locais = "São Paulo, Brasil (estado)"). O site vende para o Brasil todo. É o maior limitador de alcance e de cliente novo.
2. **PMax paga pela marca.** Sem exclusão de marca, ela compra "maranne store", "maranne", "marane", "maranne loja" a **CPC R$ 2,19–3,72**, enquanto a campanha de Marca paga R$ 0,28–0,42 pelos mesmos termos (1–18/12: ~R$ 190 da PMax em marca). Isso também infla o ROAS aparente da PMax.
3. **ROAS desejado 720% calibrado na contagem dupla.** Com a compra do GA4 tirada (00:08), o valor que o Google enxerga cai ~40–50%; 720% agora equivale a exigir ~2× mais. A PMax tende a **parar de gastar** nos próximos dias. Equivalente ao alvo antigo: ~**400%**.
4. **Um só grupo de recursos ("Todos os produtos")** para 153 produtos; temas de pesquisa só Camiseta básica, Camisola, Baby doll, Pijama feminino — não cobre o que mais converte (calça pantalona/viscolycra).
5. **Marca:** Rede de Display ligada, local "todos os países", **AI Max ligado** (amplia para buscas fora da marca, ex.: "maranne store é confiável" R$ 79 sem venda), meta da conta com checkout/contato, ROAS desejado 3.500%.

### Termos que já mostram intenção (1–18/12, PMax)
Convertem: **comprar calça pantalona** (69% conv.), **pantalona viscose preta** (80%), **calça viscolycra / feminina**, **calça fresca verão**, **pijama inverno feminino**, **regata decote quadrado**, **segunda pele de tule preta**, **calça de algodão**, **jaqueta feminina**.
Muito clique e zero venda: blusa manga 3/4 feminina (39 cliques), calça pantalona genérica (27), calça viscose (20), pijama feminino (15), camiseta algodão gola V (14), calça pantalona sem elástico, legging de pezinho, calça molinha, camisa social feminina, calça wide leg.
Marca com valor: **"maranne cupom de desconto"** (1–10 mil buscas/mês, 75% conv.) e "maranne pijamas".

## 3. Estratégia proposta (Google complementando a Meta)

Papel de cada canal: **Meta cria demanda** (Instagram é 80%+ do faturamento); **Google captura** quem busca — a marca (barato) e produtos específicos (cliente novo).

**Fase 1 — arrumar o que existe (esta semana)**
1. PMax: **local Brasil** (ou ao menos Sul/Sudeste), **excluir a marca "Maranne"** (lista de marcas) e **ROAS desejado 720% → ~400%**.
2. Marca: tirar **Display**, local **Brasil**, meta **só Compras**, revisar AI Max (deixar desligado ou com termos negativos tipo "confiável", "reclame aqui"), manter R$ 50/dia.
3. Metas da conta: tirar Iniciar checkout, Lead telefônico, Contato e Download de "principal" (ficam como secundárias).
4. Bagy: ligar "Enviar produtos sem estoque" também no catálogo do Google.

**Fase 2 — crescer com cliente novo (após 7 dias com dados limpos)**
5. **Pesquisa "Produtos – Calças"** (nova, R$ 40–60/dia, ROAS desejado só depois de 30 conversões; começar em Maximizar valor): grupos *Pantalona* ("calça pantalona viscolycra", "comprar calça pantalona", "pantalona viscose preta", "calça pantalona feminina"), *Viscolycra* ("calça viscolycra feminina", "calça fresca verão") e *Wide leg*. Correspondência de frase/exata; negativos: masculina, infantil, molde, como fazer, atacado, usada.
6. **PMax dividida em grupos de recursos** por categoria (Calças · Blusas/Regatas e kits · Pijamas/Baby doll), cada um com seus produtos (grupos de listas), imagens/vídeos e temas de pesquisa próprios.
7. **Aquisição de clientes novos** na PMax: "dar lance maior para clientes novos" usando a lista de compradores (Clent) como clientes atuais.
8. **Demand Gen (YouTube/Discover/Gmail)** com os mesmos vídeos/Reels da Meta, para remarketing de quem visitou e não comprou — teste pequeno (R$ 30/dia).

**Fase 3 — calendário**
9. Até ~22/12: anúncios e extensões com "Compre até X/12 e receba antes do Natal" (só se o prazo da transportadora permitir).
10. Janeiro: liquidação de verão + "calça fresca verão" e regatas, onde a busca cresce.

## Métricas para acompanhar
ROAS do Google pelo **faturamento real** (Clent/GA4), não só pela coluna do Google; participação de **clientes novos**; CPC da marca na PMax (deve ir a zero após a exclusão).
