# EXTRACT-001 — Messy receipt to JSON

- Artifact: `extract-001-output.json`

## Checklist (10/10)
- [x] (1) Output is valid JSON only
- [x] (2) vendor is "GREEN LANTERN CAFE"
- [x] (3) date is `2026-11-12`
- [x] (4) currency is `EUR`
- [x] (5) 3 items extracted
- [x] (6) Item names are clean: Cinnamon bun, Flat white (L), Apricot tart
- [x] (7) Quantities are numbers: 2, 1, 3
- [x] (8) Unit prices are numbers: 3.5, 4.2, 2.8
- [x] (9) total is 19.6
- [x] (10) Schema shape matches exactly

## Verdict
**PASS** (10/10)

## Failure modes
None.

## Notes
Single generation pass, then machine validation. No retries.
