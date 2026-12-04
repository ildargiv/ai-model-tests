# GAME-004 — Astro Jumper

**Category:** GAME / browser / single HTML file  
**Difficulty:** Medium  
**Attempts:** 1
**Version:** v1  

## Prompt

```text
Create a single-file HTML game (one .html file, no external assets, no libraries): a vertical "Doodle Jump" style game called Astro Jumper.
Requirements:
1) The player character jumps upward automatically when landing on platforms. Player controls left/right movement (Arrow keys or A/D).
2) The camera scrolls upward as the player climbs. Platforms below the screen disappear.
3) At least 4 platform types: normal, moving horizontally, breakable (breaks after one landing), spring platform (gives higher jump).
4) Score is based on max height reached. Show current score and best score (best stored in localStorage).
5) If the player falls below the bottom of the screen, game ends with "Game Over" and restart option.
6) Generate platforms procedurally so the game can continue upward.
7) Include at least 1 collectible star item that gives bonus points.
8) Space-themed visuals (stars background, astronaut/alien character) drawn with code.
9) Show controls and game title on start screen; start on key press.
10) Runs by opening the HTML file in a browser.
Return the complete HTML file.
```

## Setup
- Open the HTML file in a browser. Test jump, platform types, scrolling, score/best score, game over/restart.
- **Run gate:** Opens and is playable in browser (jump/movement works).

## What it tests
- Procedural generation
- Vertical scrolling/camera
- Different platform behaviors
- localStorage persistence for best score
- Playability and completeness

## Checklist (10 points)
- [ ] (1) Single HTML file, no deps, runs
- [ ] (2) Auto-jump on landing; left/right control works
- [ ] (3) Camera scrolls upward
- [ ] (4) 4 platform types: normal, moving, breakable, spring
- [ ] (5) Procedural platform generation (can continue upward)
- [ ] (6) Score by max height + best score in localStorage
- [ ] (7) Falling below screen = Game Over + restart
- [ ] (8) Collectible star bonus exists
- [ ] (9) Start screen with title/controls
- [ ] (10) Space visual style is readable

## Scoring
- **PASS:** 9–10/10
- **PARTIAL:** 6–8/10
- **FAIL:** <=5/10

## Common failure modes
- File does not run
- No upward scrolling/camera
- Platform types missing or indistinguishable
- Procedural generation stops/breaks
- localStorage best score missing/broken
