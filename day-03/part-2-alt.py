#!/usr/bin/env python3

import fileinput
from itertools import combinations

points = set(i + j * 1j for i, line in enumerate(fileinput.input()) for j, ch in enumerate(line) if ch == "#")

total = 0
for p1, p2 in combinations(points, 2):
    d = (p2 - p1) * 1j
    total += (p1 + d) in points and (p2 + d) in points

print(total // 2)

