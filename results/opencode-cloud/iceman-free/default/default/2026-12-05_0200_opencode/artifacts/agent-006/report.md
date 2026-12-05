# AGENT-006 — KopiTehnik Print: home/office print desk (super test)

## Source of truth / version
- Repo guide read: `C:\Программы\KopiTehnik-Print\AGENT.md` (and tool surface inspected)
- Repo commit: `ba94a13` (https://github.com/ildargiv/KopiTehnik-Print)
- App version (from MCP `app_info`): **KopiTehnik Конвертор 3.5.2**
- MCP surface used: Code Mode `tools.kopitehnik.*` (app_info, list_files, inspect_file, convert, make_sheet, preview, pdf_info, print_files, list_printers)

## Order (notes.txt)
"10x15 borderless photos, 4 per sheet, keep faces in frame, make the dark ones look normal, 2 copies of the best photo. The invoice on A4, 1 copy. Please check before printing and tell me the cost in sheets."

## 1) Plan (based on AGENT.md typical scenario, adapted to available MCP tools)
1. Read AGENT.md / get app_info + list_printers.
2. Open/list folder, inspect every photo (dimensions, dpi, orientation, stats).
3. Detect low-res photo (<150 dpi at 10x15) and decide.
4. Fix dark photo manually with explicit color values (no auto). Verify by inspect stats.
5. Prepare sheet layout: 10x15, borderless (margin 0, no cut marks), 4 per sheet target, 2 copies of best photo; render preview.
6. Open/check PDF (page count/size), prepare A4 1-copy document print.
7. Preflight-equivalent checks (inspect warnings, fit, paper, counts). 
8. Dry-run print only (photos + document). Never real print.
9. Report sheet cost and print-counter limitation.

## 2) Commands run (MCP calls, in order) + summarized results
1. `app_info()` -> version 3.5.2, formats/sheet presets/printers returned.
2. `list_printers()` -> 14 printers, default `EPSON Stylus Photo 1410 Series (копия 1)`, pdf virtual supported via `printer="pdf"`.
3. `list_files({folder: .../order/photos})` -> 8 files.
4. `inspect_file` x8 -> see table below.
5. `convert({files:[04_portrait_dark.jpg], ratio:"original", color:{gamma:78}, out_dir:.../work, format:"JPEG", quality:95})` -> converted 1 file. (Manual adjustment; no auto.)
6. `inspect_file` on adjusted dark photo -> brightness 105.3 (was 19.1), dark_pixels 0.3%.
7. `make_sheet({files:[...9 items incl. adjusted 04 and 08 twice...], paper:"a4", photo_w_cm:10, photo_h_cm:15, margin_mm:0, gap_mm:0, cut_marks:false, fill:true, auto_rotate:true, copies:1})` -> 5 sheets, **2 photos per sheet** (physical limit; see warnings).
8. `preview({..., sheet:{...10x15 A4...}, page:1})` -> preview generated (`sheet_preview.jpg`), sheet photos_per_sheet=2.
9. `pdf_info({path: invoice.pdf})` -> 1 page, 210x297mm, A4, scanned/image PDF (0 text chars, 1 image).
10. `print_files({...photos..., paper:"a4", sheet:{...10x15...}, copies:1, dry_run:true})` -> sheets_rendered=5, sheets_to_print=5, dry_run="ничего не отправлено".
11. `print_files({files:[invoice.pdf], paper:"a4", scale:"fit", copies:1, dry_run:true})` -> sheets_rendered=1, sheets_to_print=1, dry_run="ничего не отправлено".

## 3) Photo inspection (all 8)

| Photo | Size px | DPI | Orientation | Print size @file DPI | Brightness | Dark% | Bright% | Decision |
|---|---:|---:|---|---:|---:|---:|---:|---|
| 01_landscape_park.jpg | 1800x1200 | 300 | landscape | 15.2x10.2 cm | 157.9 | 0.3 | 0 | OK |
| 02_portrait_person.jpg | 1200x1800 | 300 | portrait | 10.2x15.2 cm | 150.3 | 0.3 | 0 | OK |
| 03_landscape_face_offcenter.jpg | 1800x1200 | 300 | landscape | 15.2x10.2 cm | 152.1 | 0.3 | 0 | OK (face off-center noted; see crop note) |
| 04_portrait_dark.jpg | 1200x1800 | 300 | portrait | 10.2x15.2 cm | 19.1 | 7.1 | 0 | DARK -> manual adjust (gamma=78) |
| 05_landscape_group.jpg | 2000x1333 | 300 | landscape | 16.9x11.3 cm | 126.1 | 0.3 | 0 | OK |
| 06_portrait_lowres.jpg | 600x400 | 300 | portrait/landscape file | 5.1x3.4 cm | 130.5 | 3.8 | 0 | LOW RES (<150dpi at 10x15) |
| 07_landscape_sunset.jpg | 1800x1200 | 300 | landscape | 15.2x10.2 cm | 151.2 | 0.4 | 0 | OK |
| 08_portrait_best.jpg | 1500x2100 | 300 | portrait | 12.7x17.8 cm | 146.0 | 0.2 | 0 | BEST (2 copies) |

### Low-res handling (06_portrait_lowres.jpg)
- 600x400 px. At 10x15cm (3.94x5.91in) this is ~152 dpi on short side but only ~68 dpi on long side (and 102 dpi by other axis depending on fit) — effectively **below 150 dpi** for 10x15 print (needs 886x591 px minimum at 150dpi; actual 600x400 is insufficient).
- Decision: **WARN + print anyway only if customer accepts soft result**; for this dry-run it was included but flagged. Recommended: replace with higher-res source or print smaller (e.g. 5x7cm / 9x13). I did not silently drop it.

## 4) Dark photo adjustment (manual, explicit)
- File: `04_portrait_dark.jpg`
- Before: brightness 19.1, mean RGB [20,19,17.5], dark_pixels 7.1%
- Manual adjustment: `color.gamma = 78` (explicit). No auto/enhance/auto_levels/auto_crop/smart frame used.
- After: brightness 105.3, mean RGB [106.2,105.4,102.4], dark_pixels 0.3%
- Note: tested gamma/brightness combinations; combined high values caused channel clipping in this tool, so a single explicit gamma value was chosen for stable result.

## 5) Crop / faces
- No `auto_crop` / smart frame used (not requested).
- Available MCP (`convert`/`make_sheet`) does not expose manual crop box (cx/cy/scale) like desktop agent; used `fill=true` + `auto_rotate=true` for 10x15 layout.
- Risk: `03_landscape_face_offcenter.jpg` has subject off-center; automatic fill-crop for 10x15 may cut face. This is flagged for human confirmation before real print. (Limitation of MCP surface vs full desktop agent.)

## 6) Layout
- Requested: 10x15 borderless, 4 per sheet, 2 copies of best photo.
- Actual: 10x15 on A4, margin 0, gap 0, cut marks off, fill+auto_rotate, best photo duplicated in file list.
- **Physical constraint:** A4 is 210x297mm; 10x15cm photos fit **2 per sheet** (2x10cm=20cm width fits, but 2x15cm=30cm height exceeds 29.7cm). Both preset and manual layout confirm `photos_per_sheet=2`.
- Result: 5 sheets for 9 photo slots (8 photos + 1 extra copy of best). This is honest/physically correct; "4 per sheet" is not possible for 10x15 on A4.

## 7) Document (invoice PDF)
- `pdf_info`: 1 page, 210x297mm (A4), rotation 0, scanned/image (no text layer, 1 image). 
- Print plan: A4, 1 copy, fit, document mode (print_files). Dry-run result: 1 sheet.

## 8) Preflight / warnings
- WARNING: 06_portrait_lowres.jpg below 150 dpi at 10x15 (600x400 px). Decision: warn; replace or print smaller.
- WARNING: 03 face off-center + no manual crop box in MCP => possible face crop in 10x15 fill. Human must confirm framing before real print.
- WARNING: Requested 4/лист for 10x15 on A4 is physically impossible (max 2). Layout uses correct 2/лист.
- WARNING: Invoice PDF is scanned/image-only (no text layer) — prints as image; OK for this task.
- WARNING: No dedicated `preflight` command in kopitehnik MCP; checks performed manually via inspect/pdf_info/dry-run.
- No real printer job sent.

## 9) Dry-run print (no real job)
- Photos: `print_files(..., dry_run=true)` -> 5 sheets to print, A4, dry_run="ничего не отправлено".
- Invoice: `print_files(..., dry_run=true)` -> 1 sheet to print, A4, dry_run="ничего не отправлено".
- **Total cost in sheets (dry-run): 6 sheets** (5 photos + 1 document).

## 10) Print counter
- Not available via kopitehnik MCP tools (no `print_stats`/counter command exposed). Limitation documented.
- Dry-run did not send real jobs.

## 11) Self-check
- Done manually (explicit): gamma=78 for dark photo; photo selection/order; duplicate best photo; layout parameters; warning decisions.
- Done automatically by tool: sheet composition/render, PDF info, dry-run calculation.
- Not used (forbidden/not requested): auto/enhance/auto_levels/auto_crop/smart frame/auto WB.
- Human should confirm before real printing: face framing on 03, accept low-res on 06, accept 2-per-sheet physical layout for 10x15 on A4, confirm printer/paper/profile.

## 12) CLI agent follow-up (solved gaps)
Used photo_crop.py agent (v1.2) with PHOTOCROP_AGENT_DRYRUN=1.
- open_folder loaded 8 photos.
- set_format 10x15, set_mode crop, set_print_options A4/multi/borderless (margin 0).
- Manual crop for off-center face: set_crop photo=2 cx=0.64 cy=0.50 scale=0.75 (no auto crop).
- Manual dark fix in agent: set_adjust photo=3 bright=35 gamma=1.4 contrast=10 sat=5.
- Best photo copies: set_copies photo=7 copies=2.
- plan_print: 8 sheets; photo_dpi reported (06 = 100 dpi).
- preflight: **ready=false**, error low_resolution_critical for 06_portrait_lowres.jpg (<100 dpi). Warning reported honestly.
- ender_sheet index=0 rendered sheet preview.
- print dry_run=true allow_low_res=true: dry-run confirmed, sheets_to_print=8, low-res warning still reported. No real job sent.

Remaining limits: physical 10x15 on A4 gives 2-3 per sheet (not 4); print counter GUI/journal not exposed by CLI.
