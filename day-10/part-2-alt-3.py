#!/usr/bin/env python3

import fileinput
import math
import heapq
import time
from collections import defaultdict
import cProfile

boards = [[]]
for line in fileinput.input():
    line = line.strip()
    if not line:
        boards.append([])
    else:
        boards[-1].append(line)

b2 = []
for board in boards:
    b = defaultdict(lambda: "#")
    for i, line in enumerate(board):
        for j, ch in enumerate(line):
            b[i + j * 1j] = ch
    b2.append(b)
boards = b2

def d(pts, estimates):
    return sum([max([estimates[pt][i] for pt in pts]) for i in range(4)])

def build_estimate_table(board):
    q = [k for k, ch in board.items() if ch == "S"]
    table = {k: [0]*4 for k in q}
    while q:
        nq = []
        for item in q:
            dist = table[item]
            for i, d in enumerate([1, -1, 1j, -1j]):
                ii = d + item
                if ii in table:
                    continue
                if board[ii] == "#":
                    continue
                ddist = dist[:]
                ddist[i] += 1
                table[ii] = ddist
                nq.append(ii)
        q = nq
    return table


def neighbors(board, poss):
    rv = []
    for d in [1, -1, 1j, -1j]:
        rv.append(tuple([c if board[c := pos + d] != "#" else pos for pos in poss]))
    return rv

counter = 0

def solve(board):
    global counter
    starts = tuple(k for k, ch in board.items() if ch == "@")
    ends = tuple(k for k, ch in board.items() if ch == "S")
    ests = build_estimate_table(board)
    q = [(d(starts, ests), 0, -1, starts)]
    seen = {q[0][2]}
    while q:
        ed, n, _, item = heapq.heappop(q)
        if item == ends:
            return n
        for item in neighbors(board, item):
            if item in seen:
                continue
            seen.add(item)
            # ed = max([abs((c := p - e).real) + abs(c.imag) for p, e in zip(item, ends)]) + n + 1
            ed = d(item, ests) + n + 1
            heapq.heappush(q, (ed, n + 1, counter, item))
            counter += 1
    return -1

# print(math.prod(solve(board) for board in boards))
for board in boards[:]:
    start = time.monotonic()
    soln = solve(board)
    # cProfile.run('solve(board)')
    print(soln, time.monotonic() - start)


