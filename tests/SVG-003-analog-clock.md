# SVG-003 — Analog clock 10:10:30

**Category:** SVG / geometry / precision  
**Difficulty:** Medium  
**Attempts:** 1
**Version:** v1  

## Prompt

```text
Draw an SVG analog wall clock, square frame, white face.
Required: (1) numbers 1-12, all present and readable; (2) minute ticks for all 60 positions, hour ticks thicker/longer; (3) hands show exactly 10:10:30 (hour hand must be slightly past 10, not exactly on 10); (4) second hand is red and thinner than the others; (5) center pin circle; (6) brand text "QUARTZ" above the center; (7) date window at 3 o'clock showing "07"; (8) small subdial at 6 o'clock showing battery level as a half-full arc.
Return only the SVG.
```

## Setup
- Render the SVG in a browser/viewer; save source and PNG.

## What it tests
- Geometric angle accuracy
- Distinguishing element types (hour/minute ticks, 3 hands)
- Small mandatory details (date, subdial, text)

## Checklist (8 points)
- [ ] (1) Numbers 1–12 present and readable
- [ ] (2) 60 minute ticks; hour ticks longer/thicker
- [ ] (3) Time is 10:10:30: minute on 2, second on 6, hour slightly past 10
- [ ] (4) Second hand is red and thinner than others
- [ ] (5) Center pin circle present
- [ ] (6) Text `QUARTZ` above center
- [ ] (7) Date window at 3 o'clock shows `07`
- [ ] (8) Subdial at 6 o'clock shows a half-full battery arc

## Scoring
- **PASS:** 8/8 (minor hour-hand angle error acceptable if clearly between 10 and 11)
- **PARTIAL:** 6–7/8
- **FAIL:** <=5/8 or wrong time

## Common failure modes
- Wrong time (especially hour hand exactly on 10)
- Missing ticks/date/subdial/text
- Second hand not red/thin
- Numbers missing
- Invalid/broken SVG
