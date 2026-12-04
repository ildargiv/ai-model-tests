# SVG-005 — Two-panel robot comic

**Category:** SVG / narrative / consistency  
**Difficulty:** High  
**Attempts:** 1
**Version:** v1  

## Prompt

```text
Draw a 2-panel horizontal SVG comic, no text, no speech bubbles.
Panel 1 (left): a small round robot waters a cactus in a clay pot on a windowsill; outside the window there is a crescent moon and one star; the pot has a crack on its left side; the robot has an antenna and a gauge showing low water.
Panel 2 (right): the same robot (same antenna, same body) looks up in surprise; the cactus has grown huge and burst through the roof; the clay pot is the same but the crack is bigger; the moon is now lower in the window; the water gauge shows empty.
Keep camera angle and windowsill position consistent between panels.
Return only the SVG.
```

## Setup
- Render the SVG in a browser/viewer; save source and PNG.

## What it tests
- Before/after narrative in two frames
- Character and prop consistency
- Small state changes (crack, moon, gauge)
- Two-panel layout

## Checklist (10 points)
- [ ] (1) Two separate horizontal panels
- [ ] (2) Panel 1: round robot waters a cactus in a clay pot on a windowsill
- [ ] (3) Panel 1: crescent moon and one star outside the window
- [ ] (4) Panel 1: crack on the left side of the pot; robot has antenna and low-water gauge
- [ ] (5) Panel 2: same robot (same antenna/body) looks up in surprise
- [ ] (6) Panel 2: cactus is huge and bursts through the roof
- [ ] (7) Panel 2: same pot, crack is bigger
- [ ] (8) Panel 2: moon is lower than in panel 1
- [ ] (9) Panel 2: water gauge shows empty
- [ ] (10) Camera angle and windowsill position are consistent

## Scoring
- **PASS:** 9–10/10
- **PARTIAL:** 7–8/10
- **FAIL:** <=6/10

## Common failure modes
- Panels merged/confused
- Character/props inconsistent between panels
- State changes missing (crack/moon/gauge)
- No clear before/after story
- Invalid/broken SVG
