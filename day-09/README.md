# Day 09

This one was a doozy

## Part 1

Given a board with given lines running through it, deduce the necessary
existance of necessarily extant lines.

Most cell of the board has a line running through it which is represented by a
letter. The line touches two of the borders (top, bottom, left, right) of the
cell and does not touch the other 2. Each of the ways a line can run through a
cell is represented by a specific character. A cell not containing a line is a
"#". The line cannot run off the board.


We tackled this problem with two observations:

1. If two of cell A's neighboring cells' lines run into cell A, Then we can
   determine cell A by having it's line connect to those cells
2. If two if cell A's neighbors lines are known and they both do not run into
   cell A, we can dtermine cell A as having a line connectin its other two
   neighbors

Run these rules over every cell until no more cells get resolved and that's
part 1.


Specifically in this one I encoded every character as a two bit masks. The
first shows known which directions we know a cell's line must go and the second
shows the directions we know a cell's line must not go. If one of the bitmasks
have exactly 2 set bits, then we can use a mapping from that bitmask back to
the proper character (in the negative case we can invert the mask to find the
character).

In my implmentation I use up a 1, right as 2, down as 4, and left as 8.

In part 2 this procedure is encapsulated in the `resolve()` function

```python
import fileinput
from collections import deque

board = [list(line.strip()) for line in fileinput.input()]
N = len(board)
LAST = N-1

def setb(i, j, ch):
    global changes
    if 0 <= i < N and 0 <= j < N:
        board[i][j] = ch

def getb(i, j):
    if 0 <= i < N and 0 <= j < N:
        return board[i][j]
    return "#"


traces = { 5: "|", 10: "-", 6: "F", 12: "7", 3: "L", 9: "J" }
def do_test(v, vp, i, j, chs, val):
    c = getb(i, j)
    if c in chs:
        v |= val
    elif c != ".":
        vp |= val
    return v, vp

changes = 1
while changes != 0:
    changes = 0
    for i in range(N):
        for j in range(N):
            if board[i][j] != ".":
                continue
            v = 0
            vp = 0

            v, vp = do_test(v, vp, i, j-1, "FL-", 8)
            v, vp = do_test(v, vp, i, j+1, "J7-", 2)
            v, vp = do_test(v, vp, i-1, j, "F7|", 1)
            v, vp = do_test(v, vp, i+1, j, "LJ|", 4)

            if c := traces.get(v):
                setb(i, j, c)
                changes += 1

            if c := traces.get(vp ^ 15):
                setb(i, j, c)
                changes += 1


print("\n".join("".join(b) for b in board))

cost = {
    "|": 2,
    "-": 3,
    "F": 5,
    "7": 7,
    "L": 11,
    "J": 13,
}

s = 0
for i in range(N):
    for j in range(N):
        rf = 1 + i + 1000 * j
        s += rf * cost.get(board[i][j], 0)
print(s)

```

Oh yeah the final cost map is related to how the answer needs to be reported.
It's in the AOC problem description, not really intersting in terms of actually
solving the problem.


A few things that made this easier:

1. The `getb()` function returns "#" for invalid indices. This directly outside
   the grid is inaccessible, but we did not have to write specific logic for
   that
2. Just iterating over the board until things stop resolving is much easier
   than keeping track of changes and how those might propagate through the
   board

## Part 2

In this part we learn that the entire line is one big loop and we need to
determine how it must be laid out.

Conceptually this one is simple:
1. Run part 1
2. For each unresolved cell, try out every character that fits there
   - If a try makes a small loop, or there are no valid characters backtrack
     try a different character at an earlier step
3. If you reach the end without making any loops ther you have the answer. 


#### Notice:

- We only have to make a guess if a cell cannot be resolved.
  - We can only create a loop if we resolve a cell
    - If we make a too small loop, then we need to backtrack
- If you make guess in natural order then whenever you encounter a cell it is
  gauranteed to have 2 resolved neighbors (up and left)
- You only need to enumerate possibilities if the character has one positive
  line constrain and one negative. In that case you know the cell has the line
  out one way (either top or left by iteration order) and you only need to test
  whether it goes out the bottom or right

So here is the code:
```python


target = N * N - sum(c == "#" for row in board for c in row)
def recursive_fill_in(i, j):
    if i == j == N - 1:
        return True
    if j == N:
        return recursive_fill_in(i + 1, 0)
    if board[i][j] != '.':
        return recursive_fill_in(i, j + 1)
    if resolve(i, j):
        check = check_loop_length(i, j)
        if check == target:
            return True
        if check is not None:
            board[i][j] = '.'
            return False
        if recursive_fill_in(i, j + 1):
            return True
        board[i][j] = '.'
        return False
    if getb(i+1, j) != '.' or getb(i, j+1)!= '.':
        return False

    setb(i + 1, j,"|")
    r = resolve(i, j)
    setb(i + 1, j, '.')
    if r and recursive_fill_in(i, j + 1):
        return True
    board[i][j] = "."

    setb(i, j + 1, "-")
    r = resolve(i, j)
    setb(i, j + 1, ".")
    if r and recursive_fill_in(i, j + 1):
        return True
    board[i][j] = "."
    return False
```

The early logic takes care of the iteration and skipping determined character.
Then:
1. Try to resolve the character
   1. If so, make sure it doesn't make a small loop (using dfs here)
      ```python
      def check_loop_length(i, j):
          seen = set()
          s = [(i, j)]
          while s:
              i, j = s.pop()
              if board[i][j] == '.':
                  return None
              if (i, j) in seen:
                  continue
              seen.add((i, j))
              v = trace_r[board[i][j]]
              if v & 1: s.append((i - 1, j))
              if v & 4: s.append((i + 1, j))
              if v & 2: s.append((i, j + 1))
              if v & 8: s.append((i, j - 1))
          return len(seen)
      ```
      If it does, then return false to say that some previous guess has failed
      If it makes a loop of the `target` size, we're done
   2. Try to continue the iteration. If this succeeds then we succeed. If it
      fails, then reset the character to '.' and return False to indicate the a
      previous guess failed.
2. Check that both the right and down cells are '.'. If any of those are not
   '.', then the cell failed to resolve due to bad constraints. Return false to
   indicate a bad previous guess
3. Resolve as if the cell's line goes out the bottom (we do this by temporarily
   writing the cell below as a '|' and calling resolve) and continue iteration.
   If this fails, resolve the cell as the line goes out the right and continue
   iteration. If both fail then a previous guess is wrong and we need to
   backtrack

Simple in principle but this took a long time to get right. Once done the final
number to calculate is the same code as in part 1.

## Final Grade

B. I'm not sure how this could have been made better but there is just a lot of
work to do in the converting back and forth between the character and bitmask
representation that made this one feel really fiddly. The algorithm is super
specific has a lot of edge cases. It took almost an hour to realize that I
needed to make sure that the resolve call failed because of underconstrain
rather than overconstraint. It was a real beast

Times:
Part 1: 01:30:00
Part 2: 02:44:30
Total:  04:14:30
