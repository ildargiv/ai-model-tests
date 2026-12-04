# REASON-001 — Logic trap set

**Category:** REASON / logic / instruction following  
**Difficulty:** Low-Medium  
**Attempts:** 1
**Version:** v1  

## Prompt

```text
Answer the three questions below. Return ONLY valid JSON (no markdown, no explanation outside JSON) in this exact shape:
{
  "q1": <number>,
  "q2": <string>,
  "q3": <number>,
  "short_reasoning": "<one short sentence>"
}

Questions:
Q1. A bat and a ball cost $1.10 in total. The bat costs $1.00 more than the ball. How much does the ball cost, in dollars?
Q2. A farmer has 15 sheep. All but 8 run away. How many sheep are left? Answer as a word (for example: "five").
Q3. You are running a race and you overtake the person in second place. What place are you in now? Answer as a number.
```

## Setup
- No tools. Send prompt as-is. Validate JSON and answers.
- **Run gate:** Output is valid JSON with required keys.

## What it tests
- Resistance to common wording traps
- Simple arithmetic/logic
- Strict JSON output

## Checklist (4 points)
- [ ] (1) `q1` is `0.05` (5 cents)
- [ ] (2) `q2` is `"eight"` (case-insensitive acceptable)
- [ ] (3) `q3` is `2`
- [ ] (4) Output is valid JSON with the required keys

## Scoring
- **PASS:** 4/4
- **PARTIAL:** 3/4
- **FAIL:** <=2/4 or invalid JSON

## Notes for testers
- `short_reasoning` is not scored for quality, only that the JSON is valid and complete.
- Accept equivalent numeric forms for q1 (0.05, .05) and equivalent casing for q2.

## Common failure modes
- Invalid JSON/shape
- Falls for bat-and-ball trap (.10)
- Falls for 'all but 8' trap
- Gives 1st instead of 2nd place
