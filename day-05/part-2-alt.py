#!/usr/bin/env python3

import fileinput
import itertools

line = fileinput.input().readline()

buttons = [l[1:-1] for l in line.split()]
seen = {0}
prev_len = 0

while True:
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
            if new <= 9999:
                seen.add(new)
    if len(seen) == prev_len:
        break
    prev_len = len(seen)

print(sum(seen))



