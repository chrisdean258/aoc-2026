#!/usr/bin/env python3

import math
import fileinput
import numpy as np
from collections import defaultdict
from collections import deque
from functools import reduce
from pprint import pprint

edges = defaultdict(set)

for line in fileinput.input():
    n1, _, rest = line.strip().partition("-")
    for n2 in rest.split(","):
        edges[n1].add(n2)
        edges[n2].add(n1)


def bfs(start):
    q = deque([start])
    seen = {start: 0}
    while q:
        item = q.popleft()
        for node in edges[item]:
            if node not in seen:
                q.append(node)
                seen[node] = seen[item] + 1
    return seen

def pts(x, y, d):
    s = set()
    for i in range(d):
        s.add((x + i, y + d - i))
        s.add((x + i, y - d + i))
        s.add((x - i, y + d - i))
        s.add((x - i, y - d + i))
    return s

def locate(known, target):
    sets = [pts(x, y, bfs(node)[target]) for node, x, y in known]
    return reduce(lambda a, b: a & b, sets)

known = [
    ("1", 47, 30),
    ("2", 29, 59),
    ("3", 56, 35),
]

corners = [n for n, es in edges.items() if len(es) == 2]

for x,y in locate(known, "2026"):
    if all(bool(locate(known + [("2026", x, y)], c)) for c in corners):
        print(x, y)
        break



