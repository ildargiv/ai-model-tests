# AGENT-007 - Notes (scored)

## Run facts
- Test: AGENT-007 colour-managed photo printing, v1, 10-point checklist, dry-run only.
- App: KopiTehnik Print **1.2** (shell agent), repo `ba94a13`; AGENT.md read from the local checkout.
- Photo: `garden.jpg` (1600x1200, 267 dpi, well exposed) from a 3-photo folder.
- ICC: `E_FICMBUP.ICM` ("Stylus Photo 1400 1410"), relative colorimetric + BPC.

## Checklist (10 points)
- [x] (1) AGENT.md read; app version 1.2 + commit ba94a13 recorded
- [x] (2) Folder opened; garden.jpg inspected (size, dpi, orientation)
- [x] (3) 75 ICC profiles listed; the Epson Stylus Photo 1400/1410 profile selected and applied
- [x] (4) Driver capabilities/settings checked; 10x15 paper (285) set; `icm_method` and `media_type` were refused by the driver (private options) - reported
- [x] (5) Manual `set_adjust`: temp -4, tint +2, shadows +18, highlights -8, sharp 45, denoise 8
- [x] (6) No auto commands used
- [ ] (7) Borderless test sheet: `add_edge_test` is not available in the shell agent build (MCP-only) - not added
- [x] (8) Sheet planned (1 sheet, 10x15) and preview rendered (`sheet_preview.png`)
- [x] (9) Preflight run: does_not_fit ERROR + profile_on INFO reported
- [ ] (10) Dry-run print: **refused by preflight** (driver 3 mm margin, borderless option is GUI-only); self-check written in report.md

## Score: 8/10
## Verdict: PARTIAL

## Notes
- The blocker is the printer driver, not the agent: the Epson driver reports a 146x96 mm printable area on 10x15 paper, so a full-bleed 152x102 photo cannot pass preflight; the borderless switch is a private driver option the agent cannot set (the app itself warns about this).
- No real print job was sent.
- The colour-management chain is correct: app-side ICC conversion with the printer profile, driver colour management expected off (documented).
