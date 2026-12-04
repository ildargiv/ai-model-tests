# BLENDER-001 — Procedural desk still life (bpy)

**Category:** BLENDER / 3D / scripting / complex scene  
**Difficulty:** Very high  
**Attempts:** 1  
**Version:** v1  
**Requires:** Blender 3.x/4.x (headless run recommended)

## Prompt

```text
Create a Python script for Blender (`bpy`) named `desk_scene.py` that builds a complete 3D desk still-life scene from scratch.

Run target:
blender --background --factory-startup --python desk_scene.py

Hard requirements:
1) Clear default scene objects first.
2) Build a desk/table: top surface + 4 legs (separate objects or clearly named parts).
3) Place these objects on the desk:
   - A mug: cup body + handle + liquid surface inside. Ceramic-like material.
   - A notebook: cover + stacked pages (at least 8 visible page layers/edges) + a small bookmark.
   - A pencil: body + sharpened wood tip + graphite tip + eraser end; at least 3 distinct materials.
   - A desk lamp: base + arm/stand + lampshade + an actual light source inside the shade.
   - A small plant in a pot: pot + soil + at least 3 leaves.
4) Add a floor plane and a simple backdrop/wall behind the desk.
5) Materials: create at least 6 named materials (e.g. Wood, Ceramic, Paper, Metal, Plant, Wall) with distinct colors/values. Assign them appropriately.
6) Lighting: at least 3 lights (key, fill, rim/back) with intentional positions and strengths.
7) Camera: one camera framed to show the full desk composition; set as active render camera.
8) Render settings: resolution 1920x1080, 50% scale allowed, engine EEVEE or CYCLES explicitly set.
9) Save outputs at the end of the script:
   - blend file: `desk_scene.blend`
   - rendered image: `desk_scene.png`
10) Script must be deterministic (no unseeded randomness), fully runnable without manual steps, and use only standard Blender bpy/bmesh/mathutils modules.
Return the complete Python script.
```

## Setup
- Run: lender --background --factory-startup --python desk_scene.py. If render is slow, score scene/build from .blend and note skipped render.
- **Run gate:** Script runs headlessly without traceback.

## What it tests
- Complex multi-object 3D scene construction via code
- Blender API knowledge (objects, mesh creation, modifiers/materials, lights, camera, render, save)
- Constraint following across many small details
- Deterministic, runnable output

## Checklist (12 points)
- [ ] (1) Script runs headlessly without errors
- [ ] (2) Default objects cleared; desk/table with top + 4 legs exists
- [ ] (3) Mug has body + handle + liquid surface
- [ ] (4) Notebook has cover + >=8 page layers/edges + bookmark
- [ ] (5) Pencil has body + wood tip + graphite tip + eraser; >=3 materials
- [ ] (6) Desk lamp has base + arm/stand + shade + actual light source inside
- [ ] (7) Plant has pot + soil + >=3 leaves
- [ ] (8) Floor + backdrop/wall present
- [ ] (9) >=6 named materials with distinct assignments
- [ ] (10) >=3 lights (key/fill/rim) + active camera framed on scene
- [ ] (11) Render settings set (1920x1080, engine explicitly set)
- [ ] (12) Script saves `desk_scene.blend` and renders `desk_scene.png`

## Scoring
- **PASS:** 11–12/12
- **PARTIAL:** 8–10/12
- **FAIL:** <=7/12 or script does not run


## Artifacts
- `desk_scene.py`
- `desk_scene.blend`
- `desk_scene.png`
- `run.log`

## Notes for testers
- Run with: `blender --background --factory-startup --python desk_scene.py`
- A headless render may use EEVEE/CYCLES depending on machine; accept either if explicitly set.
- If render is too slow on CPU, score scene construction from `.blend` and mark render as skipped with reason.

## Common failure modes
- Script errors before completion
- Missing required objects/materials
- No camera/lights/render settings
- Does not save .blend/.png
- Uses randomness without seed or external assets
