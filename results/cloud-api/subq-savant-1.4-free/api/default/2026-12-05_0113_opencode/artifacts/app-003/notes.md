# APP-003 — Mini paint app

**Model:** SubQ Savant 1.4 Free (opencode) · **Date:** 2026-12-05 · **Attempts:** 1

## Checklist (10 points)
- [x] (1) Single HTML file, no external deps/assets, runs (`paint.html`, inline CSS/JS only)
- [x] (2) Brush draws smooth round lines with adjustable size (1-60) - verified by pixel sampling
- [x] (3) Eraser uses `destination-out` = true erase (transparent result), not white paint - verified (alpha 0)
- [x] (4) Line, rectangle and filled rectangle draw a live rubber-band preview while dragging (separate overlay canvas) and commit on release
- [x] (5) 12 color swatches + a native color input
- [x] (6) Size slider 1-60 with a live preview dot (dot width follows the value; verified 40 -> 40px)
- [x] (7) Undo/redo with a 30-step history; verified: 22 strokes -> 22 undos restore the exact canvas (`fullyRestored=true`), redo brings it back
- [x] (8) Clear canvas with `confirm()` - verified with a stubbed confirm
- [x] (9) Save as PNG (download of `toDataURL`) and load a PNG back (file input -> `FileReader` -> canvas, fitted and centred) - round-trip verified
- [x] (10) Shortcuts B/E/L/R, Ctrl+Z, Ctrl+Shift+Z; cursor circle matches brush size; pointer events cover mouse, touch and pen

## Score: 10/10
## Verdict: PASS

## Notes
- Automated browser test (`apptest.py` builds `paint.test.html`, runs headless Edge with `--dump-dom --virtual-time-budget`):
  `swatches=12 | slider: size=40 dot=40px | brush: ok | eraser: ok (transparent) | line: on=true off=true | rect: edge=true inside=true | fillrect: inside=true | undo: steps=5->4 fillGone=true | redo: fillBack=true | history: after22=27 fullyRestored=true | clear: centreAlpha=0 | save: png=true bytes=true | load: green=true | keys: e->eraser b->brush ctrlZ=true | cursor: on=true size=2px`
- Canvas is DPR-aware and survives container resizes (content re-drawn from a snapshot).
- History stores PNG data URLs (cap 30) rather than raw ImageData to keep memory bounded.
- `setPointerCapture` is guarded with try/catch so synthetic events and older browsers do not throw.
- Screenshot: `paint.png` (if generated).
