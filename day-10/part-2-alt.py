#!/usr/bin/env python3

import fileinput
# import math
import time
# import profiling.tracing
from collections import defaultdict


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


def neighbors(board, pos):
    rv = []
    for d in [1, -1, 1j, -1j]:
        rv.append(tuple([c if board[c := loc + d] != "#" else loc for loc in pos]))  # Noqa:E501
    return rv

def rev_neighbors(board, pos):
    # pos: Vec<Complex>
    rv = []
    for d in [1, -1, 1j, -1j]:
        pass


def step(board, poss):
    return set(n for loc in poss for n in neighbors(board, loc))

def rev_step(board, poss):
    return set(n for loc in poss for n in rev_neighbors(board, loc))




def solve(board):
    starts = tuple(k for k, ch in board.items() if ch == "@")
    ends = tuple(k for k, ch in board.items() if ch == "S")
    forward_q = [starts]
    backward_q = [ends]
    forward_seen = {starts}
    backward_seen = {ends}
    ll = 0
    while forward_q or backward_q:
        ll += 1
        nbs = step(board, forward_q)
        nbs -= forward_seen
        if nbs & backward_seen:
            return ll
        forward_q = nbs

        ll += 1
        nbs = rev_step(board, backward_q)
        nbs -= backward_seen
        if nbs & forward_seen:
            return ll
        backward_q = nbs

    return -1


# print(math.prod(solve(board) for board in boards))
for board in boards[:1]:
    start = time.monotonic()
    soln = solve(board)
    # profiling.tracing.run('solve(board)')
    print(soln, time.monotonic() - start)
