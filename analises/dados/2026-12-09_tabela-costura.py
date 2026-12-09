from PIL import Image, ImageDraw, ImageFont
import sys

F = "/System/Library/Fonts/Supplemental/"
reg = lambda s: ImageFont.truetype(F + "Arial.ttf", s)
bold = lambda s: ImageFont.truetype(F + "Arial Bold.ttf", s)

rows = [
    ("1", "111602", "1324", "Blusa 3/4", "440", "Geralda", "—", "10/12 (?)", "0", "Preto G zerado · Preto GG 4 (~1 dia) · Verde Salsa zerada", "red"),
    ("2", "111522", "1302", "Regata decote quadrado", "560", "Daniela", "—", "24/11", "15", "Branco zerado em toda a grade · Preto P/G e Verde Musgo G/GG zerados", "red"),
    ("3", "111524", "sem pedido", "Blusa renda", "774", "Geralda", "—", "27/11", "12", "Offwhite G ~2 dias · Offwhite P 1 · Preto GG ~3 dias", "red"),
    ("4", "111607", "1329", "Camiseta (só GG)", "864", "Geralda", "—", "08/12", "1", "Preto GG ~5 dias (o que mais vende) · Pink GG ~5 · Branco GG ~7", "red"),
    ("5", "111527", "1307", "Macacão", "132", "Geralda", "19/11", "24/11", "15", "Preto M e G zerados", "orange"),
    ("6", "111605", "1327", "Pantalona lisa", "410", "Daniela", "07/12", "09/12", "0", "Marrom M zerado · Preto e Marrom, mais tamanho M", "orange"),
    ("7", "111525", "1305", "Camiseta (grade toda)", "1.099", "Geralda", "—", "04/12", "5", "Marinho G/GG ~7–8 dias (única folha com Marinho)", "orange"),
    ("8", "111517", "1285", "Pantalona lisa", "556", "Elza", "—", "09/12", "0", "Marrom M zerado · Marrom P ~2 dias · Preto G ~11", "orange"),
    ("9", "111609", "1331", "Pantacourt preta", "120", "Ivanda", "—", "09/12", "0", "G ~7 dias · GG ~10 dias", "orange"),
    ("10", "111608", "1330", "Camiseta (só G)", "504", "Cristina", "—", "08/12", "1", "Branco G ~12 dias · Preto G ~17", "gray"),
    ("11", "111514", "sem pedido", "Camiseta", "826", "Daniela", "—", "30/11", "9", "Confirmar cores da folha", "gray"),
    ("12", "111506", "sem pedido", "Camiseta de tule", "212", "Daniela", "—", "11/11", "28", "Sem urgência — 4 semanas na oficina, cobrar", "gray"),
    ("13", "111508", "sem pedido", "Kit baby doll", "84", "Ivanda", "03/12", "08/12", "1", "Sem urgência", "gray"),
    ("14", "111516", "sem pedido", "Regata franzida", "252", "Geralda", "—", "25/11", "14", "Só Poá Branco M; resto 30+ dias", "gray"),
]
head = ("#", "Folha", "Pedido Bling", "Produto", "Peças", "Oficina", "Corte", "Entrada", "Dias", "O que repõe que está acabando")
widths = [56, 110, 150, 280, 90, 130, 90, 130, 75, 860]
W = sum(widths) + 80
RH, HH = 58, 60
top = 170
oficinas = [
    "Geralda: 111602 → 111524 → 111607 → 111527 → 111525 → 111516",
    "Daniela: 111522 → 111605 → 111514 → 111506     Ivanda: 111609 → 111508     Elza: 111517     Cristina: 111608",
    "Corte = data do corte (só nas que passaram por \"aguardando\"); Entrada = entrada na oficina; Dias = dias na oficina em 09/12.",
    "(?) 111602 está com entrada 10/12 na produção — data futura, conferir.",
]
H = top + HH + RH * len(rows) + 60 + 44 * len(oficinas) + 110
img = Image.new("RGB", (W, H), "white")
d = ImageDraw.Draw(img)
INK, MUTED, LINE = (34, 34, 34), (110, 110, 110), (225, 225, 225)
COR = {"red": (200, 40, 40), "orange": (214, 120, 20), "gray": (150, 150, 150)}

d.text((40, 40), "Prioridade de costura", font=bold(46), fill=INK)
d.text((40, 105), "Maranne · 09/12/2026 16:35 · ordem pelas cores e tamanhos que cada folha repõe (estoque 2 Blings, venda 30 dias)", font=reg(24), fill=MUTED)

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
    d.text((40, y), o, font=reg(24) if not o.startswith(("Corte","(?)")) else reg(20), fill=INK if not o.startswith(("Corte","(?)")) else MUTED)
    y += 44
lx = 40
for nome, k in (("urgente", "red"), ("alta", "orange"), ("normal", "gray")):
    d.rectangle([lx, y + 20, lx + 18, y + 38], fill=COR[k])
    d.text((lx + 28, y + 16), nome, font=reg(22), fill=MUTED)
    lx += 160
img.save(sys.argv[1])
print(img.size)
