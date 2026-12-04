# GAME-002 — Dungeon: key and exit

Artifact: `dungeon-key-escape.html` (single self-contained HTML file, canvas 840×620, no external deps).

## Checklist (10 points)

- [x] (1) Single HTML file, no deps, runs
      One file, inline CSS/JS. `node --check` OK; headless Edge renders the maze and HUD without console-blocking errors.
- [x] (2) Maze >=15x11, walls block movement
      Generated 19 cols × 13 rows (verified at runtime: maze=13x19). Holding ArrowLeft against the border stopped the player at x=42.2 (border wall at x=40) instead of leaving the maze.
- [x] (3) Movement works (Arrow/WASD)
      Arrow keys and WASD both mapped; movement verified via key dispatch in headless run.
- [x] (4) 3 keys in different places, collection works
      Keys are placed at distinct dead ends (greedy farthest-point spread). Test: teleporting onto each key collected 3/3.
- [x] (5) HUD shows keys (0/3..3/3)
      "KEYS n/3" drawn in the top bar; hearts and timer beside it.
- [x] (6) Exit door visible and locked until 3/3 keys
      Door drawn at the farthest cell. Test: standing on the door with 0 keys leaves state `play`; with 3 keys it becomes `win`.
- [x] (7) 2 patrolling enemies; collision costs 1 life and resets to start
      2 enemies follow BFS corridor paths back and forth. Test: touching an enemy → lives 3→2 and player is reset to the start cell.
- [x] (8) Timer displayed
      TIME mm:ss in the HUD, driven by the fixed 60 Hz update loop and frozen outside play.
- [x] (9) Win when exiting with 3 keys + time shown
      Win overlay shows "YOU ESCAPED!" with the final time.
- [x] (10) Game Over + restart
      Test: lives drained to 0 → state `over`; pressing R restarts with state `play`, lives 3, keys 0.

## Score: 10/10

## Verdict: PASS

## Failure modes
- None observed.

## Attempts note
Single generation pass, no retries needed.

## What was verified
- `node --check` on the extracted inline script: OK.
- Headless Edge screenshot: maze, player, keys, enemies, locked door, HUD (`screenshot.png`).
- Scripted interaction tests in headless Edge (temporary instrumented copy): maze size, wall blocking, 3 key pickups, door lock at 0 keys, win at 3 keys, enemy hit (life loss + reset), game over at 0 lives, R restart.
