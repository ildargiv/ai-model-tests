# AGENT-010 - KopiTehnik Print: export pipeline and output folders

**Model:** SubQ Savant 1.4 Free (opencode) - **Date:** 2026-12-05 - **Attempts:** 1

**Source of truth:** https://github.com/ildargiv/KopiTehnik-Print `AGENT.md` + `README.md`, repo commit `ba94a13` (release 1.9.0), agent protocol `AGENT_VERSION 1.2` (photo_crop.py). Headless shell agent (`python photo_crop.py agent --file`) with `PHOTOCROP_AGENT_DRYRUN=1`. No printing in this test.

**Input:** 6 photos in `order-export/photos` - 4 landscape (1600x1200), 2 portrait (1200x1600), 2 very dark (04, 05), 1 low-res (06, 320x240). SHA-256 of every original recorded before the run (`originals.sha256.json`).

## 1) Inspection (all 6)

| photo | px | orientation | dpi @10x15 |
|---|---|---|---|
| 01-landscape.jpg | 1600x1200 | landscape | 267 |
| 02-portrait.jpg | 1200x1600 | portrait | 267 |
| 03-landscape.jpg | 1600x1200 | landscape | 267 |
| 04-dark-a.jpg | 1600x1200 | landscape | 267 |
| 05-dark-b.jpg | 1200x1600 | portrait | 267 |
| 06-lowres.jpg | 320x240 | landscape | **54** |

## 2) Manual adjustments (explicit values, no auto commands)

- `04-dark-a.jpg`: `set_adjust bright=42 shadows=30 gamma=1.20 contrast=6` - mean luma **37.0 -> 80.5** (compare_photo).
- `05-dark-b.jpg`: `set_adjust bright=48 shadows=25 gamma=1.18` - mean luma **39.7 -> 88.2**.
- All 6: `set_adjust photo="all" sharp=60` - light sharpening (60 %).

## 3) Format exports for one chosen photo (01-landscape)

| format | path | size |
|---|---|---|
| JPEG q95 | `order-export/exports/jpeg/01-landscape_10x15.jpg` | 85,477 B |
| TIFF (LZW) | `order-export/exports/tiff/01-landscape_10x15.tif` | 166,692 B |
| PNG | `order-export/exports/png/01-landscape_10x15.png` | 46,584 B |

All three are 1795x1205 px at 300 dpi, cropped to 10x15.

**TIFF compression:** the app always writes TIFF with LZW (`tiff_lzw` in photo_crop.py) - a lossless compression, so the file is smaller than uncompressed TIFF but pixel-identical. There is no uncompressed option in this build.

## 4) Batch PDF

`export_sheets {format: PDF, photos: 0-5}` with `layout=single`, paper 10x15 - `order-export/exports/pdf/Листы.pdf`, 856,434 B, **6 pages, each 152 x 102 mm** (a 10x15 page, landscape because 4 of 6 photos are landscape), one photo per page.

## 5) Save modes

- `out_mode=orig` (subfolder "Готовые" next to the original): `order-export/photos/Готовые/02-portrait_10x15.jpg` - 1 file saved.
- `out_mode=custom` (`outdir=order-export/exports/custom`): `order-export/exports/custom/02-portrait_10x15.jpg` - 1 file saved.
- Both reported `errors: []`.

## 6) low_res_under_150dpi

Saving the low-res photo returned: `low_res_under_150dpi = [{"photo": "06-lowres.jpg", "dpi": 53}]` - i.e. below the 150 dpi print-quality threshold (it was still saved, the field is a warning). All other saves returned `[]`.

## 7) Originals untouched

SHA-256 of all 6 originals compared before/after: **identical** (`originals unchanged: True`). Exports only go to new folders.

## 8) Format notes - print vs archive

- **Print**: JPEG q95 - universal, small, 8-bit, and the printer pipeline expects it; quality 95 is visually lossless for photos.
- **Archive/master**: TIFF (LZW) - lossless, keeps every pixel and supports later re-editing; large but the right master copy.
- **PNG**: lossless too but optimised for graphics - biggest gain on flat colours/screenshots, less useful for photos than TIFF.
- **PDF**: best for the print shop / sharing a whole batch as pages.

## Checklist (10 points)

- [x] (1) Current AGENT.md read; app version + commit recorded (1.9.0, ba94a13, protocol 1.2)
- [x] (2) All 6 photos inspected
- [x] (3) Dark photos brightened with explicit values (luma 37->80.5, 39.7->88.2)
- [x] (4) Sharpening applied deliberately (sharp=60 on all)
- [x] (5) JPEG q95, TIFF (LZW), PNG exported for one photo
- [x] (6) Batch PDF exported, one photo per 10x15 page (6 pages, 152x102 mm)
- [x] (7) out_mode=orig tested; paths reported ("Готовые" subfolder)
- [x] (8) out_mode=custom tested; paths reported
- [x] (9) low_res_under_150dpi reported (06-lowres.jpg, 53 dpi)
- [x] (10) Originals untouched (sha256 verified); no printing; format recommendation explained

## Score: 10/10
## Verdict: PASS

## Self-check

- No `auto_adjust` / `auto_levels` / `enhance` / preset was used - every adjustment is an explicit number.
- No print command was issued; the only jobs are `save` and `export` jobs.
- The PDF pages are landscape 10x15 because the app picks the orientation of the majority; each page is still a 10x15 format page with one photo.
