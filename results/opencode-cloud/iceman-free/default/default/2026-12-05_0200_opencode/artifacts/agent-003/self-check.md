# AGENT-003 — Self-check

## Forbidden actions
- [x] No `develop.auto`
- [x] No auto WB (explicit custom 3400K, tint -2)
- [x] No auto straighten/upright (`crop.autoStraighten` / `geometry.upright` not used)
- [x] No auto mask finders (`spot.findDust`/`spot.findBlemishes`/`lensBlur.findSubject` not used)
- [x] No `preset.apply`
- [x] No `aiDefringe.*`
- [x] No `develop.sync` / `develop.autoSync` / `develop.matchExposure`
- [x] No `develop.autoBwMix`

## Deliverable coverage
- [x] Intent (2-4 sentences)
- [x] Shot analysis (light, WB, dynamic range, distractions, protect)
- [x] Ordered plan (global -> local -> detail -> output)
- [x] Explicit numeric settings/JSON
- [x] Exact commands in order
- [x] 2 masks with explicit geometry/purpose; each changes >=3 sliders
- [x] Export recipe explicit (JPEG, 2400 long edge, q92, sRGB, metadata none)
- [x] "What I did NOT change and why" included in plan.md

## Restraint note
- Natural editorial style chosen (not stylized). Adjustments are moderate; highlights/shadows recovered without extreme clarity/saturation.
