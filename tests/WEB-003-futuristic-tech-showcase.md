# WEB-003 — Futuristic tech showcase (maximum creativity)

**Category:** WEB / frontend / creative UI / single HTML file  
**Difficulty:** Very high  
**Attempts:** 1
**Version:** v1  

## Prompt

```text
Create a single-file futuristic technology showcase website for a fictional company: "HELIOS DYNAMICS" - a lab that builds quantum energy systems.
One .html file, no frameworks, no external assets, no image files, no web fonts. Everything inline: CSS, JS, SVG. Draw all visuals with code.
The brief: maximum creativity and imagination. The visitor should feel they stepped into the year 2140 control room. But it must still be usable and readable.

Required sections:
1) Boot intro: a short terminal-style boot sequence (typed lines, progress bar) that can be skipped with a key press and does not block the page.
2) Hero: animated background drawn on <canvas> (particle field / neural constellation that reacts to the mouse), huge headline with a glitch/scramble effect, a live system readout (fake telemetry updating every second).
3) "Quantum Core": an interactive SVG or canvas visualization - a rotating reactor core with rings, pulses and energy arcs. Clicking it triggers a "charge" sequence with a visible state change (0-100%) and a status message.
4) Holographic project cards: at least 4 cards with 3D tilt on mouse move (perspective transform), scanline sheen and staggered entrance animation.
5) Data deck: at least 3 animated counters (count up when scrolled into view), one animated waveform, one radial gauge drawn with code.
6) Timeline of "inventions 2091-2140" with scroll-driven reveal.
7) A command palette (Ctrl+K or "/"): fuzzy search over sections and actions, keyboard navigation (arrows + Enter), Esc to close.
8) Footer with a fake "uplink" status widget and a system clock in UTC.

Style: one coherent design language - dark deep-space base, 1-2 neon accents, glass panels, fine grid lines, monospace accents. Avoid clownish rainbow soup.
Motion: smooth, purposeful; everything must respect prefers-reduced-motion (animations disabled or softened).
Responsive: 375px, 768px, 1440px. No horizontal scroll. Readable contrast for body text.
Performance: no layout thrash, requestAnimationFrame for canvas, no memory leaks on resize.
Return the complete HTML file.
```

## Setup
- Open the HTML file in a browser. Wait through the boot, skip it with a key.
- Move the mouse over the hero and the core; click the core; open the palette with Ctrl+K and "/"; scroll through all sections; resize to 375/768/1440; enable "reduce motion" and reload.
- **Run gate:** Page opens without console errors, boot sequence completes or can be skipped, hero renders.

## What it tests
- Creative direction and imagination (a coherent futuristic world, not random effects)
- Advanced frontend without libraries (canvas animation, pointer interaction, 3D transforms, scroll-driven motion)
- Interaction design (command palette, core states, keyboard)
- Performance discipline (rAF, resize handling, reduced motion)
- Taste: restraint inside maximalism (readable, consistent palette)

## Checklist (12 points)
- [ ] (1) Single HTML file, no external deps/assets, runs without errors
- [ ] (2) Boot intro with typed lines and progress; skippable
- [ ] (3) Hero canvas particle field reacting to the mouse
- [ ] (4) Glitch/scramble headline effect + live telemetry readout
- [ ] (5) Quantum core visualization: rotating rings/pulses; click triggers a 0-100% charge with status change
- [ ] (6) >=4 holographic cards with 3D tilt on mouse move
- [ ] (7) Data deck: >=3 animated counters (on scroll into view) + waveform + radial gauge
- [ ] (8) Timeline with scroll-driven reveal
- [ ] (9) Command palette: Ctrl+K and "/", fuzzy search, arrows + Enter, Esc
- [ ] (10) Footer: uplink widget + UTC clock
- [ ] (11) Coherent design language (dark base, 1-2 accents, glass, grid, readable contrast)
- [ ] (12) Responsive at 375/768/1440; prefers-reduced-motion respected; smooth performance

## Scoring
- **PASS:** 10–12/12
- **PARTIAL:** 7–9/12
- **FAIL:** <=6/12 or page broken

## Common failure modes
- Effects for effects' sake: unreadable text, rainbow palette, no hierarchy
- Canvas animation that keeps running forever after scrolling away (CPU burn)
- Tilt cards that jitter or break on touch devices
- Command palette that opens but cannot be closed or navigated
- Counters that already show the final value (no animation) or never trigger
- Boot sequence that blocks the page with no skip
- Layout breaks at 375px; horizontal scrollbar
- prefers-reduced-motion ignored
