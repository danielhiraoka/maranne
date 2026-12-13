import api, json, os, time, csv, collections
PROMO={1301509,1301550,1301551,1301552,1301553,1301554}
f=lambda s: float(s) if s not in ('',None) else None
R=list(csv.DictReader(open('/Users/danielhiraoka/Projetos/Maranne/precos/2026-12-12_site-bagy-promo-1212-variacoes-antes.csv',encoding='utf-8'),delimiter=';'))
P=collections.OrderedDict()
for x in R: P.setdefault(x['produto_id'],[]).append(x)
feito=json.load(open("feito_volta.json")) if os.path.exists("feito_volta.json") else {}
for pid,vs in P.items():
    if pid in feito: continue
    for v in vs:
        api.call("PUT", f"/variations/{v['variacao_id']}", {"price": f(v['price']), "price_compare": f(v['price_compare'])}); time.sleep(0.12)
    atual=[c["id"] for c in api.call("GET", f"/products/{pid}")["categories"]]
    cats=[c for c in atual if c not in PROMO]
    r=api.call("PUT", f"/products/{pid}", {"price": f(vs[0]['produto_price']), "price_compare": f(vs[0]['produto_price_compare']), "category_ids": cats})
    feito[pid]={"sku":vs[0]['sku_pai'],"price":r["price"],"pc":r["price_compare"],"cats":[c["id"] for c in r["categories"]]}
    json.dump(feito, open("feito_volta.json","w"))
    print(len(feito), vs[0]['sku_pai'], r["price"], r["price_compare"], flush=True)
print("FIM", len(feito))
