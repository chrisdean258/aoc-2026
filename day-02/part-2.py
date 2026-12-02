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

line = fileinput.input().readline().strip()
c = Counter(line)
line = "".join(ch * c[ch] for ch in "rvbgyo")

for ch in line:
    d = dists[ch]
    current += (d - current - 1) % 6 + 1

print(current)
