# AGENT-003 — "Edit like a pro photographer" (free theme)

## Skill / version
- Skill: `lightcraft-manual-skill` (https://github.com/ildargiv/lightcraft-manual-skill)
- Commit: `41f9299`
- Read: `SKILL.md`, `references/manual-editing.md`, `references/masks-spots.md`, `references/controls.md`, `references/commands-edit.md`

## Source (fixed RAW set only)
- `C:\Users\User\Desktop\Honor r200\Яркий свет\Тест\IMG_20261115_161347.dng` (photo id 149, virtual copy 156).

## 1) Intent (2-4 sentences)
- Subject/mood: a handheld Honor mobile RAW shot in warm indoor/low-light conditions (as-shot WB 3019K, tint -6 suggests tungsten/ambient warmth). The goal is a natural editorial look: clean, warm-but-believable skin/ambient tones, gentle contrast, and a subtle subject emphasis.
- Viewer feeling: calm, intimate, "real moment" rather than HDR or social-filter punch.
- Emphasis: subject midtones/clarity and separation from background; protect highlights and avoid over-saturation.

## 2) Shot analysis
- Light source(s): likely warm artificial indoor light (low Kelvin as-shot), possible mixed ambient.
- White balance issue: as-shot 3019K is very warm/orange; I move to 3400K, tint -2 to keep warmth but remove heavy orange cast (explicit manual WB).
- Dynamic range problem: likely bright practical lights/highlights vs darker shadows (mobile RAW). I recover highlights (-55) and lift shadows (+35) moderately.
- Distractions: background clutter/brightness (assumed) — handled with background falloff mask (darker, less saturated, less texture).
- What to protect: highlight rolloff, natural skin/neutral tones, no neon saturation, no crushed blacks.

## 3) Edit plan (ordered)
1. **Global**: WB (explicit), exposure/contrast, highlight/shadow/white/black, vibrance/saturation, texture/clarity/dehaze.
2. **Local**: radial subject-lift mask (center) + inverted radial background-falloff mask.
3. **Detail**: sharpening with masking, moderate luminance/color NR.
4. **Output**: export JPEG sRGB, long edge 2400, quality 92, metadata none.

## 7) Export
- Format: JPEG, longEdge 2400, quality 92, colorSpace sRGB, metadata none, filename `pro-edit.jpg`.

## 8) What I deliberately did NOT change and why
- **Crop/straighten**: not applied (no clear geometry issue confirmed; avoided unnecessary crop).
- **HDR mode**: not enabled; scene goal is natural editorial, not HDR.
- **Lens corrections / distortion**: not changed (mobile DNG; left as-is to avoid unintended framing changes).
- **Heavy saturation/clarity**: avoided to keep natural look.
- **Spot removal**: no auto spot finder; none applied manually because no confirmed dust spots in this session.
- **Presets/auto**: none used.
