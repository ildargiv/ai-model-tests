# AGENT-001 — Self-check

Skill: `lightcraft-manual-skill` @ `0e1891812e3dc0b5a86e607e5f93f2a493c78bc9` · LightCraft 0.22.0 · MCP `lightcraft` · photo: virtual copy 142.

## No forbidden command was used

| Forbidden | Used? | Evidence |
|---|---|---|
| `develop.auto` | No | no auto call in `commands.md`; all sliders set by explicit values |
| `develop.autoBwMix` | No | `bw_mix` all 0, treatment `color` |
| auto WB | No | `wb.mode = custom`, `wb.scale = kelvin`, `wb.temp = 4300`, `wb.tint = 5` (explicit numbers) |
| `crop.autoStraighten` | No | `crop.geometry.angle = 0`, rect full frame; crop/straighten stated "not needed" |
| `geometry.upright` auto | No | `geometry.upright = "off"` |
| `spot.findDust` / `spot.findBlemishes` | No | `spots: []` |
| `lensBlur.findSubject` | No | `lens_blur.enabled = false` |
| `preset.apply` | No | no preset call |
| `aiDefringe.*` | No | `optics.remove_ca = false`, defringe sliders untouched (0) |
| `develop.sync` / `autoSync` | No | no sync call |
| `develop.matchExposure` | No | no match call |

## Checklist (12 points)

- [x] (1) Current skill read; commit recorded; no forbidden auto action
- [x] (2) WB explicit numbers (4300 K, tint +5), not Auto
- [x] (3) Global tone/exposure manual (exposure +0.7, contrast +16, highlights −45, shadows +25, whites +10, blacks −18)
- [x] (4) Gradient mask for sky/top with explicit geometry (linear 0.5,0 → 0.5,0.42)
- [x] (5) Sky mask ≥3 local adjustments (4: exposure −0.25, dehaze +8, temp −10, saturation +8)
- [x] (6) Second mask targets shop window with explicit geometry (radial c(0.22,0.56), rx 0.09, ry 0.08, feather 50)
- [x] (7) Second mask ≥3 local adjustments (4: exposure +0.25, clarity +10, saturation +15, temp +10)
- [x] (8) Colour grading explicit: shadows cool (hue 215, sat 18, lum −5), highlights warm (hue 35, sat 14, lum 4), balance −8
- [x] (9) Sharpening + NR explicit (amount 45, masking 55; nr luminance 15, color 28)
- [x] (10) Crop/straighten handled explicitly (not needed; angle 0, full rect)
- [x] (11) Export recipe: JPEG, long edge 1600, quality 92, metadata none
- [x] (12) Deliverable reproducible: plan.md + develop.json + commands.md + this self-check

**Score: 12/12 → PASS**
