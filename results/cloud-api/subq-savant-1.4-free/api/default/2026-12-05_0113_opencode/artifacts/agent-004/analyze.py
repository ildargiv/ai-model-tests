import colorsys
import pathlib
import sys

from PIL import Image, ImageStat

base = pathlib.Path(r"C:\Программы\ai-model-tests\results\cloud-api\subq-savant-1.4-free\api\default\2026-12-05_0113_opencode\artifacts\agent-004")
names = ["IMG_20261008_162214", "IMG_20261025_111702", "IMG_20261115_001324"]
ramp = " .:-=+*#%@"

for name in names:
    p = base / name / "preview.jpg"
    im = Image.open(p).convert("RGB")
    w, h = im.size
    gray = im.convert("L")
    hist = gray.histogram()
    total = w * h
    def pct(v): return 100.0 * sum(hist[:v]) / total
    def tail(v): return 100.0 * sum(hist[v:]) / total
    stat = ImageStat.Stat(im)
    hsv = im.convert("HSV")
    sat = ImageStat.Stat(hsv).mean[1] / 255 * 100
    # dominant hues on saturated pixels
    small = im.resize((64, 64))
    buckets = {"warm(orange/yellow)": 0, "red/magenta": 0, "green": 0, "cyan": 0, "blue": 0, "neutral": 0}
    for r, g, b in small.getdata():
        hh, ss, vv = colorsys.rgb_to_hsv(r / 255, g / 255, b / 255)
        if ss < 0.12 or vv < 0.06:
            buckets["neutral"] += 1
        elif hh < 0.12 or hh >= 0.9:
            buckets["red/magenta"] += 1
        elif hh < 0.2:
            buckets["warm(orange/yellow)"] += 1
        elif hh < 0.45:
            buckets["green"] += 1
        elif hh < 0.6:
            buckets["cyan"] += 1
        else:
            buckets["blue"] += 1
    tot = sum(buckets.values())
    dom = sorted(((v, k) for k, v in buckets.items()), reverse=True)[:3]
    print(f"== {name}  {w}x{h}")
    print(f"   luma mean {stat.mean[0] if False else ImageStat.Stat(gray).mean[0]:.1f}/255 | p1 {next(i for i in range(256) if sum(hist[:i+1])/total>=0.01)} p99 {next(i for i in range(256) if sum(hist[:i+1])/total>=0.99)}")
    print(f"   clipped high>=250: {tail(250):.2f}%  low<=5: {pct(6):.2f}% | saturation {sat:.1f}%")
    print("   dominant: " + ", ".join(f"{k} {100*v/tot:.0f}%" for v, k in dom))
    g = gray.resize((16, 8))
    print("   tone map:")
    for y in range(8):
        row = "".join(ramp[min(9, g.getpixel((x, y)) * 10 // 256)] for x in range(16))
        print("     |" + row + "|")
    # average rgb of 3x3 zones
    zones = []
    for zy in range(3):
        for zx in range(3):
            box = (zx * w // 3, zy * h // 3, (zx + 1) * w // 3, (zy + 1) * h // 3)
            m = ImageStat.Stat(im.crop(box)).mean
            zones.append(f"({zx},{zy})#{int(m[0]):02x}{int(m[1]):02x}{int(m[2]):02x}")
    print("   zone rgb: " + "  ".join(zones[:3]))
    print("             " + "  ".join(zones[3:6]))
    print("             " + "  ".join(zones[6:]))
    print()
