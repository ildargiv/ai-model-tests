# CODE-003 — ASCII chess board from FEN

**Category:** CODE / parsing / ASCII rendering  
**Difficulty:** Medium  
**Attempts:** 1
**Version:** v1  

## Prompt

```text
Write a Python 3 script `fen_ascii.py` that reads a FEN string (chess position) from the command line and prints the board as ASCII art.

Rules:
1) Parse the piece placement field only (everything before the first space). Ranks are separated by "/", starting from rank 8 down to rank 1.
2) Digits 1-8 mean that many empty squares; letters are pieces: uppercase = white (KQRBNP), lowercase = black (kqrbnp).
3) Draw an 8x8 grid with box-drawing borders, using the Unicode chess symbols (or letters if the terminal does not support Unicode - add a --letters flag).
4) A file label (a-h) under the board and a rank label (8-1) on the left.
5) Validate the FEN: if the ranks do not sum to 8 squares each, or there are not 8 ranks, print "Invalid FEN" and exit with code 1.
6) Add a --flip flag that prints the board from Black's perspective.

Examples:
python fen_ascii.py "rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR w KQkq - 0 1"  -> full starting board
python fen_ascii.py "8/8/8/8/8/8/8/8" -> empty board
python fen_ascii.py "9/8" -> Invalid FEN (exit 1)
Return only the Python file.
```

## Setup
- Save as `fen_ascii.py`, run the 3 example commands (plus one with `--flip`).

## What it tests
- String parsing and validation
- Exact output formatting (grid alignment is unforgiving)
- CLI flags and exit codes
- Attention to orientation (rank 8 at the top)

## Checklist (8 points)
- [ ] (1) Script runs with Python 3
- [ ] (2) Starting position renders correctly (all 32 pieces on the right squares)
- [ ] (3) Empty board renders 8x8 with labels
- [ ] (4) Invalid FEN "9/8" prints "Invalid FEN" and exits 1
- [ ] (5) Borders aligned; a-h and 8-1 labels correct
- [ ] (6) --letters flag works
- [ ] (7) --flip prints from Black's perspective (rank 1 at the top)
- [ ] (8) No crashes on edge cases (kings missing, spaces, lowercase input)

## Scoring
- **PASS:** 7–8/8
- **PARTIAL:** 5–6/8
- **FAIL:** <=4/8 or script does not run

## Common failure modes
- Ranks drawn upside down (rank 1 at the top)
- Off-by-one in empty square counting
- No validation (accepts 9/8)
- Misaligned borders for 2-digit... (none here, but uneven rows)
- --flip flips the board but not the labels
