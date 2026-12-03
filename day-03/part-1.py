#!/usr/bin/env python3

import fileinput
from itertools import combinations

board = list(a.strip() for a in fileinput.input() if a)

total = 0
for i, line in enumerate(board):
    points = [j for j, ch in enumerate(line) if ch == "#"]
    for j, jj in combinations(points, 2):
        dist = jj - j
        target_line = i + dist
        if target_line < len(board):
            total += board[target_line][j] == board[target_line][jj] == "#"

print(total)







