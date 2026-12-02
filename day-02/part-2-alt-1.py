#!/usr/bin/env python3

import fileinput
from collections import Counter

dists = {
    "r":0,
    "o":1,
    "y":2,
    "g":3,
    "b":4,
    "v":5,
}

current = 0

ipt = fileinput.input().readline().strip()
c = Counter(ipt)
line = "".join(ch for ch in "rvbgyo" if ch in c)

for ch in line:
    d = dists[ch]
    current += (d - current - 1) % 6 + 1

current += 6 * (len(ipt) - len(line))

print(current)
