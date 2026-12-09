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
        changes += 1

def getb(i, j):
    if 0 <= i < N and 0 <= j < N:
        return board[i][j]
    return "#"


traces = { 5: "|", 10: "-", 6: "F", 12: "7", 3: "L", 9: "J"}
trace_r = {v:k for k,v in traces.items()} | {"#": 0}
trace_r2 = trace_r | {".": 15}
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

            if c := traces.get(vp ^ 15):
                setb(i, j, c)

print("\n".join("".join(b) for b in board))
print()

target = N * N - sum(c == "#" for row in board for c in row)

def can_go_left(i, j):
    return getb(i, j) in "J7-." and getb(i, j - 1) in "FL-."

def can_go_right(i, j):
    return getb(i, j) in "FL-." and getb(i, j + 1) in "J7-."

def can_go_up(i, j):
    return getb(i, j) in "JL|." and getb(i - 1, jRRRRRRRRRRRRRRRR

def can_go_down(i, j):
    return getb(i, j) in "F7|." and getb(i + 1, j) in "JL|."


seen = set()
l = []
start = (0,0)
def dfs(i, j):
    if (i, j) == start and len(l) == target:
        return True
    if (i, j) in seen:
        return False
    seen.add((i, j))
    l.append((i, j))
    if can_go_left(i, j) and dfs(i, j - 1):
        return True
    if can_go_right(i, j) and dfs(i, j + 1):
        return True
    if can_go_up(i, j) and dfs(i - 1, j):
        return True
    if can_go_down(i, j) and dfs(i + 1, j):
        return True
    l.pop()
    seen.remove((i, j))


dfs(*start)
print(l)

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

