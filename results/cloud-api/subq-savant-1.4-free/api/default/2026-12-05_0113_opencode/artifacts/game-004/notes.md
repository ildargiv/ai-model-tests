# GAME-004 — Astro Jumper

Artifact: `astro-jumper.html` (single self-contained HTML file, canvas 540×780, no external deps).

## Checklist (10 points)

- [x] (1) Single HTML file, no deps, runs
      One file, inline CSS/JS. `node --check` OK; headless Edge renders the start screen without console-blocking errors.
- [x] (2) Auto-jump on landing; left/right control works
      Landing sets `vy = JUMP` automatically (verified: vy negative after touching a platform); ArrowRight moved the player right. Horizontal wrap-around at screen edges.
- [x] (3) Camera scrolls upward
      Camera follows when the player rises above 40% of the screen, only upward. Verified camY moved from 0 to -1142 after climbing.
- [x] (4) 4 platform types: normal, moving, breakable, spring
      Runtime counts: normal 13, moving 6, breakable 3, spring 2 (plus star-carrying platforms). Types are colour-coded and decorated (spring coil, crack lines, moving arrows).
- [x] (5) Procedural platform generation (can continue upward)
      Platforms are spawned procedurally with random gaps and recycled above the view as the camera rises; 10 platforms existed above the visible area at the highest camera position checked.
- [x] (6) Score by max height + best score in localStorage
      Score = floor(maxClimb/10). Best score saved to localStorage on game over and loaded on startup (verified: after game over best=249; a fresh page load in the same profile read back 249).
- [x] (7) Falling below screen = Game Over + restart
      Verified: moving the player below the view set state `over`; Space restarted into `play`.
- [x] (8) Collectible star bonus exists
      Star items float above some platforms; collecting one added 150 to the climb bonus (verified `starBonus=true`).
- [x] (9) Start screen with title/controls
      Start screen shows ASTRO JUMPER, controls, legend for platform colours and star info; starts on Space/Enter/click.
- [x] (10) Space visual style is readable
      Night-sky gradient, parallax twinkling stars, nebula blobs, astronaut with helmet/visor/thruster, rounded glowing platforms.

## Score: 10/10

## Verdict: PASS

## Failure modes
- None observed.

## Attempts note
Single generation pass, no retries needed.

## What was verified
- `node --check` on the extracted inline script: OK.
- Headless Edge screenshot (`screenshot.png`): start screen.
- Scripted interaction tests in headless Edge (temporary instrumented copy): start key, movement, auto-jump, platform type counts, spring boost, breakable destruction, camera scroll, procedural platforms above view, score, star bonus, game over, restart.
- localStorage persistence of the best score across page loads in the same browser profile.
