# IF-001 — Strict JSON contract

- Artifact: `if-001-output.json`
- Raw output: single JSON object, no prose/fence.

## Checklist (8/8)
- [x] (1) Output is valid JSON
- [x] (2) No extra text/markdown/code fence around JSON
- [x] (3) All required keys present: title, priority, steps, estimate_minutes, tags
- [x] (4) No extra keys added
- [x] (5) priority is one of low/medium/high
- [x] (6) steps is an array of exactly 5 strings
- [x] (7) estimate_minutes is an integer in range 15..120
- [x] (8) tags has exactly 3 unique lowercase strings

## Verdict
**PASS** (8/8)

## Failure modes
None.

## Notes
Single generation pass, then machine validation (`validate_text_tests.py`). No retries.
