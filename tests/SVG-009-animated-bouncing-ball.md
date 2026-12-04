# SVG-009 — Animated bouncing ball with squash and stretch

**Category:** SVG / animation / timing  
**Difficulty:** Medium  
**Attempts:** 1
**Version:** v1  

## Prompt

```text
Create an animated SVG (SMIL <animate> or CSS keyframes inside <style>) of a red rubber ball bouncing on the floor, 200x200 viewBox, 2 second loop.
Requirements: (1) the ball moves down and up with easing that looks like gravity (fast near the floor, slow at the top); (2) squash and stretch: the ball is wider and flatter at the moment of impact, taller and thinner at the fastest fall; (3) a small shadow ellipse on the floor that grows and darkens at impact, shrinks at the top; (4) the animation loops seamlessly (first and last frame match); (5) no JavaScript.
Return only the SVG.
```

## Setup
- Open the SVG in a browser (SMIL and CSS both work there); save the file.
- Watch 2–3 loops and check motion feel; take screenshots at top, mid-fall, impact.

## What it tests
- Real animation knowledge (easing, anticipation, squash & stretch)
- Correct use of SMIL or CSS within SVG
- Coordinated secondary animation (shadow)
- Loop seamlessness

## Checklist (8 points)
- [ ] (1) Valid SVG, 200x200, no JavaScript
- [ ] (2) Ball animates down and up, 2s loop
- [ ] (3) Gravity-like easing (not linear)
- [ ] (4) Squash at impact (wider/flatter)
- [ ] (5) Stretch during fast fall
- [ ] (6) Shadow ellipse grows/darkens at impact, shrinks at top
- [ ] (7) Loop is seamless (no jump at restart)
- [ ] (8) Looks like a bouncing rubber ball, not a ping-pong dot

## Scoring
- **PASS:** 7–8/8
- **PARTIAL:** 5–6/8
- **FAIL:** <=4/8 or animation does not run

## Common failure modes
- Linear motion (constant speed, no gravity feel)
- No squash/stretch or applied at the wrong time
- Shadow static or moving in the wrong direction
- Visible jump at loop boundary
- JavaScript used instead of SVG animation
