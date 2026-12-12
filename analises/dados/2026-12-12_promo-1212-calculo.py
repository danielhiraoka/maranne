"""Promocao 12.12 (site Bagy): desconto da planilha sobre o preco atual e faixa de categoria."""
import csv
from pathlib import Path
d = Path(__file__).parent
rows = list(csv.DictReader(open(d / "2026-12-12_promo-1212-site-bruto.csv", encoding="utf-8"), delimiter=";"))
def faixa(pct, novo):
    if abs(novo - 19.90) < 0.005: return "Blusas por 19,90"
    if pct < 20: return "SEM FAIXA (<20%)"
    return f"Desconto de {min(50, int(pct // 10) * 10)}%"
out = []
for r in rows:
    novo = float(r["preco_planilha"])
    if r["erro"]:
        out.append({**r, "desconto_pct": "", "faixa": "URL NAO ENCONTRADA"}); continue
    atual = float(r["preco_atual"])
    pct = (1 - novo / atual) * 100
    out.append({**r, "desconto_pct": f"{pct:.1f}", "faixa": faixa(pct, novo)})
campos = ["url","sku","produto_id","cor","preco_de","preco_atual","preco_planilha","desconto_pct","faixa","estoque_cor","categorias_atuais"]
with open(d.parent.parent / "precos" / "2026-12-12_site-bagy-promo-1212-antes.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=campos, extrasaction="ignore", delimiter=";"); w.writeheader(); w.writerows(out)
from collections import Counter
print(Counter(o["faixa"] for o in out))
for o in out: print(f'{o["faixa"]:20} {o["desconto_pct"]:>5} {o["preco_atual"] or "-":>6}->{o["preco_planilha"]:>6} de={o["preco_de"] or "-":>6} est={o["estoque_cor"]:>3} {o["sku"]:18} {o["url"][1:60]}')
