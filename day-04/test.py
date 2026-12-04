#!/usr/bin/env python3

import fileinput

def solve(string):
    for l in range(1, len(string)):
        for i in range(l):
            if len(set(string[i::l]) - {"?"}) > 1:
                break
        else:
            return l
    return len(string)


print(sum(solve(line.strip()) for line in fileinput.input()))
print(solve("".join(fileinput.input()).replace("\n", "")))


