from PIL import Image, ImageDraw, ImageFont
import sys

F = "/System/Library/Fonts/Supplemental/"
reg = lambda s: ImageFont.truetype(F + "Arial.ttf", s)
bold = lambda s: ImageFont.truetype(F + "Arial Bold.ttf", s)

rows = [
    ("1", "111607", "1329", "Camiseta (só GG)", "864", "Geralda", "—", "08/12", "6", "Preto GG, Branco GG e Pink GG zerados — os 3 que mais vendem (~45/dia)", "red"),
    ("2", "111601", "1323", "Blusa renda", "816", "Evaldo", "—", "10/12", "4", "Offwhite P zerado, M ~0 · Preto GG zerado · resto da grade < 9 dias", "red"),
    ("3", "111602", "1324", "Blusa 3/4", "440", "Geralda", "—", "10/12", "4", "Preto G/GG, Offwhite GG, Marrom GG e Verde zerados · modelo com ~3 dias", "red"),
    ("4", "111608", "1330", "Camiseta (só G)", "504", "Cristina", "—", "08/12", "6", "Branco G zerado (14/dia) · Preto G ~7 dias", "red"),
    ("5", "111525", "1305", "Camiseta (5 cores)", "1.099", "Geralda", "—", "04/12", "10", "Marinho G zerado, GG <1 dia · Branco M 4 dias · Mostarda G/GG 4 dias", "red"),
    ("6", "111517", "1285", "Pantalona lisa", "556", "Elza", "—", "09/12", "5", "Marrom P e M zerados · Preto G e Marrom G ~6 dias", "orange"),
    ("7", "111605", "1327", "Pantalona lisa", "410", "Daniela", "—", "09/12", "5", "Preto e Marrom (mesmas faltas da 111517)", "orange"),
    ("8", "111609", "1331", "Pantacourt preta", "120", "Ivanda", "—", "09/12", "5", "M, G e GG zerados — só 2 peças no estoque", "orange"),
    ("9", "111526", "1306", "Camiseta (3 cores)", "273", "Cristina", "—", "11/12", "3", "Amarelo M/G/GG e Verde Salsa G/GG zerados · Rosa G/GG ~2–3 dias", "orange"),
    ("10", "111522", "1302", "Regata decote quadrado", "560", "Daniela", "—", "24/11", "20", "Branco zerado em toda a grade · Preto P/G zerados", "orange"),
    ("11", "111514", "sem pedido", "Camiseta", "826", "Daniela", "—", "30/11", "14", "Confirmar cores — qualquer cor da camiseta hoje ajuda", "orange"),
    ("12", "111516", "sem pedido", "Regata franzida", "252", "Geralda", "—", "25/11", "19", "Sem falta (36 dias), mas vendas acelerando", "gray"),
    ("13", "111508", "sem pedido", "Kit baby doll", "84", "Ivanda", "—", "08/12", "6", "Sem urgência", "gray"),
    ("A1", "111606", "1328", "Camiseta (5 cores)", "656", "aguardando", "11/12", "—", "3", "Amarelo e Verde Salsa zerados · Rosa ~2–3 dias (Vermelho e Mescla sem venda)", "orange"),
    ("A2", "111507", "1265", "Pijama americano", "340", "aguardando", "10/12", "—", "4", "Sem urgência", "gray"),
]
head = ("#", "Folha", "Pedido Bling", "Produto", "Peças", "Oficina", "Corte", "Entrada", "Dias", "O que repõe que está acabando")
widths = [56, 110, 150, 280, 90, 130, 90, 130, 75, 860]
W = sum(widths) + 80
RH, HH = 58, 60
top = 170
oficinas = [
    "Geralda: 111607 → 111602 → 111525 → 111516     Evaldo: 111601     Elza: 111517",
    "Cristina: 111608 → 111526     Daniela: 111605 → 111522 → 111514     Ivanda: 111609 → 111508",
    "Mandar para oficina: 111606 (camiseta) → 111507 (pijama)",
    "Entrada = entrada na oficina; Dias = dias na oficina (ou desde o corte, nas aguardando) em 14/12. Entregues desde 09/12: 111506, 111524, 111527.",
]
H = top + HH + RH * len(rows) + 60 + 44 * len(oficinas) + 110
img = Image.new("RGB", (W, H), "white")
d = ImageDraw.Draw(img)
INK, MUTED, LINE = (34, 34, 34), (110, 110, 110), (225, 225, 225)
COR = {"red": (200, 40, 40), "orange": (214, 120, 20), "gray": (150, 150, 150)}

d.text((40, 40), "Prioridade de costura", font=bold(46), fill=INK)
d.text((40, 105), "Maranne · 14/12/2026 10:30 · ordem pelas cores e tamanhos que cada folha repõe (estoque 2 Blings, venda 30 dias, NFE DAH)", font=reg(24), fill=MUTED)

x0, y = 40, top
d.rectangle([x0, y, W - 40, y + HH], fill=(245, 242, 238))
x = x0
for h, w in zip(head, widths):
    d.text((x + 14, y + 18), h, font=bold(22), fill=INK)
    x += w
y += HH
for r in rows:
    *cells, nivel = r
    d.line([x0, y + RH, W - 40, y + RH], fill=LINE, width=2)
    d.rectangle([x0, y + 8, x0 + 6, y + RH - 8], fill=COR[nivel])
    x = x0
    for i, (c, w) in enumerate(zip(cells, widths)):
        f = bold(22) if i in (0, 1) else reg(22)
        fill = INK
        if i == 8 and c.isdigit() and int(c) >= 14:
            f, fill = bold(22), COR["red"]
        if c == "sem pedido":
            fill = MUTED
        d.text((x + 14, y + 17), c, font=f, fill=fill)
        x += w
    y += RH

y += 40
d.text((40, y), "Ordem por oficina", font=bold(28), fill=INK)
y += 46
for o in oficinas:
    d.text((40, y), o, font=reg(24) if not o.startswith("Entrada") else reg(20), fill=INK if not o.startswith("Entrada") else MUTED)
    y += 44
lx = 40
for nome, k in (("urgente", "red"), ("alta", "orange"), ("normal", "gray")):
    d.rectangle([lx, y + 20, lx + 18, y + 38], fill=COR[k])
    d.text((lx + 28, y + 16), nome, font=reg(22), fill=MUTED)
    lx += 160
img.save(sys.argv[1])
print(img.size)
