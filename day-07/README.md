# Day 07

## Part 1

Given a bunch of relationships between nodes, find thee node labeled "SHOVEL"

Relationships look like one og the following:

```
NODE is at 123,234
NODE is +45,-564 from NODE2
NODE is between NODE2 and NODE3
```

For this one I used DFS to identify what nodes needed to be resolved, stopping
looking or more nodes when I found one with definite coordinates

```python
import fileinput

nodes = {}

class Node:
    def __init__(self, name, spec):
        self.name = name
        self.spec = spec
        self.x = None
        self.y = None

    def dependencies(self):
        if self.spec.startswith("at"):
            return []
        if self.spec.startswith("between"):
            return self.spec.split()[1::2]
        return [self.spec.split()[-1]]

    def resolve(self):
        if self.x is not None:
            return
        if self.spec.startswith("at"):
            self.x, self.y = [int(a) for a in self.spec.split()[-1].split(",")]
        elif self.spec.startswith("between"):
            n1, n2 = self.spec.split()[1::2]
            n1, n2 = nodes[n1], nodes[n2]
            self.x = (n1.x + n2.x) // 2
            self.y = (n1.y + n2.y) // 2
        else:
            dx, dy = [int(a) for a in self.spec.split()[0].split(",")]
            node = nodes[self.spec.split()[-1]]
            self.x = node.x + dx
            self.y = node.y + dy
        print(self.name, self.x, self.y)





for line in fileinput.input():
    node, _, spec = line.strip().partition(" is ")
    nodes[node] = Node(node, spec)

q = ["SHOVEL"]
seen = set()
while q:
    item = q[-1]
    if item in seen:
        nodes[item].resolve()
        q.pop()
        continue
    seen.add(item)
    for other in nodes[item].dependencies():
        if other not in seen:
            q.append(other)

print(
    nodes["SHOVEL"].x,
    nodes["SHOVEL"].y
)
```

Yeah nothing ground breaking here. Write up will not be explaining DFS strategy
further because of part 2

## Part 2

Part 2 wants you to find a different node in the graph, labeled "X". A simple
application if part 1 fails.

I first though this was because the problem writer had done something sneaky
and put the target node on the right side of constraints so that we would have
to handle making edges go both ways. Wow what a cool problem, with edges that
are connected between multiple nodes. What a cool graph search.

So after hacking that together I noticed I was still stuck. Then I realized
that there are more derivation I can make from the information give. For
example if you know that M is between A and B and you know the offset of M to B
and also the coordinates of A then you can resolve the coordinates of M and B.

So I hacked this up and it still failed. Honestly I was at a loss at this
point. So I took to reddit for inspiration. Everyone on reddit was talking
about Gaussian elimination and I was flabbergasted. What does Gaussian
elimination have to do with a graph problem?

Then it hits: All of the constraints are linear. This problem is build a matrix
and vec of constraints and throw it into a solver. Boo

So I did that. Coordinates are encoded as complex numbers (which give me
another idea for better code on a previous day). We assign every node an id and
use those to build the corresponding linear equations into matrices

For constraints of type "NODE is at 123,234": `x_NODE = 123 + 234i`
For constraints of type "NODE is +45,-564 from NODE2": `x_NODE - x_NODE2 = 45 - 564i`
For constraints of type "NODE is between NODE2 and NODE3": `2 * x_NODE - x_NODE2 - x_NODE3 = 0`

Throw these constraints into some numpy matrice and use a least squares solver
to get the locations out. Least squares is necessary here because there are
unrelated nodes that do not have enough info to solve, so we use it to ignore
that extra info. We could also have looked at connected components and only
derived equations from relevant nodes.

```python
from collections import deque
import numpy as np
import fileinput

def coord(s):
    x, y = [int(a) for a in s.split(",")]
    return x + y * 1j


def parse(line):
    match line.split():
        case a,_,_,c:     return coord(c), {a:1}              # at
        case a,_,c,_,b:   return coord(c), {a:1, b:-1}        # from
        case a,_,_,b,_,c: return 0,        {a:2, b:-1, c:-1}  # between

def nodes(line):
    match line.split():
        case a,_,_,_:     return [a]              # at
        case a,_,_,_,b:   return [a, b]           # from
        case a,_,_,b,_,c: return [a, b, c]        # between

lines = [line for line in fileinput.input()]

all_nodes = set()
for line in lines:
    all_nodes.update(nodes(line))

nodes_ids = {}
for i, node in enumerate(all_nodes):
    nodes_ids[node] = i

mat = []
vec = []

for line in lines:
    c, specs = parse(line)
    vec.append(c)
    row = [0] * len(all_nodes)
    for k, v in specs.items():
        row[nodes_ids[k]] = v
    mat.append(row)

mat = np.array(mat, dtype=complex)
vec = np.array(vec, dtype=complex)
x = np.linalg.lstsq(mat, vec)[0]
print(x[nodes_ids["X"]])
```

Fun fact this also solves part 1 (because they are the exact some problem
technically)

## Final Grade:

F: Worst problem we've seen so far by far. Written in such a way as to not
guide you through the problem, but intentionally run you into a wall that when
you finally pull back from you see the answer was linear algebra the entire
time, not something fun. Like after I realized the answer it wasn't fun to write
up. I don't like just throw it in a matrix and have a solver do it and I sure
as hell don't want to write Gaussian elimination.

The best solution I've seen so far for this is
[here](https://topaz.github.io/paste/#XQAAAQCTAgAAAAAAAAAhiAOiE3Xy2HzFN05OCwmeNOqwdmmZliwvIMsgISUWG+O7kZ+tRq0gPgJ6dN/Eqoi6vFxSjli43RlWsN+tefYdFW+XIGT7PxPYcaP5FSYG1l0ZDZCl39eFRIxQyGlux7UZxuvX/Iu572OWUNt7WQEcon0iU4PBLwpeTlKyTuubeZvpl5kFOUKOjmYoRgBZOsR1AAqC53SjwI/GOvMXZNKfC8EiUbbnl/D5rlch5QFvvjq7BgKvPpxYx6EVSpXLeZY85Ag1+vgksJiwiyf78eo0mYnXIzJTo2aYz+mDPX2UnVQRUUet8KAL80aMQdiZPN+Hggm7tn67JcsWbFWs9Tk3sQhXnnmSS8aVJUMduMGQb/FHE2dFzkJmCER2ieTUhK9qFjGuLHcydYTQvXUu7WMbogyM/lHYUtNnTAp4/g2kvG2OWX+3zbHyVhmouwPCa10KsmetrCcQMvMC9l+okrskZ3v/6ZurTw==).
They did it in 16 lines of python with no imports at all and honestly I have
not quite puzzled out how they did the Gaussian elimination on a dictionary
representation of a matrix.

Solve times:
Part 1: 00:27:29
Part 2: 02:27:05
Total:  02:54:34





