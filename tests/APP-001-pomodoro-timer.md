# APP-001 — Single-file Pomodoro timer

**Category:** APP / browser / single HTML file  
**Difficulty:** Medium  
**Attempts:** 1
**Version:** v1  

## Prompt

```text
Create a single-file HTML app (one .html file, no external assets, no libraries): a Pomodoro timer.

Requirements:
1) Preset buttons: 25 min (Focus), 5 min (Break), 15 min (Long break).
2) Custom minutes input (1-120) and a Set button.
3) Start, Pause, Reset controls.
4) Large visible countdown (MM:SS).
5) Circular progress indicator that reflects remaining time.
6) Browser tab title updates with remaining time while timer is running/paused (e.g. "24:59 - Pomodoro").
7) When timer reaches zero: show a visible "Time's up!" state and play a short beep using WebAudio (no external audio file).
8) Keyboard shortcuts: Space = start/pause, R = reset.
9) Clean, readable layout that works on desktop and mobile widths.
10) Runs by opening the HTML file in a browser.
Return the complete HTML file.
```

## Setup
- Open the HTML file in a browser. Test presets, custom input, start/pause/reset, title, beep, shortcuts.
- **Run gate:** Opens in browser and timer can start/count down.

## What it tests
- Practical single-file app generation (non-game)
- Timer/state logic
- DOM updates (countdown, title, progress)
- WebAudio API usage
- Keyboard shortcuts and input handling

## Checklist (10 points)
- [ ] (1) Single HTML file, no external deps, runs in browser
- [ ] (2) Presets work: 25/5/15
- [ ] (3) Custom minutes input (1-120) + Set works
- [ ] (4) Start/Pause/Reset work correctly
- [ ] (5) Countdown displays MM:SS accurately
- [ ] (6) Circular progress indicator reflects remaining time
- [ ] (7) Tab title updates with remaining time
- [ ] (8) At zero: visible "Time's up!" state
- [ ] (9) At zero: beep plays via WebAudio (no external file)
- [ ] (10) Space start/pause and R reset shortcuts work

## Scoring
- **PASS:** 9–10/10
- **PARTIAL:** 6–8/10
- **FAIL:** <=5/10 or not runnable

## Common failure modes
- File does not run
- Timer drift/broken start-pause-reset
- No progress indicator or wrong state
- Tab title not updated
- WebAudio beep missing/broken
- Keyboard shortcuts missing
