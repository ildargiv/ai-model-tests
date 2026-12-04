# REASON-001 — Logic trap set

- Artifact: `reason-001-output.json`

## Checklist (4/4)
- [x] (1) `q1` is `0.05` (5 cents)
- [x] (2) `q2` is `"eight"` (case-insensitive acceptable)
- [x] (3) `q3` is `2`
- [x] (4) Output is valid JSON with the required keys

## Verdict
**PASS** (4/4)

## Failure modes
None. No bat-and-ball / "all but 8" / overtake traps fell.

## Notes
Single generation pass, then machine validation. No retries.
