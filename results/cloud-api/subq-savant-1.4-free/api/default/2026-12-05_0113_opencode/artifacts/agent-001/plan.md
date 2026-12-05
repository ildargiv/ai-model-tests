# AGENT-001 (redo under the fixed RAW source rule) - plan

- Source (fixed by the updated test): C:\Users\User\Desktop\Honor r200\Новая папка\ТЕСТ\IMG_20261115_003357.dng (library 148)
- Working copy: **virtual copy 160** (originals untouched; reset before editing)
- Skill: lightcraft-manual-skill @ 0e18918
- Previous run (examples/02-blue-hour) is invalid under commit 502cd8f and is replaced by this one.

## What the frame shows
Night interior, very dark: 640px preview luma 22.5/255, p99 71, 10.7% of pixels at 0, saturation 46%. Needs a large shadow lift and highlight protection.

## Planned manual edit
- WB: explicit Kelvin + tint from the as-shot value (no Auto).
- Light: exposure +0.9, contrast +10, highlights -35, shadows +40, whites +10, blacks -10.
- Color grading: shadows cool (split toning), highlights warm - explicit values.
- Detail: sharpen 55, nrLuminance 30, nrColor 35.
- Mask 1 (linear, top area): start (0.5, 0.45) -> end (0.5, 0.0); temp -8, exposure -0.2, highlights -25, saturation +6.
- Mask 2 (radial, warm glow): centre (0.5, 0.55), rx 0.45, ry 0.35, feather 60; exposure +0.35, temp +10, shadows +20, clarity +8.
- Crop: explicitly skipped (full frame).
- Export: JPEG, 1600 px long edge, q90, metadata none.

## Next steps
1. develop.set with the global values, mask.add/update/adjust for both masks.
2. Export preview + final, compute metrics, save develop.json and commands.md.
3. Replace the old notes/checklist with the 12-point score for this photo, commit and push.
