# AGENT-002 — Edit plan (HDR River)

Source: `examples/01-river-hdr/original.dng` → library photo 90 → **virtual copy 143** (neutral, originals untouched).
WB: as shot, kept (4605 K, tint −2) — the scene is a daylight river; no auto WB was used.

## Scene reading (quantitative, from the 1600 px render of the source)

Region grid (3×3, normalized image):

| Region | Where | RGB mean | Reading |
|---|---|---|---|
| top row | sky | 0.52–0.55 / 0.67 / 0.81–0.83 | bright blue sky, near clipping in spirit but unclipped |
| middle row | trees / far bank | 0.31–0.35 warm browns, 0.31 neutral | dark structured foliage |
| bottom row | water / near bank | 0.14–0.22 | dark reflective water |

Whole frame: luma mean 0.352, p99 0.794, no clipped highlights, saturation 0.263.
Dynamic range is real: bright sky vs dark water/trees. The classic HDR failure here is
flattening the sky to grey or lifting shadows until water turns milky and noisy.

## Intent

HDR landscape with an honest split:

1. **HDR headroom** for the sky highlights above SDR white (`maxEv 3.5` = 3.5 stops above SDR white),
   so the bright sky keeps colour in the HDR export instead of clipping to white.
2. **SDR rendition** tuned separately (`sdrBrightness 8`, `sdrContrast 12`, `sdrHighlights −30`,
   `sdrShadows 25`, `sdrWhites 10`, `sdrClarity 12`) so the always-SDR preview looks like a finished
   photo, not a dark log frame.
3. **Global tone** (manual): exposure 0.15, contrast 18, highlights −55, shadows 40, whites 15, blacks −15.
4. **Local work via masks** (see below) instead of one giant global exposure cut.
5. **Water stays natural**: vibrance 18 / saturation 2 only (no HSL blue/aqua push, no sat boost).
6. **Micro-contrast**: texture 8, clarity 12, dehaze 8 (safe explicit values).
7. **Colour grading**: balance −8, blending 55, shadows hue 210 / sat 12 / lum −3 (cool shadows),
   highlights hue 40 / sat 10 / lum 4 (warm light).
8. **Detail**: sharpen 45 (masking 40), colour NR 20.
9. **Vignette** −12, feather 70.

## Masks

| id | Name | Kind | Explicit geometry | Local adjustments |
|---|---|---|---|---|
| 1 | sky | linear gradient | start (0.5, 0) → end (0.5, 0.45) | exposure −0.3, dehaze 8, temp −8, saturation 6, highlights −15 (5) |
| 2 | trees-foreground | radial | centre (0.2, 0.42), rx 0.28, ry 0.30, angle 0, feather 55, invert false | exposure 0.3, shadows 20, clarity 10, texture 8, temp 10 (5) |

## Crop / straighten decision

**No crop, no straighten** — full frame `{x0:0,x1:1,y0:0,y1:1}`, angle 0. `crop.autoStraighten` was not used.

## Forbidden commands

None used: no `develop.auto`, `develop.autoBwMix`, auto WB, `crop.autoStraighten`, `geometry.upright`
(auto), `spot.findDust`/`findBlemishes`, `lensBlur.findSubject`, `preset.apply`, `develop.sync`/`autoSync`,
`develop.matchExposure`.
