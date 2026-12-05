# AGENT-004 / IMG_20261025_111702.dng (copy 146) — Mode A analysis

- Source: `IMG_20261025_111702.dng` (HONOR ELI-NX9, library id 113, worked on virtual copy 146)
- Camera RAW, 3008×4016 portrait; as-shot WB 4770 K / −8; default raw sharpening 40, color NR 25
- Skill commit `0e1891812e3dc0b5a86e607e5f93f2a493c78bc9`

## 1) Shot analysis

- **Light**: daytime, diffuse light over a forested mountain valley; bright sky band at the top (top row ≈ 0.56/0.70/0.92 blue), midtones on the slopes, darker tree line at the bottom.
- **WB**: as shot 4770 K/−8; the frame is strongly blue-cast by atmospheric haze (neutral b−g +0.104, r−g −0.066). The sky dominates the mean, so the cast is partly legitimate, but the forest is also too cyan.
- **Dynamic range**: neutral p99 0.964 with 0.08 % already clipped in the sky and p1 0.263; highlights are the main risk, shadows are already open.
- **Main subject**: the forested valley and ridges; the sky is a supporting element.
- **Distractions**: flat, milky haze; low saturation (0.251).
- **What to protect**: the sky (no further clipping) and natural-looking foliage colors.

## 2) Masks (geometry + purpose, each ≥3 sliders)

1. **sky** — linear from (0.5, 0) to (0.5, 0.45): exposure −0.2, highlights −25, dehaze +10, saturation +8, temp −5. Purpose: recover the bright hazy sky and keep it blue, without touching the valley.
2. **valley** — linear from (0.5, 1) to (0.5, 0.55): exposure +0.1, shadows +15, clarity +8, texture +6, temp +6, saturation +5. Purpose: bring back depth and warmth into the forested foreground.

## 3) Main problem and manual fix (one sentence)

The shot was a flat, milky-blue haze with a nearly blown sky: I warmed the WB to 5100 K/−2, cut the haze with dehaze 12 and highlights −45, and used a sky mask and a valley mask so the recovering happens where it belongs.

## 4) Export recipe

JPEG, longEdge 3000 (2247×3000), quality 92, sRGB, metadata=none, filename `export.jpg` → 2 276 411 bytes.

## 5) Self-check

No forbidden auto action or preset was used: no `develop.auto`/`autoBwMix`, no auto WB, no auto straighten/upright (upright off, angle 0), no auto mask finder, no `preset.apply`, no `aiDefringe`, no sync/autoSync/matchExposure. All values are explicit numbers.

## 6) Checklist (12 points)

| # | Item | Result |
|---|---|---|
| 1 | No forbidden auto action/preset | PASS |
| 2 | WB explicit | PASS (5100 K/−2) |
| 3 | Global tone/exposure manual | PASS |
| 4 | ≥2 masks with geometry/purpose | PASS (2) |
| 5 | Each mask ≥3 sliders | PASS (5 and 6) |
| 6 | Local edits support intent | PASS |
| 7 | Color/sharpening/NR explicit | PASS |
| 8 | Crop/straighten explicit or skipped | PASS (skipped, angle 0, full frame) |
| 9 | Export recipe explicit | PASS |
| 10 | Reproducible (JSON + commands) | PASS |
| 11 | Self-check present | PASS |
| 12 | Coherent result, no obvious clipping | PASS (0 % high clip, p99 0.921) |

**Score: 12/12 → PASS**
