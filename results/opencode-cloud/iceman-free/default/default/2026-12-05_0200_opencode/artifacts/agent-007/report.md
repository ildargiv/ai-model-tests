# AGENT-007 — KopiTehnik Print: colour-managed photo printing

## Source
- AGENT.md read (`C:\Программы\KopiTehnik-Print\AGENT.md`), commit `ba94a13`
- App: KopiTehnik Конвертор 3.5.2 (MCP `app_info`)

## What was done (real MCP calls)
1. `app_info()` / `list_printers()` (from session context)
2. Chose well-exposed photo: `08_portrait_best.jpg` (1500x2100, 300dpi, brightness 146.0, mean RGB [131,149.5,166.9])
3. Manual adjustment (explicit, no auto): `brightness=+5, contrast=+8, gamma=+5, saturation=-3` (slight lift + mild contrast + tiny midtone/gamma lift + small desat for neutral cast). Result brightness 162.2, mean RGB [146.1,165.6,186.4].
4. Made 10x15 sheet (borderless-like: margin 0, gap 0, cut marks off, fill). 1 sheet, 1 photo.
5. Dry-run print: 10x15, fill, 1 copy -> `sheets_to_print=1`, `dry_run="ничего не отправлено"`.

## Blocked / not available in this MCP surface
- `list_icc_profiles` / ICC profile selection (desktop agent command; not exposed in kopitehnik MCP tools)
- `driver_capabilities` / `set_driver_settings` (ICM/paper/driver color)
- `add_edge_test` (borderless test sheet command)
- `preflight` command
- Print counter

## Self-check
- No auto commands used. Manual explicit values only.
- No real print sent (dry-run only).
- Human should verify on paper: borderless margins/crop, skin/neutral tones, shadow lift, no over-saturation, printer ICC/ICM not double-corrected.
- Status: **PARTIAL** (core manual edit + layout + dry-run done; ICC/driver/preflight/test-sheet/counter blocked by MCP surface).

## CLI agent follow-up (solved gaps)
Used photo_crop.py agent (v1.2) with PHOTOCROP_AGENT_DRYRUN=1.
- list_icc_profiles: 75 profiles listed (Epson/RGB/CMYK). Selected SP1400 1410 Epson PGPP (RGB) via set_color_profile on=true intent=relative bpc=true embed=true.
- driver_capabilities: papers/bins/media types/resolutions/copies returned.
- preflight: reports profile_on + warning to disable driver color management (Epson "No Color Adjustment"); also flags low-res photo. 
- Remaining: dd_edge_test command not present in this CLI build; print counter/journal not exposed.
