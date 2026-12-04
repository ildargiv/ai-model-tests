# SVG-004 — Burger exploded diagram

**Category:** SVG / technical diagram / ordering  
**Difficulty:** Medium  
**Attempts:** 1
**Version:** v1  

## Prompt

```text
Draw an SVG exploded-view technical diagram of a burger, vertical layout, light background.
Layers from bottom to top, separated with equal gaps: (1) bottom bun with sesame dots; (2) mayo drop; (3) lettuce leaf; (4) beef patty; (5) cheddar slice with melted corner; (6) tomato slice with 3 seeds visible; (7) onion ring; (8) pickle; (9) top bun with 5 sesame seeds.
For each layer add: a left-side horizontal leader line, a label in English, and a number 1-9. Add a vertical dimension arrow on the right showing "total height". Title at top: "BURGER ASSEMBLY". No other text.
Return only the SVG.
```

## Setup
- Render the SVG in a browser/viewer; save source and PNG.

## What it tests
- Strict layer ordering
- Diagram notation (leaders, numbers, dimension arrow)
- Repeating pattern with no omissions

## Checklist (9 points)
- [ ] (1) 9 layers present
- [ ] (2) Bottom-to-top order matches the list
- [ ] (3) Layers are separated by roughly equal gaps
- [ ] (4) Each layer has a number 1–9
- [ ] (5) Each layer has an English label
- [ ] (6) Each layer has a left-side leader line
- [ ] (7) Right side has a vertical dimension arrow labeled `total height`
- [ ] (8) Title at top reads `BURGER ASSEMBLY`
- [ ] (9) Recognizable details: sesame on buns, 3 tomato seeds, melted cheese corner

## Scoring
- **PASS:** 9/9
- **PARTIAL:** 7–8/9
- **FAIL:** <=6/9

## Common failure modes
- Wrong layer order/count
- Missing labels/numbers/leader lines
- No dimension arrow/title
- Layers not separated
- Invalid/broken SVG
