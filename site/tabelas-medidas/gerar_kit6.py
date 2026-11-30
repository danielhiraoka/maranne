"""Gera a tabela de medidas com croqui da Camiseta Gola V de viscolycra (Kit 5 camisetas: Kit1, 2, 3, 6, 7, 8, 9, 10).

Uso: .venv/bin/python site/tabelas-medidas/gerar_kit6.py
Saída: SVG nesta pasta; PNG e PDF com rsvg-convert.
"""
from pathlib import Path
import math

AQUI = Path(__file__).parent
W, H = 1080, 1350
FONTE = "Montserrat, 'Avenir Next', Helvetica, Arial, sans-serif"
TXT, PRETO, TECIDO, LINHA, COTA = "#5c5255", "#141213", "#f3ede2", "#2b2527", "#b0806a"

# tamanho, comprimento, busto, cintura, barra, manga, veste
MEDIDAS = [
    ("P", 58, 100, 96, 48, 18, "36/38"),
    ("M", 61, 102, 100, 50, 20, "40/42"),
    ("G", 64, 106, 106, 52, 21, "44"),
    ("GG", 65, 108, 112, 54, 23, "46"),
]
CORES = [("Preta", "#1b1819"), ("Pink", "#d63a7a"), ("Mostarda", "#d9a62a"), ("Branca", "#ffffff"), ("Azul", "#2c4a7a")]

el = []
add = el.append
add(f'<text x="540" y="92" text-anchor="middle" font-family="{FONTE}" font-size="46" font-weight="500" letter-spacing="2" fill="{PRETO}">maranne</text>')
add(f'<text x="540" y="160" text-anchor="middle" font-family="{FONTE}" font-size="30" font-weight="700" letter-spacing="6" fill="{PRETO}">TABELA DE MEDIDAS</text>')
add(f'<text x="540" y="200" text-anchor="middle" font-family="{FONTE}" font-size="21" fill="{TXT}">Camiseta Gola V de Viscolycra</text>')
add(f'<line x1="470" y1="226" x2="610" y2="226" stroke="{COTA}" stroke-width="2"/>')

# ---------- croqui ----------
corpo = ("M 488,290 L 540,372 L 592,290 "
         "L 690,312 L 762,430 L 708,458 L 672,440 "
         "L 664,600 L 674,770 L 406,770 L 416,600 L 408,440 "
         "L 372,458 L 318,430 L 390,312 Z")
add(f'<path d="{corpo}" fill="{TECIDO}" stroke="{LINHA}" stroke-width="3" stroke-linejoin="round"/>')
# gola V com ribana e decote das costas
add(f'<path d="M 488,290 Q 540,306 592,290" fill="none" stroke="{LINHA}" stroke-width="2.4"/>')
add(f'<path d="M 488,290 L 540,372 L 592,290 L 576,290 L 540,348 L 504,290 Z" fill="{TECIDO}" stroke="{LINHA}" stroke-width="2.6" stroke-linejoin="round"/>')
add(f'<path d="M 496,290 L 540,360 L 584,290" fill="none" stroke="{LINHA}" stroke-width="1.2" stroke-dasharray="4 4"/>')
# costuras: ombro/cava, barra da manga, barra
add(f'<path d="M 390,312 L 408,440 M 690,312 L 672,440" stroke="{LINHA}" stroke-width="1.6" stroke-dasharray="5 5" fill="none"/>')
add(f'<path d="M 326,418 L 378,446 M 754,418 L 702,446" stroke="{LINHA}" stroke-width="1.4" stroke-dasharray="5 5"/>')
add(f'<path d="M 407,756 L 673,756" stroke="{LINHA}" stroke-width="1.4" stroke-dasharray="5 5"/>')

def seta(xa, ya, xb, yb):
    a = math.atan2(yb - ya, xb - xa); s = 12
    def ponta(x, y, ang):
        return (f'<path d="M {x + s*math.cos(ang+0.45):.1f},{y + s*math.sin(ang+0.45):.1f} L {x},{y} '
                f'L {x + s*math.cos(ang-0.45):.1f},{y + s*math.sin(ang-0.45):.1f}" fill="none" stroke="{COTA}" '
                f'stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/>')
    add(f'<line x1="{xa}" y1="{ya}" x2="{xb}" y2="{yb}" stroke="{COTA}" stroke-width="2.4"/>')
    add(ponta(xa, ya, a)); add(ponta(xb, yb, a + math.pi))

