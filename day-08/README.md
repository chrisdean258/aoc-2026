# Day 08

## Part 1

Given a starting string and an algorithm to continually product letter, produce
a substring at a certain reasonable length into the string.

Wow. Implement the algorithm as described

```python
import fileinput

with fileinput.input() as f:
    seed = f.readline().split()[-1]
    start = int(f.readline().split()[-1])
    length = int(f.readline().split()[-1])

l = 0
while len(seed) < start + length:
    seed += seed[l:2 * l + 1][::-1]
    l += 1

print(seed[start-1:start-1+length])
```

There is some futzing about with reversing the string but in general for step n
take the characters from `n` to `2*n` (inclusive), reverse them, and stick them
on the back. Repeat until the string is long enough to contain the password and
pick out the password


## Part 2

Oh actually the password starts 100_000_000_000_000 places farther to the
right. That's 100 trillion or about 2 ^ 46. That's a big number. Even a square
root algorithm will be slow, so we'll need something logarithmic or faster.

Our general approach here is to find a way to take an index and to see where
the character at that index came from. Then do that for every index in the
password and we should be able to read out the password character by character.

For small examples let's look at index 8

8 came from the substring where we copied over 1 character. We started that
substring at index 0. 8 is at index 0 in the substring copied over. In this
case that is also index -1. Since we reversed the range index -1 maps to the
original substring index 0. The original substring began at 0 and so our final
character was take from 0

Taking this general algorithm let's start filling out the table

| Index | Substring length | Origin Substring Start | Target substring start | Negative Index | index in origin | Final Index |
|-------|------------------|------------------------|----------------------- |----------------|-----------------|-------------|
| 8     | 1                | 0                      | 8                      | -1             | 0               | 0           |
| 9     | 2                | 1                      | 9                      | -1             | 1               | 2           |
| 10    | 2                | 1                      | 9                      | -2             | 0               | 1           |
| 11    | 3                | 2                      | 11                     | -1             | 2               | 4           |
| 12    | 3                | 2                      | 11                     | -2             | 1               | 3           |
| 13    | 3                | 2                      | 11                     | -3             | 0               | 3           |
| 14    | 4                | 3                      | 14                     | -1             | 3               | 6           |

So how do we find some of these values for larger numbers? 

We can see the string length after step N is 8 + 1 + 2 + 3 + ... + N.
This is 8 plus the Nth triangular number so we can simplify to 8 + N(N+1)/2

So for index I if we have `8 + N(N-1)/2 <= I < 8 + N(N + 1) / 2` We can say the
`I` came from the substring with N elements. 

```
8 + N(N-1)/2 <= I
N(N-1) + 16 <= 2I
N^2 - N -2I + 16 <= 0
```

So we have a quadratic in N.

This give zeros at 
```
N = (1 +- sqrt(1 - 4 * (-2I + 16))) / 2
```

We are only worried about the positive root so `N = (1 + sqrt(1 - 4 * (-2I +
1))) / 2`. This is not guaranteed to be an integer though so we can take the
floor. This is because of the `<=` in the equation and the fact that WE are
working with positive integer.

Alright, now N is the length of the substring. It was copied starting at N - 1.
We can calculate the target substring start by the Nth triangular number + 8

Out target substring index is then our original index minus our target start
index and we can calculate the origin index with N and our target index and add
that to the origin start to get the final index.

This roughly maps an index to its square root, so repeated application should
approximately half the number of bits each time. TO get down to a small number
of bits So for an n bit number this give `O(log(n))` or `O(log(log(v))` for
input value v. That's a bit faster than logarithmic.

Anyway here is the final code

```python
import fileinput
import math

with fileinput.input() as f:
    seed = f.readline().split()[-1]
    pstart = int(f.readline().split()[-1])
    plength = int(f.readline().split()[-1])

pstart += 100000000000000

def cal_reduced_idx(idx):
    N = int((1 + math.sqrt(1 - 4 * (-2 * idx + 16))) / 2)
    origin_start = N - 1
    target_start = origin_start * (origin_start + 1) // 2 + 8
    target_index = idx - target_start
    origin_index = N - 1 - target_index
    return origin_start + origin_index

r = ""
for val in range(pstart-1, pstart + plength-1):
    while val >= len(seed):
        val = cal_reduced_idx(val)
    r += seed[val]
print(r)
```

## Final Grade

A. This problem rocks. Classic small input, huge input AOC problem. After
yesterday's disaster, a nice algorithmic reverse engineering problem is great.

Final Times:
Part 1: 00:07:35
Part 2: 01:03:18
Total:  01:10:53

