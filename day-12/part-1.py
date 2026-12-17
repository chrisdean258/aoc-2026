#!/usr/bin/env python3

import fileinput
from collections import defaultdict
import itertools
import math
from pprint import pprint
import heapq

rooms = {}
rooms_b = {}
with fileinput.input() as f:
    while True:
        line = f.readline()
        if not line:
            break
        room = line.split('"')[1]
        f.readline()
        rooms[room] = defaultdict(lambda: "#")
        rooms_b[room] = defaultdict(lambda: "#")
        for i, line in enumerate(iter(lambda: f.readline().strip(), "")):
            for j, ch in enumerate(line):
                rooms[room][i + j * 1j] = ch
        for i, line in enumerate(iter(lambda: f.readline().strip(), "")):
            for j, ch in enumerate(line):
                rooms_b[room][i + j * 1j] = ch
        f.readline()
        N = int(math.sqrt(len(rooms[room])))


def mundane_bfs(room, start):
    seen = {start: 0}
    nodes = [start]
    l = 0
    while True:
        gen = []
        for n in nodes:
            for d in [1, -1, -1j, 1j]:
                nn = d + n
                if room[nn] != "#" and nn not in seen:
                    seen[nn] = l + 1
                    gen.append(nn)
        nodes = gen
        if not nodes:
            break
        l += 1
    return seen

entrances = [
    (N // 2, -1j),
    (N // 2 + (N - 1) * 1j, 1j),
    (0 + N // 2 * 1j, -1),
    ((N - 1) + N // 2 * 1j, 1)
]

key = defaultdict(lambda: defaultdict(dict))
for rn, room in rooms_b.items():
    bfss = {n: mundane_bfs(room, n) for n, _ in entrances}
    for (n1, j1), (n2, j2) in itertools.combinations(entrances, 2):
        v = bfss[n1].get(n2)
        if v is not None:
            key[rn][j1][j2] = v
            key[rn][j2][j1] = v

def expanded_dijkstra(room, key, start):
    def add(loc, dist):
        nonlocal seen, q, counter
        if loc in seen:
            return
        heapq.heappush(q, (dist, counter, loc))
        counter += 1

    seen = {}
    counter = 0
    q = [(0, -1, start)]
    while q:
        d, _, (coord, direction) = heapq.heappop(q)
        if (coord, direction) in seen:
            continue
        seen[(coord, direction)] = d
        rn = room[coord]
        for new_dir, v in key[rn][direction].items():
            add((coord, new_dir), v + d)
            add((coord + new_dir, -new_dir), v + d + 1)
    return seen

vals = []
for i in range(9):
    nk = defaultdict(lambda: defaultdict(dict))
    for rn, room in rooms.items():
        djks = {n: expanded_dijkstra(room, key, n) for n in entrances}
        for (n1, j1), (n2, j2) in itertools.combinations(entrances, 2):
            if v := djks[(n1, j1)].get((n2, j2)):
                nk[rn][j1][j2] = v
                nk[rn][j2][j1] = v
    key = nk
print(key["T"][-1j][1j])






