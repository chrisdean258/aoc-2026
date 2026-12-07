#!/usr/bin/env python3

import fileinput


class defaultdict(dict):
    def __missing__(self, key):
        v = Node(key)
        self[key] = v
        return v


class Node:
    def __init__(self, name):
        self.specs = []
        self.name = name
        self.x = None
        self.y = None
        self.seen = 0

    def __repr__(self):
        return f"<Node {self.name!r}>"

    def dependencies(self):
        if self.x is not None:
            return []
        rv = []
        for spec in self.specs:
            rv += spec.dependencies()
        return rv


    def resolve(self):
        if self.x is not None:
            return
        for spec in self.specs:
            if isinstance(spec, Between):
                if spec.a.seen != 2 or spec.b.seen != 2:
                    continue
                self.x = (spec.a.x + spec.b.x // 2)
                self.y = (spec.a.y + spec.b.y // 2)
            elif isinstance(spec, OtherBetweenMeAnd):
                if spec.other.seen != 2 or spec.endpoint.seen != 2:
                    continue
                self.x = 2 * spec.other.x - spec.endpoint.x
                self.y = 2 * spec.other.y - spec.endpoint.y
            elif isinstance(spec, Offset):
                if spec.n.seen != 2 or spec.n.seen != 2:
                    continue
                self.x = spec.n.x + spec.x
                self.y = spec.n.y + spec.y
        assert self.x is not None


nodes = defaultdict()


class Between:
    def __init__(self, a, b):
        self.a = a
        self.b = b

    def dependencies(self):
        return [self.a, self.b]


class OtherBetweenMeAnd:
    def __init__(self, other, endpoint):
        self.other = other
        self.endpoint = endpoint

    def dependencies(self):
        return [self.other, self.endpoint]

class Offset:
    def __init__(self, n, x, y):
        self.n = n
        self.x = x
        self.y = y

    def dependencies(self):
        return [self.n]

    def counterpart(self, n):
        return Offset(n, -self.x, -self.y)

class Coords:
    def __init__(self, x, y):
        self.x = x
        self.y = y



def parse_spec(spec):
    if spec.startswith("at"):
        return Coords(*[int(a) for a in spec.split()[-1].split(",")])
    if spec.startswith("between"):
        return Between(*[nodes[a] for a in spec.split()[1::2]])
    else:
        coords, _, node = spec.split()
        x, y = [int(a) for a in coords.split(",")]
        return Offset(nodes[node], x, y)



for line in fileinput.input():
    node_name, _, spec = line.strip().partition(" is ")
    node = nodes[node_name]
    spec = parse_spec(spec)
    if isinstance(spec, Coords):
        node.x = spec.x
        node.y = spec.y
        continue
    node.specs.append(spec)
    if isinstance(spec, Offset):
        spec.n.specs.append(spec.counterpart(node))
    if isinstance(spec, Between):
        spec.a.specs.append(OtherBetweenMeAnd(node, spec.b))
        spec.b.specs.append(OtherBetweenMeAnd(node, spec.a))


q = [nodes["X"]]
while q:
    print(q)
    item = q[-1]
    if item.seen:
        item.resolve()
        item.seen = 2
        q.pop()
        continue
    item.seen = 1
    for other in item.dependencies():
        if not other.seen:
            q.append(other)

print(
    nodes["X"].x,
    nodes["X"].y
)




