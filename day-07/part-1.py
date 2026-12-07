#!/usr/bin/env python3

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




