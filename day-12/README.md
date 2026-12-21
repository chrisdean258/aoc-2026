# Day 12

Final Day hope this is a good one (ominous foreshadowing)

## Part 1

The final day of the AOC is a 1 parter, but it really has the scope of a 2
parter.

In this one the request is that we find our way through a massive maze.
Particularly we have rooms that are specified both as a small piece of the maze
and as a recursively defined grid of other rooms. For this one you have to
expand the recursive definitions 8 times then apply the small piece and find a
shortest path through the maze from the left side to the right side

### The thing to notice

In the specification, the smallest sections only have one entrance and exit on
each wall.

Not stated in the write up but by the construction of the maze, when the rooms
are expanded they also only have one exit on each wall. In this solution I
labeled those with the imaginary units of the vector taken when entering
through that entrance, when you consider the real part as moving down rows as
it increases and the imaginary part as moving to the right across columns as it
increases, which is rotated 90 degrees from the traditional imaginary axis but
I've used it a lot in these right ups and this is the first time I've even
noticed the rotation.

Without this, this problem is not really feasible without some serious
computational power so I see why... but I hate having to derive something not
specified from the problem write up by looking at my input. Feels not in the
spirit of programming puzzles. I want to solve the puzzle as presented.

### Solution

Anyway, we use dynamic programming to solve the puzzle at each level before
applying a recursive de-nesting and solving at a higher level.

First find paths from the 4 doors to each of the other doors in non recursive
room definitions using BFS. Then use those distances to find the distances in
the recursive definition applies once, twice, three times, etc using Dijkstra's
algorithm. Technically, by construction there is only one path from each door
to each other door, so weight tracking BFS should be fine either way but alas I
did not do that, but maybe I will later.


The recursive definition path finding is similar to day 9 where each cell has
four nodes that connect to its neighbor's cells.

```python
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
```

The edge distances from the doors are calculated and then only the relevant
door to door distance is recorded from the next step. Impossible paths are not
in the map so validity of an edge is important to consider when propagating
edge weights to the next level.

## Final Score

Yeah this one gets a D from me. Ok problem, but needed to be stated in the
write up that rooms only have one entrance in the recursive case because my
early attempts just did not terminate.

Final Times:
Part 1: 03:55:13
Part 2: 00:00:08
Total:  03:55:21
