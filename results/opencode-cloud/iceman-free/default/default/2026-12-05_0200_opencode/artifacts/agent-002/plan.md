# AGENT-002 — HDR River (manual HDR assignment)

## Skill / version
- Skill: `lightcraft-manual-skill` (https://github.com/ildargiv/lightcraft-manual-skill)
- Commit: `41f9299`
- Read before work: `SKILL.md`, `references/manual-editing.md`, `references/hdr.md`, `references/masks-spots.md`, `references/controls.md`, `references/commands-edit.md`

## Source (from fixed RAW set only)
- Selected file: `C:\Users\User\Desktop\Honor r200\Яркий свет\Тест\IMG_20261115_162848.dng` (the test-named file; only file in the required Test subfolder of the fixed Honor r200 RAW set).
- Imported into LightCraft as photo id 150 (duplicate by content on re-import); working copy: virtual copy id 155.
- Source copied to artifact folder for stable path: `source_IMG_20261115_162848.dng`.

## Intent
- Manual HDR look: keep bright areas controlled, lift shadows, natural but crisp detail, no auto shortcuts.

## Manual HDR decision
- `hdr.enabled=true`, `hdr.max_ev=3.5` (explicit manual HDR).
- Exposure slightly down (-0.10) to protect highlights in HDR headroom.
- Highlights strongly pulled (-70), whites -20; shadows +45, blacks -15.
- WB explicit custom: 5200K, tint +6.

## Masks (>=1 required)
1. Linear "Sky highlights" (requested start 0.5,0.0 end 0.5,0.55): exposure -0.35, highlights -25, dehaze 8, temp -8.
2. Linear "Foreground ground" (requested start 0.5,1.0 end 0.5,0.45): exposure +0.15, shadows +15, contrast +8, texture +10.

## Crop/geometry
- Not applied (no crop/straighten needed; stated explicitly).

## Export
- JPEG, longEdge 2400, quality 92, sRGB, metadata=none -> `hdr-edit.jpg`
