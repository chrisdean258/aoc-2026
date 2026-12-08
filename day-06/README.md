# Day 06

## Part 1

Today we are given a representation of a grid as collection of edges between
vertices and we need to find the center vertex. I chose to do this by iterating
through edges and nodes with certain conditions to find the one in the center.
This ended up being a bad decision going into part 2.

But any way, first I parsed the graph into an adjacency list and found the
size of the square grid by taking the square root of the number of vertices

Then I found a node with only 2 neighbor nodes. This must be one of the
corners. Then I found the common neighbor between its two neighbors and that
must be the next one diagonally in from the corner. This can be repeated so
long as previously visited nodes are excluded to prevent going backwards.

After `size // 2` steps you will be at the center

```python
import fileinput
import math

from collections import defaultdict


edges = defaultdict(set)

for line in fileinput.input():
    n1, _, rest = line.strip().partition("-")
    for n2 in rest.split(","):
        edges[n1].add(n2)
        edges[n2].add(n1)


size = int(math.sqrt(len(edges)))

node = None
for node, es in edges.items():
    if len(es) == 2:
        break

exclude = set()
targets = set()
for _ in range(size // 2):
    targets = edges[node] - targets
    t1, t2 = targets
    node = (edges[t1] & edges[t2] - {node}).pop()
print(node)
```

Wow, day 3 of using set difference. Apparently I'm on a roll with this one.

## Part 2

And here's where my approach to part 1 bit me in the butt. In this part we need
to find out where in physical space the node "2026" is given the locations of
nodes "1", "2", and "3". This means we actually need to build the grid in
memory, find the coordinates in the memory grid for "1", "2", "3", and "2026"
and use some math to map the grid coordinates onto real coordinates.

### Build the grid

First I identified one corner and put it at `grid[0][0]` then arbitrarily
picked one of its neighbors and followed it down the line (from `grid[0][1]` to
`grid[0][size-1]`)by picking its neighbors with the minimum number of neighbor
nodes. These nodes with fewer neighbors must lie along the edge. Then I chose
the other neighbor of the one at `grid[0][0]` and it must be at `grid[1][0]`.

Then we fill out the rest of the grid by looking at the neighbors of the square
we just placed and choosing the neighbor with 2 already placed neighbors to
place next in the row. When going down a row, simply look at the only unplaced
neighbor of the node in the first column in the row that just got finished.

```python

import math
import fileinput
from collections import defaultdict

edges = defaultdict(set)

for line in fileinput.input():
    n1, _, rest = line.strip().partition("-")
    for n2 in rest.split(","):
        edges[n1].add(n2)
        edges[n2].add(n1)


size = int(math.sqrt(len(edges)))
grid = [[None] * size for _ in range(size)]

placed = set()
node = None
for node, es in edges.items():
    if len(es) == 2:
        break

first_node = node
for j in range(size):
    grid[0][j] = node
    placed.add(node)
    targets = edges[node] - placed
    node = min(targets, key= lambda n: len(edges[n]))


for i in range(1, size):
    for node in edges[first_node]:
        if node not in placed:
            break
    first_node = node
    for j in range(size):
        grid[i][j] = node
        placed.add(node)
        for node in edges[node]:
            if node in placed:
                continue
            if sum(other_node in placed for other_node in edges[node]) == 2:
                break

```

If I had been smart I would have jumped directly to this for part one.

j
### Figure out where things are

We are given the coordinates 
```
The light with ID 1 goes at coordinates 47,30.
The light with ID 2 goes at coordinates 29,59.
The light with ID 3 goes at coordinates 56,35.
```

And need to find where the light with ID 2026 goes.

Given the arbitrary nature of the placements, I chose to go with the linear
algebra approach to this one.

First I find all the coordinates with ids "1", "2", and "3" and encode them
into a with the `i`s and `j`s corresponding the grid indexed at `grid[i][j]`.
The last row is all `1`s, as this allows the matrix to represent translation as
well as rotation and reflection. I cannot justify why this is true but it is a
well known fact in graphics programming.

```
A = |i1 i2 i3|
    |j1 j2 j3|
    | 1  1  1|
```
Then I define our matrix of given values
```
B = |47 29 56|
    |30 59 35|
    | 1  1  1|
```

So now there is some unknown 3x3 matrix `C` such that `C * A = B` or `C = B *
inv(A)` This matrix when multiplied by the vector of the location of node
"2026" will give us the final location 