def rotulo(x, y, letra):
    add(f'<circle cx="{x}" cy="{y}" r="19" fill="{COTA}"/>')
    add(f'<text x="{x}" y="{y + 7}" text-anchor="middle" font-family="{FONTE}" font-size="20" font-weight="700" fill="#fff">{letra}</text>')

def guia(xa, ya, xb, yb):
    add(f'<line x1="{xa}" y1="{ya}" x2="{xb}" y2="{yb}" stroke="{COTA}" stroke-width="1.4" stroke-dasharray="4 5"/>')

# A comprimento
guia(592, 290, 836, 290); guia(680, 770, 836, 770)
seta(826, 290, 826, 770); rotulo(860, 530, "A")
# B busto
seta(416, 472, 664, 472); rotulo(540, 446, "B")
# C cintura
seta(422, 600, 658, 600); rotulo(540, 574, "C")
# D barra
seta(414, 730, 666, 730); rotulo(540, 704, "D")
# E manga
ang = math.atan2(430 - 312, 318 - 390)
ox, oy = -math.cos(ang - math.pi/2) * 26, -math.sin(ang - math.pi/2) * 26
guia(390, 312, 390 + ox*1.4, 312 + oy*1.4); guia(318, 430, 318 + ox*1.4, 430 + oy*1.4)
seta(390 + ox, 312 + oy, 318 + ox, 430 + oy)
rotulo(round(354 + ox*2.4), round(371 + oy*2.4), "E")

# cores do kit
add(f'<text x="110" y="660" font-family="{FONTE}" font-size="15" font-weight="600" letter-spacing="2" fill="{TXT}">CORES DO KIT</text>')
for i, (nome, cor) in enumerate(CORES):
    y = 694 + i * 34
    add(f'<circle cx="122" cy="{y - 6}" r="11" fill="{cor}" stroke="#cfc6bf" stroke-width="1.5"/>')
    add(f'<text x="142" y="{y}" font-family="{FONTE}" font-size="16" fill="{TXT}">{nome}</text>')

# ---------- tabela ----------
tx, ty = 70, 900
cols = [("TAMANHO", 125), ("A · COMPR.", 135), ("B · BUSTO", 135), ("C · CINTURA", 150), ("D · BARRA", 135), ("E · MANGA", 135), ("VESTE", 125)]
largura = sum(c[1] for c in cols); lin_h = 58
add(f'<rect x="{tx}" y="{ty}" width="{largura}" height="{lin_h}" rx="10" fill="{PRETO}"/>')
add(f'<rect x="{tx}" y="{ty + lin_h - 10}" width="{largura}" height="10" fill="{PRETO}"/>')
x = tx
for nome, w in cols:
    add(f'<text x="{x + w/2}" y="{ty + 36}" text-anchor="middle" font-family="{FONTE}" font-size="14" font-weight="700" letter-spacing="1" fill="#fff">{nome}</text>')
    x += w
for r, (tam, *nums, veste) in enumerate(MEDIDAS):
    y = ty + lin_h * (r + 1)
    add(f'<rect x="{tx}" y="{y}" width="{largura}" height="{lin_h}" fill="{"#f7f3ef" if r % 2 == 0 else "#ffffff"}"/>')
    vals = [tam] + [f"{n} cm" for n in nums] + [veste]
    x = tx
    for j, ((_, w), v) in enumerate(zip(cols, vals)):
        add(f'<text x="{x + w/2}" y="{y + 38}" text-anchor="middle" font-family="{FONTE}" font-size="{24 if j == 0 else 21}" '
            f'font-weight="{700 if j == 0 else 500}" fill="{PRETO if j == 0 else TXT}">{v}</text>')
        x += w
fim = ty + lin_h * 5
add(f'<rect x="{tx}" y="{ty}" width="{largura}" height="{lin_h * 5}" rx="10" fill="none" stroke="#e4dcd5" stroke-width="1.5"/>')

for i, (t, peso) in enumerate([
    ("Medidas aproximadas da peça, em centímetros. Podem variar de 1 a 2 cm.", "500"),
    ("A malha viscolycra pode encolher até 10% após a primeira lavagem.", "400"),
    ("Modelo veste P · Altura 1,55 m · Cintura 66 · Quadril 93", "400"),
]):
    add(f'<text x="540" y="{fim + 58 + i * 32}" text-anchor="middle" font-family="{FONTE}" font-size="17" font-weight="{peso}" fill="{TXT}">{t}</text>')

svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">'
       f'<rect width="{W}" height="{H}" fill="#ffffff"/>' + "".join(el) + "</svg>")
saida = AQUI / "kit6-camiseta-gola-v.svg"
saida.write_text(svg, encoding="utf-8")
print(saida)
