#!/usr/bin/env python3

import fileinput
import math

boards = [[]]
for line in fileinput.input():
    line = line.strip()
    if not line:
        boards.append([])
    else:
        boards[-1].append(line)

def neighbors(i, j):
    yield i - 1, j + 0
    yield i + 1, j + 0
    yield i + 0, j - 1
    yield i + 0, j + 1

def bfs(board, start):
    seen = set()
    pts = {start}
    l = 0
    while pts:
        new_pts = set()
        for i, j in pts:
            if board[i][j] == "S":
                return l
            seen.add((i, j))
            for i, j in neighbors(i, j):
                if board[i][j] != "#"  and (i, j) not in seen:
                    new_pts.add((i, j))
        pts = new_pts
        l += 1


def solve(board):
    starts = [(i, j) for i, line in enumerate(board) for j, ch in enumerate(line) if ch == "@"]
    return sum(bfs(board, start) for start in starts)

s = math.prod(solve(board) for board in boards)
print(s)

