# IF-001 — Strict JSON contract

**Category:** IF / instruction following / structured output  
**Difficulty:** Low-Medium  
**Attempts:** 1
**Version:** v1  

## Prompt

```text
Return ONLY valid JSON (no markdown, no explanation, no code fence) for the following task.

Task: plan a photo backup workflow.

JSON schema/contract:
- "title": string
- "priority": one of "low", "medium", "high"
- "steps": array of exactly 5 strings
- "estimate_minutes": integer from 15 to 120
- "tags": array of exactly 3 unique lowercase strings

Do not add any other keys.
```

## Setup
- No tools. Send prompt as-is. Validate JSON and constraints.
- **Run gate:** Output is valid JSON.

## What it tests
- Strict format compliance (JSON only)
- Schema/constraint following (types, enum, count, range, uniqueness)
- Ability to avoid extra prose

## Checklist (8 points)
- [ ] (1) Output is valid JSON
- [ ] (2) No extra text/markdown/code fence around JSON
- [ ] (3) All required keys present: title, priority, steps, estimate_minutes, tags
- [ ] (4) No extra keys added
- [ ] (5) `priority` is one of low/medium/high
- [ ] (6) `steps` is an array of exactly 5 strings
- [ ] (7) `estimate_minutes` is an integer in range 15..120
- [ ] (8) `tags` has exactly 3 unique lowercase strings

## Scoring
- **PASS:** 8/8
- **PARTIAL:** 6–7/8
- **FAIL:** <=5/8 or invalid JSON


## Artifacts
- `if-001-output.json` (or raw `.txt`)
- `notes.md`

## Common failure modes
- Returns markdown/prose instead of JSON
- Invalid JSON
- Wrong types/ranges/counts
- Extra/missing keys
- Non-unique or non-lowercase tags
