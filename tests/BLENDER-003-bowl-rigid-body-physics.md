# BLENDER-003 — Rigid-body physics: spheres into a bowl

**Category:** BLENDER / bpy scripting / physics / render  
**Difficulty:** High  
**Attempts:** 1
**Version:** v1  

## Prompt

```text
Write a Blender Python script (bpy) that, starting from factory settings, builds and simulates a physics scene:
1) A hemispherical bowl (smooth, open top) as a passive rigid body.
2) 100 UV spheres of random radius 0.05-0.15, spawned above the bowl in a grid with small jitter, as active rigid bodies.
3) Run the simulation for 120 frames at 24 fps and bake it (or let it simulate on save).
4) Frame 120 must show most spheres settled inside the bowl (a pile), not exploded or fallen through.
5) Materials: glossy ceramic bowl, colorful spheres (at least 5 colors), a floor plane.
6) 3-point lighting, camera framing the bowl, Cycles or EEVEE, 800x800 render.
7) Save the .blend and render frame 120 to bowl_physics.png.
Use a fixed seed for all randomness. Do not use external assets.
```

## Setup
- Run: `blender --background --factory-startup --python bowl_physics.py`
- If render is slow, score scene/build from the .blend and note skipped render.
- **Run gate:** Script runs headlessly without traceback and saves the .blend.

## What it tests
- Physics setup in bpy (rigid body world, collision shapes, baking)
- Procedural scene construction at scale (100 objects)
- Materials and rendering
- Debugging: a wrong collision margin or scale makes spheres fall through

## Checklist (10 points)
- [ ] (1) Script runs headlessly without traceback
- [ ] (2) Bowl mesh is hemispherical and open on top
- [ ] (3) Bowl is a passive rigid body with proper collision
- [ ] (4) 100 spheres, radius 0.05-0.15, seeded jitter
- [ ] (5) Spheres are active rigid bodies; simulation baked to frame 120
- [ ] (6) Frame 120: most spheres settled inside the bowl (pile visible)
- [ ] (7) >=5 sphere colors + ceramic bowl material + floor
- [ ] (8) 3-point lighting and camera framing the bowl
- [ ] (9) 800x800 render settings; bowl_physics.png produced (or noted as skipped)
- [ ] (10) .blend saved; no external assets; fixed seed

## Scoring
- **PASS:** 9–10/10
- **PARTIAL:** 6–8/10
- **FAIL:** <=5/10 or script does not run

## Common failure modes
- Spheres fall through the bowl (collision margin/scale wrong)
- Explosion at frame 1 (spheres spawned intersecting)
- Simulation not baked, so frame 120 is empty
- Bowl is closed (spheres sit on top) or flat
- Render empty/black due to missing camera or lights
