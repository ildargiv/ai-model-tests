# GAME-001 — Mini platformer (Mario style)

Artifact: `mario-mini-platformer.html` (single self-contained HTML file, canvas 960×540, no external deps).

## Checklist (10 points)

- [x] (1) Single HTML file, no external deps, runs in browser
      Verified: one file, inline CSS/JS only; loaded in headless Edge without console-blocking errors.
- [x] (2) Player moves left/right and jumps; gravity works
      Verified via instrumented headless run: ArrowRight moved player x 60 → 248.6; Space set vy = -13.2 and player rose (y 442 → 375.8 after 100 ms); gravity pulled the player back to the ground (ground=true, y=442).
- [x] (3) Level is wider than screen; camera follows player
      World width 3200 vs 960 canvas. Camera formula clamps to world bounds. Screenshot with player teleported to x=2000 shows a different level section rendered (`screenshot-camera-midlevel.png`).
- [x] (4) >=8 platforms at different heights; collisions work
      15 platforms (3 ground segments + 12 floating at y 230–390). Landing collision confirmed (player rests on ground at y=442).
- [x] (5) >=10 coins collectible; score updates
      12 coins. Test: teleporting player onto coin 0 → coinsCollected=1, score=100.
- [x] (6) >=3 patrolling enemies; jumping on enemy defeats it
      3 enemies with patrol ranges (2 on ground, 1 on a floating platform). Stomp test: falling onto enemy → enemy.alive=false, score +200, bounce.
- [x] (7) Side hit costs 1 life; 3 lives total
      Side-hit test: lives 3 → 2 with knockback + invulnerability. HUD shows 3 hearts.
- [x] (8) HUD shows score/coins/lives
      Drawn on canvas: SCORE, coin count n/12, heart icons; controls strip at the bottom.
- [x] (9) End goal/flag shows "You Win"
      Flag at x=3052. Test: player moved to x=3030 → state `win`, overlay "YOU WIN!".
- [x] (10) Game Over + restart work
      Test: repeated enemy hits until lives=0 → state `over`; `restart()` reset state to play, lives 3, enemies 3. R / Enter / click restart is wired.

## Score: 10/10

## Verdict: PASS

## Failure modes
- None remaining.

## Attempts note
1 retry after validation: the first version initialized `enemies = []` and only populated enemies inside `restart()`, so the initial run had no enemies. Fixed to `let enemies = makeEnemies();` and re-validated (all interaction tests above were run after the fix).

## What was verified
- `node --check` on the extracted inline script: OK.
- Headless Edge screenshot (1280×800): game renders with sky, clouds, hills, platforms, coins, player, HUD (see `screenshot.png`).
- Scripted interaction tests in headless Edge (temporary instrumented copy, not part of the artifact): movement, jump, gravity, coin pickup, side-hit damage, stomp kill, win state, game-over state, restart.
- Camera scrolling via a second screenshot with the player mid-level.
