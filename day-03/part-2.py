#!/usr/bin/env python3

import fileinput
from itertools import combinations


board = list(a.strip() for a in fileinput.input() if a)

points = [(i, j) for i, line in enumerate(board) for j, ch in enumerate(line) if ch == "#"]
points_s = set(points)

total = 0
for (i, j), (ii, jj) in combinations(points, 2):
    if jj <= j:
        continue
    di = ii - i
    dj = jj - j

    t1 = (i - dj, j + di)
    t2 = (ii - dj, jj + di)
    total += t1 in points_s and t2 in points_s

print(total)








