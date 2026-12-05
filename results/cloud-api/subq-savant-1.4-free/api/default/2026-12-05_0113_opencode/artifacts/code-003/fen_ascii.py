#!/usr/bin/env python3
"""Render a chess position given as FEN on the command line as ASCII art."""

import sys

UNICODE = {
    "K": "\u2654", "Q": "\u2655", "R": "\u2656", "B": "\u2657", "N": "\u2658", "P": "\u2659",
    "k": "\u265a", "q": "\u265b", "r": "\u265c", "b": "\u265d", "n": "\u265e", "p": "\u265f",
}
PIECES = set(UNICODE)


def parse_fen(fen):
    field = fen.split()[0] if fen.split() else ""
    ranks = field.split("/")
    if len(ranks) != 8:
        raise ValueError("expected 8 ranks")
    board = []
    for rank in ranks:
        row = []
        for ch in rank:
            if ch.isdigit():
                n = int(ch)
                if not 1 <= n <= 8:
                    raise ValueError("bad empty count")
                row.extend([None] * n)
            elif ch in PIECES:
                row.append(ch)
            else:
                raise ValueError("bad piece")
        if len(row) != 8:
            raise ValueError("rank does not sum to 8")
        board.append(row)
    return board


def render(board, letters=False, flip=False):
    rows = list(reversed(board)) if flip else board              # rank 8 first normally
    rank_labels = list(range(1, 9)) if flip else list(range(8, 0, -1))
    files = list("hgfedcba") if flip else list("abcdefgh")
    if letters:
        cell = lambda p: f" {p if p else '.'} "
    else:
        cell = lambda p: f" {UNICODE[p] if p else ' '} "

    lines = []
    lines.append("   \u250c" + "\u252c".join("\u2500" * 3 for _ in range(8)) + "\u2510")
    for i, row in enumerate(rows):
        cells = row[::-1] if flip else row
        lines.append(f"{rank_labels[i]:>2} \u2502" + "\u2502".join(cell(p) for p in cells) + "\u2502")
        if i < 7:
            lines.append("   \u251c" + "\u253c".join("\u2500" * 3 for _ in range(8)) + "\u2524")
    lines.append("   \u2514" + "\u2534".join("\u2500" * 3 for _ in range(8)) + "\u2518")
    lines.append("     " + "   ".join(files))
    return "\n".join(lines)


def main(argv):
    args = [a for a in argv[1:] if not a.startswith("--")]
    flags = {a for a in argv[1:] if a.startswith("--")}
    unknown = flags - {"--letters", "--flip"}
    if unknown or len(args) != 1:
        print("usage: fen_ascii.py [--letters] [--flip] \"FEN\"", file=sys.stderr)
        return 2
    try:
        board = parse_fen(args[0])
    except ValueError:
        print("Invalid FEN")
        return 1
    print(render(board, letters="--letters" in flags, flip="--flip" in flags))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
