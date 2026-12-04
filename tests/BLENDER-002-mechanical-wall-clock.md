# BLENDER-002 — Mechanical wall clock (bpy, animated)

**Category:** BLENDER / 3D / scripting / animation  
**Difficulty:** Very high  
**Attempts:** 1  
**Version:** v1  
**Requires:** Blender 3.x/4.x (headless run recommended)

## Prompt

```text
Create a Python script for Blender (`bpy`) named `mechanical_clock.py` that builds and animates a mechanical wall clock.

Run target:
blender --background --factory-startup --python mechanical_clock.py

Hard requirements:
1) Clear default scene objects.
2) Clock body:
   - round clock case/ring
   - back plate
   - glass front (transparent material)
   - 12 hour markers
   - numbers 12, 3, 6, 9 visible (text or mesh numbers)
3) Hands:
   - hour, minute, second hands (distinct lengths/thickness)
   - center pin/cap
   - hands set to show exactly 10:10:30 at frame 1
4) Visible mechanism behind/inside:
   - at least 3 gears (different sizes) with teeth
   - 2 shafts/axles
   - gears interlock visually (sizes/positions make sense)
5) Materials: at least 5 named materials (e.g. Brass, Glass, DarkWood, Steel, Dial) with distinct values.
6) Animation:
   - frame range 1..240, fps 24
   - second hand completes one full rotation over 60 frames
   - minute and hour hands rotate consistently with time
   - keyframes inserted (not just static pose)
7) Scene:
   - one camera framed on the clock face
   - at least 2 lights
   - world/background not default gray (set intentionally)
8) Save outputs:
   - `mechanical_clock.blend`
   - render frame 1 as `mechanical_clock.png`
9) Deterministic, fully runnable, standard bpy/bmesh/mathutils only.
Return the complete Python script.
```

## Setup
- Run: lender --background --factory-startup --python mechanical_clock.py. Inspect frame 1 and animation/keyframes.
- **Run gate:** Script runs headlessly without traceback.

## What it tests
- Precise geometry and positioning
- Mechanical composition (gears/shafts/hands)
- Materials including transparency
- Animation/keyframes with correct time ratios
- Deterministic runnable script

## Checklist (12 points)
- [ ] (1) Script runs headlessly without errors
- [ ] (2) Clock case/ring + back plate + glass front exist
- [ ] (3) 12 hour markers and numbers 12/3/6/9 visible
- [ ] (4) 3 distinct hands + center pin; frame 1 shows 10:10:30
- [ ] (5) >=3 gears with teeth + 2 shafts/axles
- [ ] (6) Gears/shafts are visually interlocked/plausible
- [ ] (7) >=5 named materials with distinct assignments (incl. transparent glass)
- [ ] (8) Animation range 1..240 fps 24 with keyframes
- [ ] (9) Second hand rotates once per 60 frames; minute/hour move consistently
- [ ] (10) Camera framed on clock face + >=2 lights
- [ ] (11) World/background intentionally set
- [ ] (12) Saves `mechanical_clock.blend` and renders `mechanical_clock.png`

## Scoring
- **PASS:** 11–12/12
- **PARTIAL:** 8–10/12
- **FAIL:** <=7/12 or script does not run


## Artifacts
- `mechanical_clock.py`
- `mechanical_clock.blend`
- `mechanical_clock.png`
- `run.log`

## Common failure modes
- Script errors before completion
- Wrong hand positions at frame 1
- No gears/teeth/shafts
- No keyframes or wrong rotation ratios
- Missing glass/materials/camera/lights/save
