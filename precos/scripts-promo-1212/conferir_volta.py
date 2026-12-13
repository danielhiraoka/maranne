import api, csv, collections, time
PROMO={1301509,1301550,1301551,1301552,1301553,1301554}
f=lambda s: round(float(s),2) if s not in ('',None) else None
g=lambda s: round(float(s),2) if s is not None else None
R=list(csv.DictReader(open('/Users/danielhiraoka/Projetos/Maranne/precos/2026-12-12_site-bagy-promo-1212-variacoes-antes.csv',encoding='utf-8'),delimiter=';'))
P=collections.OrderedDict()
for x in R: P.setdefault(x['produto_id'],[]).append(x)
erros=[]; nv=0
for pid,vs in P.items():
    p=api.call("GET", f"/products/{pid}")
    cats={c["id"] for c in p["categories"]}
    orig={int(c) for c in vs[0]['categorias'].split('|') if c}
    if g(p["price"])!=f(vs[0]['produto_price']) or g(p["price_compare"])!=f(vs[0]['produto_price_compare']): erros.append((vs[0]['sku_pai'],'produto',p["price"],p["price_compare"]))
    if cats & PROMO: erros.append((vs[0]['sku_pai'],'cat promo',sorted(cats&PROMO)))
    if not (orig-PROMO) <= cats: erros.append((vs[0]['sku_pai'],'perdeu cat',sorted((orig-PROMO)-cats)))
    for v in vs:
        a=api.call("GET", f"/variations/{v['variacao_id']}"); nv+=1
        if g(a.get("price"))!=f(v['price']) or g(a.get("price_compare"))!=f(v['price_compare']): erros.append((v['sku'],a.get("price"),a.get("price_compare"),v['price'],v['price_compare']))
        time.sleep(0.05)
print("produtos",len(P),"variacoes",nv,"erros",len(erros))
for e in erros[:40]: print(e)
