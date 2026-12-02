# Day 02

## Part 1

In part 1 of today's problem we are given a sequence of the characters "roygbv"
and must find how far we move along the string "roygbv" repeated indefinitely
if whenever we encounter a character in our input we move to the next spot of
that chartacter in the repeated string. We start on "r"

First, we are going to convert the characters to integers, by their index in
"roygbv". This means we can use math to figure out how far each step is.

r => 0
o => 1
y => 2
g => 3
b => 4
v => 5


In this case notice that going from "y" to "b" is going from 2 to 4 so we can
say `"b" - "v" = 4 - 2 = 2`. However going from "b" to "y" gives us `"b" - y" =
2 - 4 = -2`, which is wrong because we never move backward. We can solve this
by knowing that the next "y" is 6 ahead of the and going ahead and adding 6.
This can combined into one expression using the `%` operator with 6 which in
the range of -5 to 5 will add 6 to the negative numbers and leave the positive
numbers alone. `("b" - y") % 6 = (2 - 4) % 6 = 4`

This leaves just one problem to solve: if we go from one character to the same
char, we get a 0 instead of a 6. This can be solved by subtracting 1 inside the
modulo and adding one outside the modulo. For example

```
("v" - "v")     % 6     = (5 - 5)     % 6 =    0 % 6     = 0
vs
("v" - "v" - 1) % 6 + 1 = (5 - 5 - 1) % 6 = (-1) % 6 + 1 = 5 + 1 = 6
```

### Current distance vs encoding previous character

Since we're trying to sum up the entire distance, ovbiously we need to keep
track of how far we've gone in total. But notice that when we move to a letter,
by design that total will have the same value % 6 as that letter's encoding. So
we can just use the current distance instead of rencoding the previous
character. Putting it all together we get

```python
import fileinput

dists = {
    "r":0,
    "o":1,
    "y":2,
    "g":3,
    "b":4,
    "v":5,
}

line = fileinput.input().readline().strip()

current = 0
for ch in line:
    d = dists[ch]
    current += (d - current - 1) % 6 + 1

print(current)
```

Note we don't actually have to reduce `current % 6` in the interior as the
other `% 6` takes care of it.

## Part 2

Now we want to rearrange our input to give the longest distance we can travel.
There are 2 things to notice here:
1. Traveling from one character to that same character is 6 units and that is
   as far as we can go
2. Traveling between colors in the order "rvbgyo" means we are always traveling
   the maximum distance when changing colors

So the strategy is simple: put all characters of a type together then traverse
those groups in the order "rvbgyo". In this case we use a `collections.Counter`
to get the counts of each character then put them back together into a string
with the right number of each character and run it back through our counting
algorithm

```python
import fileinput
from collections import Counter

dists = {
    "r":0,
    "o":1,
    "y":2,
    "g":3,
    "b":4,
    "v":5,
}

current = 0

line = fileinput.input().readline().strip()
c = Counter(line)
line = "".join(ch * c[ch] for ch in "rvbgyo")

for ch in line:
    d = dists[ch]
    current += (d - current - 1) % 6 + 1

print(current)
```

### Improvement

Our approach works pretty well but we do a lot of extra work by manually
building such a big string. We can do this in a lot less memory by only
recording the transition between colors and then do some math on the counts for
how many repeated steps of 6 to take

```python
import fileinput
from collections import Counter

dists = {
    "r":0,
    "o":1,
    "y":2,
    "g":3,
    "b":4,
    "v":5,
}

current = 0

ipt = fileinput.input().readline().strip()
c = Counter(ipt)
line = "".join(ch for ch in "rvbgyo" if ch in c)

for ch in line:
    d = dists[ch]
    current += (d - current - 1) % 6 + 1

current += 6 * (len(ipt) - len(line))

print(current)
```

### Shortcut

Our input it pretty long and definitely contains all the letters, and that
means out "rvbgyo" string will always be "rvbgyo", which is 25 distance. So
without even looking at the input we can say:

```python
import fileinput

print(6 * len(fileinput.input().readline().strip()) - 5)

```

Definitely not a general solution but almost definitely works for inputs
generated for users.

### Golf

As short as I could make it 

```python
print(6*len(open(0).read())-11)
```

I will not be explaining

## Final Thoughs

I had a good time solving this problem. Part 1 had some fun modular math and
part 2 had a very good code reduction. I'm going to give this a B+. Potential
for an A- here but held back by the fact that you dod not have to actually look
at the input to solve part 2.

Part 2 also makes me wonder if there are any shortcuts possible in part 1, but
off the top of my head I can't find any. 
