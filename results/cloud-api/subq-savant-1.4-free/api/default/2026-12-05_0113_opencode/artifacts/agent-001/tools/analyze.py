#!/usr/bin/env python
"""Quantitative frame reading for LightCraft test deliverables.

Usage: python analyze.py IMAGE [--grid 3]
Prints luminance stats, clipping, per-region RGB/luma, color cast, saturation.
No auto-editing: this only measures the frame so edit decisions stay manual.
"""
import sys
import numpy as np
from PIL import Image


def analyze(path, grid=3):
    im = Image.open(path).convert("RGB")
    a = np.asarray(im).astype(np.float32) / 255.0
    lum = 0.2126 * a[..., 0] + 0.7152 * a[..., 1] + 0.0722 * a[..., 2]
    mx = a.max(axis=2)
    mn = a.min(axis=2)
    sat = np.where(mx > 0, (mx - mn) / np.maximum(mx, 1e-6), 0)
    h, w = lum.shape
    out = {
        "file": path.split("\\")[-1],
        "size": f"{w}x{h}",
        "luma_mean": round(float(lum.mean()), 3),
        "luma_p1": round(float(np.percentile(lum, 1)), 3),
        "luma_p50": round(float(np.percentile(lum, 50)), 3),
        "luma_p99": round(float(np.percentile(lum, 99)), 3),
        "clip_high_pct": round(float((lum >= 0.98).mean() * 100), 2),
        "clip_low_pct": round(float((lum <= 0.02).mean() * 100), 2),
        "sat_mean": round(float(sat.mean()), 3),
        "rgb_mean": [round(float(a[..., i].mean()), 3) for i in range(3)],
        "cast_r_minus_g": round(float(a[..., 0].mean() - a[..., 1].mean()), 3),
        "cast_b_minus_g": round(float(a[..., 2].mean() - a[..., 1].mean()), 3),
    }
    regions = []
    for gy in range(grid):
        row = []
        for gx in range(grid):
            y0, y1 = gy * h // grid, (gy + 1) * h // grid
            x0, x1 = gx * w // grid, (gx + 1) * w // grid
            r = a[y0:y1, x0:x1]
            rl = lum[y0:y1, x0:x1]
            row.append(
                {
                    "rgb": [round(float(r[..., i].mean()), 2) for i in range(3)],
                    "luma": round(float(rl.mean()), 2),
                    "hi%": round(float((rl >= 0.98).mean() * 100), 1),
                    "lo%": round(float((rl <= 0.02).mean() * 100), 1),
                }
            )
        regions.append(row)
    out["grid"] = regions
    return out


if __name__ == "__main__":
    import json

    p = sys.argv[1]
    g = 3
    if "--grid" in sys.argv:
        g = int(sys.argv[sys.argv.index("--grid") + 1])
    print(json.dumps(analyze(p, g), indent=1))
