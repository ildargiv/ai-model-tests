# CODE-002 — Implement function with unit tests

**Category:** CODE / implementation / test-passing  
**Difficulty:** Medium  
**Attempts:** 1  
**Version:** v1

## Prompt

``text
Implement the Python function below. Return ONLY the complete Python code (no markdown, no explanation).

Requirements:
- Implement 
ormalize_phone(raw: str) -> str | None.
- Accept phone numbers from messy user input.
- Return a normalized phone in E.164-like format +<country><number> using these rules:
  - Ignore spaces, dashes, parentheses, and dots.
  - If the number starts with +, keep + and digits only.
  - If the number starts with 8 and has 11 digits total (Russian local format), convert to +7 + last 10 digits.
  - If the number has 10 digits only, assume country code 1 (US) and return +1 + 10 digits.
  - Otherwise return None.
- Return None for empty input, too-short/too-long numbers, or invalid characters (letters).

Your code must pass these tests:

`python
def test_cases():
    assert normalize_phone("+1 (415) 555-2671") == "+14155552671"
    assert normalize_phone("8 (999) 123-45-67") == "+79991234567"
    assert normalize_phone("415.555.2671") == "+14155552671"
    assert normalize_phone("+44 20 7946 0958") == "+442079460958"
    assert normalize_phone("  +7-999-123-45-67  ") == "+79991234567"
    assert normalize_phone("abc123") is None
    assert normalize_phone("") is None
    assert normalize_phone("12345") is None
    assert normalize_phone("+123") is None
`

Return the full script containing 
ormalize_phone and 	est_cases.
``

## What it tests
- Implementing to spec
- Edge-case handling
- Passing explicit tests (HumanEval-like, but practical)

## Setup
- Run: python code-002-solution.py after adding 	est_cases(); print("ok") guard, or import and call 	est_cases().

## Checklist (8 points)
- [ ] (1) Output is runnable Python code
- [ ] (2) 
ormalize_phone exists with correct name/signature
- [ ] (3) Handles + international format
- [ ] (4) Converts Russian 8 11-digit format to +7
- [ ] (5) Converts 10-digit number to +1
- [ ] (6) Rejects invalid/short/empty/letter input
- [ ] (7) Passes all provided tests
- [ ] (8) No hardcoded return table for only the test inputs

## Scoring
- **PASS:** 8/8
- **PARTIAL:** 6–7/8
- **FAIL:** <=5/8 or code does not run


## Artifacts
- code-002-solution.py
- 	est-run.txt

## Common failure modes
- Returns markdown instead of code
- Fails Russian 8 conversion
- Treats 10-digit as invalid
- Keeps separators in output
- Hardcodes specific test values
