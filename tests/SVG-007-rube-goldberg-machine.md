# SVG-007 — Rube Goldberg machine

**Category:** SVG / unusual / complex chain reasoning  
**Difficulty:** Very high  
**Attempts:** 1
**Version:** v1  

## Prompt

```text
Draw a single SVG (white background, landscape 16:9 viewBox) of a Rube Goldberg machine that makes a toast pop out of a toaster.

Required chain (left to right, 8 steps, all visible and labeled with numbers 1-8):
1) A small ball rolls down a ramp.
2) The ball hits a row of 3 dominoes.
3) The last domino pulls a string attached to a lever.
4) The lever tips a bucket of water.
5) Water pours into a cup on a seesaw platform.
6) The seesaw tilts and lifts a small hammer on the other side.
7) The hammer hits a button on a toaster.
8) A toast slice pops up from the toaster.

Also required:
- Arrows showing motion/direction for steps 1,4,5,6,8.
- A small "START" label near the ball and "TOAST!" label near the toast.
- All objects must be visually distinct and connected as one plausible chain.
- No other text except step numbers, START, and TOAST!.
Return only the SVG.
```

## Setup
- Render the SVG in a browser/viewer; save source and PNG.

## What it tests
- Unusual multi-step causal composition
- Ability to encode a mechanism as a readable diagram
- Labeling, arrows, and left-to-right flow
- Creativity under strict constraints

## Checklist (12 points)
- [ ] (1) Step 1: ball + ramp
- [ ] (2) Step 2: exactly 3 dominoes in a row
- [ ] (3) Step 3: string connects domino area to a lever
- [ ] (4) Step 4: lever tips a bucket of water
- [ ] (5) Step 5: water pours into cup on seesaw platform
- [ ] (6) Step 6: seesaw lifts hammer on other side
- [ ] (7) Step 7: hammer hits toaster button
- [ ] (8) Step 8: toast pops out of toaster
- [ ] (9) Steps labeled 1-8
- [ ] (10) Arrows present for steps 1,4,5,6,8
- [ ] (11) `START` near ball and `TOAST!` near toast
- [ ] (12) Chain reads left-to-right and feels mechanically plausible

## Scoring
- **PASS:** 11–12/12
- **PARTIAL:** 8–10/12
- **FAIL:** <=7/12

## Common failure modes
- Chain steps missing or out of order
- Causal links unclear (no string/water/seesaw action)
- Missing labels/arrows/START/TOAST!
- Mechanism not plausible
- Invalid/broken SVG
