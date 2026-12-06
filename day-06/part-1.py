#!/usr/bin/env python3

import fileinput
import math

from collections import defaultdict


edges = defaultdict(set)

for line in fileinput.input():
    n1, _, rest = line.strip().partition("-")
    for n2 in rest.split(","):
        edges[n1].add(n2)
        edges[n2].add(n1)


size = int(math.sqrt(len(edges)))

node = None
for node, es in edges.items():
    if len(es) == 2:
        break

exclude = set()
targets = set()
for _ in range(size // 2):
    targets = edges[node] - targets
    t1, t2 = targets
    node = (edges[t1] & edges[t2] - {node}).pop()
print(node)



