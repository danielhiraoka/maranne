"""Cupom x Monte seu kit (site Bagy) - so leitura, nao mexe no site.

Le os pedidos da Bagy (API Dooca) desde uma data e separa, para cada kit
"monte seu kit", os pedidos que tinham pecas suficientes para a promocao:
  - com a promocao (ok)
  - com cupom no lugar da promocao (a Bagy troca a promocao pelo cupom)
e calcula quanto a cliente pagou a mais (promocao que perdeu - cupom que ganhou).
Nao le nem grava dado de cliente (LGPD): so numero do pedido, itens e descontos.

Uso (Mac):     .venv/bin/python analises/dados/cupom_x_monte_seu_kit.py 2026-11-30
Uso (Windows): .venv\\Scripts\\python.exe analises\\dados\\cupom_x_monte_seu_kit.py 2026-11-30
Precisa de BAGY_TOKEN no .env da pasta.
"""
import json
import sys
import time
import urllib.error
import urllib.request
from collections import defaultdict
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]

# referencia da peca avulsa: (nome, pecas para a promocao, nome da promocao na Bagy, desconto prometido por kit)
# promocao None = ainda nao criada (a regata nao tem landing nem promocao em 15/12/2026)
KITS = {
    "5926631": ("Camisetas gola V - leve 5 pague 4", 5, "Kit 5 camisetas básicas 2007113", 29.90),
    "8405336": ("Blusas manga 3/4 - 3 por 109,90", 3, "Kit 3 blusas manga 3/4", 9.80),
    "8008496": ("Regatas decote quadrado - leve 5 pague 4", 5, None, 34.90),
}


def token():
    for linha in (RAIZ / ".env").read_text(encoding="utf-8").splitlines():
        if linha.startswith("BAGY_TOKEN="):
            return linha.split("=", 1)[1].strip().strip('"')
    sys.exit("BAGY_TOKEN nao encontrado no .env")


def get(caminho, tok):
    req = urllib.request.Request(
        "https://api.dooca.store" + caminho,
        headers={"Authorization": "Bearer " + tok, "Accept": "application/json", "User-Agent": "maranne-wiki"},
    )
    for t in range(8):
        try:
            with urllib.request.urlopen(req, timeout=60) as r:
                return json.loads(r.read())
        except urllib.error.HTTPError as e:
            if e.code in (429, 502, 503, 504):
                time.sleep(2 + 3 * t)
                continue
            raise
        except (urllib.error.URLError, TimeoutError, ConnectionError):
            time.sleep(3 + 5 * t)
    raise RuntimeError("API da Bagy nao respondeu: " + caminho)


def pedidos(desde, tok):
    pagina = 1
    while True:
        dados = get(f"/orders?sort=-id&limit=100&page={pagina}", tok)["data"]
        if not dados:
            return
        for o in dados:
            if o["created_at"] < desde:
                return
            yield o
        pagina += 1


def main():
    desde = sys.argv[1] if len(sys.argv) > 1 else "2026-11-30"
    tok = token()
    res = defaultdict(lambda: {"ok": 0, "cupom": [], "sem": 0})
    for o in pedidos(desde, tok):
        if o.get("payment_status") not in ("approved", "pending"):
            continue
        descontos = o.get("discounts") or []
        for ref, (nome, n, promo, prometido) in KITS.items():
            q = sum(i["quantity"] for i in o["items"] if i.get("reference") == ref)
            if q < n or promo is None:
                continue
            cupom = sum(float(d["amount"]) for d in descontos if d.get("type") == "coupon")
            tem_promo = any(d.get("type") == "buy_and_get" and d.get("name") == promo for d in descontos)
            if cupom:
                perdeu = (q // n) * prometido
                res[ref]["cupom"].append({
                    "pedido": o["id"], "data": o["created_at"][:10], "pecas": q,
                    "codigos": [d.get("code") for d in descontos if d.get("type") == "coupon"],
                    "cupom": round(cupom, 2), "promo_perdida": round(perdeu, 2),
                    "pagou_a_mais": round(perdeu - cupom, 2),
                })
            elif tem_promo:
                res[ref]["ok"] += 1
            else:
                res[ref]["sem"] += 1

    print(f"Pedidos pagos ou aguardando desde {desde}\n")
    for ref, (nome, n, promo, prometido) in KITS.items():
        if promo is None:
            print(f"{nome}: promocao ainda nao criada na Bagy (nada a medir)\n")
            continue
        r = res[ref]
        total = r["ok"] + len(r["cupom"]) + r["sem"]
        if not total:
            print(f"{nome}: nenhum pedido com {n}+ pecas\n")
            continue
        a_mais = sum(c["pagou_a_mais"] for c in r["cupom"])
        print(f"{nome}: {total} pedidos com {n}+ pecas")
        print(f"  com a promocao: {r['ok']} | com cupom no lugar: {len(r['cupom'])} ({len(r['cupom']) / total:.0%}) | sem nenhum: {r['sem']}")
        print(f"  clientes com cupom pagaram a mais: R$ {a_mais:.2f}".replace(".", ","))
        for c in r["cupom"][:5]:
            print(f"    pedido {c['pedido']} {c['data']} {c['pecas']} pecas, cupom {c['codigos']} R$ {c['cupom']:.2f}, pagou a mais R$ {c['pagou_a_mais']:.2f}")
        print()
    saida = RAIZ / "analises" / "dados" / f"cupom_x_monte_seu_kit_{time.strftime('%Y-%m-%d')}.json"
    saida.write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
    print("Detalhe:", saida.relative_to(RAIZ))


if __name__ == "__main__":
    main()
