# SVG-007 — Rube Goldberg machine

**Model:** SubQ Savant 1.4 Free (opencode) · **Date:** 2026-12-05 · **Attempts:** 1

## Checklist (12 points)
- [x] (1) Step 1: ball + ramp
- [x] (2) Step 2: exactly 3 dominoes in a row
- [x] (3) Step 3: string connects domino area to a lever
- [x] (4) Step 4: lever tips a bucket of water
- [x] (5) Step 5: water pours into cup on seesaw platform
- [x] (6) Step 6: seesaw lifts hammer on other side
- [ ] (7) Step 7: hammer hits toaster button
- [x] (8) Step 8: toast pops out of toaster
- [x] (9) Steps labeled 1-8
- [x] (10) Arrows present for steps 1,4,5,6,8
- [x] (11) `START` near ball and `TOAST!` near toast
- [x] (12) Chain reads left-to-right and feels mechanically plausible

## Score: 11/12
## Verdict: PASS

## Notes
- The chain runs left→right: ramp+ball → 3 dominoes → string → lever with fulcrum → tipped bucket → water stream → cup on seesaw → hammer on the raised end → toaster button → toast with up-arrow.
- Deducted (7): the hammer head is drawn adjacent to the red toaster button with a small visible gap; contact is implied by the arrow but not literally shown.
- Only permitted text is used: circled digits 1-8, `START` and `TOAST!`.
- Arrows are drawn for steps 1, 4, 5, 6 and 8 as required.
- Attempts: single generation pass; XML validated, PNG rendered at 1600x900. No retry needed.
