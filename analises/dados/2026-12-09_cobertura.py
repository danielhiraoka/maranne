"""Cobertura de estoque × produção (09/12/2026). Fontes: API de produção, Bling 1 + MRN II (NFE DAH),
vendas do site (Clent, curva ABC por unidades) e dos marketplaces (Emori, previsão de estoque)."""
import json,glob,re
from pathlib import Path
D=Path(__file__).parent
# ---- estoque real por cor × tamanho (Bling 1 + MRN II, negativo = 0), gravado em 09/12 ~16h ----
var=json.load(open(D/'2026-12-09_estoque-real.json'))
est={r:sum(v.values()) for r,v in var.items()}
# ---- vendas em peças ----
def mult(s):
    s=s.lower()
    if s in('111429394','94088161') or 'kit6viscose' in s or 'kit10viscose' in s or 'kit5' in s: return 5
    m=re.search(r'kit(\d)',s); return int(m.group(1)) if m else 1
def ref_de(s):
    for p,r in [('111429394','2007113'),('94088161','2007113'),('48705557','19750'),('70995685','19750'),('80965435','19750'),('1975003','19750')]:
        if s.startswith(p): return r
    for r in ['2007113','25343','25128','2605084','2605085','2605086','2501141','25764','231472','26101301','2610161','26072702','20102010','20111805']:
        if s.startswith(r): return r
mkt30="""2007113Un 256|2007113Kit2 133|2007113Kit2 87|2007113Un 78|111429394 75|2007113Kit2 74|2007113Kit3 72|25128 71|25343Un 61|25343Un 57|2007113Kit3 54|25128 52|111429394 50|25343Un 42|25343Un 29|25343Kit3 29|48705557 23|70995685 21|25343Kit3 21|2605084 20|2007113Kit3 17|2007113Un 17|2605084 16|25343Kit2 15|48705557 12|48705557 10|25764Un 10|25343Kit2 9|25343Kit3 8|2501141Kit2 7|2605085 7|2007113Un 7|2605084Kit2 6|25764Un 6|25128 6|2605084 6|2605084 6|2007113Kit2 6|2007113Kit2 5|2501141Kit3 5|2501141Kit2 4|111429394 4|2501141Un 4|94088161 4|25128Kit2 4|2007113Un 4|25128 3|2605084Kit2 3|25343Un 3|25764Kit2 2|25764Kit3 2|25764Un 2|2605085 2|2007113Un 1|2007113Kit3 1|2501141Kit3 1|2605085 1|25764Kit2 1|25764Kit2 1|2007113Kit6Viscose 1|25343Kit2 1|80965435Kit2 1|2605086Un 1|25343Kit2 1|25343Kit2 5|2610161 3|2610161 1|26072702 5"""
mkt8="""2007113Un 72|2007113Kit2 30|2007113Kit2 30|25128 22|25128 21|25343Un 21|25343Un 16|111429394 14|2007113Kit3 13|2007113Kit2 13|2007113Un 11|25343Kit3 11|25343Un 11|25343Kit2 10|2007113Kit3 10|48705557 8|111429394 7|2605084 7|25343Kit3 6|2007113Un 6|25343Un 5|2605084 5|2007113Kit3 4|2007113Kit2 3|25343Kit2 3|48705557 3|2007113Un 3|70995685 3|25764Un 3|2007113Un 2|2501141Un 2|48705557 2|2605084Kit2 2|2605085 2|2007113Kit2 2|2605084 2|2605084Kit2 1|94088161 1|25128Kit2 1|2007113Kit6Viscose 1|25128 1|2501141Kit2 1|25343Kit3 1|25128 1|111429394 1|25343Kit2 1|25764Un 1|25343Kit2 1|2605086Un 1"""
site30="2605084Kit2 780|2605084 196|2007113Un 721|2007113Kit10Viscose 279|2007113Kit2 29|2007113Kit3 23|2610161 260|26072702 260|25128Kit2 222|25128 83|2501141Kit3 189|2501141Un 54|2501141Kit2 33|2605085 144|25343Kit2 134|25343Un 64|25343Kit3 25|25764Un 70|25764Kit2 30|25764Kit3 12|2605086Un 58|2605086Kit2 27|231472 48|1975003 22|20102010Un 15"
site8="2007113Un 621|2605084Kit2 199|2007113Kit10Viscose 118|25128Kit2 50|26072702 48|2605084 45|25343Kit2 32|2610161 31|25343Un 29|231472 19|2605085 18|25128 17|2605086Un 12|25764Kit2 10|2605086Kit2 9|2501141Kit2 9|2007113Kit2 8|2007113Kit3 6|2501141Un 6|25764Un 4|25764Kit3 3|25343Kit3 3|2501141Kit3 3|1975003 3|2501141Kit4 1"
def soma(txt):
    o={}
    for it in txt.split('|'):
        s,q=it.split(); r=ref_de(s)
        if r: o[r]=o.get(r,0)+int(q)*mult(s)
    return o
s30,s8,m30,m8=soma(site30),soma(site8),soma(mkt30),soma(mkt8)
# ---- produção ----
prod=json.load(open(D/'2026-12-09_producao.json'))
NORM={'2007133':'2007113','250141':'2501141','20111805kit':'20111805'}
pipe={}
for p in prod['pecas_em_aberto']:
    r=NORM.get(p['referencia'],p['referencia']); e=p['etapa']
    pipe.setdefault(r,{}).setdefault(e,0); pipe[r][e]+=p['quantidade']
NOME={'2007113':'Camiseta gola V','2605084':'Blusa renda na barra','25343':'Blusa manga 3/4','25128':'Calça pantalona lisa','2501141':'Regata decote quadrado','2605085':'Macacão um ombro','25764':'Regata poliamida decote V','2605086':'Regata gola alta franzida','231472':'Vestido 3 Marias','26101301':'Camiseta de tule','19750':'Calça pantacourt','20102010':'Pijama MC','20111805':'Kit baby doll','2610161':'Calça pantalona poá','26072702':'Camisa acetinada'}
linhas=[]
for r,n in NOME.items():
    v8=(s8.get(r,0)+m8.get(r,0))/8; v30=(s30.get(r,0)+m30.get(r,0))/30
    v=max(v8,v30*0.8) if v8 else v30   # dezembro pesa mais; Black Friday infla os 30 dias
    e=est.get(r); pp=pipe.get(r,{})
    cost=pp.get('em_costura',0)+pp.get('aguardando_costura',0); corte=pp.get('corte_programado',0)+pp.get('corte_aberto',0)
    cob=lambda x:(round(x/v) if v else None)
    linhas.append(dict(ref=r,nome=n,v8=round(v8,1),v30=round(v30,1),vel=round(v,1),estoque=e,costura=cost,corte=corte,
        dias_estoque=cob(e or 0),dias_com_costura=cob((e or 0)+cost),dias_com_tudo=cob((e or 0)+cost+corte),
        zeradas=[k for k,q in var.get(r,{}).items() if q==0]))
linhas.sort(key=lambda l:(l['dias_estoque'] if l['dias_estoque'] is not None else 9999))
json.dump(linhas,open(D/'2026-12-09_cobertura.json','w'),indent=1,ensure_ascii=False)
for l in linhas: print(l)
