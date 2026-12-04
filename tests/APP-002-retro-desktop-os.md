# APP-002 — Retro desktop OS (single HTML file)

**Category:** APP / browser / unusual UI simulation  
**Difficulty:** High  
**Attempts:** 1
**Version:** v1  

## Prompt

```text
Create a single-file HTML app (one .html file, no external assets, no libraries) that simulates a tiny retro desktop OS.

Requirements:
1) Boot screen that appears for ~2 seconds, then switches to desktop.
2) Desktop has a wallpaper, a top menu bar (or taskbar), and a clock showing real current time (updates every second).
3) At least 4 desktop icons: "Notes", "Calculator", "About", "Trash".
4) Double-clicking an icon opens a window. Windows must be draggable by title bar.
5) Each window has: title bar, close button, minimize button (minimize hides window; can be restored from taskbar/menu).
6) Notes app: editable text area; content saved to localStorage.
7) Calculator app: working basic calculator (+ - * /, decimal, clear, equals).
8) About app: shows system name "MiniOS 1.0" and a short fake system info block.
9) Trash app: shows "Trash is empty" and a "Empty Trash" button (disabled state is fine).
10) Visual style should feel retro (e.g. 90s/early 2000s), coherent, and usable.
11) Runs by opening the HTML file in a browser.
Return the complete HTML file.
```

## Setup
- Open the HTML file in a browser. Test boot, icons, windows drag/minimize/restore, apps, clock, localStorage.
- **Run gate:** Opens in browser and desktop appears after boot.

## What it tests
- Unusual multi-component UI in one file
- State management (windows, minimize/restore, persistence)
- Draggable interaction
- Multiple mini-apps inside one app
- Polish/consistency

## Checklist (12 points)
- [ ] (1) Single HTML file, no deps, runs
- [ ] (2) Boot screen appears then transitions to desktop
- [ ] (3) Desktop with wallpaper + menu/taskbar + live clock
- [ ] (4) 4 icons present: Notes, Calculator, About, Trash
- [ ] (5) Double-click opens windows
- [ ] (6) Windows draggable by title bar
- [ ] (7) Window close + minimize work; restore from taskbar/menu works
- [ ] (8) Notes has editable text area saved to localStorage
- [ ] (9) Calculator works for basic operations
- [ ] (10) About shows "MiniOS 1.0" and fake system info
- [ ] (11) Trash shows "Trash is empty" and Empty Trash button
- [ ] (12) Retro style is coherent and usable

## Scoring
- **PASS:** 11–12/12
- **PARTIAL:** 8–10/12
- **FAIL:** <=7/12

## Common failure modes
- File does not run
- Windows not draggable or cannot restore
- Notes not persisted to localStorage
- Calculator broken
- Boot/clock/icons missing
- UI unusable/confusing
