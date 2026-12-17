#!/usr/bin/env python3

import fileinput
import math
import heapq
import time
# import profiling.tracing
from collections import defaultdict
import numpy as np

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

def d(pts, es):
    m = pts - es
    return np.max(np.abs(m.real)) + np.max(np.abs(m.imag))

col = np.array([[1], [-1], [1j], [-1j]])

def neighbors(board, fcb, pos):
    colp = np.repeat(col, len(pos), axis=1)
    a = pos + colp
    contains = np.isin(a, fcb)
    return a * contains + pos * (1 - contains)

counter = 0

def solve(board):
    global counter
    starts = np.array([k for k, ch in board.items() if ch == "@"])
    ends = np.array([k for k, ch in board.items() if ch == "S"])
    fcb = [k for k, ch in board.items() if ch != "#"]
    q = [(d(starts, ends), 0, -1, starts)]
    seen = {q[0][-1].tobytes()}
    while q:
        ed, n, _, item = heapq.heappop(q)
        if (item == ends).all():
            return n
        for item in neighbors(board, fcb, item):
            bts = item.tobytes()
            if bts in seen:
                continue
            seen.add(bts)
            ed = d(item, ends) + n + 1
            heapq.heappush(q, (ed, n + 1, counter, item))
            counter += 1
    return -1

# print(math.prod(solve(board) for board in boards))
for board in boards[:]:
    start = time.monotonic()
    soln = solve(board)
    # profiling.tracing.run('solve(board)')
    print(soln, time.monotonic() - start)


