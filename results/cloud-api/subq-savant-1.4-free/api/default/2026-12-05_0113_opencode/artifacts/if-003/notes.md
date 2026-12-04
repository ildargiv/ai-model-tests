# IF-003 — Machine-checkable instruction set

- Artifact: `if-003-output.json`

## Checklist (10/10)
- [x] (1) Output is valid JSON only (no extra text/fence)
- [x] (2) Keys are exactly: headline, slug, attendees, tags, body, cta
- [x] (3) headline is exactly 4 words
- [x] (4) slug is lowercase kebab-case (^[a-z]+(-[a-z]+)*$)
- [x] (5) attendees is integer 25
- [x] (6) tags has exactly 4 unique lowercase strings
- [x] (7) body is exactly 2 sentences
- [x] (8) body total length is 30-40 words (30 words)
- [x] (9) cta starts with `Register:`
- [x] (10) No extra keys

## Verdict
**PASS** (10/10)

## Failure modes
None.

## Notes
Single generation pass, then machine validation (`validate_text_tests.py`). No retries.
