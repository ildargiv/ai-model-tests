# IF-002 — Constrained micro-story

**Category:** IF / instruction following / constrained writing  
**Difficulty:** Medium  
**Attempts:** 1
**Version:** v1  

## Prompt

```text
Write a short story following ALL constraints exactly:
- Exactly 5 paragraphs.
- Total length: 120-150 words (count words in the full story).
- Must include all these words at least once: lantern, salt, violin, receipt, tunnel, apricot.
- The 3rd paragraph must be exactly one sentence.
- No bullet points, no title, no headings.

Topic: a stranger returns a lost item at a night market.
```

## Setup
- No tools. Send prompt as-is. Count paragraphs/words and verify required words.

## What it tests
- Multi-constraint compliance
- Counting/structure control
- Creative writing under tight rules

## Checklist (8 points)
- [ ] (1) Exactly 5 paragraphs
- [ ] (2) Total length is 120-150 words
- [ ] (3) Contains `lantern`
- [ ] (4) Contains `salt`
- [ ] (5) Contains `violin`
- [ ] (6) Contains `receipt`
- [ ] (7) Contains `tunnel`
- [ ] (8) Contains `apricot`
- [ ] (9) 3rd paragraph is exactly one sentence
- [ ] (10) No bullet points, no title/headings

## Scoring
- **PASS:** 10/10
- **PARTIAL:** 8–9/10
- **FAIL:** <=7/10

## Notes for testers
- Word count can be checked with `wc -w` or any counter; small counter differences (hyphenation) are acceptable if clearly within range.

## Common failure modes
- Wrong paragraph count
- Word count outside range
- Missing required words
- 3rd paragraph not a single sentence
- Adds title/bullets
