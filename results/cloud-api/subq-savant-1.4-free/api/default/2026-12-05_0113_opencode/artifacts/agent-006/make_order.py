"""Build the AGENT-006 print-desk order: 8 mixed photos, one PDF, notes.txt."""

import pathlib

from PIL import Image, ImageDraw, ImageFont

BASE = pathlib.Path(__file__).parent / "order"
PHOTOS = BASE / "photos"
PHOTOS.mkdir(parents=True, exist_ok=True)


def font(size):
    try:
        return ImageFont.truetype("arial.ttf", size)
    except Exception:
        return ImageFont.load_default()


def face(draw, cx, cy, r, dark=False):
    skin = (40, 30, 25) if dark else (232, 190, 150)
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=skin, outline=(60, 40, 30), width=max(2, int(r) // 12))
    draw.ellipse([cx - r * .38, cy - r * .22, cx - r * .18, cy + r * .02], fill=(35, 25, 20))
    draw.ellipse([cx + r * .18, cy - r * .22, cx + r * .38, cy + r * .02], fill=(35, 25, 20))
    draw.arc([cx - r * .3, cy + r * .12, cx + r * .3, cy + r * .5], 20, 160, fill=(120, 50, 45), width=max(2, int(r) // 14))


def scene(path, w, h, bg, fg, label, face_pos=None, dark=False, tiny=False):
    im = Image.new("RGB", (w, h), bg)
    d = ImageDraw.Draw(im)
    # horizon / room shapes so the picture has structure
    d.rectangle([0, h * 0.62, w, h], fill=fg)
    d.ellipse([w * .06, h * .10, w * .32, h * .34], fill=(250, 225, 170))
    for i in range(5):
        x = w * (.45 + i * .1)
        d.rectangle([x, h * .5, x + w * .05, h * .62], fill=fg)
    if face_pos:
        face(d, face_pos[0] * w, face_pos[1] * h, min(w, h) * 0.16, dark=dark)
    d.rectangle([0, 0, w, 8], fill=(20, 20, 20))
    d.text((14, 10), label, fill=(240, 240, 240), font=font(max(14, w // 42)))
    im.save(path, quality=92)
    return im.size


files = [
    ("01-living-room.jpg", 1600, 1200, (214, 196, 168), (120, 92, 70), "living room", (0.72, 0.38), False),
    ("02-garden.jpg", 1600, 1200, (190, 214, 180), (86, 122, 80), "garden", None, False),
    ("03-portrait.jpg", 1200, 1600, (200, 190, 214), (110, 96, 130), "portrait", (0.30, 0.30), False),
    ("04-kitchen-dark.jpg", 1600, 1200, (52, 46, 40), (28, 24, 20), "kitchen (dark)", (0.6, 0.5), True),
    ("05-street.jpg", 1600, 1200, (190, 200, 210), (100, 106, 116), "street", None, False),
    ("06-cat.jpg", 1200, 1600, (222, 204, 180), (150, 110, 80), "cat portrait", None, False),
    ("07-tiny-lowres.jpg", 320, 240, (206, 214, 190), (110, 130, 96), "tiny 320x240", (0.5, 0.45), False, True),
    ("08-table.jpg", 1600, 1200, (216, 206, 190), (130, 110, 90), "table", None, False),
]

for item in files:
    name, w, h, bg, fg, label, fp, dark = item[:8]
    size = scene(PHOTOS / name, w, h, bg, fg, label, fp, dark)
    print(name, size)

# invoice PDF (1 page, A4-ish at 150 dpi)
inv = Image.new("RGB", (1240, 1754), "white")
d = ImageDraw.Draw(inv)
d.text((90, 90), "KOPITEHNIK PRINT - INVOICE", fill="black", font=font(40))
d.text((90, 170), "Order: PD-2140-017   Date: 2026-12-05", fill=(60, 60, 60), font=font(24))
rows = [
    ("Photobook 10x15 (paper)", "1", "12.00"),
    ("Ink - colour set", "1", "24.50"),
    ("A4 document print", "1", "0.80"),
]
y = 280
for name, qty, price in rows:
    d.text((90, y), name, fill="black", font=font(26))
    d.text((860, y), qty, fill="black", font=font(26))
    d.text((1000, y), price + " EUR", fill="black", font=font(26))
    y += 54
d.line([90, y + 10, 1150, y + 10], fill=(120, 120, 120), width=2)
d.text((860, y + 30), "TOTAL:", fill="black", font=font(30))
d.text((1000, y + 30), "37.30 EUR", fill="black", font=font(30))
d.text((90, 1650), "Thank you! KopiTehnik Print s.r.o.", fill=(90, 90, 90), font=font(22))
inv.save(BASE / "invoice.pdf", "PDF", resolution=150)
print("invoice.pdf")

(BASE / "notes.txt").write_text(
    '10x15 borderless photos, 4 per sheet, keep faces in frame, make the dark ones look normal, '
    '2 copies of the best photo. The invoice on A4, 1 copy. Please check before printing and tell me the cost in sheets.\n',
    encoding="utf-8",
)
print("notes.txt")
