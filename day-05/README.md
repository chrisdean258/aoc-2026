# Day 05

## Part 1

Today's problem essentially wanted us to have a series of operations and apply
them to an integer to see resulting integers. For my input we had 8 operations
and we needed to find all terminal states of applying those operations up to 3
times. 

For this one I added all states to a set for deduplication and then ran it
through all the opeartions 3 times and summed up the results. Nothing ground
breaking here, just keep track of everything you see and use the set to
eliminate duplicates.

```python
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
```

## Part 2

This is the first time this year I have outright called the second problem. SO
much so that one of my slow downs on the first problem was re-reading the
description to see if there was a limit on digits.

Anyway, problem 2 wanted us to enumerate all the numbers that we could reach
using these operations with the caveat that any operation that resulted in a
more than 4 digit number did not do anything.

Our strategy is as follows:

In a loop:

For all the numbers that were produced in the previous iteration, apply all the
actions and record them into a set. Then remove previously produced numbers
from that set. If there are no numbers left then stop, otherwise add the newly
produced numbers to the full set of seen numbers and repeat.

```python
import fileinput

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
```

We start the loop with just having seen 0. Making sure to remove previously
seen numbers from the `to_add` set reduces the amount of potential repeated
work.

## Final Grade

Yeah I guess this problem gets a C. Part 1 is dragging it down, because its not
a problem to solve so much as "make sure you can apply the operations
correctly". Part 2 is slightly more interesting, but limiting it to 4 digit
numbers means that even relatively inefficient work reductions could still run
plenty fast. In the following code we do no work reduction and it still runs in
under a second

```python
import fileinput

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
```

Yeah nothing special about this problem except recognizing that there is a
stopping criterion.

I upped it to 6 digits and got a 3 second solve for my first code for part 2
and 27 seconds for my simplified one which seems a little bit closer to what I
would expect for this problem. Maybe 6 or 7 digits would have made this problem
interesting, but at 4 just kinda underwhelming.

Although shout out using set difference two days in a row.


Solve times:
Part 1: 00:20:39
Part 2: 00:05:48
Total:  00:26:27
