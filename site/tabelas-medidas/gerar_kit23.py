"""Gera a tabela de medidas com croqui da Blusa Oversized Manga Curta com Barra de Renda (Kit21/22/23).

Uso: .venv/bin/python site/tabelas-medidas/gerar_kit23.py
Saída: SVG nesta pasta (o PNG e o PDF saem com rsvg-convert, ver o .md da pasta).
"""
from pathlib import Path
import math

AQUI = Path(__file__).parent
W, H = 1080, 1350
FONTE = "Montserrat, 'Avenir Next', Helvetica, Arial, sans-serif"
TXT = "#5c5255"      # cor do texto do site
PRETO = "#141213"
TECIDO = "#f3ede2"   # offwhite
LINHA = "#2b2527"
COTA = "#b0806a"     # cor das cotas (tom terroso, combina com o marrom do kit)

MEDIDAS = [
    ("P", 57, 103, 100, 19, "36/38"),
    ("M", 60, 112, 106, 20, "40/42"),
    ("G", 63, 116, 114, 23, "44"),
    ("GG", 63, 124, 120, 23, "46"),
]

el = []
add = el.append

# ---------- cabeçalho ----------
add(f'<text x="540" y="92" text-anchor="middle" font-family="{FONTE}" font-size="46" font-weight="500" letter-spacing="2" fill="{PRETO}">maranne</text>')
add(f'<text x="540" y="160" text-anchor="middle" font-family="{FONTE}" font-size="30" font-weight="700" letter-spacing="6" fill="{PRETO}">TABELA DE MEDIDAS</text>')
add(f'<text x="540" y="200" text-anchor="middle" font-family="{FONTE}" font-size="21" fill="{TXT}">Blusa Oversized Manga Curta com Barra de Renda</text>')
add(f'<line x1="470" y1="226" x2="610" y2="226" stroke="{COTA}" stroke-width="2"/>')

# ---------- croqui (frente) ----------
dy = 40  # desloca o desenho para baixo
def p(x, y):
    return f"{x},{y + dy}"

corpo = (
    f"M {p(482,250)} "
    f"Q {p(540,300)} {p(598,250)} "          # decote
    f"L {p(708,274)} "                        # ombro direito (caído)
    f"L {p(782,392)} "                        # manga direita, borda externa
    f"L {p(726,424)} "                        # barra da manga
    f"L {p(684,404)} "                        # cava
    f"L {p(684,722)} "                        # lateral direita (lado mais comprido)
    f"L {p(396,640)} "                        # barra assimétrica
    f"L {p(396,404)} "                        # lateral esquerda
    f"L {p(354,424)} "                        # cava
    f"L {p(298,392)} "                        # barra da manga
    f"L {p(372,274)} Z"                       # ombro esquerdo
)
add(f'<path d="{corpo}" fill="{TECIDO}" stroke="{LINHA}" stroke-width="3" stroke-linejoin="round"/>')

# gola (ribana)
add(f'<path d="M {p(482,250)} Q {p(540,300)} {p(598,250)}" fill="none" stroke="{LINHA}" stroke-width="3"/>')
add(f'<path d="M {p(470,252)} Q {p(540,318)} {p(610,252)}" fill="none" stroke="{LINHA}" stroke-width="2"/>')
add(f'<path d="M {p(482,250)} L {p(470,252)} M {p(598,250)} L {p(610,252)}" stroke="{LINHA}" stroke-width="2"/>')
# costura do ombro caído
add(f'<path d="M {p(372,274)} L {p(396,404)} M {p(708,274)} L {p(684,404)}" stroke="{LINHA}" stroke-width="1.6" stroke-dasharray="5 5" fill="none"/>')
# pesponto da barra da manga
add(f'<path d="M {p(306,380)} L {p(360,411)} M {p(774,380)} L {p(720,411)}" stroke="{LINHA}" stroke-width="1.4" stroke-dasharray="5 5"/>')

