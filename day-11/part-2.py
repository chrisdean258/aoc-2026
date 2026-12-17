#!/usr/bin/env python3

import fileinput

instrs = [line.strip() for line in fileinput.input()][::-1]

vals = [(2026, 2026)]

def combine(arr):
    arr.sort()
    rv = arr[:1]
    for ll, hh in arr[1:]:
        l, h = rv[-1]
        if h + 1 >= ll:
            rv[-1] = (l, hh)
        else:
            rv.append((ll, hh))
    return rv



for i, line in enumerate(instrs):
    print(f"{i} =>  {len(vals)} => {line}")
    parts = line.split()
    match parts[2:5]:
        case ["acc", "+", i]:
            i = int(i)
            new_vals = [(l - i, h - i) for l, h in vals]
        case [i , "-", "acc"]:
            i = int(i)
            new_vals = [(i - h, i - l) for l, h in vals]


    match parts[7:]:
        case []:
            vals = new_vals

        case [">", j]:
            j = int(j)
            v1 = [(l, h) for l, h in vals if h <= j]
            v2 = [(l, j) for l, h in vals if l <= j < h]
            v3 = [(l, h) for l, h in new_vals if l > j ]
            v4 = [(j, h) for l, h in new_vals if l <= j < h]
            vals = combine(v1 + v2 + v3 + v4)


        case ["<", j]:
            j = int(j)
            v1 = [(l, h) for l, h in vals if l >= j]
            v2 = [(j, h) for l, h in vals if h >= j > l]
            v3 = [(l, h) for l, h in new_vals if h < j ]
            v4 = [(l, j) for l, h in new_vals if l <= j < h]

            vals = combine(v1 + v2 + v3 + v4)


print(sum(h - l + 1 for l, h in vals))

