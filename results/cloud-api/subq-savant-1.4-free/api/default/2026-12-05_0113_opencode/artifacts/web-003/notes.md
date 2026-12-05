# WEB-003 — Futuristic tech showcase (HELIOS DYNAMICS)

**Model:** SubQ Savant 1.4 Free (opencode) · **Date:** 2026-12-05 · **Attempts:** 1

## Checklist (12 points)
- [x] (1) Single HTML file, no external deps/assets (inline CSS/JS/SVG, canvas, system fonts), no JS errors (real-browser run: `no-js-errors` PASS)
- [x] (2) Boot intro with typed terminal lines and a progress bar, skippable with any key or click
- [x] (3) Hero canvas particle constellation (2:1-ish iso-free particle field with distance links), reacts to the pointer (repel force), rAF loop stops when the hero leaves the viewport
- [x] (4) Glitch/scramble headline (verified: settles to "HELIOS") + live telemetry readout updating every second (flux/temp/qubits/uplink + UTC)
- [x] (5) Quantum core: rotating SVG rings, pulses and energy arcs; clicking charges 0→100 % with a ring progress and status changes (CHARGING → CONTAINMENT STABLE)
- [x] (6) 4 holographic cards with pointer-driven 3D tilt (measured `--ry: 6deg`), scanline sheen and staggered entrance
- [x] (7) Data deck: 3 animated counters (count up on scroll into view: 12.4 / 4096 / 99.98), animated plasma waveform, radial gauge animated to 87 %
- [x] (8) Timeline 2091-2140 with scroll-driven reveal (6/6 items got the `in` class after scrolling)
- [x] (9) Command palette: Ctrl+K and `/`, fuzzy subsequence search, ↑/↓ navigation, Enter runs, Esc closes (all verified)
- [x] (10) Footer with uplink status widget and a UTC clock updating every second
- [x] (11) Coherent design language: deep-space base, two accents (cyan + violet), glass panels, fine grid, monospace accents, readable contrast
- [x] (12) Responsive at 375/768/1440 (no horizontal overflow at any width), prefers-reduced-motion respected (separate run: boot instant, no glitch scramble, static canvas frame, gauge jumps to final), rAF for canvas

## Score: 12/12
## Verdict: PASS

## Notes
- Functional validation ran in a real browser via `browser.evaluate` (headless virtual-time runs cannot advance requestAnimationFrame beyond a couple of frames, so rAF/IntersectionObserver-driven animations were validated in the real desktop browser instead):
  - normal run: **22/22 PASS** (`vw=1000 reduced=false`)
  - reduced-motion run (matchMedia stubbed before load): **21/21 PASS** (`reduced=true`; boot-present is skipped because the boot is instant)
- Headless Edge runs at 375/768/1440 confirmed no horizontal overflow; the remaining structural checks (palette, boot skip, telemetry, clock, errors) pass there too.
- Two real fixes found by the tests: in reduced-motion mode the canvas never drew a frame, and the gauge needed a direct final state under reduced motion.
- Screenshots: `web-003-1440.png`, `web-003-375.png`, `web-003-1440-small.png`.
