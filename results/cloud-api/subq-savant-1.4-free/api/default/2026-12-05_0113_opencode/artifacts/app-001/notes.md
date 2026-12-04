# APP-001 — Single-file Pomodoro timer

Artifact: `pomodoro-timer.html` (single self-contained HTML file, inline CSS/JS, no external deps).

## Checklist (10 points)

- [x] (1) Single HTML file, no external deps, runs in browser
      One file, inline CSS/JS. `node --check` OK; headless Edge renders the full UI without console-blocking errors.
- [x] (2) Presets work: 25/5/15
      Clicking Break · 5 → 05:00, Long break · 15 → 15:00, Focus · 25 → 25:00 (verified).
- [x] (3) Custom minutes input (1-120) + Set works
      Input 99 → 99:00. Input 500 → clamped to 120:00 (verified). Input is also clamped to 1 on the low end.
- [x] (4) Start/Pause/Reset work correctly
      Start → running; button becomes Pause; R reset restores the full duration and stops (verified).
- [x] (5) Countdown displays MM:SS accurately
      Counts down from 25:00 using an end-timestamp (no interval drift), `Math.ceil` to whole seconds (verified 1499 s remaining after ~1.2 s).
- [x] (6) Circular progress indicator reflects remaining time
      SVG ring with `stroke-dashoffset = circumference × (1 - remaining/total)`; offset changed while running (verified).
- [x] (7) Tab title updates with remaining time
      `document.title = "MM:SS - Pomodoro"` on every render (verified "24:59 - Pomodoro" while running).
- [x] (8) At zero: visible "Time's up!" state
      Banner overlay shown, ring label switches to "Time's up!", title set (verified after the countdown hit 0).
- [x] (9) At zero: beep plays via WebAudio (no external file)
      `beep()` builds three sine oscillators with gain envelopes in an AudioContext (created lazily on finish). Ran in headless Edge without exception; actual audible output could not be checked in a headless environment.
- [x] (10) Space start/pause and R reset shortcuts work
      Space toggled paused → resumed, R reset (verified via dispatched key events). Shortcuts are ignored while typing in the minutes input.

## Score: 10/10

## Verdict: PASS

## Failure modes
- None observed.

## Attempts note
Single generation pass, no retries needed.

## What was verified
- `node --check` on the extracted inline script: OK.
- Headless Edge screenshot (`screenshot.png`): ring, 25:00, presets, controls, custom input, hint.
- Scripted interaction test in headless Edge (temporary instrumented copy): presets, custom input + clamping, start/pause/resume/reset, countdown, title updates, ring progress change, zero state + banner, Space/R shortcuts.
