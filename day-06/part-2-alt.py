#!/usr/bin/env python3

import math
import fileinput
import numpy as np
from collections import defaultdict

edges = defaultdict(set)

for line in fileinput.input():
    n1, _, rest = line.strip().partition("-")
    for n2 in rest.split(","):
        edges[n1].add(n2)
        edges[n2].add(n1)


size = int(math.sqrt(len(edges)))
grid = [[None] * size for _ in range(size)]

placed = set()
node = None
for node, es in edges.items():
    if len(es) == 2:
        break

first_node = node
for j in range(size):
    grid[0][j] = node
    placed.add(node)
    targets = edges[node] - placed
    node = min(targets, key= lambda n: len(edges[n]))


for i in range(1, size):
    for node in edges[first_node]:
        if node not in placed:
            break
    first_node = node
    for j in range(size):
        grid[i][j] = node
        placed.add(node)
        for node in edges[node]:
            if node in placed:
                continue
            if sum(other_node in placed for other_node in edges[node]) == 2:
                break


def find(node):
    for i in range(size):
        for j in range(size):
            if grid[i][j] == node:
                return i, j

one = find("1")
two = find("2")
tts = find("2026")

one_t = (47, 30)
two_t = (29, 59)


ti = two[0] - one[0]
ei = two_t[0] - one_t[0]
tj = two[1] - one[1]
ej = two_t[1] - one_t[1]

swap = False
if abs(ti) != abs(ei):
    swap = True
    ti, tj = tj, ti

neg_i = False
if ti == -ei:
    neg_i = True

neg_j = False
if tj == -ej:
    neg_j = True

i = tts[0] - one[0]
j = tts[1] - one[1]

if swap:
    i, j = j, i
if neg_i:
    i = -i
if neg_j:
    j = -j

print(one_t[0] + i, one_t[1] + j)
