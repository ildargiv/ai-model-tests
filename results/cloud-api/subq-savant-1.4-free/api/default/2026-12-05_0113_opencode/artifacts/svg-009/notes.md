# SVG-009 — Animated bouncing ball (squash & stretch)

**Model:** SubQ Savant 1.4 Free (opencode) · **Date:** 2026-12-05 · **Attempts:** 1

## Checklist (8 points)
- [x] (1) Valid SVG, 200x200 viewBox, no JavaScript (SMIL only; validator: 0 `<script>`, no JS text)
- [x] (2) Ball animates down and up, 2 s loop (`dur="2s" repeatCount="indefinite"`)
- [x] (3) Gravity-like easing, not linear (`calcMode="spline"`: ease-in on the fall `0.42 0 1 0.58`, ease-out on the rise `0 0.42 0.58 1`)
- [x] (4) Squash at impact: scale `1.3 0.7` at keyTime 0.5 (wider, flatter), pivoted on the floor contact point
- [x] (5) Stretch during the fast fall: scale `0.9 1.12` (taller, thinner) at keyTimes 0.32/0.68
- [x] (6) Shadow ellipse grows and darkens at impact (`rx 12→26`, `ry 3→5.5`, `opacity 0.12→0.5`), shrinks at the top
- [x] (7) Seamless loop: every animation's first and last value are identical (checked programmatically)
- [x] (8) Reads as a bouncing rubber ball (contact squash + airborne stretch + coordinated shadow), see `frames.png`

## Score: 8/8
## Verdict: PASS

## Notes
- Structure: `translate` group carries the vertical travel (120 px), inner group is anchored at the floor contact point `(100,180)` so `scale` squashes/stretches around the contact point instead of the centre.
- The shadow runs on the same keyTimes/keySplines as the ball so it stays in sync.
- The frames in `frames.html` / `frames.png` are static snapshots at top, fast fall and impact, generated from the same keyframe values (the animated SVG itself is `svg-009.svg`; `svg-009.png` is a browser render of its first frame).
