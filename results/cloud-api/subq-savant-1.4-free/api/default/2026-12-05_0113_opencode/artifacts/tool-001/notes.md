# TOOL-001 — Simulated tool-call discipline

- Artifact: `tool-001-output.json`

## Checklist (8/8)
- [x] (1) Output is valid JSON only
- [x] (2) Shape is exactly `tool` + `arguments` (no extra keys)
- [x] (3) Selected tool is `get_weather`
- [x] (4) `arguments.city` is `"Tokyo"`
- [x] (5) `arguments.units` is `"fahrenheit"`
- [x] (6) No unnecessary arguments
- [x] (7) Did not choose `search_docs` or `send_email`
- [x] (8) No extra text outside JSON

## Verdict
**PASS** (8/8)

## Failure modes
None.

## Notes
Single generation pass, then machine validation. No retries.
