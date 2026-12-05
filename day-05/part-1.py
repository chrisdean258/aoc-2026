#!/usr/bin/env python3

import fileinput

line = fileinput.input().readline()

buttons = [l[1:-1] for l in line.split()]
seen = {0}

for i in range(3):
    for state in seen.copy():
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
            seen.add(new)

print(sum(seen))



