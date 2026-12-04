# GAME-003 — Neon Arkanoid

**Category:** GAME / browser / single HTML file  
**Difficulty:** Medium  
**Attempts:** 1
**Version:** v1  

## Prompt

```text
Create a single-file HTML game (one .html file, no external assets, no libraries): a neon-style Arkanoid/Breakout game.
Requirements:
1) A paddle at the bottom controlled by mouse and also by Arrow keys.
2) A ball that bounces off walls, paddle, and bricks. Angle changes depending on where it hits the paddle.
3) At least 5 rows x 10 columns of bricks (50 bricks).
4) Three brick types: normal (1 hit, 10 points), strong (2 hits, 25 points, changes appearance after 1 hit), unbreakable (cannot be destroyed, different color).
5) Score, lives (3), and level-cleared condition shown in HUD.
6) Ball speed increases slightly after every 10 brick hits.
7) Win screen when all breakable bricks are destroyed. Lose a life when ball falls below paddle. Game Over at 0 lives.
8) Start/pause with Space. Restart with R.
9) Neon visual style (dark background, glowing colors) drawn with code.
10) Runs by opening the HTML file in a browser.
Return the complete HTML file.
```

## Setup
- Open the HTML file in a browser. Test paddle controls, ball bounce, brick types, score/lives, pause/restart.
- **Run gate:** Opens and is playable in browser (paddle moves, ball launches).

## What it tests
- Bounce physics and input handling
- Different object types with state (1-hit/2-hit/unbreakable bricks)
- Difficulty progression (speed)
- Full game loop (start/pause/win/lose/restart)

## Checklist (10 points)
- [ ] (1) Single HTML file, no deps, runs
- [ ] (2) Paddle controlled by mouse and arrow keys
- [ ] (3) Ball bounces off walls/paddle/bricks
- [ ] (4) Bounce angle depends on paddle hit position
- [ ] (5) >=50 bricks, 3 types: normal, strong (2 hits), unbreakable
- [ ] (6) Strong brick changes appearance after 1 hit
- [ ] (7) Score/lives/HUD shown; 3 lives
- [ ] (8) Speed increases slightly every 10 brick hits
- [ ] (9) Start/Pause (Space) and Restart (R) work
- [ ] (10) Win/Game Over screens correct

## Scoring
- **PASS:** 9–10/10
- **PARTIAL:** 6–8/10
- **FAIL:** <=5/10

## Common failure modes
- File does not run
- Ball/paddle physics broken
- Brick types not implemented
- No pause/restart or win/lose states
- Speed never increases
