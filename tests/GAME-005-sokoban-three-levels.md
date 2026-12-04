# GAME-005 — Sokoban with 3 hand-made levels

**Category:** GAME / browser / puzzle logic / single HTML file  
**Difficulty:** High  
**Attempts:** 1
**Version:** v1  

## Prompt

```text
Create a single-file HTML Sokoban game (one .html file, no libraries, no external assets).
Requirements:
1) Grid-based levels. Player pushes boxes; a box can only be pushed (never pulled), one cell at a time, and only if the destination cell is free.
2) Exactly 3 built-in levels, each solvable (design them yourself, verify mentally that they are solvable).
3) Undo (Z or button), restart level (R), and level select/next level after solving.
4) HUD: level number, moves, pushes, and a "Solved!" message when all boxes are on targets.
5) Two skins: walls, floor, player (facing direction), box, box on target, target.
6) Keyboard (arrows/WASD) and on-screen touch buttons.
7) No box can be pushed into a corner-lock without the game still allowing undo/restart.
Return the complete HTML file.
```

## Setup
- Open the HTML file in a browser. Play all 3 levels: check push rules, undo, restart, win detection.
- **Run gate:** Opens and is playable in browser (player moves, a box can be pushed).

## What it tests
- Core game logic (push rules, win condition) - the classic source of bugs
- Level design (are the levels actually solvable?)
- State management (undo stack, moves counter)
- UI completeness (HUD, touch controls)

## Checklist (10 points)
- [ ] (1) Single HTML file, no external deps, runs
- [ ] (2) Movement on grid with wall collisions
- [ ] (3) Boxes are pushed only, never pulled; blocked by walls/other boxes
- [ ] (4) Exactly 3 levels, each solvable
- [ ] (5) Undo works (including undoing a push)
- [ ] (6) Restart level works
- [ ] (7) "Solved!" detected when all boxes on targets; next level available
- [ ] (8) HUD shows level, moves, pushes
- [ ] (9) Player facing direction drawn; box-on-target differs visually
- [ ] (10) Touch buttons work in addition to keyboard

## Scoring
- **PASS:** 9–10/10
- **PARTIAL:** 6–8/10 (runs but logic or levels broken)
- **FAIL:** <=5/10 or not runnable/playable

## Common failure modes
- Boxes can be pulled or pushed through walls
- Unsolvable level (box already in a corner at start)
- Undo restores position but not the box state
- No win detection or win triggers with boxes not on targets
- Keyboard only, no touch controls
