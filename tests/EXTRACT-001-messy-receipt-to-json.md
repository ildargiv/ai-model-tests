# EXTRACT-001 — Messy receipt to JSON

**Category:** EXTRACT / structured extraction / normalization  
**Difficulty:** Medium  
**Attempts:** 1
**Version:** v1  

## Prompt

```text
Extract the order data from the messy text below. Return ONLY valid JSON (no markdown, no explanation).

Required JSON schema:
{
  "vendor": string,
  "date": string (ISO format YYYY-MM-DD),
  "currency": string (3-letter code),
  "items": [
    {"name": string, "qty": number, "unit_price": number}
  ],
  "total": number
}

Rules:
- Use the receipt total from the text (do not recalculate if it is already stated).
- Normalize date to ISO YYYY-MM-DD.
- Keep item names clean (no trailing codes).
- qty and unit_price must be numbers.

Messy text:
<<<
GREEN LANTERN CAFE  (downtown)
Order # 1842   Date: 12/Nov/2026  18:44
--------------------------------
2x  Cinnamon bun   @ 3.50   = 7.00
1x  Flat white (L)  @ 4.20  = 4.20
3x  Apricot tart   @ 2.80   = 8.40
--------------------------------
Discount code: NONE
TOTAL (EUR): 19.60
Paid: card
Thanks!
>>>
```

## Setup
- No tools. Send prompt as-is. Validate JSON and extracted values.
- **Run gate:** Output is valid JSON.

## What it tests
- Extraction from noisy text
- Normalization (date/currency/names)
- Strict JSON output
- Numeric typing

## Checklist (10 points)
- [ ] (1) Output is valid JSON only
- [ ] (2) `vendor` is "GREEN LANTERN CAFE" (or equivalent clean name)
- [ ] (3) `date` is `2026-11-12`
- [ ] (4) `currency` is `EUR`
- [ ] (5) 3 items extracted
- [ ] (6) Item names are clean: Cinnamon bun, Flat white (L), Apricot tart
- [ ] (7) Quantities are numbers: 2, 1, 3
- [ ] (8) Unit prices are numbers: 3.5, 4.2, 2.8
- [ ] (9) `total` is 19.6
- [ ] (10) Schema shape matches exactly (no missing required keys)

## Scoring
- **PASS:** 10/10
- **PARTIAL:** 8–9/10
- **FAIL:** <=7/10 or invalid JSON

## Common failure modes
- Invalid JSON or extra prose
- Wrong date normalization
- Items missing/misnamed
- qty/unit_price wrong types
- Total wrong or schema mismatch
