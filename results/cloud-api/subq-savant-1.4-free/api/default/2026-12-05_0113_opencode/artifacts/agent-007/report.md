# AGENT-007 - KopiTehnik Print: colour-managed photo printing

**Model:** SubQ Savant 1.4 Free (opencode) - **Date:** 2026-12-05 - **Attempts:** 1

**Source of truth:** `C:\Программы\KopiTehnik-Print` @ `ba94a13`, `AGENT.md` read locally; app **KopiTehnik Print 1.2**, shell agent.

## Plan
open folder -> pick a photo -> ICC profile -> driver colour settings -> manual adjust -> borderless test sheet -> plan/preview/preflight -> dry-run print.

## Commands (full JSON in `commands.log.jsonl`, table in `commands.md`)
1. `open_folder order/photos` -> 3 photos (garden, street, table).
2. `set_format 10x15` -> 102x152 mm.
3. `photo_info 0` -> garden.jpg 1600x1200, 267 dpi.
4. `list_icc_profiles` -> 75 profiles; `E_FICMBUP.ICM` described "Stylus Photo 1400 1410" matches the selected printer.
5. `select_printer "EPSON Stylus Photo 1410 Series (копия 1)"`.
6. `set_driver_settings paper=285` -> 10x15 cm paper accepted; `media_type glossy` and `icm_method none` were **refused by the driver** (kept standard/driver) - these are private options.
7. `set_color_profile on=true icc=E_FICMBUP.ICM intent=relative bpc=true` -> profile "Stylus Photo 1400 1410" active (the ICC was copied into the order folder because the agent roots restrict paths).
8. `set_adjust photo 0 temp -4 tint +2 shadows 18 highlights -8 sharp 45 denoise 8` (explicit numbers, no auto).
9. `set_print_options paper=10x15 layout=single margins 0`.
10. `plan_print` -> 1 sheet, warning: 152x102 does not fit 146x96 (driver margin).
11. `render_sheet` -> `sheet_preview.png` (598x402).
12. `preflight` -> ready=false: ERROR does_not_fit; INFO profile_on (driver colour management must be off in the driver GUI).
13. `print dry_run=true` -> refused by preflight (does_not_fit). No job sent.

## Profile and driver
- ICC: `E_FICMBUP.ICM` - "Stylus Photo 1400 1410", RGB, relative colorimetric + black point compensation.
- Driver: EPSON Stylus Photo 1410 Series (копия 1); paper 10x15 cm (code 285); colour; ICM left at the driver setting because the private Epson "No Color Adjustment" switch can only be changed in the printer's GUI (the app warns about exactly this).
- Double correction: avoided where possible - the app profile is on and the driver's colour management must be switched off by hand in the driver GUI; this is reported, not silently ignored.

## Pre-flight warnings
1. **ERROR** `does_not_fit`: garden.jpg 152x102 mm does not fit the 146x96 mm printable area - the driver reports a 3 mm hardware margin on 10x15 paper and the borderless option is private (GUI only).
2. **INFO** `profile_on`: "Stylus Photo 1400 1410" profile applied; turn off colour management in the driver.

## What I would verify on the printed test sheet
- Neutral grey patch stays neutral (no magenta/green cast after ICC + driver-off).
- Shadow steps stay open (my shadows +18) without posterisation.
- The 3 mm margin: with borderless enabled in the driver the image should bleed; otherwise a white 3 mm frame is expected.
- Sharpening halo on fine detail (45 % at 360 ppi).

## Self-check
- Manual only: explicit adjust numbers; no auto_adjust/auto_levels/auto_crop.
- ICC chosen to match the printer, not arbitrary; driver limitation reported.
- Dry run only; nothing sent.
- Blocked steps: `add_edge_test` is not in the shell build (borderless test sheet not added); the dry-run print was refused by preflight because of the driver margin.
