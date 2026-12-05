# AGENT-002 — Self-check

## Forbidden actions
- [x] No `develop.auto`
- [x] No `develop.autoBwMix`
- [x] No auto WB (explicit custom 5200K/+6)
- [x] No `crop.autoStraighten`
- [x] No `geometry.upright` auto
- [x] No `spot.findDust` / `spot.findBlemishes`
- [x] No `lensBlur.findSubject`
- [x] No `preset.apply`
- [x] No `aiDefringe.*`
- [x] No `develop.sync` / `develop.autoSync` / `develop.matchExposure`

## Goal coverage
- [x] HDR enabled manually (`hdr.enabled=true`, `hdr.max_ev=3.5`)
- [x] Highlight/shadow/white/black control explicit
- [x] WB explicit (Kelvin+tint)
- [x] >=1 local mask with >=2 local adjustments (2 masks, 4 adjustments each)
- [x] Crop/straighten stated as not needed
- [x] Export recipe explicit
- [x] Deliverables: plan/JSON/commands/self-check + exported JPG

## Notes
- Mask geometry returned by `get_develop()` shows normalized component coordinates; requested command params are recorded in commands.md for reproducibility.
- Used fixed-set source only (Test/IMG_20261115_162848.dng).
