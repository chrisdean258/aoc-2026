#!/usr/bin/env python3

import fileinput
from collections import deque

board = [list(line.strip()) for line in fileinput.input()]
N = len(board)
LAST = N-1

def setb(i, j, ch):
    global changes
    if 0 <= i < N and 0 <= j < N:
        board[i][j] = ch

def getb(i, j):
    if 0 <= i < N and 0 <= j < N:
        return board[i][j]
    return "#"


traces = { 5: "|", 10: "-", 6: "F", 12: "7", 3: "L", 9: "J" }
def do_test(v, vp, i, j, chs, val):
    c = getb(i, j)
    if c in chs:
        v |= val
    elif c != ".":
        vp |= val
    return v, vp

changes = 1
while changes != 0:
    changes = 0
    for i in range(N):
        for j in range(N):
            if board[i][j] != ".":
                continue
            v = 0
            vp = 0

            v, vp = do_test(v, vp, i, j-1, "FL-", 8)
            v, vp = do_test(v, vp, i, j+1, "J7-", 2)
            v, vp = do_test(v, vp, i-1, j, "F7|", 1)
            v, vp = do_test(v, vp, i+1, j, "LJ|", 4)

            if c := traces.get(v):
                setb(i, j, c)
                changes += 1

            if c := traces.get(vp ^ 15):
                setb(i, j, c)
                changes += 1


print("\n".join("".join(b) for b in board))

cost = {
    "|": 2,
    "-": 3,
    "F": 5,
    "7": 7,
    "L": 11,
    "J": 13,
}

s = 0
for i in range(N):
    for j in range(N):
        rf = 1 + i + 1000 * j
        s += rf * cost.get(board[i][j], 0)
print(s)

