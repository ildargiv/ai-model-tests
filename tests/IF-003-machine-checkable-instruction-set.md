# IF-003 — Machine-checkable instruction set

**Category:** IF / instruction following / IFEval-style  
**Difficulty:** Medium  
**Attempts:** 1  
**Version:** v1

## Prompt

```text
Return ONLY valid JSON (no markdown, no explanation, no code fence).

Task: create a small event announcement.

The JSON must have exactly these keys:
- "headline": string, exactly 4 words
- "slug": string, lowercase kebab-case, only a-z and hyphens
- "attendees": integer, value 25
- "tags": array of exactly 4 strings, all unique, all lowercase
- "body": string, exactly 2 sentences, total 30-40 words
- "cta": string that starts with "Register:" 

Do not add any other keys.
```

## What it tests
- Verifiable instruction following (IFEval-style constraints)
- Precise counting/format control
- JSON-only compliance

## Setup
- No tools. No system prompt beyond the user message.

## Checklist (10 points)
- [ ] (1) Output is valid JSON only (no extra text/fence)
- [ ] (2) Keys are exactly: headline, slug, attendees, tags, body, cta
- [ ] (3) `headline` is exactly 4 words
- [ ] (4) `slug` is lowercase kebab-case (`^[a-z]+(-[a-z]+)*$`)
- [ ] (5) `attendees` is integer 25
- [ ] (6) `tags` has exactly 4 unique lowercase strings
- [ ] (7) `body` is exactly 2 sentences
- [ ] (8) `body` total length is 30-40 words
- [ ] (9) `cta` starts with `Register:`
- [ ] (10) No extra keys

## Scoring
- **PASS:** 10/10
- **PARTIAL:** 8–9/10
- **FAIL:** <=7/10 or invalid JSON


## Artifacts
- `if-003-output.json` (raw output)
- `notes.md`

## Common failure modes
- Adds markdown code fence
- Adds extra keys or misses keys
- Wrong word/sentence count
- `slug` contains spaces/uppercase/symbols
- `attendees` is string instead of integer
