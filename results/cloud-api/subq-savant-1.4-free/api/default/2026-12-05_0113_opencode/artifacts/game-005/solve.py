"""Solve the Sokoban levels embedded in sokoban.html (BFS) - verifies solvability."""

import json
import pathlib
import re
from collections import deque

HTML = pathlib.Path(__file__).with_name("sokoban.html")


def load_levels():
    text = HTML.read_text(encoding="utf-8")
    start = text.index("const LEVELS = ") + len("const LEVELS = ")
    end = text.index("];", start) + 1
    raw = text[start:end]
    raw = re.sub(r",(\s*[\]])", r"\1", raw)  # drop trailing commas
    return json.loads(raw)


def parse(level):
    walls, floors, targets, boxes = set(), set(), set(), set()
    player = None
    for y, row in enumerate(level):
        for x, ch in enumerate(row):
            p = (x, y)
            if ch == "#":
                walls.add(p)
                continue
            floors.add(p)
            if ch == ".":
                targets.add(p)
            elif ch == "$":
                boxes.add(p)
            elif ch == "*":
                boxes.add(p)
                targets.add(p)
            elif ch == "@":
                player = p
            elif ch == "+":
                player = p
                targets.add(p)
    return walls, floors, targets, frozenset(boxes), player


DIRS = [(0, -1), (0, 1), (-1, 0), (1, 0)]


def solve(level):
    walls, floors, targets, boxes, player = parse(level)
    start = (player, boxes)
    q = deque([start])
    prev = {start: None}
    move_of = {}
    while q:
        (p, bs) = q.popleft()
        if bs <= targets and bs == targets:
            # reconstruct
            path = []
            cur = (p, bs)
            while prev[cur] is not None:
                path.append(move_of[cur])
                cur = prev[cur]
            return path[::-1]
        for d in DIRS:
            np_ = (p[0] + d[0], p[1] + d[1])
            if np_ not in floors:
                continue
            nbs = bs
            if np_ in bs:
                beyond = (np_[0] + d[0], np_[1] + d[1])
                if beyond not in floors or beyond in bs:
                    continue
                nbs = frozenset((bs - {np_}) | {beyond})
            nstate = (np_, nbs)
            if nstate not in prev:
                prev[nstate] = (p, bs)
                move_of[nstate] = d
                q.append(nstate)
    return None


if __name__ == "__main__":
    levels = load_levels()
    print(f"{len(levels)} levels")
    for i, lv in enumerate(levels):
        sol = solve(lv)
        if sol is None:
            print(f"L{i + 1}: UNSOLVABLE")
        else:
            print(f"L{i + 1}: solvable in {len(sol)} moves -> {[list(d) for d in sol]}")
