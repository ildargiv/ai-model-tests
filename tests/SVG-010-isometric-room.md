# SVG-010 — Isometric room

**Category:** SVG / 3D projection / spatial reasoning  
**Difficulty:** High  
**Attempts:** 1
**Version:** v1  

## Prompt

```text
Draw an isometric view of a small room corner as an SVG, viewBox 800x800, true isometric projection (30° axes, 2:1 pixel-friendly grid).
Contents required: (1) a floor made of 8x8 visible tiles; (2) two walls (left and right) with a window in the left wall; (3) a wooden desk with a computer monitor, keyboard and a mug; (4) a chair; (5) a bookshelf with at least 10 books of different colors; (6) a floor lamp; (7) a potted plant; (8) a rug under the desk.
Rules: all objects must sit on the floor or be attached to walls (no floating objects); consistent light direction from the top-right (shade each object's left/bottom faces darker); correct depth order (the desk hides the rug behind it, the chair is in front of the desk).
Return only the SVG.
```

## Setup
- Render the SVG in a browser/viewer; save source and PNG.

## What it tests
- True isometric geometry (axes must be consistent, not "fake 3D")
- Depth ordering of many overlapping objects
- Lighting consistency
- Dense scene construction from a list

## Checklist (10 points)
- [ ] (1) Valid SVG, 800x800, renders
- [ ] (2) True isometric axes (consistent 30° / 2:1)
- [ ] (3) Floor with 8x8 tiles
- [ ] (4) Two walls + window in the left wall
- [ ] (5) Desk with monitor, keyboard, mug
- [ ] (6) Chair
- [ ] (7) Bookshelf with >=10 books, different colors
- [ ] (8) Floor lamp and potted plant
- [ ] (9) Rug under the desk
- [ ] (10) Correct depth order + consistent top-right lighting (no floating objects)

## Scoring
- **PASS:** 9–10/10
- **PARTIAL:** 6–8/10
- **FAIL:** <=5/10 or projection clearly inconsistent

## Common failure modes
- Objects drawn in mixed projections (some side-view, some isometric)
- Wrong depth order (chair behind desk, rug on top of desk)
- Floating objects
- Lighting from different directions on different objects
- Bookshelf as a plain rectangle with 2 books
