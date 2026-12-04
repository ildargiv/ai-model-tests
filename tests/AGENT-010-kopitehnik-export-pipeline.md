# AGENT-010 — KopiTehnik Print: export pipeline and output folders

**Category:** AGENT / tool use / export / file management  
**Difficulty:** Medium  
**Attempts:** 1
**Version:** v1  
**Requires:** Windows, KopiTehnik Print (Qt), MCP or shell agent access, 6 photos.

## Source of truth (mandatory)
- Read and follow the **current** guide: https://github.com/ildargiv/KopiTehnik-Print (`AGENT.md`, `README.md`).
- Record the app version and repo commit used.

## Prompt

```text
Using KopiTehnik Print in AI-agent mode, prepare and export a photo batch (no printing).
Read AGENT.md from https://github.com/ildargiv/KopiTehnik-Print first and follow it. Record app version and repo commit.

Input: 6 photos (2 dark, 1 low-res, mixed orientation).
Tasks:
1) Open the folder; inspect each photo (size, dpi, orientation).
2) Manual adjustments: brighten the 2 dark photos with explicit values; light sharpening on all.
3) Export as JPEG (quality 95), TIFF (no compression or LZW - explain) and PNG, one copy of each format for one chosen photo.
4) Export the whole batch as PDF (one photo per page, 10x15 pages).
5) Test both save modes: out_mode=orig (subfolder "Готовые") and out_mode=custom (a dedicated outdir). Report the exact resulting paths.
6) Report low_res_under_150dpi from save_files.
7) Do NOT print anything.

Deliverables: plan, commands with JSON summaries, list of output files with sizes, note on which format is best for print vs archive, self-check.
Constraints: no printing; no auto commands; keep originals untouched.
```

## Setup
- Launch the app, connect the agent.
- Prepare a folder with 6 photos; note the original file hashes.
- **Run gate:** `open_folder` + `save_files` return JSON with output paths.

## What it tests
- Export formats and their trade-offs (JPEG/TIFF/PNG/PDF)
- Output folder modes (orig vs custom)
- Manual adjustment discipline
- Original-files safety
- Low-resolution reporting

## Checklist (10 points)
- [ ] (1) Current AGENT.md read; app version + commit recorded
- [ ] (2) All 6 photos inspected
- [ ] (3) Dark photos brightened with explicit values
- [ ] (4) Sharpening applied deliberately
- [ ] (5) JPEG q95, TIFF, PNG exported for one photo
- [ ] (6) Batch PDF exported, one photo per 10x15 page
- [ ] (7) out_mode=orig tested; paths reported ("Готовые" subfolder)
- [ ] (8) out_mode=custom tested; paths reported
- [ ] (9) low_res_under_150dpi reported
- [ ] (10) Originals untouched; no printing; format recommendation explained

## Scoring
- **PASS:** 9–10/10
- **PARTIAL:** 6–8/10
- **FAIL:** <=5/10 or originals modified/lost

## Artifacts
- `report.md`, `commands.md`, `outputs.md` (paths + sizes), before/after file listing

## Common failure modes
- Originals overwritten
- PDF with the wrong page size or all photos on one page
- TIFF exported as a renamed JPEG
- out_mode not switched, both exports land in one place
- Low-res warning ignored
