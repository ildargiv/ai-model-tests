# GAME-005 — Sokoban with 3 hand-made levels

**Model:** SubQ Savant 1.4 Free (opencode) · **Date:** 2026-12-05 · **Attempts:** 1

## Checklist (10 points)
- [x] (1) Single HTML file, no external deps/assets, runs (`sokoban.html`; inline CSS + JS only)
- [x] (2) Grid movement with wall collisions (wall/out-of-floor moves are rejected; verified: moves stay at 2 when walking into a wall)
- [x] (3) Boxes are pushed only, never pulled; blocked by walls and other boxes (push requires a free cell beyond)
- [x] (4) Exactly 3 levels, each verified solvable by a BFS solver (`solve.py`):
  - L1 solved in 1 move, L2 in 4 moves, L3 in 9 moves
- [x] (5) Undo works, including undoing a push (box, player, moves, pushes and the Solved overlay are restored)
- [x] (6) Restart level works (R key and button)
- [x] (7) "Solved!" overlay when all boxes are on targets; Next level (and Replay) offered
- [x] (8) HUD shows level, moves and pushes
- [x] (9) Player drawn with facing direction (arrow rotates per move); box-on-target is a different colour and has a different border
- [x] (10) Touch buttons: on-screen D-pad plus Undo/Restart/level/skin buttons; verified by dispatching a click on the D-pad

## Score: 10/10
## Verdict: PASS

## Notes
- Levels are validated, not just eyeballed: `solve.py` parses the `LEVELS` array from the HTML and runs BFS. The first draft of level 3 turned out **unsolvable**, was replaced, and the final three are all solvable.
- Automated browser test (`mktest.py` builds `sokoban.test.html`, run headless with Edge `--dump-dom`):
  `L1: solved=true overlay=true moves=1 pushes=1 | L2: solved=true overlay=true moves=4 pushes=2 | L3: solved=true overlay=true moves=9 pushes=2 | undo: pushed=true restoredBox=true player=3,4 moves=0 solved=false | restart: moves=0 pushes=0 boxes=3,3;4,5 player=3,4 | wall: movesBefore=2 movesAfter=2 | touch: moves=3 | skin=neon | undo-btn: moves=2 | restart-btn: moves=0`
- Two skins (classic warm / neon), toggled by the Skin button.
- Corner-locks are always recoverable: Undo and Restart are never disabled and the history includes every push.
- Screenshot: `sokoban.png`.
