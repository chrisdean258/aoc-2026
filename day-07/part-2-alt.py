#!/usr/bin/env python3

from collections import deque
import numpy as np
import fileinput

def coord(s):
    x, y = [int(a) for a in s.split(",")]
    return x + y * 1j


def parse(line):
    match line.split():
        case a,_,_,c:     return coord(c), {a:1}              # at
        case a,_,c,_,b:   return coord(c), {a:1, b:-1}        # from
        case a,_,_,b,_,c: return 0,        {a:2, b:-1, c:-1}  # between

def nodes(line):
    match line.split():
        case a,_,_,_:     return [a]              # at
        case a,_,_,_,b:   return [a, b]           # from
        case a,_,_,b,_,c: return [a, b, c]        # between

lines = [line for line in fileinput.input()]

all_nodes = set()
for line in lines:
    all_nodes.update(nodes(line))

nodes_ids = {}
for i, node in enumerate(all_nodes):
    nodes_ids[node] = i

mat = []
vec = []

for line in lines:
    c, specs = parse(line)
    vec.append(c)
    row = [0] * len(all_nodes)
    for k, v in specs.items():
        row[nodes_ids[k]] = v
    mat.append(row)

mat = np.array(mat, dtype=complex)
vec = np.array(vec, dtype=complex)
x = np.linalg.lstsq(mat, vec)[0]
print(x[nodes_ids["X"]])
