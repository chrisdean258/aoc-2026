#!/usr/bin/env python3

import fileinput
from collections import deque
import sys

sys.setrecursionlimit(1000000000)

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
trace_r = {v:k for k,v in traces.items()} | {"#": 0, '.': 15}
def do_test(v, vp, i, j, chs, val):
    c = getb(i, j)
    if c in chs:
        v |= val
    elif c != ".":
        vp |= val
    return v, vp

def resolve(i, j):
    v = 0
    vp = 0

    v, vp = do_test(v, vp, i, j-1, "FL-", 8)
    v, vp = do_test(v, vp, i, j+1, "J7-", 2)
    v, vp = do_test(v, vp, i-1, j, "F7|", 1)
    v, vp = do_test(v, vp, i+1, j, "LJ|", 4)

    if c := traces.get(v):
        setb(i, j, c)
        return True

    if c := traces.get(vp ^ 15):
        setb(i, j, c)
        return True
    return False


changes = 1
while changes != 0:
    changes = 0
    for i in range(N):
        for j in range(N):
            if board[i][j] != ".":
                continue
            changes += resolve(i, j)


target = N * N - sum(c == "#" for row in board for c in row)

def check_loop_length(i, j):
    seen = set()
    s = [(i, j)]
    while s:
        i, j = s.pop()
        if board[i][j] == '.':
            return None
        if (i, j) in seen:
            continue
        seen.add((i, j))
        v = trace_r[board[i][j]]
        if v & 1: s.append((i - 1, j))
        if v & 4: s.append((i + 1, j))
        if v & 2: s.append((i, j + 1))
        if v & 8: s.append((i, j - 1))
    return len(seen)


def recursive_fill_in(i, j):
    if i == j == N - 1:
        return True
    if j == N:
        return recursive_fill_in(i + 1, 0)
    if board[i][j] != '.':
        return recursive_fill_in(i, j + 1)
    if resolve(i, j):
        check = check_loop_length(i, j)
        if check == target:
            return True
        if check is not None:
            board[i][j] = '.'
            return False
        if recursive_fill_in(i, j + 1):
            return True
        board[i][j] = '.'
        return False
    if getb(i+1, j) != '.' or getb(i, j+1)!= '.':
        return False

    setb(i + 1, j,"|")
    r = resolve(i, j)
    setb(i + 1, j, '.')
    if r and recursive_fill_in(i, j + 1):
        return True
    board[i][j] = "."

    setb(i, j + 1, "-")
    r = resolve(i, j)
    setb(i, j + 1, ".")
    if r and recursive_fill_in(i, j + 1):
        return True
    board[i][j] = "."
    return False



print(recursive_fill_in(0, 0))

mapping = "|-F7LJ#", "│─┌┐└┘ "


print("\n".join("".join(b) for b in board).translate(str.maketrans(*mapping)))
print()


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