# renda na barra: faixa paralela à barra com borda em ondas
x1, y1, x2, y2 = 396, 640 + dy, 684, 722 + dy
larg = 30
ang = math.atan2(y2 - y1, x2 - x1)
nx, ny = -math.sin(ang), math.cos(ang)  # normal para baixo
comp = math.hypot(x2 - x1, y2 - y1)
n_ondas = 16
passo = comp / n_ondas
ux, uy = math.cos(ang), math.sin(ang)
bx1, by1 = x1 + nx * larg, y1 + ny * larg
renda = [f"M {x1},{y1} L {x2},{y2} L {x2 + nx*larg:.1f},{y2 + ny*larg:.1f}"]
for i in range(n_ondas, 0, -1):
    ax = x1 + ux * passo * (i - 1) + nx * larg
    ay = y1 + uy * passo * (i - 1) + ny * larg
    cx = x1 + ux * passo * (i - 0.5) + nx * (larg + 12)
    cy = y1 + uy * passo * (i - 0.5) + ny * (larg + 12)
    renda.append(f"Q {cx:.1f},{cy:.1f} {ax:.1f},{ay:.1f}")
renda.append("Z")
add(f'<path d="{" ".join(renda)}" fill="#2a2426" stroke="{LINHA}" stroke-width="2" stroke-linejoin="round"/>')
# desenho da renda (losangos vazados)
for i in range(n_ondas):
    t = passo * (i + 0.5)
    cx = x1 + ux * t + nx * (larg * 0.5)
    cy = y1 + uy * t + ny * (larg * 0.5)
    add(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="5" fill="none" stroke="{TECIDO}" stroke-width="1.3" opacity="0.8"/>')
    cx2 = x1 + ux * (t + passo / 2) + nx * (larg * 0.82)
    cy2 = y1 + uy * (t + passo / 2) + ny * (larg * 0.82)
    if i < n_ondas - 1:
        add(f'<circle cx="{cx2:.1f}" cy="{cy2:.1f}" r="2.2" fill="{TECIDO}" opacity="0.7"/>')


# ---------- cotas ----------
def seta(xa, ya, xb, yb):
    """linha de cota com setas nas duas pontas"""
    a = math.atan2(yb - ya, xb - xa)
    s = 12
    def ponta(x, y, ang):
        return (f'<path d="M {x + s*math.cos(ang+0.45):.1f},{y + s*math.sin(ang+0.45):.1f} '
                f'L {x},{y} L {x + s*math.cos(ang-0.45):.1f},{y + s*math.sin(ang-0.45):.1f}" '
                f'fill="none" stroke="{COTA}" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/>')
    add(f'<line x1="{xa}" y1="{ya}" x2="{xb}" y2="{yb}" stroke="{COTA}" stroke-width="2.4"/>')
    add(ponta(xa, ya, a))
    add(ponta(xb, yb, a + math.pi))

def rotulo(x, y, letra):
    add(f'<circle cx="{x}" cy="{y}" r="19" fill="{COTA}"/>')
    add(f'<text x="{x}" y="{y + 7}" text-anchor="middle" font-family="{FONTE}" font-size="20" font-weight="700" fill="#fff">{letra}</text>')

def guia(xa, ya, xb, yb):
    add(f'<line x1="{xa}" y1="{ya}" x2="{xb}" y2="{yb}" stroke="{COTA}" stroke-width="1.4" stroke-dasharray="4 5"/>')

# A — comprimento (do ombro, junto à gola, até a barra no lado mais comprido)
guia(598, 250 + dy, 836, 250 + dy)
guia(690, 752 + dy, 836, 752 + dy)
seta(826, 250 + dy, 826, 752 + dy)
rotulo(860, 500 + dy, "A")

# B — busto (de cava a cava)
seta(404, 430 + dy, 676, 430 + dy)
rotulo(540, 404 + dy, "B")

# C — cintura
seta(404, 560 + dy, 676, 560 + dy)
rotulo(540, 534 + dy, "C")

# D — manga (do ombro à barra, pela borda externa)
off = 26
ang_m = math.atan2(392 - 274, 298 - 372)
mx, my = -math.sin(ang_m) * -off, math.cos(ang_m) * -off
mx, my = math.sin(ang_m) * off * -1, -math.cos(ang_m) * off * -1
# deslocar para fora (para cima/esquerda)
ox, oy = -math.cos(ang_m - math.pi / 2) * off, -math.sin(ang_m - math.pi / 2) * off
guia(372, 274 + dy, 372 + ox * 1.4, 274 + dy + oy * 1.4)
guia(298, 392 + dy, 298 + ox * 1.4, 392 + dy + oy * 1.4)
seta(372 + ox, 274 + dy + oy, 298 + ox, 392 + dy + oy)
rotulo(round((372 + 298) / 2 + ox * 2.4), round((274 + 392) / 2 + dy + oy * 2.4), "D")

# cores do kit
add(f'<text x="120" y="770" font-family="{FONTE}" font-size="15" font-weight="600" letter-spacing="2" fill="{TXT}">CORES</text>')
for i, (nome, cor) in enumerate([("Preto", "#1b1819"), ("Offwhite", "#efe8dc"), ("Marrom", "#6b4a3a")]):
    y = 800 + i * 34
    add(f'<circle cx="132" cy="{y - 6}" r="11" fill="{cor}" stroke="#cfc6bf" stroke-width="1.5"/>')
    add(f'<text x="152" y="{y}" font-family="{FONTE}" font-size="16" fill="{TXT}">{nome}</text>')

# ---------- tabela ----------
tx, ty = 90, 900
cols = [("TAMANHO", 150), ("A · COMPR.", 160), ("B · BUSTO", 160), ("C · CINTURA", 170), ("D · MANGA", 160), ("VESTE", 100)]
largura = sum(c[1] for c in cols)
lin_h = 58
add(f'<rect x="{tx}" y="{ty}" width="{largura}" height="{lin_h}" rx="10" fill="{PRETO}"/>')
add(f'<rect x="{tx}" y="{ty + lin_h - 10}" width="{largura}" height="10" fill="{PRETO}"/>')
x = tx
for nome, w in cols:
    add(f'<text x="{x + w/2}" y="{ty + 36}" text-anchor="middle" font-family="{FONTE}" font-size="15" font-weight="700" letter-spacing="1" fill="#fff">{nome}</text>')
    x += w
for r, (tam, a, b, c, d, veste) in enumerate(MEDIDAS):
    y = ty + lin_h * (r + 1)
    fundo = "#f7f3ef" if r % 2 == 0 else "#ffffff"
    add(f'<rect x="{tx}" y="{y}" width="{largura}" height="{lin_h}" fill="{fundo}"/>')
    vals = [tam, f"{a} cm", f"{b} cm", f"{c} cm", f"{d} cm", veste]
    x = tx
    for j, ((_, w), v) in enumerate(zip(cols, vals)):
        peso = "700" if j == 0 else "500"
        cor = PRETO if j == 0 else TXT
        tam_f = 24 if j == 0 else 21
        add(f'<text x="{x + w/2}" y="{y + 38}" text-anchor="middle" font-family="{FONTE}" font-size="{tam_f}" font-weight="{peso}" fill="{cor}">{v}</text>')
        x += w
fim_tab = ty + lin_h * 5
add(f'<rect x="{tx}" y="{ty}" width="{largura}" height="{lin_h * 5}" rx="10" fill="none" stroke="#e4dcd5" stroke-width="1.5"/>')

# ---------- rodapé ----------
notas = [
    ("Medidas aproximadas da peça, em centímetros. Podem variar de 1 a 2 cm.", "500"),
    ("A malha viscolycra pode encolher até 10% após a primeira lavagem.", "400"),
    ("Modelo veste P · Altura 1,65 m · Busto 88 · Cintura 66 · Quadril 96", "400"),
]
for i, (t, peso) in enumerate(notas):
    add(f'<text x="540" y="{fim_tab + 58 + i * 32}" text-anchor="middle" font-family="{FONTE}" font-size="17" font-weight="{peso}" fill="{TXT}">{t}</text>')

svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">'
       f'<rect width="{W}" height="{H}" fill="#ffffff"/>' + "".join(el) + "</svg>")
saida = AQUI / "kit23-blusa-oversized-renda.svg"
saida.write_text(svg, encoding="utf-8")
print(saida)
