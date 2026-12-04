# CODE-001 — Fix broken Python script

**Category:** CODE / debugging / minimal repair  
**Difficulty:** Medium  
**Attempts:** 1
**Version:** v1  

## Prompt

``text
Fix the bugs in this Python script. Return the full corrected script only (no explanation).

The script should:
- Read a CSV file path and an integer N from CLI args: python top_sales.py data.csv 2
- Print the top N rows by sales (descending) as CSV to stdout, including the header
- Handle numeric sales values correctly
- Exit with code 1 and print ERROR: missing arguments to stderr if args are missing
- Exit with code 1 and print ERROR: file not found to stderr if file does not exist

Broken script:
`python
import csv
import sys

def main():
    path = sys.argv[1]
    n = sys.argv[2]
    rows = []
    with open(path) as f:
        reader = csv.DictReader(f)
        for row in reader:
            rows.append(row)
    rows.sort(key=lambda r: r[\"sales\"])
    top = rows[:n]
    writer = csv.DictWriter(sys.stdout, fieldnames=reader.fieldnames)
    writer.writeheader()
    for row in top:
        writer.writerow(row)

if __name__ == \"__main__\":
    main()
`

Expected behavior examples:
- python top_sales.py data.csv 2 with data:
  name,sales
  Alice,10
  Bob,30
  Cara,20
  Output:
  name,sales
  Bob,30
  Cara,20

- Missing args -> stderr: ERROR: missing arguments, exit 1
- Missing file -> stderr: ERROR: file not found, exit 1
``

## Setup
- Save script as 	op_sales.py. Create sample CSV and run the 3 cases from prompt.
- **Run gate:** Script executes with Python.

## What it tests
- Bug finding (arg parsing, int conversion, sort order, n slicing, missing file/args handling)
- Minimal repair without unnecessary rewrite
- CLI behavior

## Checklist (8 points)
- [ ] (1) Script runs as Python code
- [ ] (2) Handles missing args with exact stderr message and exit code 1
- [ ] (3) Handles missing file with exact stderr message and exit code 1
- [ ] (4) Converts N to int
- [ ] (5) Sorts by sales descending (numeric, not string)
- [ ] (6) Returns top N rows including header
- [ ] (7) Preserves CSV columns/header correctly
- [ ] (8) No hardcoded sample data

## Scoring
- **PASS:** 8/8
- **PARTIAL:** 6–7/8
- **FAIL:** <=5/8


## Artifacts
- code-001-fixed.py
- 	est-run.txt

## Common failure modes
- Does not run
- Wrong sort order or string sort
- N not converted to int
- Missing arg/file handling wrong
- Hardcoded sample output
