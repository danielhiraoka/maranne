"""Site 17/12/2026 x média 01-16/12. Dados copiados do Clent (vendas_por_dia, navegacao_resumo/hoje) e DAH (Meta diário, GA4)."""
ped=[83,83,83,99,96,101,87,102,115,106,101,145,77,68,103,82]
fat=[9124.82,9574.32,10269.21,12612.28,11180.79,11645.63,10445.33,12295.92,14306,11725.68,12159.05,19677.48,10165.54,7773.87,12080.58,10870.93]
vis=[3206,3275,2996,2984,3223,4165,3661,4232,4252,4375,4056,4964,6306,5804,5394,6908]
inv=[2247.39,2181.8,2266.77,2468.65,2590.24,3046.23,2643.26,3209.71,3458.53,3518.83,3381.57,3308.64,4371.32,3179.03,3053.85,3202.87]
imp=[83532,87841,91792,95354,102459,139558,123521,139439,135070,143664,130292,131111,197828,156228,138967,150638]
cli=[2539,2444,2461,2677,2937,3959,3210,3941,3662,3873,3536,3906,6302,5398,5088,6706]
hoje=dict(ped=52,fat=6484.60,vis=5215,inv=2159.02,imp=103894,cli=4919)
def row(nome,lst,h,soma=False):
    m=sum(lst)/len(lst); print(f"{nome:12s} média {m:10.2f}  hoje {h:10.2f}  {100*(h/m-1):+.0f}%")
row('pedidos',ped,hoje['ped']); row('faturamento',fat,hoje['fat']); row('visitas',vis,hoje['vis']); row('investido',inv,hoje['inv'])
cpm=sum(inv)/sum(imp)*1000; ctr=sum(cli)/sum(imp)*100; cpc=sum(inv)/sum(cli)
print(f"CPM {cpm:.2f} x {hoje['inv']/hoje['imp']*1000:.2f} | CTR {ctr:.2f} x {hoje['cli']/hoje['imp']*100:.2f} | CPC {cpc:.2f} x {hoje['inv']/hoje['cli']:.2f}")
print(f"ROAS real (fat site/Meta) {sum(fat)/sum(inv):.2f} x {hoje['fat']/hoje['inv']:.2f}")
print(f"conv (pedidos/visitas) {100*sum(ped)/sum(vis):.2f}% x {100*hoje['ped']/hoje['vis']:.2f}%")
print(f"ticket {sum(fat)/sum(ped):.2f} x {hoje['fat']/hoje['ped']:.2f}")
# 01-12 x 13-16
a=slice(0,12); b=slice(12,16)
for nm,s in (('01-12',a),('13-16',b)):
    print(nm, 'ped/dia',round(sum(ped[s])/len(ped[s]),1),'vis/dia',round(sum(vis[s])/len(vis[s])),'conv',round(100*sum(ped[s])/sum(vis[s]),2),'inv/dia',round(sum(inv[s])/len(inv[s])),'ROASsite',round(sum(fat[s])/sum(inv[s]),2),'CPC',round(sum(inv[s])/sum(cli[s]),2),'CTR',round(100*sum(cli[s])/sum(imp[s]),2))
