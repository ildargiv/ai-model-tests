# SVG-001 — Lobster conductor at rehearsal

**Category:** SVG / composition / object counting  
**Difficulty:** Medium  
**Attempts:** 1
**Version:** v1  

## Prompt

```text
Draw a single SVG (white background, 16:9 viewBox) of a lobster in a black tuxedo conducting an orchestra. Front view.
Required details: (1) the lobster holds a baton in the right claw, left claw is raised; (2) tuxedo has a bow tie and two lapels; (3) there are exactly 4 music stands in front of him; (4) on each stand there is a sheet with 5 staff lines; (5) behind him there is a semicircle of 7 chairs; (6) a hanging lamp above him; (7) a small metronome on the floor to the left; (8) the lobster has 6 legs visible plus 2 claws. No text labels.
Return only the SVG.
```

## Setup
- Render the SVG in a browser/viewer; save source and PNG.

## What it tests
- Following a long list of requirements
- Object counting (4 stands, 7 chairs, 6 legs, 2 claws)
- Scene composition without visual noise
- Basic SVG competence

## Checklist (8 points)
- [ ] (1) Lobster is recognizable, conducting pose: baton in right claw, left claw raised
- [ ] (2) Tuxedo reads clearly: bow tie + 2 lapels
- [ ] (3) Exactly 4 music stands in front
- [ ] (4) Each stand has a sheet with 5 staff lines
- [ ] (5) Semicircle of 7 chairs behind
- [ ] (6) Hanging lamp above
- [ ] (7) Small metronome on the floor to the left
- [ ] (8) 6 legs + 2 claws visible (8 limbs total)

## Scoring
- **PASS:** 8/8
- **PARTIAL:** 6–7/8
- **FAIL:** <=5/8 or broken SVG


## Artifacts
- `svg-001-output.svg`
- `svg-001-render.png`
- `notes.md`

## Common failure modes
- Misses object counts (stands/chairs/legs)
- Wrong pose (baton/claw)
- Unreadable clutter
- Invalid/broken SVG
