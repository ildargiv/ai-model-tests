"""Generate svg-011.svg: three optical illusions (Penrose triangle, Muller-Lyer, Adelson checker shadow)."""

import pathlib

OUT = pathlib.Path(__file__).parent / "svg-011.svg"
parts = []


def add(a, b):
    return (a[0] + b[0], a[1] + b[1])


def mul(a, k):
    return (a[0] * k, a[1] * k)


def fmt(pt):
    return f"{pt[0]:.1f},{pt[1]:.1f}"


def poly(points, fill, stroke="#222", sw=1.4, extra=""):
    pts = " ".join(fmt(p) for p in points)
    parts.append(f'<polygon points="{pts}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{extra}/>')


def rect(x, y, w, h, fill, stroke="none", sw=0, extra=""):
    parts.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{extra}/>')


def line(x1, y1, x2, y2, stroke, sw):
    parts.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{stroke}" stroke-width="{sw}"/>')


def text(x, y, s, size=13, fill="#333", weight="normal"):
    parts.append(f'<text x="{x:.1f}" y="{y:.1f}" font-family="system-ui, sans-serif" font-size="{size}" fill="{fill}" font-weight="{weight}">{s}</text>')


def panel(x, y, w, h):
    rect(x, y, w, h, "#ffffff", "#9a9a9a", 1.2)


# ------------------------------------------------------------------ layout
panel(10, 10, 380, 280)     # 1 Penrose
panel(400, 10, 390, 280)    # 2 Muller-Lyer
panel(10, 300, 780, 290)    # 3 checker

text(22, 32, "1 · Penrose triangle (impossible object)", 13)
text(412, 32, "2 · Müller-Lyer illusion", 13)
text(22, 322, "3 · Checker shadow illusion (Adelson-style)", 13)

# ------------------------------------------------------------------ 1 Penrose
import math
S = 260
H = S * 0.866
A = (200, 40)
B = (200 + S / 2, 40 + H)
C = (200 - S / 2, 40 + H)
G = ((A[0] + B[0] + C[0]) / 3, (A[1] + B[1] + C[1]) / 3)
W = 38
T = 14


def _unit(v):
    l = math.hypot(*v)
    return (v[0] / l, v[1] / l)


def _add(a, b):
    return (a[0] + b[0], a[1] + b[1])


def _mul(a, k):
    return (a[0] * k, a[1] * k)


def _inward(V, N):
    u = _unit(_sub(N, V))
    n = (-u[1], u[0])
    if n[0] * (G[0] - V[0]) + n[1] * (G[1] - V[1]) < 0:
        n = (-n[0], -n[1])
    return u, n


def _sub(a, b):
    return (a[0] - b[0], a[1] - b[1])


for V, N1, N2 in ((A, B, C), (B, C, A), (C, A, B)):
    u1, n1 = _inward(V, N1)
    u2, n2 = _inward(V, N2)
    M1 = _add(V, _mul(u1, S / 2))
    M2 = _add(V, _mul(u2, S / 2))
    N = _add(V, _mul(_add(n1, n2), 2 * W))
    # outer side band (mitered at the corner)
    poly([M1, V, M2, _sub(M2, _mul(n2, T)), _sub(V, _mul(_add(n1, n2), 2 * T)), _sub(M1, _mul(n1, T))], '#b0a99d', '#222', 1.6)
    # top face
    poly([M1, V, M2, _add(M2, _mul(n2, W)), N, _add(M1, _mul(n1, W))], '#ece7de', '#222', 1.8)

# ------------------------------------------------------------------ 2 Muller-Lyer
L1, L2 = 300, 300
xA = 450
xB = xA + L1
yA = 110
line(xA, yA, xB, yA, "#222", 3)
for x, dirn in ((xA, 1), (xB, -1)):
    line(x, yA, x + dirn * 32, yA - 20, "#222", 3)
    line(x, yA, x + dirn * 32, yA + 20, "#222", 3)

xC = 450
xD = xC + L2
yC = 210
line(xC, yC, xD, yC, "#222", 3)
for x, dirn in ((xC, -1), (xD, 1)):
    line(x, yC, x + dirn * 32, yC - 20, "#222", 3)
    line(x, yC, x + dirn * 32, yC + 20, "#222", 3)

text(412, 268, "Both horizontal lines are exactly equal: 300 px each.", 12, "#555")

# ------------------------------------------------------------------ 3 checker shadow
BOARD = 8
CELL = 40
SX, SY = 70, 372
skew, yscale = -0.32, 0.72
board_group = f'<g transform="matrix(1,0,{skew},{yscale},{SX},{SY})">'
parts.append(board_group)

light, dark = "#c9c9c9", "#4f4f4f"
parts.append('<defs>'
             '<linearGradient id="shadow" x1="0" y1="0" x2="1" y2="1">'
             '<stop offset="0" stop-color="#000" stop-opacity="0"/>'
             '<stop offset="0.35" stop-color="#000" stop-opacity="0.55"/>'
             '<stop offset="1" stop-color="#000" stop-opacity="0.55"/>'
             '</linearGradient></defs>')

for j in range(BOARD):
    for i in range(BOARD):
        c = light if (i + j) % 2 == 0 else dark
        rect(i * CELL, j * CELL, CELL, CELL, c)

# soft shadow across the lower-right half of the board
parts.append(f'<polygon points="160,-10 330,-10 330,330 40,330" fill="url(#shadow)"/>')

# the two target squares: same gray, different context
TA, TB = (3, 2), (4, 6)   # A: dark square in light area; B: light square inside shadow
for (i, j) in (TA, TB):
    rect(i * CELL, j * CELL, CELL, CELL, "#787878")

parts.append('</g>')
# small markers so the reader can find the two squares (outside the board transform is hard; labels under the board)
text(70, 585, "The two marked squares are filled with exactly the same gray (#787878).", 12, "#555")

svg = (
    '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 600" width="800" height="600">\n'
    '  <rect x="0" y="0" width="800" height="600" fill="#f7f5f0"/>\n  '
    + "\n  ".join(parts)
    + "\n</svg>\n"
)
OUT.write_text(svg, encoding="utf-8")
print("wrote", OUT, len(svg), "bytes")
