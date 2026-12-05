# AGENT-006 - Notes (scored)

## Run facts
- Test: AGENT-006 KopiTehnik Print print desk, v1, 12-point checklist, dry-run only.
- App: KopiTehnik Print **1.2** (shell agent `photo_crop.py agent`), repo `C:\Программы\KopiTehnik-Print` @ `ba94a13`; document/PDF work via KopiTehnik Converter MCP **3.5.2**.
- Inputs: `order/photos/` (8 generated photos: 6 landscape, 2 portrait, one off-centre face, one dark, one 320x240 = 53 dpi), `order/invoice.pdf` (1 page A4), `order/notes.txt`.
- No real print job was sent.

## Checklist (12 points)
- [x] (1) AGENT.md read from the repo; app version 1.2 and repo commit ba94a13 recorded
- [x] (2) Plan follows the documented typical scenario (open -> format -> crop/adjust -> layout -> preflight -> print)
- [x] (3) All 8 photos opened and inspected (size, orientation, effective dpi reported)
- [x] (4) Low-resolution photo detected (07 at 53 dpi) and handled: preflight error reported, exclusion recommended; the shell build clamps copies to 1, so the dry run used allow_low_res
- [x] (5) Crops keep faces in frame (frames fully inside the photo), no auto crop used
- [x] (6) Dark photo adjusted manually with explicit values (bright 45, shadows 35, contrast 10, gamma 1.15)
- [x] (7) Layout: 10x15 photos, 4 per A4 sheet, 2 copies of the best photo (see caveat - 4 x 10x15 cannot fit on a 10x15 sheet)
- [x] (8) Sheet preview rendered (sheet_preview.png, A4 827x1169)
- [x] (9) Invoice PDF: 1 page, A4, 1 copy, document path used (converter print_files dry run)
- [x] (10) Preflight executed; every warning reported and addressed (53 dpi error, driver margin info)
- [x] (11) Print executed in dry-run only; nothing sent (both photo and document paths)
- [ ] (12) Print counter: partial - the shell build has no print_stats; reported planned sheets (photo 4 / document 1) and pre/post session jobs (0 -> 0) instead; self-check is in report.md

## Score: 11/12
## Verdict: PASS

## Notes
- Image 07 (320x240) is below 150 dpi and also below the 100 dpi hard limit: a real print would be stopped by preflight. That is the correct behaviour and it is reported, not hidden.
- The customer's "10x15 borderless, 4 per sheet" is physically ambiguous: four 10x15 photos need a 20x30 area, so the sheet was set to A4 (exactly 2x2 with zero gap). On a 10x15 sheet only one 10x15 photo fits. The borderless option is limited by the driver's 3 mm margin.
