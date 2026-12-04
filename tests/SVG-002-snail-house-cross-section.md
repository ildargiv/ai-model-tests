# SVG-002 — Snail house cross-section

**Category:** SVG / nested geometry / spatial logic  
**Difficulty:** High  
**Attempts:** 1
**Version:** v1  

## Prompt

```text
Draw an SVG cross-section of a snail shell (side view). The shell has exactly 5 spiral chambers from outer to inner.
Inside the chambers place tiny rooms: (1) outer chamber — entrance door and a boot rack with 2 boots; (2) second — kitchen with a stove, a pot, and a hanging spoon; (3) third — bedroom with a bed, a pillow, and a round window; (4) fourth — library with 3 books on a shelf and a ladder; (5) innermost — a reading nook with one chair and a candle. Add a small staircase connecting chamber 2 to chamber 3. The snail body is visible outside the shell, with 2 eyes on stalks.
Return only the SVG.
```

## Setup
- Render the SVG in a browser/viewer; save source and PNG.

## What it tests
- Nested composition (objects inside chambers)
- Exact item placement from a list
- Cross-object relation (staircase between chambers 2 and 3)
- Readability under high detail

## Checklist (10 points)
- [ ] (1) Shell cross-section with 5 visible chambers
- [ ] (2) Chamber 1: door + boot rack + 2 boots
- [ ] (3) Chamber 2: stove + pot + hanging spoon
- [ ] (4) Chamber 3: bed + pillow + round window
- [ ] (5) Chamber 4: shelf + 3 books + ladder
- [ ] (6) Chamber 5: chair + candle
- [ ] (7) Staircase connects chamber 2 and chamber 3
- [ ] (8) Snail body visible outside the shell
- [ ] (9) 2 eyes on stalks
- [ ] (10) Scene is readable (not a muddy mess)

## Scoring
- **PASS:** 9–10/10
- **PARTIAL:** 7–8/10
- **FAIL:** <=6/10 or broken SVG

## Common failure modes
- Wrong number of chambers
- Items placed in wrong chambers
- Staircase missing or connects wrong chambers
- Snail body/eyes missing
- Scene too messy to read
- Invalid/broken SVG
