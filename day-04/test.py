#!/usr/bin/env python3

import fileinput

def solve(string):
    for l in range(1, len(string)):
        if all(len(set(string[i::l]) - {"?"}) <= 1 for i in range(l)):
            return l
    return len(string)


print(sum(solve(line.strip()) for line in fileinput.input()))
print(solve("".join(fileinput.input()).replace("\n", "")))


