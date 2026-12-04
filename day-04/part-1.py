#!/usr/bin/env python3

import fileinput

def matches(pattern, string):
    rv = []
    for p, s in zip(pattern, string):
        if p == s or p == "?":
            rv.append(s)
        elif s == "?":
            rv.append(p)
        else:
            return None
    return rv


def solve(string):
    l = 1
    while l < len(string):
        pattern = string[:l]
        for i in range(l, len(string), l):
            pattern = matches(pattern, string[i:i+l])
            if pattern is None:
                break
        else:
            return l
        l += 1
    return l

print(sum(solve(line.strip()) for line in fileinput.input()))


