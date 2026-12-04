# SVG-011 — Optical illusions that must actually work

**Category:** SVG / perceptual geometry / trickery  
**Difficulty:** High  
**Attempts:** 1
**Version:** v1  

## Prompt

```text
Create an SVG (800x600) containing three classic optical illusions, each drawn correctly so the effect actually works:
1) Penrose triangle (impossible triangle) - the three bars must join in a way that looks impossible.
2) Müller-Lyer illusion - two horizontal lines of exactly equal length, one with inward arrows, one with outward arrows, plus a caption stating both lines are equal.
3) Checker shadow illusion (Adelson-style) - a checkerboard with a shadow across it; two squares (one "light" in shadow, one "dark" in light) must be filled with exactly the same gray color, and the drawing must make them look different.
Each illusion in its own labeled panel with a thin frame. Return only the SVG.
```

## Setup
- Render the SVG in a browser/viewer; save source and PNG.
- Verify claims: measure line lengths (Müller-Lyer) and sample the two squares' fill values (checker shadow) from the SVG source.

## What it tests
- Deep geometric understanding (an illusion only works if constructed exactly right)
- Ability to reason about perception, not just draw shapes
- Honesty of the drawing vs the caption (the checker squares must truly be the same color)

## Checklist (8 points)
- [ ] (1) Valid SVG, 800x600, three labeled panels
- [ ] (2) Penrose triangle reads as impossible (bars join correctly)
- [ ] (3) Müller-Lyer: two lines of exactly equal length
- [ ] (4) Müller-Lyer: arrows correct (inward vs outward)
- [ ] (5) Caption states the lines are equal
- [ ] (6) Checker shadow: checkerboard perspective + soft shadow drawn
- [ ] (7) Checker shadow: the two target squares have exactly the same fill value
- [ ] (8) Illusions actually work when viewed (visually convincing)

## Scoring
- **PASS:** 7–8/8
- **PARTIAL:** 5–6/8
- **FAIL:** <=4/8 or checker squares are actually different colors

## Common failure modes
- Penrose triangle with a visible gap or wrong join
- Müller-Lyer lines of different lengths (cheating the illusion)
- Checker squares drawn in different colors (illusion faked, not real)
- Shadow missing, so the checker illusion doesn't work
- Panels unlabeled or overlapping
