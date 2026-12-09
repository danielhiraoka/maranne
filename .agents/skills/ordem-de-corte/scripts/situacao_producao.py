"""Monta as duas listas da ordem de corte: já cortado (prioridade de costura) e a cortar.

Lê a API de produção (status de cada folha) e cruza com:
  --pedidos    JSON com os pedidos de compra abertos no Bling (resposta de `pedidos_compra`
               do NFE DAH salva como está, ou lista [{"folha": "...", "numero": 1323, "pecas_pedidas": 912}])
  --cobertura  JSON {"<ref do Bling>": dias_que_o_estoque_dura} (ex.: {"25343": 7, "2605084": 10})

Uso (Mac):     python3 .agents/skills/ordem-de-corte/scripts/situacao_producao.py --pedidos p.json --cobertura c.json
Uso (Windows): py .agents\\skills\\ordem-de-corte\\scripts\\situacao_producao.py --pedidos p.json --cobertura c.json
Só lê; não altera nada. Saída em Markdown.
"""
import argparse
import datetime as dt
import json
import sys
import urllib.parse
import urllib.request
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[4]
sys.path.insert(0, str(RAIZ / ".agents"))
from producao import BASE, chave  # noqa: E402

# Código da produção → código do pai no Bling (a produção usa códigos antigos)
REF_BLING = {"2007133": "2007113", "250141": "2501141", "20111805kit": "20111805", "19750": "48705557"}


def ref_bling(ref):
    return REF_BLING.get(str(ref), str(ref))


def get(recurso):
    headers = {"X-API-Key": chave(), "Accept": "application/json", "User-Agent": "maranne-wiki/1.0"}
    url = BASE + "?" + urllib.parse.urlencode({"recurso": recurso, "incluir_drive": "0"})
    with urllib.request.urlopen(urllib.request.Request(url, headers=headers), timeout=60) as r:
        return json.loads(r.read().decode("utf-8"))


def ler_pedidos(caminho):
    if not caminho:
        return {}
    dados = json.loads(Path(caminho).read_text(encoding="utf-8"))
    lista = dados.get("compras", dados) if isinstance(dados, dict) else dados
    return {str(p["folha"]): p for p in lista if p.get("folha")}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--pedidos")
    ap.add_argument("--cobertura")
    a = ap.parse_args()
    pedidos = ler_pedidos(a.pedidos)
    cob = json.loads(Path(a.cobertura).read_text(encoding="utf-8")) if a.cobertura else {}

    def dias(ref):
        d = cob.get(ref_bling(ref))
        return d if d is not None else 999

    def ped(folha):
        p = pedidos.get(str(folha))
        return str(p["numero"]) if p else "**sem pedido**"

    cortes = get("cortes")["cortes_em_aberto"]
    aguard = get("aguardando")["aguardando_costura"]
    costura = get("costura")["em_costura"]

    hoje = dt.date.today()

    def br(data):
        return dt.date.fromisoformat(str(data)[:10]).strftime("%d/%m") if data else "—"

    def dias_desde(data):
        return (hoje - dt.date.fromisoformat(str(data)[:10])).days if data else ""

    cortado = [dict(x, onde="**aguardando costura**", corte=br(x.get("data_corte")), entrada="—",
                    parado=dias_desde(x.get("data_corte"))) for x in aguard]
    cortado += [dict(x, onde="costura · " + str(x.get("costureira")), corte="—", entrada=br(x.get("data_entrada")),
                     parado=dias_desde(x.get("data_entrada"))) for x in costura]
    cortado.sort(key=lambda x: (dias(x["referencia"]), x["onde"].startswith("costura")))

    print("### A) Já cortado — prioridade de costura (estoque que acaba antes vem primeiro)")
    print("| # | Folha | Pedido Bling | Ref Bling | Produto | Peças | Onde está | Corte | Entrada oficina | Dias parada/na oficina | Estoque dura |")
    print("|---|---|---|---|---|---|---|---|---|---|---|")
    for i, x in enumerate(cortado, 1):
        d = dias(x["referencia"])
        print(f"| {i} | {x['folha']} | {ped(x['folha'])} | {ref_bling(x['referencia'])} | {x['descricao']} | "
              f"{x['qtd_cortada']} | {x['onde']} | {x['corte']} | {x['entrada']} | {x['parado']} | {'—' if d == 999 else f'{d} dias'} |")

    print("\n### B) Falta cortar — ordem atual na produção e sugestão pela cobertura")
    print("| Atual | Sugestão | Folha | Pedido Bling | Ref Bling | Produto | Peças | Folha criada | Corte início → fim | Entrega prevista | Estoque dura |")
    print("|---|---|---|---|---|---|---|---|---|---|---|")
    sug = {x["folha"]: i for i, x in enumerate(sorted(cortes, key=lambda x: dias(x["referencia"])), 1)}
    for x in sorted(cortes, key=lambda x: (x["ordem"] or 999)):
        d = dias(x["referencia"])
        prog = f"{x['data_inicio'][:16]} → {x['data_fim'][11:16]}" if x.get("programado") else "sem programação"
        print(f"| {x['ordem'] or '—'} | {sug[x['folha']]} | {x['folha']} | {ped(x['folha'])} | {ref_bling(x['referencia'])} | "
              f"{x['descricao']} | {x['qtd_pedido']} | {br(x.get('data_criacao'))} | {prog} | {br(x.get('data_entrega'))} | {'—' if d == 999 else f'{d} dias'} |")

    if pedidos:
        print("\n### Divergências produção × Bling")
        abertas = {str(x["folha"]): x for x in cortes + aguard + costura}
        sem = [f for f in abertas if f not in pedidos]
        if sem:
            print("- Folhas sem pedido de compra aberto no Bling: " + ", ".join(sorted(sem)))
        orfaos = [f"{p['numero']} (folha {f})" for f, p in pedidos.items() if f not in abertas]
        if orfaos:
            print("- Pedidos abertos no Bling sem folha aberta na produção (entregues? dar entrada): " + ", ".join(orfaos))
        for f, x in abertas.items():
            p = pedidos.get(f)
            qtd = x.get("qtd_cortada") or x.get("qtd_pedido")
            # diferença de até 10% é sobra/perda normal de corte; só aponta o que passa disso
            if p and qtd and p.get("pecas_pedidas") and abs(int(p["pecas_pedidas"]) - int(qtd)) > 0.1 * int(p["pecas_pedidas"]):
                print(f"- Folha {f}: pedido Bling {p['numero']} com {p['pecas_pedidas']} peças × produção {qtd}")


if __name__ == "__main__":
    main()
