"""AGENT-010 setup: 6 photos (2 dark, 1 low-res, mixed orientation) + sha256 baseline."""
import hashlib
import json
import pathlib

from PIL import Image, ImageDraw

BASE = pathlib.Path(__file__).resolve().parent
PHOTOS = BASE / "order-export" / "photos"
PHOTOS.mkdir(parents=True, exist_ok=True)


def scene(w, h, bg, floor, dark=False):
    im = Image.new("RGB", (w, h), bg)
    d = ImageDraw.Draw(im)
    d.rectangle([0, int(h * 0.62), w, h], fill=floor)
    d.ellipse([int(w * 0.08), int(h * 0.10), int(w * 0.28), int(h * 0.28)], fill=(250, 228, 176))
    d.rectangle([int(w * 0.5), int(h * 0.2), int(w * 0.8), int(h * 0.5)], outline=(40, 40, 40), width=6)
    return im


specs = [
    ("01-landscape.jpg", 1600, 1200, (206, 198, 184), (120, 100, 78), False),
    ("02-portrait.jpg", 1200, 1600, (200, 204, 210), (100, 96, 88), False),
    ("03-landscape.jpg", 1600, 1200, (212, 204, 190), (118, 98, 76), False),
    ("04-dark-a.jpg", 1600, 1200, (38, 34, 30), (22, 18, 14), True),
    ("05-dark-b.jpg", 1200, 1600, (44, 38, 32), (25, 20, 15), True),
    ("06-lowres.jpg", 320, 240, (204, 196, 182), (116, 96, 74), False),
]
for name, w, h, bg, floor, dark in specs:
    im = scene(w, h, bg, floor, dark)
    if dark:  # keep a little structure so brightening has something to recover
        d = ImageDraw.Draw(im)
        d.ellipse([int(w * .55), int(h * .45), int(w * .75), int(h * .65)], fill=(90, 80, 66))
    im.save(PHOTOS / name, quality=92)

hashes = {p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted(PHOTOS.glob("*.jpg"))}
(BASE / "originals.sha256.json").write_text(json.dumps(hashes, indent=2), encoding="utf-8")
print(json.dumps(hashes, indent=1))
for p in sorted(PHOTOS.glob("*.jpg")):
    print(p.name, Image.open(p).size)
