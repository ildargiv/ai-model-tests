# AGENT-006 - KopiTehnik Print: the home/office print desk

**Model:** SubQ Savant 1.4 Free (opencode) - **Date:** 2026-12-05 - **Attempts:** 1 full run

**Source of truth:** `C:\Программы\KopiTehnik-Print` (repo commit `ba94a13`), `AGENT.md` read via the local checkout (the installed build is KopiTehnik Print **1.2**). Document/PDF work used the KopiTehnik Converter MCP (3.5.2) because the shell agent build has no `doc_*` commands.

## 1) Plan (from AGENT.md's typical scenario)
`open_folder` → inspect/analyse → `set_format` → deliberate `set_crop` / `set_adjust` → print options (paper, margins, layout) → `plan_print` → `render_sheet` → `preflight` → `print` (dry run) → status. Invoice: `pdf_info` / `pdf_get_text` → `print_files` (dry run, A4, 1 copy).

## 2) Commands run (full JSON in `commands.log.jsonl`, summary in `commands.md`)
- `open_folder` → 8 photos loaded.
- `analyze_photos` → per-photo luma, clipping, saturation, sharpness, skin share.
- `photo_info` → image size, orientation, effective dpi, frame geometry.
- `set_format 10x15` → 102x152 mm.
- `set_crop` x3 (face photos) → frames fully inside the photo (`outside_pct = 0`), faces inside.
- `set_adjust` (dark photo) → bright +45, shadows +35, contrast +10, gamma 1.15.
- `set_copies` → 2 copies of the best photo (03-portrait, highest sharpness 34.5), others 1.
- `select_printer` → EPSON Stylus Photo 1410 Series (копия 1).
- `set_print_options` → paper A4, layout multi, gap 0, margins 0.
- `plan_print` → 4 sheets for 9 prints (4+4+1), fill 58.7 %, no warnings.
- `render_sheet` → `sheet_preview.png` (827x1169, A4).
- `preflight` → ready=false, one error: `07-tiny-lowres.jpg` 53 dpi.
- `print dry_run=true allow_low_res=true` → ok, 4 sheets, one warning (the 53 dpi photo).
- `pdf_info` (invoice) → 1 page, 210x297 mm, image-only PDF.
- `print_files` dry run (invoice, A4, 1 copy) → 1 sheet, no errors, nothing sent.

## 3) Photo preparation
| photo | px | orient | eff. dpi | decision |
|---|---|---|---|---|
| 01-living-room | 1600x1200 | landscape | 214 | crop cx .60 cy .38 s .80 (face in frame) |
| 02-garden | 1600x1200 | landscape | 267 | full frame |
| 03-portrait | 1200x1600 | portrait | 201 | crop cx .34 cy .38 s .75, **2 copies** (sharpest) |
| 04-kitchen-dark | 1600x1200 | landscape | 227 | crop cx .57 s .85 + manual exposure fix |
| 05-street | 1600x1200 | landscape | 267 | full frame |
| 06-cat | 1200x1600 | portrait | 267 | full frame |
| 07-tiny-lowres | 320x240 | landscape | **53** | below 150 dpi -> flagged; excluded from a real print (the shell build cannot set copies=0 - it clamps to 1 - so the dry run ran with `allow_low_res=true` and the warning is reported) |
| 08-table | 1600x1200 | landscape | 267 | full frame |

## 4) Layout
- 10x15 photos, 9 prints (8 photos + 1 extra copy of 03), 4 per A4 sheet -> 4 sheets.
- Why A4: 4 x 10x15 = 20x30 cm cannot fit on a 10x15 sheet. With the sheet set to 10x15 only one 10x15 photo fits (the app then plans 9 sheets). A4 with zero gap fits exactly 2x2 = 4 per sheet. This is reported as an interpretation, not hidden.
- Borderless: margins set to 0; the selected Epson driver still reports a 3 mm hardware margin, so true borderless depends on the printer's borderless paper setting (a driver option outside the agent API).

## 5) Document
`invoice.pdf`: 1 page, A4, 1 copy, dry-run via the converter (the shell agent has no document mode). `pdf_get_text` returned no text - the PDF is image-only (made from a rendered page), which is normal for a scanned invoice.

## 6) Pre-flight warnings
1. **ERROR** `low_resolution_critical`: 07-tiny-lowres.jpg 53 dpi (< 100). Addressed: reported to the customer; the photo should be skipped for a real print. The dry run used `allow_low_res=true` only to exercise the print path; no ink was used.
2. Info: the Epson driver hardware margin (3 mm) means borderless is not guaranteed.

## 7) Print
Dry run only (`dry_run=true`). No real job was sent, by the agent or the converter. The print reply: 4 sheets, printer EPSON Stylus Photo 1410 Series (копия 1).

## 8) Print counter
- Before: no jobs from this session (status.jobs empty; the shell build has no `print_stats`).
- Planned/after dry run: photo sheets **4**, document sheets **1** (dry run sends nothing, so the spooler counter stays 0).
- 07-tiny is included in the 4 sheets only because the build cannot exclude a single photo.

## 9) Self-check
- Manual: crops (explicit cx/cy/scale), exposure numbers, copies, paper and margins.
- Automatic: none - no auto_crop, no auto_adjust, no smart frame.
- Skipped: the 53 dpi photo should be skipped in a real print; document printing from the shell agent is unavailable (done via the converter).
- A human should confirm before real printing: the 53 dpi exclusion and the borderless capability of the printer.
