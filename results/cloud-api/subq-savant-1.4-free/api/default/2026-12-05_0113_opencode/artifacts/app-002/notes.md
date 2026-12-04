# APP-002 — Retro desktop OS

Artifact: `retro-desktop-os.html` (single self-contained HTML file, inline CSS/JS, no external deps).

## Checklist (12 points)

- [x] (1) Single HTML file, no deps, runs
      One file, inline CSS/JS. `node --check` OK; headless Edge renders the desktop without console-blocking errors.
- [x] (2) Boot screen appears then transitions to desktop
      Black boot screen with logo and animated progress bar for 2 s (`BOOT_MS = 2000`), then fades out. Verified the boot element is gone afterwards.
- [x] (3) Desktop with wallpaper + menu/taskbar + live clock
      Gradient "teal" wallpaper with grid and MiniOS watermark; bottom taskbar with Start button, task buttons and clock; clock shows HH:MM:SS and ticks every second (verified format and that it changes).
- [x] (4) 4 icons present: Notes, Calculator, About, Trash
      Four SVG icons verified in the DOM, plus matching Start-menu entries.
- [x] (5) Double-click opens windows
      Double-clicking the Notes icon created its window (verified); Start-menu items open the same apps.
- [x] (6) Windows draggable by title bar
      Dragging the Notes title bar moved the window left 120px → 180px (verified with synthetic mouse events).
- [x] (7) Window close + minimize work; restore from taskbar/menu works
      Minimize hides the window (verified), clicking its taskbar button restores it (verified), close removes window and task button (verified).
- [x] (8) Notes has editable text area saved to localStorage
      Typing saves to `localStorage['miniOS.notes']` (debounced). Verified the stored value equals the typed text.
- [x] (9) Calculator works for basic operations
      12 + 3 = 15, 9 × 8 = 72, 1.5 + 2.25 = 3.75, 7 ÷ 0 = Error (verified). Has + − × ÷, decimal, C, backspace, % and equals.
- [x] (10) About shows "MiniOS 1.0" and fake system info
      Shows "MiniOS 1.0", build, CPU, 8 MB RAM, VGA display, storage, date, license (verified text content).
- [x] (11) Trash shows "Trash is empty" and Empty Trash button
      Verified text and that the button is present in the disabled state.
- [x] (12) Retro style is coherent and usable
      Win9x-style bevels, Tahoma, taskbar/Start menu, cascading windows, title-bar focus colors.

## Score: 12/12

## Verdict: PASS

## Failure modes
- None remaining.

## Attempts note
1 retry after validation: the first version had a JS syntax error (an extra `}` closing the Trash `createWindow` call) and the calculator init was missing its `#calcGrid` lookup. Both fixed, `node --check` passed, and every check above was re-run after the fix.

## What was verified
- `node --check` on the extracted inline script: OK.
- Headless Edge screenshots: desktop after boot (`screenshot.png`) and desktop with Notes/Calculator/About windows open (`screenshot-windows-open.png`).
- Scripted interaction test in headless Edge (temporary instrumented copy): boot transition, icons, clock, double-click window open, Notes localStorage, calculator operations, About content, Trash content, minimize/restore, drag, close, Start menu, clock ticking.
