# GAME-003 — Neon Arkanoid

Artifact: `arkanoid-neon.html` (single self-contained HTML file, canvas 900×620, no external deps).

## Checklist (10 points)

- [x] (1) Single HTML file, no deps, runs
      One file, inline CSS/JS. `node --check` OK; headless Edge renders the neon field without console-blocking errors.
- [x] (2) Paddle controlled by mouse and arrow keys
      ArrowLeft moved the paddle (verified). Synthetic mousemove at 25% width → paddle.x = 163.8 (expected ~165). Space also used for launch/pause.
- [x] (3) Ball bounces off walls/paddle/bricks
      Wall and paddle reflections implement position clamp + velocity flip; brick collisions compute the smaller penetration axis and flip the matching velocity component. Launch verified (vx 1.81, vy -4.87).
- [x] (4) Bounce angle depends on paddle hit position
      Reflection uses `rel = (ball.x - paddleCenter) / halfWidth` mapped to ±60°: `vx = speed·sin(angle)`, `vy = -speed·cos(angle)`.
- [x] (5) >=50 bricks, 3 types: normal, strong (2 hits), unbreakable
      Runtime count: 50 bricks = 28 normal + 20 strong + 2 unbreakable (5 rows × 10 columns).
- [x] (6) Strong brick changes appearance after 1 hit
      Strong brick hp 2 → 1 verified via hitBrick, and its colour changes from hot pink to pale pink plus a crack overlay is drawn at hp 1.
- [x] (7) Score/lives/HUD shown; 3 lives
      HUD shows SCORE, BRICKS remaining and LIVES bars. loseLife verified 3 → 2.
- [x] (8) Speed increases slightly every 10 brick hits
      `speed = min(2×base, base × (1 + floor(hits/10) × 0.06))`; verified 5.20 → 5.51 after 10 hits.
- [x] (9) Start/Pause (Space) and Restart (R) work
      Space launches/pauses/resumes (state verified running → paused → running); R resets the board (lives 3, 50 bricks).
- [x] (10) Win/Game Over screens correct
      Draining all breakable bricks → state `win`; losing 3 balls → state `over`; both draw the corresponding overlay.

## Score: 10/10

## Verdict: PASS

## Failure modes
- None observed.

## Attempts note
Single generation pass. One pre-validation cleanup of the unbreakable-brick hatch drawing (now clipped to the rounded rect); no retry after validation.

## What was verified
- `node --check` on the extracted inline script: OK.
- Headless Edge screenshot (`screenshot.png`): neon grid, bricks of all 3 types, glowing paddle, ball, HUD.
- Scripted interaction tests in headless Edge (temporary instrumented copy): brick counts/types, paddle via arrows and mouse, launch, pause/resume, strong brick two-hit lifecycle, unbreakable immunity, speed increase, life loss, game over, R restart, win.
