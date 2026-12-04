# SVG-008 — Seamless wallpaper tile

**Category:** SVG / pattern design / tiling  
**Difficulty:** Medium  
**Attempts:** 1
**Version:** v1  

## Prompt

```text
Design a seamless repeating wallpaper tile as an SVG (256x256 viewBox).
Theme: art-deco botanicals.
Requirements: (1) the tile must tile perfectly: every shape that leaves one edge must continue exactly at the opposite edge (no visible seams); (2) use at least 3 colors and at most 5; (3) include at least 6 distinct motifs (leaves, flowers, stems) arranged with rotational or mirror symmetry; (4) the background must be a flat color, not transparent; (5) include one small accent motif repeated exactly 4 times, centered in each quadrant.
Return only the SVG.
```

## Setup
- Render the SVG in a browser/viewer; save source and PNG.
- Repeat the tile 3x3 (e.g. put 9 copies in a 768x768 grid, or use a browser snippet with background-repeat) and inspect for seams.

## What it tests
- Understanding of seamless tiling (edge continuity is a hard geometric constraint)
- Symmetry and composition planning
- Palette discipline
- Dense small details that must stay consistent

## Checklist (8 points)
- [ ] (1) Valid SVG, 256x256 viewBox, renders
- [ ] (2) 3–5 colors used
- [ ] (3) Flat background color (not transparent)
- [ ] (4) At least 6 distinct motifs
- [ ] (5) Accent motif present exactly 4 times, one per quadrant
- [ ] (6) Tiles 3x3 with no visible seams at the edges (shapes continue across)
- [ ] (7) Symmetry is deliberate (rotational or mirror), not random
- [ ] (8) Overall look is coherent art-deco botanicals, readable at small size

## Scoring
- **PASS:** 7–8/8
- **PARTIAL:** 5–6/8
- **FAIL:** <=4/8 or seams clearly visible when tiled

## Common failure modes
- Decorative border that breaks tiling (everything stops inside the tile)
- Shapes cut at the edge but not continued on the opposite side
- Accent count wrong (0, 2, 5…)
- Too many colors or gradient soup
- Motifs overlap into mud at 3x3 repetition
