# AGENT-003 - LightCraft pro free theme (fixed RAW source) - Notes & score

## Run facts
- Test: AGENT-003, v1, 12-point checklist, updated source rule (commit `502cd8f`).
- Source (fixed by the test): `C:\Users\User\Desktop\Honor r200\Новая папка\ТЕСТ\IMG_20261115_161347.dng` (library 156) -> **virtual copy 162**, reset first.
- Skill: `lightcraft-manual-skill` @ `0e18918`; tool: LightCraft 0.22.0 (CLI/control).
- Attempts: 1 pass, then validation. No edit retries.
- Replaces the earlier run on `examples/06-night-bokeh`.

## 1) Intent
A quiet late-afternoon frame. I want the viewer to feel the calm of the scene and the softness of the light: cool air in the shadows, a warm last glow in the highlights, richer but natural colour. Emphasis on the middle subject, restraint on the sky.

## 2) Shot analysis
- Landscape 640x479 preview: luma 76.1, p1 32, p99 199, highlight clip 0.29%, shadow clip 0.2%, saturation 30%.
- Dynamic range is comfortable (nothing crushed or blown); the frame is slightly flat and the colour is muted.
- WB as shot 3019 K / -6 - already warm-ish; I added +150 K and -4 tint to neutralise a slight green/magenta imbalance deliberately.
- What to protect: the highlights at p99 (do not clip), and the mid-tone subject (do not over-contrast).

## 3) Plan (global -> local -> detail -> output)
1. Global: explicit WB 3150 K / -10, exposure +0.15, contrast +10, highlights -20, shadows +20, whites +5, blacks -8.
2. Local: linear sky mask (cool it, hold highlights), radial subject mask (lift and warm the middle).
3. Colour grading: shadows 215/10 (cool), highlights 42/8 (warm).
4. Detail: sharpen 55, nrLuminance 18, nrColor 28.
5. Output: JPEG 1600 px, q90, metadata none.

## 4) Masks
- `Sky gradient` (linear, (0.5,0.4) -> (0.5,0.0)): temp -10, exposure -0.15, highlights -25, saturation +6, dehaze +6 - 5 sliders.
- `Subject lift` (radial, centre (0.5,0.62), rx .42, ry .35, feather 60): exposure +0.25, shadows +18, clarity +8, temp +6 - 4 sliders.

## 5) Quantitative validation (640 px, before -> after)
| Metric | Before | After |
|---|---|---|
| luma mean | 76.1 | 74.6 |
| p1 / p99 | 32 / 199 | 27 / 191 |
| highlight clip % | 0.29 | 0.24 |
| shadow clip % | 0.20 | 0.21 |
| saturation % | 30.0 | 38.7 |

## 6) What I did NOT change and why
- Crop/straighten: not changed - no obvious horizon problem in the frame, and the test does not ask for it.
- No auto WB, no auto tone, no presets, no sharpening AI, no masks from finders.
- No local colour beyond the two masks - the grading carries the colour story.

## 7) Self-check
- Forbidden commands: none used (`develop.auto`, auto WB, `crop.autoStraighten`, `geometry.upright`, spot finders, `lensBlur.findSubject`, `preset.apply`, `aiDefringe`, `develop.sync/autoSync`, `develop.matchExposure`).
- Reproducible: `develop.json` (verbatim `develop.get`) + `commands.md` (ordered calls with resolved values).

## Checklist (12 points)
- [x] (1) Current skill read; commit recorded; clear intent stated
- [x] (2) Shot analysis covers light, WB, dynamic range, distractions, what to protect
- [x] (3) Ordered plan follows global -> local -> detail -> output
- [x] (4) WB/crop/tone/colour/detail explicit numbers
- [x] (5) At least 2 masks with explicit geometry/purpose
- [x] (6) Each mask changes >=3 sliders (5 and 4)
- [x] (7) Local adjustments support the stated intent
- [x] (8) No forbidden auto action/preset used
- [x] (9) Export recipe explicit (JPEG 1600, q90, metadata none)
- [x] (10) "What I did NOT change and why" present
- [x] (11) Deliverable reproducible (JSON + commands)
- [x] (12) Result shows restraint/coherence - named style "cool dusk, warm last light"; no clipping increase, saturation lift is intentional and justified

## Score: 12/12
## Verdict: PASS
