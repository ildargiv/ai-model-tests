# SVG-003 — Analog clock 10:10:30

**Model:** SubQ Savant 1.4 Free (opencode) · **Date:** 2026-12-05 · **Attempts:** 1

## Checklist (8 points)
- [x] (1) Numbers 1–12 present and readable
- [x] (2) 60 minute ticks; hour ticks longer/thicker
- [x] (3) Time is 10:10:30: minute on 2, second on 6, hour slightly past 10
- [x] (4) Second hand is red and thinner than others
- [x] (5) Center pin circle present
- [x] (6) Text `QUARTZ` above center
- [x] (7) Date window at 3 o'clock shows `07`
- [x] (8) Subdial at 6 o'clock shows a half-full battery arc

## Score: 8/8
## Verdict: PASS

## Notes
- Geometry is exact: hour angle 305.25° (10 h + 10 min + 30 s → 5.25° past the 10 numeral, clearly between 10 and 11), minute 63°, second 180°.
- 60 ticks generated, every 5th is 7 px wide and 40 px long vs 2 px / 22 px for minutes. Second hand is #c0392b, 3 px, vs 8 px minute and 13 px hour hands.
- Subdial track is a 270° arc with a 135° green filled portion (= half full).
- Attempts: single generation pass; XML validated, PNG rendered at 800x800. No retry needed.
