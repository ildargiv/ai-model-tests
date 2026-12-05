import json
import pathlib

from PIL import Image, ImageStat

BASE = pathlib.Path(__file__).parent
NAMES = ["IMG_20261008_162214", "IMG_20261025_111702", "IMG_20261115_001324"]


def metrics(path):
    im = Image.open(path).convert("RGB")
    gray = im.convert("L")
    hist = gray.histogram()
    total = sum(hist)
    luma = ImageStat.Stat(gray).mean[0]
    p1 = next(i for i in range(256) if sum(hist[: i + 1]) / total >= 0.01)
    p99 = next(i for i in range(256) if sum(hist[: i + 1]) / total >= 0.99)
    clip_hi = 100.0 * sum(hist[250:]) / total
    clip_lo = 100.0 * sum(hist[:6]) / total
    sat = ImageStat.Stat(im.convert("HSV")).mean[1] / 255 * 100
    return {
        "size": list(im.size),
        "luma_mean": round(luma, 1),
        "p1": p1,
        "p99": p99,
        "clip_hi_pct": round(clip_hi, 2),
        "clip_lo_pct": round(clip_lo, 2),
        "sat_pct": round(sat, 1),
    }


rows = {}
for name in NAMES:
    d = BASE / name
    before = metrics(d / "before.jpg")
    after = metrics(d / "preview-after.jpg")
    rows[name] = {"before": before, "after": after}
    print(f"== {name}")
    for key in ("luma_mean", "p1", "p99", "clip_hi_pct", "clip_lo_pct", "sat_pct"):
        print(f"   {key:12} {before[key]:>8} -> {after[key]:>8}")

(BASE / "metrics.json").write_text(json.dumps(rows, indent=2), encoding="utf-8")
print("\nwritten metrics.json")
