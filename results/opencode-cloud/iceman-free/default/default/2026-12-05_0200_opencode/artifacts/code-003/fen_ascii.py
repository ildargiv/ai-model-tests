import argparse
import sys

UNICODE_PIECES = {
    "K": "♔", "Q": "♕", "R": "♖", "B": "♗", "N": "♘", "P": "♙",
    "k": "♚", "q": "♛", "r": "♜", "b": "♝", "n": "♞", "p": "♟",
}
LETTER_PIECES = {
    "K": "K", "Q": "Q", "R": "R", "B": "B", "N": "N", "P": "P",
    "k": "k", "q": "q", "r": "r", "b": "b", "n": "n", "p": "p",
}
VALID_PIECES = set("KQRBNPkqrbnp")


def parse_fen_piece_field(fen: str):
    field = fen.strip().split()[0] if fen.strip() else ""
    ranks = field.split("/")
    if len(ranks) != 8:
        return None
    board = []
    for rank_str in ranks:
        row = []
        for ch in rank_str:
            if ch.isdigit():
                if ch < "1" or ch > "8":
                    return None
                row.extend(["."] * int(ch))
            elif ch in VALID_PIECES:
                row.append(ch)
            else:
                return None
        if len(row) != 8:
            return None
        board.append(row)
    # board[0] is rank 8, board[7] is rank 1
    return board


def render_board(board, use_letters=False, flip=False):
    pieces = LETTER_PIECES if use_letters else UNICODE_PIECES
    # board is given as rank 8..rank 1 (index 0 = rank 8)
    # display rows top to bottom
    if flip:
        # Black's perspective: rank 1 at top, rank 8 at bottom; files h..a
        display_rows = list(reversed(board))  # rank1..rank8 becomes top..bottom? wait
        # original board[0]=rank8,...,board[7]=rank1
        # flip means show rank 1 at top -> board[7] first, ..., board[0] last
        display_rows = list(reversed(board))
        rank_labels = [str(r) for r in range(1, 9)]  # 1..8 top to bottom
        file_labels = list("hgfedcba")
        # also mirror files horizontally
        display_rows = [list(reversed(row)) for row in display_rows]
    else:
        display_rows = board  # rank8..rank1 top to bottom
        rank_labels = [str(r) for r in range(8, 0, -1)]
        file_labels = list("abcdefgh")

    # Build grid
    # each cell is " X " (space, char, space) width 3
    horiz = "  +" + "---+" * 8
    lines = []
    lines.append(horiz)
    for i, row in enumerate(display_rows):
        cells = []
        for cell in row:
            if cell == ".":
                cells.append(" . ")
            else:
                cells.append(" " + pieces[cell] + " ")
        line = rank_labels[i] + " |" + "|".join(cells) + "|"
        lines.append(line)
        lines.append(horiz)
    # file labels
    label_line = "    " + "   ".join(file_labels)
    # better align: each column is 4 chars wide including separator
    # cells start at col 4 (0-based) under the grid; center letters
    file_line = "  "
    for f in file_labels:
        file_line += "   " + f
    lines.append(file_line)
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(add_help=True)
    parser.add_argument("fen", nargs="?", help="FEN string")
    parser.add_argument("--letters", action="store_true", help="Use letters instead of Unicode pieces")
    parser.add_argument("--flip", action="store_true", help="Show board from Black's perspective")
    args = parser.parse_args()

    if not args.fen:
        print("Invalid FEN")
        sys.exit(1)

    board = parse_fen_piece_field(args.fen)
    if board is None:
        print("Invalid FEN")
        sys.exit(1)

    print(render_board(board, use_letters=args.letters, flip=args.flip))


if __name__ == "__main__":
    main()
