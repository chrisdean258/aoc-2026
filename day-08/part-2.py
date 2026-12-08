#!/usr/bin/env python3

import math
import fileinput

with fileinput.input() as f:
    seed = f.readline().split()[-1]
    pstart = int(f.readline().split()[-1]) + 100000000000000
    plength = int(f.readline().split()[-1])

def cal_reduced_idx(idx):
    while idx >= len(seed):
        N = int((1 + math.sqrt(1 + 8 * (idx - len(seed)))) / 2)
        idx = N * (N + 3) // 2 - 2 + len(seed) - idx
    return idx

print("".join(seed[cal_reduced_idx(idx)] for idx in range(pstart - 1, pstart + plength - 1)))

