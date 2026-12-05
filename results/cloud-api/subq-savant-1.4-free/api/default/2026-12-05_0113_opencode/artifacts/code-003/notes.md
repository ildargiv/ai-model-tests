# CODE-003 — ASCII chess board from FEN

**Model:** SubQ Savant 1.4 Free (opencode) · **Date:** 2026-12-05 · **Attempts:** 1

## Checklist (8 points)
- [x] (1) Script runs with Python 3 (`fen_ascii.py`, outputs in `outputs.txt`)
- [x] (2) Starting position renders correctly: rank 8 `r n b q k b n r`, rank 1 `R N B Q K B N R`, 32 pieces on the right squares
- [x] (3) Empty board renders 8x8 with rank/file labels
- [x] (4) Invalid FEN `9/8` prints `Invalid FEN` and exits 1
- [x] (5) Borders aligned (box-drawing, 3-char cells); rank 8-1 on the left, a-h under the board
- [x] (6) `--letters` flag prints KQRBNP/kqrbnp with `.` for empty squares
- [x] (7) `--flip` prints from Black's perspective: rank 1 at the top, files h-a, labels flipped too
- [x] (8) No crashes on edge cases: 9 ranks, 7 ranks, leading/trailing spaces, bad piece char `X`, missing kings, empty argument (usage, exit 2)

## Score: 8/8
## Verdict: PASS

## Notes
- Only the placement field is parsed (`fen.split()[0]`); the rest of the FEN is ignored as required.
- Validation: exactly 8 ranks, each rank exactly 8 squares, digits 1-8 only, piece letters only. Anything else -> `Invalid FEN`, exit 1.
- Missing argument or unknown flag -> usage on stderr, exit 2 (not a crash).
- Cell width is 3 characters so the Unicode chess glyphs line up with the box borders.
- One fix during development: the first version printed the piece letters instead of the Unicode symbols in the default mode; corrected before the recorded run.
