# BLENDER-001 — Procedural desk still life (bpy)

**Run folder:** `results/cloud-api/subq-savant-1.4-free/api/default/2026-12-05_0113_opencode/artifacts/blender-001/`
**Environment:** Windows x64, Blender **5.2.2 LTS** (`C:\Program Files\Blender Foundation\Blender 5.2\blender.exe`).
The brief said Blender was not installed, but 5.2.2 LTS was present, so no portable download was needed.
The test targets Blender 3.x/4.x; 5.2 is newer, and two 5.x API differences were hit (see Attempts).

## Checklist (12 points)

- [x] **(1) Script runs headlessly without errors** — PASS. Final run: `blender --background --factory-startup --python desk_scene.py` finishes without traceback, prints `BUILD OK` / `DONE`. (First run failed on a 5.x enum rename; fixed once, see Attempts.)
- [x] **(2) Default objects cleared; desk/table with top + 4 legs exists** — PASS. `clear_scene()` deletes all factory objects; `Desk_Top` + `Desk_Leg_1..4` verified in the saved .blend.
- [x] **(3) Mug has body + handle + liquid surface** — PASS. `Mug_Body` (cylinder), `Mug_Handle` (torus), `Mug_Liquid` (coffee disc inside rim), ceramic material.
- [x] **(4) Notebook has cover + >=8 page layers/edges + bookmark** — PASS. Bottom cover, **10** stacked page boxes (`Notebook_Page_01..10`), top cover, `Notebook_Bookmark`.
- [x] **(5) Pencil has body + wood tip + graphite tip + eraser; >=3 materials** — PASS. Hex body, wood cone, graphite cone, metal ferrule, pink eraser = **5** materials.
- [x] **(6) Desk lamp has base + arm/stand + shade + actual light source inside** — PASS. `Lamp_Base`, `Lamp_Pole`, `Lamp_Arm`, `Lamp_Shade` (open cone), emissive `Lamp_Bulb`, and a real `Lamp_Light` POINT light positioned inside the shade.
- [x] **(7) Plant has pot + soil + >=3 leaves** — PASS. `Plant_Pot`, `Plant_Soil`, **8** leaves (6 outer + 2 inner).
- [x] **(8) Floor + backdrop/wall present** — PASS. `Floor` plane and `Backdrop_Wall` behind the desk.
- [x] **(9) >=6 named materials with distinct assignments** — PASS. **19** named materials (Wood_Desk, Ceramic_Mug, Paper_Pages, Metal_Lamp, Plant_Green, Wall_Plaster, ...) assigned to appropriate objects.
- [x] **(10) >=3 lights (key/fill/rim) + active camera framed on scene** — PASS. `Light_Key`, `Light_Fill`, `Light_Rim` (+ the lamp's point light) = 4 lights; active camera, 40 mm, aimed at the composition.
- [x] **(11) Render settings set (1920x1080, engine explicitly set)** — PASS. 1920x1080 @ 50 % (960x540, allowed), engine explicitly `CYCLES` (CPU).
- [x] **(12) Script saves `desk_scene.blend` and renders `desk_scene.png`** — PASS. Both present (194 KB / 557 KB); PNG rendered at 960x540, Cycles CPU, 24 samples + denoise.

## Score: 12/12 → PASS (threshold 11–12)

## Attempts / fixes
1. First run: `TypeError: enum "NONE" not found in ('NOTHING', 'NGON', 'TRIFAN')` on the lamp-shade cone. Blender 5.x renamed the open-cap enum. **One fix applied**: the `add_cone` helper now tries `NOTHING` then falls back to `NONE` (works on 3.x/4.x too). Second run clean.
2. No other fixes; the scene/render succeeded on the fixed run.

## Failure modes avoided
- Deterministic: no randomness anywhere, no external assets, only `bpy`/`mathutils`.
- Outputs written next to the script (`__file__` dir), so artifacts land in this folder.
- Render engine explicitly set with a fallback chain; Cycles CPU chosen because EEVEE is unreliable headless.

## Notes
- Harmless `DeprecationWarning`s: `Material.use_nodes` / `World.use_nodes` are deprecated in 5.2 (still functional).
- Render is a still; the scene's default frame range (1..250) is irrelevant.
