# AGENT-009 — KopiTehnik Print: multi-photo sheet layout

## Source
- AGENT.md read, repo commit `ba94a13`
- App: KopiTehnik Конвертор 3.5.2 (MCP)

## Real MCP attempt
- 9 photos placed on 10x15 sheet, 3x3 grid (cols=3, rows=3, margin 0, gap 0, fill, auto_rotate) -> 1 sheet, 9 photos/sheet. Dry-run print: 1 sheet, nothing sent.
- Layout math: 10x15 cm sheet / 3 cols = 3.33 cm width per cell; / 3 rows = 5.0 cm height per cell. 9 photos fit (3x3).

## Not available / blocked in MCP
- Manual crop boxes (set_crop) / face-aware deliberate crop (MCP has no crop box; only fill/ratio).
- Per-side bleed controls (bleed_t/bleed_b) and one_by_one/job_pause (desktop agent settings).
- preflight command, print counter.
- Second sheet scenario (3 photos, bleed, one_by_one) not fully executable via MCP.

## Self-check
- No real print sent. No auto crop.
- Status: **PARTIAL** (layout math + 9-up sheet + dry-run demonstrated; bleed/job_pause/manual-crop/preflight blocked by MCP surface).

## CLI follow-up (solved gaps)
- set_print_options with one_by_one=true job_pause=2 bleed_on=true bleed_l=0 bleed_t=2 bleed_r=0 bleed_b=2 applied.
- Preflight (multi layout): warning leed_ignored (bleed works only in single layout).
- Preflight (single 10x15 layout): warns bleed will be clipped by printer non-printable margin (3mm) unless borderless mode; low-res still flagged.
- Demonstrated per-side bleed + one_by_one/job_pause + preflight evidence via CLI.
