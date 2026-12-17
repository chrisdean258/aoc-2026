#!/usr/bin/env python3

import fileinput

instrs = [line.strip() for line in fileinput.input()][::-1]

vals = {2026}

for line in instrs:
    parts = line.split()
    match parts[2:5]:
        case ["acc", "+", i]:
            i = int(i)
            new_vals = {v - i for v in vals}
        case [i , "-", acc]:
            i = int(i)
            new_vals = {i - v for v in vals}


    match parts[7:]:
        case []:
            vals = new_vals
        case [">", j]:
            j = int(j)
            v1 = {v for v in vals if v <= j}
            v2 = {v for v in new_vals if v > j }
            vals = v1 | v2
        case ["<", j]:
            j = int(j)
            v1 = {v for v in vals if v >= j}
            v2 = {v for v in new_vals if v < j }
            vals = v1 | v2



print(len(vals))