```python
def find(node):
    for i in range(size):
        for j in range(size):
            if grid[i][j] == node:
                return i, j

one = find("1")
two = find("2")
three = find("3")
tts = find("2026")

A = np.array([
    [*one, 1],
    [*two, 1],
    [*three,1]
]).T

B = np.array([
    [47, 29, 56],
    [30, 59, 35],
    [1,1,1]
])

print((B @ np.linalg.inv(A) @ np.array([*tts, 1]).T))
```

### Final Grade

A. Yeah this problem really made me think. Part 1 was straight forward but
actually rendering the given graph into the grid was tricky and took a good 30
minutes for me to figure out how to do. 

I'm sure there's a cleaner way to do the second part of part 2, but honestly,
given the arbitrary position we're handed as a part of the problem, I don't see
it. I assume it has something to do with looking at rotating the grid about the
center and then checking if the points line up, but as a general solution I'm
happy with the matrices. I might come back to it to see if I can do the
calculations without using floats.

Good problem. Would recommend to a friend

Final times:
Part 1: 00:15:24  
Part 2: 01:01:41  
Total:  01:17:05   


### Post Solution notes

Alright, here's the keys to what I missed night of:

1. Given the three known coordinates we can determine that the distance between
   adjacent nodes is 1. This is because there must be a whole number of squares
   between nodes and were given nodes that fall with first coordinates at 47,
   29, and 56. The greatest common divisor of these three numbers is 1, so we
   do not have a scaling factor.
2. To transform a vector (from one node to another) from our grid to the given
   coordinate system, we only need to decide whether to swap the two elements,
   and whether to negate the two elements.

This I give you

```python
def find(node):
    for i in range(size):
        for j in range(size):
            if grid[i][j] == node:
                return i, j

one = find("1")
two = find("2")
tts = find("2026")

one_t = (47, 30)
two_t = (29, 59)


ti = two[0] - one[0]
ei = two_t[0] - one_t[0]
tj = two[1] - one[1]
ej = two_t[1] - one_t[1]

swap = False
if abs(ti) != abs(ei):
    swap = True
    ti, tj = tj, ti

neg_i = False
if ti == -ei:
    neg_i = True

neg_j = False
if tj == -ej:
    neg_j = True

i = tts[0] - one[0]
j = tts[1] - one[1]

if swap:
    i, j = j, i
if neg_i:
    i = -i
if neg_j:
    j = -j

print(one_t[0] + i, one_t[1] + j)
```

First, find the nodes. We do not need to find "3", as we only used it to
determine the scale factor (1) statically. Then look at the vector from grid
"1" to grid "2" and compare it to the expected vector from given coordinates of
"1" to "2". Record if a swap is needed and what elements should be negated.

Then look at the the grid vector from "1" to "2026". Replay the swaps and
negations and add it to the coordinate vector to "1" to find the final location.

Definitely a trick heren that the grid and real world spacing matched but that
has to be  derived, and its also worth noting that it does assume that the grid
is aligned to the coordinate system (otherwise we would be pretty boxed in to
using linear algebra).

Anyway, knowign that I'm pretty happy with my numpy based solution as it seems
to make the fewest ungiven assumptions, even though it ends up using floating
point

#### Post Post note:

This gets a lot easier if you encode the coordinates as complex numbers

```python
def find(node):
    for i in range(size):
        for j in range(size):
            if grid[i][j] == node:
                return i +  j * 1j

one = find("1")
two = find("2")
tts = find("2026")

one_t = 47 + 30j
two_t = 29 + 59j

t = two - one
e = two_t - one_t

r = e / t

print(r * (tts - one) + one_t)
```

Rather than manually figuring out how to rotate and flip the vector, just
divide two complex numbers and that will naturally give you the roation and
flip.

#### And another solution

A solution that doesn't involve rendering a grid, but uses bfs to figure out
the Manhattan distance between nodes:

```python
import math
import fileinput
import numpy as np
from collections import defaultdict
from collections import deque
from functools import reduce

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
```

The bfs returns a diction of distance from a given starting node, edgewise
which is equivalent to Manhattan distance. Then the use the `pts()` function to
generate a Manhattan circle of radius `d`. So for each given point we generate
a circle around that point an then and together all the sets of circle points
and one of the remaining candidates must be the point.

That point will be consistent with the rest of the grid so if adding it to the
list of known values causes other points to not be resolvable then it must be a
false positive. We attempt it vs all the corners, and discard ones that fail.

In my input we got one real and one fake answer and the fake answer could not
resolve all 4 corners.

I understand the 3 points and distances is not enough to locate a 4th point
using Manhattan distance, but I'm not completely sure that this is a general
enough solution to be called a fully general solution.
