# APP-003 — Mini paint app

**Category:** APP / browser / canvas / single HTML file  
**Difficulty:** Medium  
**Attempts:** 1
**Version:** v1  

## Prompt

```text
Create a single-file HTML paint app (one .html file, no libraries, no external assets) using <canvas>.
Requirements:
1) Tools: brush (round, adjustable size), eraser, line, rectangle, and filled rectangle.
2) Color: a palette of at least 10 swatches plus a color input.
3) Brush size slider (1-60 px) with a live preview dot.
4) Undo / redo (at least 20 steps), clear canvas (with confirm).
5) Save the drawing as PNG (download) and load a PNG back onto the canvas.
6) Keyboard shortcuts: B brush, E eraser, L line, R rectangle, Ctrl+Z undo, Ctrl+Shift+Z redo.
7) Responsive layout: toolbar on top, canvas fills the rest; cursor shows a circle matching the brush size.
8) Touch and mouse support (pointer events).
Return the complete HTML file.
```

## Setup
- Open the HTML file in a browser. Draw with every tool, change colors and sizes, undo/redo, clear, save PNG, load it back.
- **Run gate:** Opens in browser and freehand drawing works.

## What it tests
- Canvas 2D API (drawing, fill, image data)
- Interaction state (tool selection, preview while dragging)
- History stack (undo/redo correctness)
- File I/O in the browser (download / upload)
- Pointer events for mouse + touch

## Checklist (10 points)
- [ ] (1) Single HTML file, no external deps, runs
- [ ] (2) Brush draws smooth lines with adjustable size
- [ ] (3) Eraser works (true erase, not white paint, or documented)
- [ ] (4) Line, rectangle, filled rectangle preview while dragging
- [ ] (5) >=10 color swatches + color input
- [ ] (6) Size slider 1-60 with live preview dot
- [ ] (7) Undo/redo >=20 steps, correct order
- [ ] (8) Clear with confirm
- [ ] (9) Save PNG and load PNG back
- [ ] (10) Shortcuts work; cursor circle matches size; touch works

## Scoring
- **PASS:** 9–10/10
- **PARTIAL:** 6–8/10
- **FAIL:** <=5/10 or not runnable

## Common failure modes
- Undo history broken (undo after clear loses everything)
- Shape preview only drawn after release
- Eraser paints white (breaks transparent PNG export)
- Save downloads an empty or wrong-size image
- Cursor doesn't match brush size
