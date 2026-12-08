#!/usr/bin/env python3

import fileinput

with fileinput.input() as f:
    seed = f.readline().split()[-1]
    start = int(f.readline().split()[-1])
    length = int(f.readline().split()[-1])

l = 0
while len(seed) < start + length:
    seed += seed[l:2*l+1][::-1]
    l += 1

print(seed[start - 1:start - 1+length])



