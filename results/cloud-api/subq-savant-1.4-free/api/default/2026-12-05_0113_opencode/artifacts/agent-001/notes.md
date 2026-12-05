# AGENT-001 - LightCraft Blue Hour assignment (fixed RAW source) - Notes (scored)

## Run facts
- Test: AGENT-001, v1, 12-point checklist, updated source rule (commit `502cd8f`).
- Source (fixed by the test): `C:\Users\User\Desktop\Honor r200\Новая папка\ТЕСТ\IMG_20261115_003357.dng` (library 148) -> **virtual copy 160**.
- Skill: `lightcraft-manual-skill` @ `0e18918`; tool: LightCraft 0.22.0 via CLI/control.
- Attempts: 1 + one recorded retry after validation (`retry.md`).
- This replaces the earlier run on `examples/02-blue-hour`, which does not follow the current source rule.

## Edit summary
- WB explicit **3500 K / +4** (as shot was 3439 K / +8).
- Light: exposure **+1.3**, contrast **+10**, highlights **-45**, shadows **+50**, whites **+10**, blacks **-2**.
- Colour grading: shadows hue **220** sat **12** (cool), highlights hue **40** sat **10** (warm), blending 55.
- Detail: sharpen **55**, nrLuminance **30**, nrColor **35**.
- Mask 1 `Top gradient (ceiling / window)`: linear start (0.5, 0.45) -> end (0.5, 0.0); temp **-8**, exposure **-0.2**, highlights **-25**, saturation **+6**.
- Mask 2 `Warm glow`: radial centre (0.5, 0.55), rx 0.45, ry 0.35, feather 60; exposure **+0.35**, temp **+10**, shadows **+20**, clarity **+8**.
- Crop: explicitly skipped (full frame).
- Export: JPEG, long edge 1600, q90, metadata none (`export.jpg`); preview 640/q85 (`preview-after.jpg`).

## Quantitative validation (640 px, before -> after)
| Metric | Before | After |
|---|---|---|
| luma mean | 22.5 | 38.8 |
| p1 / p99 | 1 / 71 | 1 / 110 |
| highlight clip % | 0.00 | 0.00 |
| shadow clip % | 10.74 | 6.66 |
| saturation % | 46.1 | 49.5 |

## Checklist (12 points)
- [x] (1) Current skill read; commit recorded; no forbidden auto command/action used
- [x] (2) WB is explicit numbers (3500 K / +4), not Auto
- [x] (3) Global tone/exposure adjusted manually
- [x] (4) Gradient mask for the top area with explicit geometry
- [x] (5) Top mask has 4 local adjustments
- [x] (6) Second mask targets the warm glow with explicit radial geometry
- [x] (7) Second mask has 4 local adjustments
- [x] (8) Colour grading explicit: shadows cool (220/12), highlights warm (40/10)
- [x] (9) Sharpening + noise reduction with explicit values
- [x] (10) Crop/straighten explicitly skipped
- [x] (11) Export recipe: JPEG, 1600 px, q90, metadata none
- [x] (12) Reproducible: plan.md + develop.json + commands.md + self-check

## Score: 12/12
## Verdict: PASS

## Self-check
- Commands used: `library.select`, `mask.add`, `mask.update`, `mask.adjust`, `develop.set`, `develop.get`, `app.export`, and `develop.reset` as setup. No `develop.auto`, auto WB, `crop.autoStraighten`, `geometry.upright`, spot finders, `lensBlur.findSubject`, `preset.apply`, `aiDefringe`, `develop.sync/autoSync` or `develop.matchExposure`.
- The retry is recorded, not hidden: after validation the shadow clipping had worsened (10.7% -> 16.1%), so exposure/shadows/blacks/highlights were corrected once (now 6.7%).
- Subjective look (night mood, warmth) is the model's own judgement and deserves human review.
