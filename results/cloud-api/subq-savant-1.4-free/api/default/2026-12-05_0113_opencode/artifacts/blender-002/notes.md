# BLENDER-002 — Mechanical wall clock (bpy, animated)

**Run folder:** `results/cloud-api/subq-savant-1.4-free/api/default/2026-12-05_0113_opencode/artifacts/blender-002/`
**Environment:** Windows x64, Blender **5.2.2 LTS** (`C:\Program Files\Blender Foundation\Blender 5.2\blender.exe`).
The brief said Blender was not installed, but 5.2.2 LTS was present, so no portable download was needed.
The test targets Blender 3.x/4.x; 5.2 uses layered actions and changed some enums (see Attempts).

## Checklist (12 points)

- [x] **(1) Script runs headlessly without errors** — PASS. Final run finishes without traceback, prints `BUILD OK` / `DONE`.
- [x] **(2) Clock case/ring + back plate + glass front exist** — PASS. `Clock_Case` (torus ring), `Clock_BackPlate` (cylinder), `Clock_Glass` (cylinder with transmissive Glass material).
- [x] **(3) 12 hour markers and numbers 12/3/6/9 visible** — PASS. `Hour_Marker_01..12` + text objects `Number_12`, `Number_3`, `Number_6`, `Number_9` on the dial.
- [x] **(4) 3 distinct hands + center pin; frame 1 shows 10:10:30** — PASS. Hands differ in length (0.28/0.40/0.44) and width; `Center_Pin` + `Center_Cap`. Verified in the saved .blend at frame 1: hour **305.25°**, minute **63.00°**, second **180.00°** = exactly 10:10:30.
- [x] **(5) >=3 gears with teeth + 2 shafts/axles** — PASS. `Gear_A` (18 teeth), `Gear_B` (12), `Gear_C` (10), each with hub and a `Gear_*_Shaft` axle cylinder = 3 shafts.
- [x] **(6) Gears/shafts are visually interlocked/plausible** — PASS. Gear centers are placed at the sum of pitch radii (A→B 0.2085, B→C 0.151), i.e. teeth mesh; distances derived from tooth counts so sizes are consistent.
- [x] **(7) >=5 named materials with distinct assignments (incl. transparent glass)** — PASS. 8 materials: Brass, DarkWood, Dial, Glass (Transmission Weight = 1), Hand_Red, Ink, Steel, Wall_Warm.
- [x] **(8) Animation range 1..240 fps 24 with keyframes** — PASS. Verified `frame_start=1`, `frame_end=240`, `fps=24`; 9 keyframes total (hour 2, minute 2, second 5).
- [x] **(9) Second hand rotates once per 60 frames; minute/hour move consistently** — PASS. After the fix (LINEAR interpolation): second 180° at f1 → 540° at f61 → 900° at f121 (exactly +360° per 60 frames); minute 0.1°/frame; hour 0.008333°/frame → exact 1:60:720 ratios.
- [x] **(10) Camera framed on clock face + >=2 lights** — PASS. Active camera, 70 mm, aimed at the clock; `Light_Key` + `Light_Fill` area lights.
- [x] **(11) World/background intentionally set** — PASS. World background dark blue `(0.02, 0.03, 0.05)`, strength 0.8 (not default gray), plus a warm wall behind the clock.
- [x] **(12) Saves `mechanical_clock.blend` and renders `mechanical_clock.png`** — PASS. Both present (185 KB / 640 KB); frame 1 rendered with Cycles CPU, 960x540, 32 samples + denoise.

## Score: 12/12 → PASS (threshold 11–12)

## Attempts / fixes
1. First run: clean (no traceback), .blend + .png saved. But validation of the saved .blend showed the keyframes were **Bezier**-interpolated (Blender 5.2 ignored the `keyframe_new_interpolation_type` preference): the minute hand moved 3.75° instead of 6° over frames 1→61, i.e. inconsistent instantaneous rates.
2. **One fix applied**: after inserting keys, all f-curves of the three hands are set to `LINEAR` by walking the action (legacy `action.fcurves`, falling back to the 5.x layered `action.layers[].strips[].channelbags[].fcurves`). Re-run clean; re-inspection confirms `INTERP: LINEAR`.
3. No other fixes.

## Failure modes avoided
- Hands are objects whose origin is the clock center, so rotation about Y is exact; frame-1 pose computed from 10:10:30 and verified numerically.
- Deterministic: no randomness, no external assets, only `bpy`/`mathutils`.
- Numbers are real FONT text objects (allowed by the prompt), markers are mesh cubes.

## Notes
- Harmless `DeprecationWarning`s: `Material.use_nodes` / `World.use_nodes` deprecated in 5.2.
- The render is frame 1; the animation itself is verified from the saved .blend by evaluating frames 1/31/61/121/240.
