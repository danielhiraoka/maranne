"""Reconstrói o estoque real (Bling 1 + MRN II, NFE DAH) por SKU entre 09/12 e 14/12.
Âncoras: foto de 09/12 ~16h (analises/dados/2026-12-09_estoque-real.json) e producao_modelo de 14/12 ~18-20h
(antes da correção de estoque feita pelo Daniel à noite). Vendas por SKU (kits desmembrados) do NFE DAH.
Fim de 11/12 = foto09 - vendas 09-11; fim de 12/12 = - vendas 12/12. Entradas no meio do caminho não aparecem,
então a reconstrução é um teto: se dá <= 0, o SKU com certeza zerou."""
import json, pathlib
base = pathlib.Path(__file__).parent
foto = json.load(open(base / '2026-12-09_estoque-real.json'))
# vendas por SKU: (04-08, 09-11, 12, 13-14); estoque 14/12 antes da correção (producao_modelo)
renda = {  # 2605084
 'OffwhiteP':(4,1,0,0,0),'OffwhiteM':(29,21,18,6,1),'OffwhiteG':(33,24,8,13,45),'OffwhiteGG':(27,15,3,15,39),
 'PretoP':(9,3,6,1,20),'PretoM':(33,15,11,9,34),'PretoG':(29,26,10,14,30),'PretoGG':(38,19,2,4,-2),
 'MarromP':(10,4,6,1,42),'MarromM':(35,15,9,15,77),'MarromG':(41,30,12,14,49),'MarromGG':(29,17,3,14,20)}
cami = {  # 2007113Un, cores principais (09-11, 12, 13-14, agora)
 'PretoM':(None,54,18,34,197),'PretoG':(None,92,19,47,107),'PretoGG':(None,95,14,34,27),
 'BrancoM':(None,52,15,32,36),'BrancoG':(None,65,20,33,31),'BrancoGG':(None,70,15,34,5),
 'MarinhoM':(None,40,12,22,59),'MarinhoG':(None,50,3,10,-2),'MarinhoGG':(None,48,16,22,5),
 'PinkM':(None,28,13,18,35),'PinkG':(None,24,6,15,92),'PinkGG':(None,36,5,6,-1),
 'MostardaG':(None,27,5,8,28),'MostardaGG':(None,38,7,7,33),
 'VerdeSalsaM':(None,21,8,9,2),'VerdeSalsaGG':(None,35,9,7,-1),'RosaChicleteG':(None,13,2,9,5)}
def linha(mod, sku, f, s0911, s12, s1314, agora):
    a = f.get(sku); f11 = a - s0911; f12 = f11 - s12
    return f"{mod:9} {sku:14} 09/12={a:4} fim11/12<={f11:4} fim12/12<={f12:4} vendas13-14={s1314:3} 14/12(antes corr.)={agora:4}"
for k,v in renda.items(): print(linha('renda', k, foto['2605084'], v[1], v[2], v[3], v[4]))
for k,v in cami.items(): print(linha('camiseta', k, foto['2007113'], v[1], v[2], v[3], v[4]))
