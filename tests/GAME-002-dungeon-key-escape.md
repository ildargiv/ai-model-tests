# GAME-002 — Dungeon: key and exit

**Category:** GAME / browser / single HTML file  
**Difficulty:** Medium  
**Attempts:** 1
**Version:** v1  

## Prompt

```text
Create a single-file HTML game (one .html file, no external assets, no libraries): a top-down dungeon maze.
Requirements:
1) A visible grid-based maze (at least 15x11 tiles) with walls and floor.
2) Player starts near the entrance. Movement with Arrow keys or WASD (tile-by-tile or smooth).
3) There are 3 keys placed in different parts of the maze. HUD shows keys collected (0/3).
4) The exit door is visible but locked until all 3 keys are collected.
5) There are 2 patrolling enemies moving on loops. Touching an enemy resets player to start and costs 1 life (3 lives total).
6) A simple timer is shown. When all 3 keys are collected and player reaches exit, show win screen with time.
7) Game Over screen when lives reach 0, with restart.
8) Draw everything with code (walls, floor, player, keys, enemies, door). Distinct colors/shapes.
9) Include a small "level map" feel: at least 2 dead ends and one short corridor.
10) Runs by opening the HTML file in a browser.
Return the complete HTML file.
```

## Setup
- Open the HTML file in a browser. Test movement, wall collisions, key pickup, door lock, enemies, timer, win/lose.
- **Run gate:** Opens and is playable in browser (movement + maze visible).

## What it tests
- Maze/map generation in code
- Wall collisions
- Item collection and exit condition
- Simple enemy behavior
- Game state (lives, timer, win/lose)

## Checklist (10 points)
- [ ] (1) Single HTML file, no deps, runs
- [ ] (2) Maze >=15x11, walls block movement
- [ ] (3) Movement works (Arrow/WASD)
- [ ] (4) 3 keys in different places, collection works
- [ ] (5) HUD shows keys (0/3..3/3)
- [ ] (6) Exit door visible and locked until 3/3 keys
- [ ] (7) 2 patrolling enemies; collision costs 1 life and resets to start
- [ ] (8) Timer displayed
- [ ] (9) Win when exiting with 3 keys + time shown
- [ ] (10) Game Over + restart

## Scoring
- **PASS:** 9–10/10
- **PARTIAL:** 6–8/10
- **FAIL:** <=5/10

## Common failure modes
- File does not run
- Walls do not block movement
- Keys/door logic broken
- Enemies do not affect player/lives
- No timer or no restart
