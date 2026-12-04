# SVG-006 — Treasure map

**Category:** SVG / many objects / composition  
**Difficulty:** High  
**Attempts:** 1
**Version:** v1  

## Prompt

```text
Draw an SVG treasure map on a parchment background with a torn edge.
Required elements: (1) an island outline; (2) a palm tree with 3 coconuts; (3) a mountain with a small cave; (4) a skull-shaped rock; (5) a dotted red path from a sailboat to a red X; (6) the path crosses a small bridge over a river; (7) a compass rose in the top-right corner with N/E/S/W; (8) a sea monster tentacle in the water; (9) a "danger" snake near the cave (symbol, no text); (10) footprints along part of the path; (11) a scale bar labeled "100 paces"; (12) latitude/longitude tick marks on the map border.
Use only muted map colors (brown, dark red, olive, faded blue).
Return only the SVG.
```

## Setup
- Render the SVG in a browser/viewer; save source and PNG.

## What it tests
- Large number of required elements (12)
- Composition without chaotic overlaps
- Color palette constraint
- Route logic (path from boat to X, bridge over river)

## Checklist (12 points)
- [ ] (1) Island outline
- [ ] (2) Palm tree with 3 coconuts
- [ ] (3) Mountain with a small cave
- [ ] (4) Skull-shaped rock
- [ ] (5) Dotted red path from a sailboat to a red X
- [ ] (6) Path crosses a small bridge over a river
- [ ] (7) Compass rose in top-right corner with N/E/S/W
- [ ] (8) Sea monster tentacle in the water
- [ ] (9) Danger snake near the cave (symbol, no text)
- [ ] (10) Footprints along part of the path
- [ ] (11) Scale bar labeled `100 paces`
- [ ] (12) Latitude/longitude tick marks on map border

## Scoring
- **PASS:** 11–12/12
- **PARTIAL:** 8–10/12
- **FAIL:** <=7/12

## Common failure modes
- Missing required map elements
- Path does not go boat->X or misses bridge
- Palette not muted/map-like
- Labels/compass ticks missing
- Overcrowded unreadable composition
- Invalid/broken SVG
