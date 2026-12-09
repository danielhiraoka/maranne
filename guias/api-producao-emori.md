# API de produção (Admin Emori — legado)

Onde está cada folha/peça em aberto na produção — corte, aguardando envio para a costura e em
costura nas oficinas — e gestão da fila de corte e dos apontamentos de costura.

- **Endereço:** `https://admin.emori.com.br/controller/api_legado.php`
- **Chave:** fica no `.env` (fora do Git) como `EMORI_PRODUCAO_API_KEY`. Nunca escrever a chave
  em página, log ou script. Computador novo: peça a chave ao daniel e acrescente a linha no `.env`.
- **Como chamar:** use o script `.agents/producao.py` (Mac `python3`, Windows `py`). Ele lê a chave,
  manda o header `X-API-Key` e formata o JSON.
- **Aprendido (09/12/2026):** o servidor tem ModSecurity e devolve **HTTP 406** para o
  User-Agent padrão do Python (`Python-urllib`). O script manda `User-Agent: maranne-wiki/1.0`.
  Se chamar por outro meio, mande um User-Agent próprio.

Para montar a ordem de corte / prioridade de costura, use a skill `ordem-de-corte` (`.agents/skills/ordem-de-corte/SKILL.md`).

## Consultas (GET) — só leitura

```
python3 .agents/producao.py recurso=resumo
python3 .agents/producao.py recurso=ordem_corte
python3 .agents/producao.py recurso=pecas referencia=2605084
python3 .agents/producao.py recurso=costura costureira=GERALDA
```

| Parâmetro | Valores | Padrão | O que faz |
|---|---|---|---|
| `recurso` | `tudo`, `pecas`, `cortes`, `ordem_corte`, `aguardando`, `costura`, `resumo` | `tudo` | bloco a devolver (todos trazem `resumo`) |
| `folha` | ex.: `111601` ou `0111601` | — | filtra pela folha (ignora zeros à esquerda) |
| `referencia` | ex.: `2605084` | — | filtro parcial pela referência (= SKU base) |
| `costureira` | ex.: `GERALDA` | — | filtro parcial pela oficina |
| `meses` | 1 a 36 | 12 | janela histórica |
| `incluir_drive` | `1` / `0` | `1` | traz `link_drive` da folha |

Folhas ocultas (`folhas_ocultas`) ficam fora de todas as consultas.

**O que vem em `recurso=tudo`:**
- `resumo` — nº de folhas e soma de peças por etapa (`cortes_programados`, `cortes_backlog`,
  `cortes_em_aberto`, `aguardando_costura`, `em_costura`, `oficinas_ativas`, `total_pecas_em_aberto`…).
- `ordem_corte.programados` — cortes com `ordem > 0` na sequência 1º, 2º…, com `data_inicio`,
  `data_fim`, `minutos_estimados`, `referencia`, `descricao`, `qtd_pedido`, `data_entrega`.
- `ordem_corte.backlog` — cortes em aberto ainda sem ordem (`ordem = 0`).
- `cortes_em_aberto` — programados (em ordem) + backlog numa lista só.
- `aguardando_costura` — já cortadas (`qtd_cortada > 0`), ainda não enviadas (traz `costureira` se pré-alocada).
- `em_costura` — nas oficinas sem retorno: `costureira`, `data_entrada`, `previsao`, `qtd_cortada`, `custo_costura`, `valor_estimado`.
- `costura_por_oficina` — totais por oficina (`folhas`, `quantidade`, `valor_estimado`).
- `pecas_em_aberto` — lista única sem duplicar: `etapa` (`corte_programado` | `corte_aberto` |
  `aguardando_costura` | `em_costura`), `local_atual`, `quantidade`, `ordem_corte`, `costureira`, datas.

Para "quanto vai chegar de um SKU e quando": `recurso=pecas referencia=<SKU base>` e olhe
`etapa`, `quantidade` e `previsao_costura`.

## Escritas (POST) — alteram a produção

**Só com OK do usuário** (regra de ações que alteram ERP). Salve o corpo num `.json` (ex.: em
`analises/` ou na pasta de trabalho) e rode `python3 .agents/producao.py --post <arquivo>.json`.
Tudo roda em transação; a ação vai no campo `acao`. Depois, registre no log (`#tema/producao`).

- **Antes de `ordenar_cortes` com `modo: "substituir"`, sempre faça `recurso=ordem_corte`**: o que
  ficar fora da lista volta para o backlog.
- Para só incluir ou subir prioridade, prefira `acrescentar_ordem_corte`.
- Não programe folhas ocultas nem já cortadas: a API devolve 422.

| `acao` | Para quê | Campos |
|---|---|---|
| `ordenar_cortes` | substitui a fila inteira | `modo: "substituir"`, `folhas: [...]` (ou `itens: [{folha, data_inicio, data_fim}]`), `data_inicio_base` opcional (`AAAA-MM-DD HH:MM:SS`), `ignorar_invalidas` (padrão `false` → 422; `true` → devolve em `ignoradas`) |
| `acrescentar_ordem_corte` | insere/reposiciona sem apagar a fila | `folhas: [...]`, `posicao`: `"fim"` (padrão), `"inicio"` ou número 1..N; ou `incluir_todos_abertos: true` (todo o backlog no fim) |
| `remover_ordem_corte` | devolve ao backlog e renumera | `folhas: [...]` |
| `atualizar_costura` | oficina/envio/retorno (parcial: só o que for enviado) | `folha` + qualquer de `costureira`, `data_entrada` (`""` limpa), `data_saida` (encerra na oficina), `previsao` (`null` limpa), `custo_costura`, `qtd_costura`, `nao_costura`, `falta_costura`, `defeito_costura` |
| `concluir_corte` | grava o corte, tira da fila e renumera | `folha`, `qtd_cortada`, `data_corte`, `n_corte` (ex.: `"Mesa 1"`) |
| `ocultar_folha` | inativa (desistência) e tira da fila | `folha`, `motivo` |
| `desocultar_folha` | reativa e devolve ao backlog | `folha` |

Datas de corte são recalculadas pelo servidor na jornada **seg–sex, 08:00–16:00 (Brasília)**;
sem `data_inicio_base`, usa agora (ou o próximo dia útil 08:00, se passar das 16h).

Exemplo (`acrescentar_ordem_corte` no topo):
```json
{ "acao": "acrescentar_ordem_corte", "folhas": ["111616", "111615"], "posicao": "inicio" }
```

## Respostas

`200` ok · `400` JSON/parâmetro inválido · `401` chave ausente ou errada · `403` sem permissão ·
`406` User-Agent bloqueado (ver acima) · `422` folha oculta, já cortada ou inexistente
(`detalhes.invalidas`) · `500` erro interno.
