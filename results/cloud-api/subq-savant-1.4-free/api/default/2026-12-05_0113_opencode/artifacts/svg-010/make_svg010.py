"""Generate svg-010.svg: isometric room corner, true 2:1 isometric projection."""

import pathlib

W2, H2, ZK = 40, 20, 40
CX, CY = 400, 300

OUT = pathlib.Path(__file__).parent / "svg-010.svg"
parts = []


def P(x, y, z=0):
    return (CX + (x - y) * W2, CY + (x + y) * H2 - z * ZK)


def f(v):
    return f"{v:.1f}"


def poly(points, fill, stroke="#3b3129", sw=1.2, opacity=None, extra=""):
    pts = " ".join(f"{f(px)},{f(py)}" for px, py in points)
    op = f' opacity="{opacity}"' if opacity is not None else ""
    parts.append(f'<polygon points="{pts}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{op}{extra}/>')


def shape(d, fill, stroke="#3b3129", sw=1.2, opacity=None):
    op = f' opacity="{opacity}"' if opacity is not None else ""
    parts.append(f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{op}/>')


def line(p1, p2, stroke, sw=2):
    parts.append(f'<line x1="{f(p1[0])}" y1="{f(p1[1])}" x2="{f(p2[0])}" y2="{f(p2[1])}" stroke="{stroke}" stroke-width="{sw}"/>')


def face(pts, fill, **kw):
    poly(pts, fill, **kw)


def ground_shadow(x, y, w, d, opacity=0.14):
    poly([P(x, y), P(x + w, y), P(x + w, y + d), P(x, y + d)], "#2a2119", stroke="none", opacity=opacity)


def box(x, y, z, w, d, h, top, right, left, stroke="#3b3129", sw=1.2):
    # right face (+x), then left face (+y), then top, so edges read correctly
    face([P(x + w, y, z), P(x + w, y + d, z), P(x + w, y + d, z + h), P(x + w, y, z + h)], right, stroke=stroke, sw=sw)
    face([P(x, y + d, z), P(x + w, y + d, z), P(x + w, y + d, z + h), P(x, y + d, z + h)], left, stroke=stroke, sw=sw)
    face([P(x, y, z + h), P(x + w, y, z + h), P(x + w, y + d, z + h), P(x, y + d, z + h)], top, stroke=stroke, sw=sw)


# ---------------------------------------------------------------- floor
FLOOR_A, FLOOR_B = "#ddc8a4", "#cfb78f"
for i in range(8):
    for j in range(8):
        color = FLOOR_A if (i + j) % 2 == 0 else FLOOR_B
        face([P(i, j), P(i + 1, j), P(i + 1, j + 1), P(i, j + 1)], color, stroke="#b49c74", sw=0.8)

# ---------------------------------------------------------------- walls
WALL_L, WALL_R = "#e9e1d3", "#d3c9b7"
WALL_EDGE = "#b3a68f"

# left wall (x = 0), visible side faces +x : lit
face([P(0, 0, 0), P(0, 8, 0), P(0, 8, 6), P(0, 0, 6)], WALL_L, stroke=WALL_EDGE, sw=1.4)
# right wall (y = 0), faces +y : shaded
face([P(0, 0, 0), P(8, 0, 0), P(8, 0, 6), P(0, 0, 6)], WALL_R, stroke=WALL_EDGE, sw=1.4)

# baseboards
face([P(0, 0, 0), P(0, 8, 0), P(0, 8, 0.35), P(0, 0, 0.35)], "#b9a98f", stroke="#8e8069", sw=1)
face([P(0, 0, 0), P(8, 0, 0), P(8, 0, 0.35), P(0, 0, 0.35)], "#a89981", stroke="#8e8069", sw=1)

# window in the left wall: y 2..5.4, z 2..4.8
Y0, Y1, Z0, Z1 = 2.0, 5.4, 2.0, 4.8
face([P(0, Y0, Z0), P(0, Y1, Z0), P(0, Y1, Z1), P(0, Y0, Z1)], "#9ec8e8", stroke="#8e8069", sw=5)
# sky tint and mullions
face([P(0, Y0 + 0.15, Z0 + 0.15), P(0, Y1 - 0.15, Z0 + 0.15), P(0, Y1 - 0.15, Z0 + 1.4), P(0, Y0 + 0.15, Z0 + 1.4)], "#c3ddf0", stroke="none", sw=0)
mid_y = (Y0 + Y1) / 2
line(P(0, mid_y, Z0), P(0, mid_y, Z1), "#8e8069", 3)
line(P(0, Y0, (Z0 + Z1) / 2), P(0, Y1, (Z0 + Z1) / 2), "#8e8069", 3)
# windowsill
box(0, Y0 - 0.1, Z0 - 0.25, 0.45, Y1 - Y0 + 0.2, 0.25, "#efe9dd", "#ddd5c5", "#c9bfae")

# ---------------------------------------------------------------- bookshelf (left wall)
ground_shadow(0.45, 1.2, 1.15, 3.0)
SX0, SX1, SY0, SY1, SZ = 0.5, 1.5, 1.2, 4.2, 3.6
box(SX0, SY0, 0, SX1 - SX0, SY1 - SY0, SZ, "#7d5c3b", "#6a4c2f", "#513a22")
# shelf boards visible on the +x face
for z in (0.25, 1.45, 2.65, SZ - 0.1):
    face([P(SX1, SY0, z), P(SX1, SY1, z), P(SX1, SY1, z + 0.14), P(SX1, SY0, z + 0.14)], "#8a6742", stroke="#4e3720", sw=1)

book_colors = ["#c0392b", "#2e86c1", "#27ae60", "#d4ac0d", "#8e44ad", "#e67e22", "#16a085", "#cd6155", "#5d6d7e", "#af7ac5"]
bi = 0
for shelf_z in (0.39, 1.59, 2.79):
    y = SY0 + 0.25
    for _ in range(4):
        w = 0.42
        h = 0.65 + 0.12 * (bi % 3)
        face([P(SX1, y, shelf_z), P(SX1, y + w, shelf_z), P(SX1, y + w, shelf_z + h), P(SX1, y, shelf_z + h)], book_colors[bi % len(book_colors)], stroke="#2f2620", sw=0.8)
        y += w + 0.08
        bi += 1
# one leaning book
face([P(SX1, SY1 - 0.5, 0.39), P(SX1, SY1 - 0.14, 0.44), P(SX1, SY1 - 0.14, 1.24), P(SX1, SY1 - 0.5, 1.09)], "#34495e", stroke="#2f2620", sw=0.8)

# ---------------------------------------------------------------- rug under the desk
RX0, RY0, RX1, RY1 = 3.7, 0.6, 7.05, 3.3
face([P(RX0, RY0), P(RX1, RY0), P(RX1, RY1), P(RX0, RY1)], "#b25b52", stroke="#7e3c36", sw=1.4)
face([P(RX0 + 0.18, RY0 + 0.18), P(RX1 - 0.18, RY0 + 0.18), P(RX1 - 0.18, RY1 - 0.18), P(RX0 + 0.18, RY1 - 0.18)], "#c47168", stroke="#8e4a42", sw=1)

# ---------------------------------------------------------------- desk
DX0, DY0, DX1, DY1, DT = 4.2, 1.0, 6.6, 2.6, 2.2
ground_shadow(DX0, DY0, DX1 - DX0, DY1 - DY0, 0.18)
# legs (visible front pair + rear pair)
for lx, ly in ((DX0 + 0.08, DY1 - 0.12), (DX1 - 0.18, DY1 - 0.12), (DX0 + 0.08, DY0 + 0.04), (DX1 - 0.18, DY0 + 0.04)):
    box(lx, ly, 0, 0.12, 0.12, DT - 0.22, "#a97a40", "#93682f", "#7a5224")
box(DX0, DY0, DT - 0.22, DX1 - DX0, DY1 - DY0, 0.22, "#c98f4e", "#b07838", "#8a5c28")

# monitor on the desk (screen faces the chair, +y)
MX0, MX1, MY, MZ = 4.95, 6.05, 1.35, DT
box(MX0 - 0.12, MY - 0.1, MZ, MX1 - MX0 + 0.24, 0.2, 0.12, "#2f2f36", "#26262c", "#1d1d22")  # stand base
box((MX0 + MX1) / 2 - 0.06, MY, MZ + 0.1, 0.12, 0.08, 0.55, "#2f2f36", "#26262c", "#1d1d22")  # stem
box(MX0, MY - 0.02, MZ + 0.6, MX1 - MX0, 0.12, 1.35, "#2f2f36", "#26262c", "#1d1d22")  # bezel
face([P(MX0 + 0.06, MY + 0.12, MZ + 0.68), P(MX1 - 0.06, MY + 0.12, MZ + 0.68), P(MX1 - 0.06, MY + 0.12, MZ + 1.85), P(MX0 + 0.06, MY + 0.12, MZ + 1.85)], "#7fb2d9", stroke="#2f2f36", sw=1.5)
face([P(MX0 + 0.12, MY + 0.13, MZ + 0.75), P(MX1 - 0.4, MY + 0.13, MZ + 0.75), P(MX1 - 0.4, MY + 0.13, MZ + 1.3), P(MX0 + 0.12, MY + 0.13, MZ + 1.3)], "#a9cfe8", stroke="none", sw=0, opacity=0.8)

# keyboard
box(4.95, 2.08, DT, 1.15, 0.34, 0.09, "#e8e8e8", "#d4d4d4", "#bcbcbc")
for k in range(6):
    line(P(5.02 + k * 0.17, 2.16, DT + 0.1), P(5.02 + k * 0.17, 2.34, DT + 0.1), "#9a9a9a", 1.2)

# mug
box(6.15, 2.08, DT, 0.3, 0.3, 0.38, "#e9e9e9", "#d6d6d6", "#c0c0c0")
face([P(6.15, 2.08, DT + 0.38), P(6.45, 2.08, DT + 0.38), P(6.45, 2.38, DT + 0.38), P(6.15, 2.38, DT + 0.38)], "#f5f5f5", stroke="#a8a8a8", sw=1)
shape(f"M {f(P(6.45, 2.23, DT + 0.2)[0])} {f(P(6.45, 2.23, DT + 0.2)[1])} q 14 4 0 12", "none", stroke="#b8b8b8", sw=2.6)

# ---------------------------------------------------------------- chair (in front of the desk)
CX0, CY0, CX1, CY1 = 4.55, 3.35, 5.75, 4.45
ground_shadow(CX0, CY0, CX1 - CX0, CY1 - CY0, 0.16)
for lx, ly in ((CX0 + 0.06, CY0 + 0.06), (CX1 - 0.14, CY0 + 0.06), (CX0 + 0.06, CY1 - 0.14), (CX1 - 0.14, CY1 - 0.14)):
    box(lx, ly, 0, 0.08, 0.08, 1.15, "#4e5d6b", "#3f4c58", "#333e48")
box(CX0, CY0, 1.15, CX1 - CX0, CY1 - CY0, 0.18, "#5a6b7a", "#4a5865", "#3b4650")
box(CX0 + 0.05, CY1 - 0.12, 1.33, CX1 - CX0 - 0.1, 0.12, 1.1, "#5a6b7a", "#4a5865", "#3b4650")

# ---------------------------------------------------------------- potted plant (front left)
ground_shadow(1.95, 5.55, 0.7, 0.7, 0.14)
box(2.0, 5.6, 0, 0.6, 0.6, 0.7, "#b06a45", "#9a5a39", "#7e482d")
pot_top = P(2.3, 5.9, 0.72)
parts.append(f'<ellipse cx="{f(pot_top[0])}" cy="{f(pot_top[1])}" rx="{f(0.6 * 40 * 0.9)}" ry="{f(0.6 * 20 * 0.9)}" fill="#4e3826" stroke="#3b2b1d" stroke-width="1.2"/>')
for ang, dx, dz, rx in ((-40, -0.35, 1.1, 0.22), (-15, -0.1, 1.5, 0.26), (10, 0.15, 1.3, 0.24), (35, 0.4, 0.95, 0.2), (0, 0.0, 1.8, 0.2)):
    tip = P(2.3 + dx, 5.9, 0.7 + dz)
    ctrl = P(2.3 + dx * 1.6, 5.9 + 0.1, 0.7 + dz * 0.4)
    shape(f"M {f(pot_top[0])} {f(pot_top[1])} Q {f(ctrl[0])} {f(ctrl[1])} {f(tip[0])} {f(tip[1])}", "#6f9d72", stroke="#4c7350", sw=1.4)
    parts.append(f'<ellipse cx="{f(tip[0])}" cy="{f(tip[1])}" rx="{f(rx * 40)}" ry="{f(rx * 22)}" transform="rotate({ang} {f(tip[0])} {f(tip[1])})" fill="#5e8c61" stroke="#446b47" stroke-width="1.2"/>')

# ---------------------------------------------------------------- floor lamp (front right)
ground_shadow(6.85, 4.35, 0.5, 0.5, 0.16)
box(6.95, 4.45, 0, 0.3, 0.3, 0.12, "#4a4a52", "#3c3c43", "#2f2f35")
line(P(7.1, 4.6, 0.12), P(7.1, 4.6, 3.6), "#3f3f46", 4)
# shade: truncated cone in iso (two ellipses + sides)
top = P(7.1, 4.6, 4.35)
bot = P(7.1, 4.6, 3.65)
shape(f"M {f(bot[0] - 26)} {f(bot[1])} L {f(top[0] - 16)} {f(top[1])} L {f(top[0] + 16)} {f(top[1])} L {f(bot[0] + 26)} {f(bot[1])} Z", "#e8c96a", stroke="#b99a3e", sw=1.4)
parts.append(f'<ellipse cx="{f(top[0])}" cy="{f(top[1])}" rx="16" ry="7" fill="#f1da8e" stroke="#b99a3e" stroke-width="1.2"/>')
parts.append(f'<ellipse cx="{f(bot[0])}" cy="{f(bot[1])}" rx="26" ry="11" fill="#f6e6ad" stroke="#b99a3e" stroke-width="1.2"/>')

# ---------------------------------------------------------------- output
svg = (
    '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 800" width="800" height="800">\n'
    '  <rect x="0" y="0" width="800" height="800" fill="#f4efe6"/>\n  '
    + "\n  ".join(parts)
    + "\n</svg>\n"
)
OUT.write_text(svg, encoding="utf-8")
print("wrote", OUT, len(svg), "bytes,", len(parts), "elements")
