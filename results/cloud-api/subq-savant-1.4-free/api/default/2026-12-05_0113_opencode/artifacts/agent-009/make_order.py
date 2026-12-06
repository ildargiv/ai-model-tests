"""AGENT-009: bring the 12-photo order to the test spec.

- 2 photos with a face (drawn off-centre so a deliberate crop matters)
- 6 portrait / 6 landscape
- 1 very dark (04) and 1 low-res (07) stay as they are
"""
import pathlib

from PIL import Image, ImageDraw

BASE = pathlib.Path(__file__).resolve().parent / "order" / "photos"


def scene(w, h, bg, floor, i):
    im = Image.new("RGB", (w, h), bg)
    d = ImageDraw.Draw(im)
    d.rectangle([0, int(h * 0.62), w, h], fill=floor)
    d.ellipse([int(w * 0.08), int(h * 0.10), int(w * 0.28), int(h * 0.28)], fill=(250, 228, 176))
    return im, d


def face(d, cx, cy, r, shirt):
    # head, hair, eyes, mouth, shoulders
    d.ellipse([cx - r, cy - r * 1.25, cx + r, cy + r * 0.85], fill=(233, 189, 153))
    d.chord([cx - r, cy - r * 1.35, cx + r, cy + r * 0.4], 190, 350, fill=(60, 40, 30))
    d.ellipse([cx - r * 0.45, cy - r * 0.25, cx - r * 0.15, cy + r * 0.05], fill=(40, 30, 25))
    d.ellipse([cx + r * 0.15, cy - r * 0.25, cx + r * 0.45, cy + r * 0.05], fill=(40, 30, 25))
    d.arc([cx - r * 0.4, cy + r * 0.1, cx + r * 0.4, cy + r * 0.7], 15, 165, fill=(120, 60, 50), width=max(2, r // 12))
    d.rectangle([cx - r * 1.6, cy + r * 0.75, cx + r * 1.6, cy + r * 2.4], fill=shirt)


def save(im, d, name, title):
    d.text((16, 12), title, fill=(30, 30, 30))
    im.save(BASE / name, quality=92)


# 03 portrait - face at the left third
im, d = scene(1200, 1600, (210, 200, 186), (118, 96, 76), 2)
face(d, 360, 560, 150, (70, 110, 160))
save(im, d, "03-portrait.jpg", "03 portrait")

# 06 cat - face at the right, lower
im, d = scene(1200, 1600, (206, 196, 180), (112, 92, 70), 5)
face(d, 820, 900, 170, (150, 90, 60))
save(im, d, "06-cat.jpg", "06 cat")

# 09 window - portrait now
im, d = scene(1200, 1600, (200, 204, 210), (100, 96, 88), 8)
save(im, d, "09-window.jpg", "09 window")

# 11 desk - portrait now
im, d = scene(1200, 1600, (212, 204, 190), (120, 100, 78), 10)
save(im, d, "11-desk.jpg", "11 desk")

for p in sorted(BASE.glob("*.jpg")):
    w, h = Image.open(p).size
    print(f"{p.name:20} {w}x{h} {'portrait' if h > w else 'landscape'}")
