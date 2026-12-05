#!/usr/bin/env python3

import fileinput
import itertools

line = fileinput.input().readline()

buttons = [l[1:-1] for l in line.split()]
seen = set()
to_add_prev = {0}

while True:
    to_add = set()
    for state in to_add_prev:
        for action in buttons:
            if action == "oct":
                new = int(f"{state:o}")
            elif action == "bksp":
                new = int(str(state)[:-1] or "0")
            elif "->" in action:
                l, _, r = action.partition("->")
                new = int(str(state).replace(l, r))
            elif action[0] == "/":
                new = state // int(action[1:])
            elif action[0] == "*":
                new = state * int(action[1:])
            else:
                new = int(str(state) + action)
            if new <= 9999:
                to_add.add(new)
    to_add -= seen
    if not to_add:
        break
    seen |= to_add
    to_add_prev = to_add

print(sum(seen))



