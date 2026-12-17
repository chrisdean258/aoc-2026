# Day 10

## Part 1

Today's part 1 asks us to help guide some robots (symbolized as "@") through
some mazes. Each presented board has some number of robots that need to be
guided, but critically, They all have their own independent area and target.
For part 1 each receives separate instructions.

### Things to note:

1. For each robot, it has only one place it's trying to go
2. Robots cannot enter each other's areas but input construction

### The Solution

Yeah this one is just bfs on each subcell. Find the shortest path and return
it. I chose to go "generational" bfs where instead of individually tracking
distances I build a set of all spots of a given distance but there's not much
to this one

Essentially, have a list of nodes, look at all their unvisited neighbors and
form those into the new list. Keep track of how many times you do this.

```python
#!/usr/bin/env python3

import fileinput
import math

boards = [[]]
for line in fileinput.input():
    line = line.strip()
    if not line:
        boards.append([])
    else:
        boards[-1].append(line)

def neighbors(i, j):
    yield i - 1, j + 0
    yield i + 1, j + 0
    yield i + 0, j - 1
    yield i + 0, j + 1

def bfs(board, start): seen = set()
    pts = {start}
    l = 0
    while pts:
        new_pts = set()
        for i, j in pts:
            if board[i][j] == "S":
                return l
            seen.add((i, j))
            for i, j in neighbors(i, j):
                if board[i][j] != "#"  and (i, j) not in seen:
                    new_pts.add((i, j))
        pts = new_pts
        l += 1


def solve(board):
    starts = [(i, j) for i, line in enumerate(board) for j, ch in enumerate(line) if ch == "@"]
    return sum(bfs(board, start) for start in starts)

s = math.prod(solve(board) for board in boards)
print(s)
```

### Notes:

This one also could easily have been encoded as complex numbers 


## Part 2:

Instead of receiving instructions individually, every robot follows every
instruction.

### Things to note:


1. Robots ignore instructions that move them to invalid spots
2. Robots can move off of their target if they receive a valid instruction to
3. This problem is not guaranteed to be solvable given arbitrary mazes but is
   solvable by input construction.

### Solution

This one is a much larger search space, but its still manageable if we use A\*.
A* is a variant of Dijkstra's algorithm that takes into account not just the
total distance seen but also an estimate of the total distance that would be
traversed if that path is taken

For this one we switched to representing the indices as complex numbers. Our
search space then became a tuple of the indices representing the nth robot's
location. The `neighbors()` function does the work of actually calculating the
where the robots will go broadcast each instruction.

For this solution I used the maximum Manhattan distance any robot to it's
target as the distance estimate for A\*. This is an underestimate, so it
satisfies A\*'s need.

Basically, keep a priority queue of all the nodes so far visited keyed on how
far they are form the initial position + an estimate of how far they have to
go. So long as that estimate is an underestimate this will give the right
answer and eliminate looking as bad paths.

Here it is in it's full glory

```python
#!/usr/bin/env python3

import fileinput
import math
import heapq
import time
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

def d(pts, es):
    return max([abs((c := p - e).real) + abs(c.imag) for p, e in zip(pts, es)])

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
    q = [(d(starts, ends), 0, -1, starts)]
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
```

This write up might feel a little shorter than others but honestly these are
just very direct implementations of the given algorithm and there's not much I
can say about them the is at all better than what other's have said. Make sure
to also keep track of the total distance of each node.

Since heaps need `<` and `>` comparable object, and complex numbers are not, I
insert the counter into the tuple and make sure it's incremented every time, so
that will always break ties.

## Final Score

B+. This is a good problem, but I think an A+ version of this problem would be
if that the robots could be addressed individually or as a group. It's not much
of change, but I feel like is just a bit better and might lead people to try to
factor out common command sequences or something, which could lead down the
wrong path or might become a cool project

The code for that just involves modifying neighbor's (something like this but I
haven't full tested)

```python
def neighbors(board, poss):
    rv = []
    for d in [1, -1, 1j, -1j]:
        rv.append(tuple([c if board[c := pos + d] != "#" else pos for pos in poss]))
    l = list(poss)
    for i, loc in enumerate(poss):
        for d in [1, -1, 1j, -1j]:
            if board[c := loc + d] != "#":
                l[i] = c
                rv.append(tuple(l))
                l[i] = poss[i]
    return rv
```

Although I ran this and it was quite a bit slower than part 2, so it might
actually have just hit some complexity limit. 

My solution to part 2 is not particularly optimized so there's probably a lot
of wins that could be made here. One big optimization is to use the max BFS
distance as the estimate for A\*.

Times:
Part 1: 00:14:47
Part 2: 00:38:22
Total:  00:53:09


## Post Solution

So I implemented the BFS based estimates and holy hell it sped
things up. The BFS based estimates sped things up by a factor of about 31.

Basically, precompute a table of ditances that each robot would have to travel
from the square it currently is in the the end. This is done with BFS from the
target square kind of like a backwards part 1. Use that table for estimates
instead of manhattan distance


```python
import fileinput
import math
import heapq
import time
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

def d(pts, estimates):
    return max(estimates[pt] for pt in pts)

def build_estimate_table(board):
    q = [k for k, ch in board.items() if ch == "S"]
    table = {k: 0 for k in q}
    l = 0
    while q:
        nq = []
        for item in q:
            dist = table[item]
            for d in [1, -1, 1j, -1j]:
                ii = d + item
                if ii in table:
                    continue
                if board[ii] == "#":
                    continue
                table[ii] = dist + 1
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
    # profiling.tracing.run('solve(board)')
    print(soln, time.monotonic() - start)
```

Although this is still slow for my proposed problem
