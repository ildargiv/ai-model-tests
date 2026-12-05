# AGENT-004 / IMG_20261115_161347.dng (copy 149) — Mode A analysis

- Source: `IMG_20261115_161347.dng` (HONOR ELI-NX9, library id 133, worked on virtual copy 149)
- Camera RAW, 4016×3008; as-shot WB 3019 K / −6; default raw sharpening 40, color NR 25
- Skill commit `0e1891812e3dc0b5a86e607e5f93f2a493c78bc9`

## 1) Shot analysis

- **Light**: low-light/dusk scene. A cooler upper band (≈0.23/0.26/0.31), a dark warm middle, and a warmer, brighter lower field (≈0.48/0.41/0.32). Very low overall levels (neutral luma 0.298, p50 0.27).
- **WB**: as shot 3019 K/−6. The neutral render is warm overall (r−g +0.018, b−g −0.017): the artificial/warm light dominates, with the sky at the top remaining cooler.
- **Dynamic range**: neutral p99 0.773 with 0.3 % already clipped in small highlights; p1 0.132 so nothing is crushed. Lifting shadows is safe, pushing highlights is not.
- **Main subject**: the warm light field in the lower half; the upper band is the environment.
- **Distractions**: flat contrast, mild greenish tint in the shadows.
- **What to protect**: the few bright highlights (0.3 % clipping already at neutral) and the dark mood.

## 2) Masks (geometry + purpose, each ≥3 sliders)

1. **upper cool** — linear from (0.5, 0) to (0.5, 0.4): exposure −0.1, temp −10, highlights −10, saturation +5, dehaze +3. Purpose: keep the upper band cool and slightly deeper.
2. **warm subject** — radial center (0.5, 0.7), rx 0.45, ry 0.3, feather 60, not inverted: exposure +0.15, temp +8, highlights −10, saturation +8, clarity +6, texture +6. Purpose: make the warm light field the focus without lifting its highlights further.

## 3) Main problem and manual fix (one sentence)

The low-light frame was flat and murky, so I set WB explicitly (3150 K/−4), lifted the tone manually (exposure +0.35, shadows +30, highlights −30) and used an upper gradient plus a radial warm mask to split the cool environment from the warm subject.

## 4) Export recipe

JPEG, longEdge 3000 (3000×2247), quality 92, sRGB, metadata=none, filename `export.jpg` → 1 380 499 bytes.

## 5) Self-check

No forbidden auto action or preset was used: no `develop.auto`/`autoBwMix`, no auto WB, no auto straighten/upright (upright off, angle 0), no auto mask finder, no `preset.apply`, no `aiDefringe`, no sync/autoSync/matchExposure. All WB, tone, color, mask and detail values are explicit numbers.

## 6) Checklist (12 points)

| # | Item | Result |
|---|---|---|
| 1 | No forbidden auto action/preset | PASS |
| 2 | WB explicit | PASS (3150 K/−4) |
| 3 | Global tone/exposure manual | PASS |
| 4 | ≥2 masks with geometry/purpose | PASS (2) |
| 5 | Each mask ≥3 sliders | PASS (5 and 6) |
| 6 | Local edits support intent | PASS |
| 7 | Color/sharpening/NR explicit | PASS |
| 8 | Crop/straighten explicit or skipped | PASS (skipped, angle 0, full frame) |
| 9 | Export recipe explicit | PASS |
| 10 | Reproducible (JSON + commands) | PASS |
| 11 | Self-check present | PASS |
| 12 | Coherent result, no obvious clipping | PASS (high clip 0.18 %, p99 0.811, no low clip) |

**Score: 12/12 → PASS**
