# Day 03

## Part 1

We are given a grid of dots (`.`) and hashes (`#`) and are looking to count how
many grid aligned squares are in the grid.

So this is a layered scan: For every line take every hash for those hashes take
every hash to the right of it look down at the line that is below those hashes
by the same as the distance between the hashes and if there are coresponding
hashes at those positions on the grid then that's a square. This is kind of a
tounge twister so let's do an example.

Say line 12 looks like this

```
..............#.................#......
              ^                 ^
              14                32
```

Notice we have hashes at indices 14 and 32. The distance between these hashes
is `32 - 14 = 18`, so look down to line `12 + 18 = 30` and see if it has hashes
at postitions 14 and 32. If so add one to the total number of squares seen

This approach identifies potential top lines of the square and then looks down
to se if the rest of the sqaure is there

### `enumerate()`

This function give us the ability to get back the index and item from an
iterable, not just the item. 

### `Itertools.combination()`

This gives us a way to look at ever pair of hashes we have without repeating a
pair. Note that the first of the two values it returns is the item with the
lower index in the list. This is used to prevent looking at repeats

### Adding a boolean to an integer

If you add a boolean to an integer then its like adding a 0 if the boolean is
false and a 1 if it is true. Very convienient for summing up totals of
candidates that match conditions.


### Putting it together

```python
#!/usr/bin/env python3

import fileinput
from itertools import combinations

board = list(a.strip() for a in fileinput.input() if a)

total = 0
for i, line in enumerate(board):
    points = [j for j, ch in enumerate(line) if ch == "#"]
    for j, jj in combinations(points, 2):
        dist = jj - j
        target_line = i + dist
        if target_line < len(board):
            total += board[target_line][j] == board[target_line][jj] == "#"

print(total)
```

## Part 2

Now we have to find all the squares on the grid, not just the aligned one

We have a similar approach to part 1, but now, instead of just looking at pairs
of points that share a row, we look at all pairs of point.

Note that out list of points spans the grid in row order from top to bottom,
this means the first point that we get back from `combinations` is always the
leftmost point in the top row of the square. To avoid processing duplicate
square, we will reject any points that are not to the right of the first point.
If we don't do this then we will count each square twice. This roughly
corresponds to part 1 where we identifed the top line of the square but in this
case we always find the line from the top left point of the square to the next
point clockwise.

Then we have to find out if the rest of the square is there.

In this case we define a vector `<di, dj> = <ii, jj> - <i, j>` and then
rotate is clockwise 90 degrees to `<-dj, di>` and add it to each of `<i, j>`
and `<ii, jj>` to produce the other candidate points of the square and check
whether or not they are marked with hashes in the grid. In this case we put all
the points that are hashes in a set and use set membership to test because the
corresponding nested if statements that are needed to bounds check if you
director test the grid are gross.

Say we are looking at these two points

```
..........
..#....... <- (1, 2)
..........
......#... <- (3, 6)
..........
..........
```

Then we get this vector

```
..........
..#━━━┓... <2, 4>
......┃...
......v...
..........
..........
```

And rotate it and add it to the two original points to see if those targets are also hashes

```
..........
..#....... <- (1, 2)
..┃.......
..┃...#... <- (4, 6)
..┃...┃...
<━┛...┃... <- (6, 0)
      ┃
    <━┛    <- (8, 4)
```

This also demonstrates why the bounds checking is necessary if you're trying to directly index the grid


### Final Result

```python
#!/usr/bin/env python3

import fileinput
from itertools import combinations


board = list(a.strip() for a in fileinput.input() if a)

points = [(i, j) for i, line in enumerate(board) for j, ch in enumerate(line) if ch == "#"]
points_s = set(points)

total = 0
for (i, j), (ii, jj) in combinations(points, 2):
    if jj > j:
        continue
    di = ii - i
    dj = jj - j

    t1 = (i - dj, j + di)
    t2 = (ii - dj, jj + di)
    total += t1 in points_s and t2 in points_s

print(total)
```

## Final Grade

This is a B- problem, only tricky hang up is using 2 points and looking for the
other 2 points rather than iterating through combinations of all 4 points. I
don't particularly like programming the rotating vectors because I always get
signs messed up. However, saving grace is that this had the absolute classic
AOC feeling of wondering what the second part of the problem could be and when
opening it up feeling like it couldn't possibly have been anything else


## Notes from Later

I converted this to use complex numbers. Its marginally slower but the code is
a lot better IMO.

```python
import fileinput
from itertools import combinations

points = set(i + j * 1j for i, line in enumerate(fileinput.input()) for j, ch in enumerate(line) if ch == "#")

total = 0
for p1, p2 in combinations(points, 2):
    d = (p2 - p1) * 1j
    total += (p1 + d) in points and (p2 + d) in points

print(total // 2)
```

For some reason I am getting the count wrong when I add the check equivalent to this
```python
    if jj > j:
        continue
```

But double counting everything and dividing by 2 is perfectly fine and doesn't
affect time complexity. Its only about 10% savings (for the incorrect result).
I suspect there is a lot that could be optimized here
