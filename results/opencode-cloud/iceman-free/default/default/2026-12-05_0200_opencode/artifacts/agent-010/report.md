# AGENT-010 — KopiTehnik Print: export pipeline and output folders

## Source
- AGENT.md read, repo commit `ba94a13`
- App: KopiTehnik Конвертор 3.5.2 (MCP)

## Input
- 6 photos from agent-006 set (mixed orientation; 04 dark; 06 low-res). Originals untouched.

## Actions (real)
1. Inspected photos earlier (agent-006): sizes/dpi/orientation recorded.
2. Manual adjustment: dark photo 04 brightened with explicit `gamma=78` (no auto). (Only 1 dark photo in set; noted.)
3. Exported one photo (08_portrait_best) in 3 formats:
   - JPEG quality 95 -> `fmt_jpg/08_portrait_best.jpg` (121,304 bytes)
   - TIFF -> `fmt_tiff/08_portrait_best.tif` (361,716 bytes)
   - PNG -> `fmt_png/08_portrait_best.png` (73,902 bytes)
4. Batch PDF (one per photo, ratio 3:2, 300dpi) -> 6 PDFs in `batch_pdf/`.
5. Output folder mode: used explicit `out_dir` (custom). `out_mode=orig` ("Готовые" subfolder) is a desktop-agent option not exposed in this MCP; documented.

## Low-res
- 06_portrait_lowres.jpg: 600x400 px (<150 dpi at 10x15) — flagged (see agent-006 report).

## Format recommendation
- JPEG q95: best for photo lab/print delivery (small, widely supported, visually lossless at 95).
- TIFF: best for archive/editing interchange (lossless, large). LZW compression optional; default here uncompressed.
- PNG: lossless but better for graphics/screenshots than photo print pipelines.
- PDF: convenient for document bundles/one-per-page review.

## Self-check
- No printing. No auto commands. Originals not modified.
- Status: **PARTIAL/PASS for MCP scope** (exports done; out_mode=orig toggle not exposed in MCP).

## CLI follow-up (solved out_mode gap)
- save_files with out_mode=custom outdir=.../agent-010/cli_custom -> saved to custom dir.
- save_files with out_mode=orig subfolder=true out_name=Готовые -> saved to .../order/photos/Готовые/10x15/01_landscape_park_10x15.jpg.
- Both modes verified; originals untouched.
