# AGENT-001 — Blue Hour Shop (strict assignment)

## Skill / version
- Skill: `lightcraft-manual-skill` (https://github.com/ildargiv/lightcraft-manual-skill)
- Commit: `41f9299` (2026, "Replace river-heavy gallery with diverse city scenes")
- Read before work: `SKILL.md`, `references/manual-editing.md`, `references/masks-spots.md`, `references/commands-edit.md`

## Source
- Input: `C:/Программы/lightcraft-manual-skill/examples/02-blue-hour/original.dng` (imported as photo id 142, duplicate by content)
- Working copy: virtual copy id 154 (`photo.virtualCopy`) to avoid touching original
- Edits reset before work (`develop.reset`, `mask.deleteAll`)

## What I see / intent
- Blue hour street/shop scene (dark ambient blue outside, warm shop/window glow inside). 
- Intent: keep the blue-hour mood, make the shop glow inviting but not clipped, add gentle local contrast/clarity, keep a natural cinematic look.

## Edit plan (manual only)
1. WB explicit (Kelvin/tint numbers), no Auto.
2. Global tone: lift exposure slightly, recover window highlights (negative highlights/whites), open shadows moderately, modest contrast/clarity/dehaze/vibrance.
3. Mask 1 (linear gradient, sky/top): cool and darken sky slightly, add dehaze, reduce saturation.
4. Mask 2 (radial, shop window/glow): warm lift, protect highlights, soften clarity slightly.
5. Color grading: shadows cool (blue), highlights warm (amber), explicit values.
6. Detail: mild sharpening + masking, moderate NR (luma/color).
7. Crop/straighten: not needed (horizon/geometry not adjusted; no explicit crop applied).
8. Export: JPEG, long edge 2400, quality 90, sRGB, metadata=none.
