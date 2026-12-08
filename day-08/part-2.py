#!/usr/bin/env python3

import fileinput
import math

with fileinput.input() as f:
    seed = f.readline().split()[-1]
    pstart = int(f.readline().split()[-1])
    plength = int(f.readline().split()[-1])

pstart += 100000000000000

def cal_reduced_idx(idx):
    N = int((1 + math.sqrt(1 + 8 * (idx - len(seed)))) / 2)
    return N * (N + 3) // 2 - 2 + len(seed) - idx

r = ""
for val in range(pstart-1, pstart + plength-1):
    while val >= len(seed):
        val = cal_reduced_idx(val)
    r += seed[val]
print(r)
