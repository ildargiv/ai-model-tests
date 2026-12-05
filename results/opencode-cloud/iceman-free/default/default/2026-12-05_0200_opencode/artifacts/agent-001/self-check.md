# AGENT-001 — Self-check (manual-only / no forbidden actions)

## Forbidden actions check
- [x] No `develop.auto`
- [x] No `develop.autoBwMix`
- [x] No auto WB (`develop.wb` used with explicit `mode:"custom", temp:4800, tint:5`)
- [x] No `crop.autoStraighten`
- [x] No `geometry.upright` auto
- [x] No `spot.findDust` / `spot.findBlemishes`
- [x] No `lensBlur.findSubject`
- [x] No `preset.apply`
- [x] No `aiDefringe.*`
- [x] No `develop.sync` / `develop.autoSync` / `develop.matchExposure`

## Goal coverage
- [x] WB explicit Kelvin+tint (4800K, +5)
- [x] Exposure/contrast recovered; highlights protected (highlights -60, whites -15)
- [x] Linear gradient mask for sky/top with explicit geometry (start 0.5,0.0 end 0.5,0.45)
- [x] Sky mask has >=3 local adjustments (exposure, temp, dehaze, saturation = 4)
- [x] Second mask targets shop window/glow with explicit geometry (radial center 0.52,0.62 rx 0.18 ry 0.22 feather 60)
- [x] Second mask has >=3 local adjustments (exposure, temp, highlights, clarity, saturation = 5)
- [x] Color grading explicit (shadows hue 215 sat 12 lum -5; highlights hue 40 sat 14 lum 3)
- [x] Mild sharpening + NR explicit (sharpenAmount 40, radius 1.0, detail 25, masking 40; nrLuminance 15, nrColor 20)
- [x] Crop/straighten explicitly stated as not needed (no crop applied)
- [x] Export recipe explicit (JPEG, longEdge 2400, quality 90, sRGB, metadata=none)
- [x] Reproducible deliverable: plan + JSON + commands + self-check

## Notes
- Worked on virtual copy (id 154) created from imported original (id 142).
- Mask placement is an explicit assumption (no visual subject-detection auto tools used); geometry is recorded for reproducibility.
