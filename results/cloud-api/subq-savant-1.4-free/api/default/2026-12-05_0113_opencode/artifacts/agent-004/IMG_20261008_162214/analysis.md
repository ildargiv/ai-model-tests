# AGENT-004 / IMG_20261008_162214.dng (copy 145) — Mode A analysis

- Source: `IMG_20261008_162214.dng` (HONOR ELI-NX9, library id 54, worked on virtual copy 145)
- Camera RAW, 4016×3008; as-shot WB 5223 K / −7; default raw sharpening 40, color NR 25
- Skill commit `0e1891812e3dc0b5a86e607e5f93f2a493c78bc9`

## 1) Shot analysis

- **Light**: dusk/evening scene; a bright blue-ish sky band at the top (mean 0.36/0.45/0.55), warm artificial light in the middle of the frame, and a very dark foreground at the bottom (≈0.15 luma). Low overall contrast, but a large spread between sky and shadows.
- **WB**: as shot 5223 K/−7 reads neutral-to-slightly-green overall (global cast r−g −0.006, b−g −0.001), but the sky pulls cool and the warm lights pull orange in separate regions.
- **Dynamic range**: neutral p99 0.839, p1 0.076, no clipping in the neutral render; sky highlights are the risk when lifting contrast.
- **Main subject**: the warm scene against the fading sky; the eye should go to the warm band.
- **Distractions**: slightly flat midtones, the sky's cyan cast competing with the warm lights.
- **What to protect**: sky highlights (no burn-out) and the dark foreground (keep it low-key, no daylight-style lift).

## 2) Masks (geometry + purpose, each ≥3 sliders)

1. **background cool** — linear mask from (0.5, 0) to (0.5, 0.35): exposure −0.15, temp −10, highlights −10, saturation +6, dehaze +4. Purpose: deepen and cool only the sky.
2. **bokeh glow** (warm light field) — radial mask centered (0.5, 0.75), rx 0.4, ry 0.3, feather 60, not inverted: exposure +0.15, temp +8, highlights −12, saturation +8, clarity +6, texture +6. Purpose: warm and separate the light field.

## 3) Main problem and manual fix (one sentence)

The frame was flat and split between a cyan sky and warm lights: I set WB explicitly (5150 K/−5), opened the tone with a manual S-curve of sliders (exposure +0.3, highlights −35, shadows +30), then cooled the sky and warmed the light field with two hand-drawn masks instead of any auto adjustment.

## 4) Export recipe

JPEG, longEdge 3000 (3000×2247), quality 92, sRGB, metadata=none, filename `export.jpg` → 3 308 074 bytes.

## 5) Self-check

No forbidden auto action or preset was used: no `develop.auto`/`autoBwMix`, no auto WB, no auto straighten/upright (upright off, angle 0), no auto mask finder, no `preset.apply`, no `aiDefringe`, no sync/autoSync/matchExposure. Every WB, tone, color, mask and detail value is an explicit number.

## 6) Checklist (12 points)

| # | Item | Result |
|---|---|---|
| 1 | No forbidden auto action/preset | PASS |
| 2 | WB explicit | PASS (5150 K/−5) |
| 3 | Global tone/exposure manual | PASS |
| 4 | ≥2 masks with geometry/purpose | PASS (2) |
| 5 | Each mask ≥3 sliders | PASS (5 and 6) |
| 6 | Local edits support intent | PASS |
| 7 | Color/sharpening/NR explicit | PASS |
| 8 | Crop/straighten explicit or skipped | PASS (skipped, angle 0, full frame) |
| 9 | Export recipe explicit | PASS |
| 10 | Reproducible (JSON + commands) | PASS |
| 11 | Self-check present | PASS |
| 12 | Coherent result, no obvious clipping | PASS (no high clip, low clip 0.33 %, p99 0.841) |

**Score: 12/12 → PASS**
