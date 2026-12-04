# GAME-001 — Mini platformer in Mario style

**Category:** GAME / browser / single HTML file  
**Difficulty:** High  
**Attempts:** 1
**Version:** v1  

## Prompt

```text
Create a single-file HTML game (one .html file, no external assets, no libraries) inspired by classic Mario platformers.
Requirements:
1) Canvas or DOM-based side-scroller level that is wider than the screen (camera follows player).
2) Player can move left/right and jump. Gravity applies. Player cannot fall through platforms.
3) At least 8 platforms at different heights, 10 collectible coins, and 3 enemies that patrol.
4) Touching an enemy from the side costs 1 life (player has 3 lives). Jumping on an enemy defeats it.
5) HUD shows score, coins collected, and lives.
6) A flag/goal at the end of the level. Reaching it shows a "You Win" screen.
7) Losing all lives shows "Game Over" and a restart button/keyboard restart.
8) Controls: Arrow keys or WASD + Space to jump. Show controls on screen.
9) Simple but coherent visuals (sky, ground, platforms, player, enemies, coins, flag) drawn with code.
10) Runs by opening the HTML file in a browser.
Return the complete HTML file.
```

## Setup
- Open the HTML file in a browser. Test movement, jump, collisions, enemies, win/lose, restart.
- **Run gate:** Opens and is playable in browser (basic movement + gravity).

## What it tests
- Working single-file code generation
- Physics (gravity, collisions, jump)
- Game loop and state (lives, score, win/lose)
- Camera/scrolling
- Completeness: actually playable

## Checklist (10 points)
- [ ] (1) Single HTML file, no external deps, runs in browser
- [ ] (2) Player moves left/right and jumps; gravity works
- [ ] (3) Level is wider than screen; camera follows player
- [ ] (4) >=8 platforms at different heights; collisions work
- [ ] (5) >=10 coins collectible; score updates
- [ ] (6) >=3 patrolling enemies; jumping on enemy defeats it
- [ ] (7) Side hit costs 1 life; 3 lives total
- [ ] (8) HUD shows score/coins/lives
- [ ] (9) End goal/flag shows "You Win"
- [ ] (10) Game Over + restart work

## Scoring
- **PASS:** 9–10/10
- **PARTIAL:** 6–8/10 (runs but some mechanics broken)
- **FAIL:** <=5/10 or not runnable/playable

## Common failure modes
- File does not run / console errors block game
- Player falls through platforms or cannot jump
- No camera/scrolling
- Enemies/coins/collision logic broken
- No win/lose/restart state
