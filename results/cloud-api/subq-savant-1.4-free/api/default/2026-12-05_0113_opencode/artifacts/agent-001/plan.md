# AGENT-001 — Edit plan: Blue Hour Shop (strict assignment)

## Setup
- Source of truth: skill `lightcraft-manual-skill` @ commit `0e1891812e3dc0b5a86e607e5f93f2a493c78bc9`
- Source image: `examples/02-blue-hour/original.dng` (from the skill repo), library photo 97
- Worked on **virtual copy 142** (reset to neutral) so existing library edits stay untouched
- Tool: LightCraft 0.22.0 via MCP (`lightcraft`, connect mode)
- Doctrine: **manual only** — no auto/preset/AI-driven action

## What I see in the frame
A blue-hour street scene (1600×1198 preview, 4:3):
- Top ~40% is a deep, cool blue sky, already dark, with a soft gradient toward the horizon.
- A warm shop window glows left of centre (localized at x ≈ 0.17–0.27, y ≈ 0.50–0.62 in normalized coordinates) and spills warm light onto the pavement.
- Buildings and street sit between the two, mostly in shadow; the foreground street is the darkest band.

## Intent
Keep the blue-hour mood but make it readable:
1. Set WB **explicitly** to a cooler-than-as-shot value so the sky reads blue (as-shot was 3923 K / tint −1; chosen 4300 K / tint +5 by eye on the preview, not Auto).
2. Lift the overall exposure and open shadows, while pulling highlights down so the shop-window highlights are not clipped.
3. Cool and clean the **sky** with a linear gradient mask (top → 42% height), and warm/boost the **shop window glow** with a small radial mask.
4. Grade: shadows cool (hue 215), highlights warm (hue 35), slight balance toward shadows.
5. Mild sharpening + noise reduction with explicit values (raw already carries default sharpening, so the numbers are chosen, not blindly added).
6. Crop/straighten: **not needed** — keep the full frame, angle 0 (explicitly stated, no autoStraighten).
7. Export JPEG, 1600 px long edge, quality 92, metadata none.

## Result (validated on the rendered preview)
- luma mean 0.252 → 0.305 (lifted, still dark-mood blue hour)
- saturation mean 0.228 → 0.343
- highlight clipping 0.41% of pixels (was 0.06% — negligible increase, window not blown)
- sky region reads bluer (b−r grows), shop region warmer (r−b grows)

Artifacts: `preview.jpg`, `export.jpg` (1600×1198), `develop.json`, `commands.md`, `self-check.md`.
