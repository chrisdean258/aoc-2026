#!/usr/bin/env python3

import fileinput

dists = {
    "r":0,
    "o":1,
    "y":2,
    "g":3,
    "b":4,
    "v":5,
}

line = fileinput.input().readline().strip()

current = 0
for ch in line:
    d = dists[ch]
    current += (d - current - 1) % 6 + 1

print(current)
