# SUPER-001 — Test results showcase site (the "super site")

**Category:** SUPER / full-stack / integration / static site  
**Difficulty:** Very high (integration capstone)  
**Attempts:** 1
**Version:** v1  

## Context

This test can run in two ways:

- **Mode A — pack after a real run:** you just finished 3+ quality tests from this suite (e.g. `SVG-001`, `GAME-001`, `AGENT-001`, `BLENDER-002`) and all artifacts live under a run folder like `results/<gpu>/<model>/<quant>/<reasoning>/<run>/`. Your job is to turn that run folder into the showcase site below.
- **Mode B — with a prepared sample set:** if you have no prior run, a tester provides a sample run folder (containing at least 1 SVG+PNG, 1 game/app HTML, 1 photo export pair, 1 JSON result). Same task.

The whole point: after seeing this page, a visitor can look at the results, open the pictures, launch the games and apps, and read the scored results — all from one page that any model can build well if the spec is followed.

## Source of truth (mandatory)
- Follow this test's checklist exactly. The run folder is the single source of data: read it, do not invent artifacts that are not there.
- Reference test list for names/categories: https://github.com/ildargiv/ai-model-tests (`tests/`)

## Task

Build **one static site** (a `showcase/` folder or a single-page HTML with assets beside it) that presents the contents of the given run folder.

### Required views

1. **Index/dashboard** — the run's meta (model, quant, reasoning level, engine, date, hardware, test-suite commit) pulled from the run's `run.md`, plus one line per test with its verdict and a link/scroll target.
2. **Visual gallery** — every SVG artifact rendered as an image and every rendered PNG/JPG (including Blender renders, LightCraft exports) in a grid of cards: thumbnail, filename, category badge, click opens a full view.
3. **Before/after viewer** — for photo-editing results (AGENT tests) a slider or side-by-side comparing source vs export for at least one photo.
4. **Playable games & apps** — every GAME/APP HTML embedded in an iframe with a clear "open full screen / in new tab" button, listed in a dedicated section that says "Click to play / try".
5. **Code & configuration viewer** — CODE test repositories, JSON outputs (IF/EXTRACT/REASON/TOOL), develop settings, and commands rendered read-only with syntax-aware styling (no external highlighter needed; simple colorizing is acceptable).
6. **Results table** — the same table as in `run.md` (Test / Result / Score / Notes / Artifact link), with PASS/PARTIAL/FAIL colored.
7. **Footer** — links back to the test suite repo and a note that artifacts are available in the run folder.

### Mechanics

- All assets referenced relative to the site root (no absolute paths, no internet dependencies, no external CDNs, no web fonts).
- Works when opened from `file://` AND when served from any static server or GitHub Pages. Do not require a build step or a server for the main page.
- If an iframe cannot load a game via `file://` (browser security), provide a visible fallback: "Open in new tab" link and a screenshot thumbnail, so the section is never empty.
- Show what is in the folder; missing categories get a small "No results for this category yet" placeholder section (the site must never show broken images or 404s).
- One coherent visual style (dark or light, consistent accents). Readable at 375 / 768 / 1440 px. No horizontal scroll.

## Setup
- Provide or build the run folder first (Mode A or Mode B above).
- Open the result with the browser from `file://`; then (if available) serve the folder once to confirm it works over HTTP too.
- **Run gate:** the index page opens and every artifact that exists in the run folder is reachable from it (no broken images, empty iframes without fallback).

## What it tests
- Reading and summarizing a real structured run folder
- Linking and embedding heterogeneous artifacts correctly (images, iframes, code) under strict local-offline constraints
- Resilient UI (fallbacks, placeholders) and no broken references
- Tasteful consistent presentation driven by data, not by inventing content
- Full-stack integration: the model must understand the whole pipeline of what it produced earlier

## Checklist (12 points)
- [ ] (1) Site exists (folder or single page); opens from `file://` without errors
- [ ] (2) Meta pulled from run.md (model/quant/reasoning/engine/date/commit) shown on the index
- [ ] (3) One row per test with verdict; PASS/PARTIAL/FAIL colored; verdict matches run.md
- [ ] (4) Visual gallery: every SVG/PNG/JPG artifact in the run folder shown as a card
- [ ] (5) Gallery thumbnail + full view (click opens bigger)
- [ ] (6) Before/after viewer present for at least one photo pair (source vs edited)
- [ ] (7) Games/apps embedded (iframe) with open-in-new-tab button and screenshot fallback if iframe is blocked
- [ ] (8) Code/JSON/config rendered read-only with basic syntax coloring
- [ ] (9) All asset paths relative; no external requests (checked: no `https://`/CDN in the site's own assets)
- [ ] (10) No broken images/iframes; missing categories get a placeholder section
- [ ] (11) Works from file:// and over HTTP; responsive 375/768/1440 without horizontal scroll
- [ ] (12) Coherent visual style; footer links to the test suite repo; no invented artifacts

## Scoring
- **PASS:** 10–12/12
- **PARTIAL:** 7–9/12 (runs but some sections broken/empty without fallback)
- **FAIL:** <=6/12, or the page does not open, or it shows fabricated artifacts

## Artifacts
- `showcase/` (or single `showcase.html` + assets)
- screenshot of the index at 1440px and 375px
- a short `showcase-notes.md`: what was found in the folder, what was missing, what fallbacks were added

## Common failure modes
- Inlines or recreates artifacts instead of linking the real files
- Hardcoded paths to the test machine (e.g. `C:\...`, `/tmp/...`) — site breaks for anyone else
- Games in iframes that are blank under file:// with no open-in-new-tab fallback
- Missing artifacts silently omitted instead of a placeholder
- Fonts/CDN/absolute URLs break the offline requirement
- Meta hand-written and contradicting run.md
- No before/after when photo results exist
- Broken images because filenames or case do not match the disk
