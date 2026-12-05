# SVG-008 — Seamless wallpaper tile (art-deco botanicals)

**Model:** SubQ Savant 1.4 Free (opencode) · **Date:** 2026-12-05 · **Attempts:** 1

## Checklist (8 points)
- [x] (1) Valid SVG, 256x256 viewBox, renders (`svg-008.svg`, `svg-008.png`)
- [x] (2) 3–5 colors: exactly 4 (`#0f3b40` bg, `#d9b45b` gold, `#f4ead2` cream, `#7fa889` sage)
- [x] (3) Flat background colour (`#0f3b40` rect, not transparent)
- [x] (4) At least 6 distinct motifs: fan, flower, frond, bud, spray, medallion, accent = 7
- [x] (5) Accent motif exactly 4 times, centered in each quadrant at (64,64), (192,64), (64,192), (192,192)
- [x] (6) Tiles 3x3 with no visible seams (checked `tile3x3.png`, 768x768)
- [x] (7) Deliberate symmetry: the quadrant group is mirrored 4 ways (both axes), edge motifs are drawn in mirrored pairs
- [x] (8) Coherent art-deco botanical look, readable at small size

## Score: 8/8
## Verdict: PASS

## Notes
- Seamlessness is guaranteed by construction: the full tile content is drawn on a 3x3 lattice of `#content` clones and clipped to the 0..256 viewBox, so every shape crossing an edge continues exactly on the opposite edge. The rendered 3x3 HTML repeat (`tile3x3.html` → `tile3x3.png`) confirms it visually.
- Palette discipline: only 4 hex colours appear in the file, all fills/strokes.
- The accent (4-point deco star) is only drawn at the four quadrant centres, so the count is exact.
- No text, no gradients, no external references.
