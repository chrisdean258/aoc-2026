#!/usr/bin/env python3

import fileinput
import math

with fileinput.input() as f:
    seed = f.readline().split()[-1]
    pstart = int(f.readline().split()[-1])
    plength = int(f.readline().split()[-1])

pstart += 100000000000000

def cal_reduced_idx(idx):
    N = int((1 + math.sqrt(1 - 4 * (-2 * idx + 16))) / 2)
    origin_start = N - 1
    target_start = origin_start * (origin_start + 1) // 2 + 8
    target_index = idx - target_start
    origin_index = N - 1 - target_index
    return origin_start + origin_index

r = ""
for val in range(pstart-1, pstart + plength-1):
    while val >= len(seed):
        val = cal_reduced_idx(val)
    r += seed[val]
print(r)
