# Day 04

## Parts 1 and 2

These are together today as there was only a single line difference between the
implementations, and it was only dealing with summing subproblem or running it
as a whole big problem.

Today's problem is a little more abstract an involves generating the shortest
string of characters that when repeated over and over again matches another
string of character, with the caveat that the target string might not specify
every single position.

Target string consist of the characters "roygbv" and "?" to indicate that
anything can be matched. As an aside this is the second day we've had a color
problem so I'm wondering if that's part of the theme this year.

My approach to this problem was top use an expanding pattern and match it
against different portions of the target string. The pattern starts as the
beginning of the target string and if there are an "?" they are allowed to
match anything, but crucially, are updated to one of the other characters in
the pattern if they match that character (since our repeated string needs to be
defined at every character unless a bunch of "?"s line up).

So for the example "rgbrgb" we do something like this

```
string = "rgbrgb"

pattern = "r" -- chunks = [ "g", "b", "r", "g", "b"]
           |    ╭────────────╯ 
           v    v
  matches("r", "g")? No, so the pattern must be length > 1
-------------------------- ----------------------------------
pattern = "rg" -- chunks = ["br", "gb"]
           |     ╭───────────╯ 
           v     v
  matches("rg", "br")? No, so the pattern must be length > 2
-------------------------- ----------------------------------
pattern = "rgb" -- chunks = ["rgb"]
           |      ╭───────────╯ 
           v      v
  matches("rgb", "rgb")? Yes, and we have no more chunks left to test, so the length is 3
```

For "?bg?"

```
string = "?bg?"

pattern = "?" -- chunks = [ "b", "g", "?"]
           |    ╭────────────╯ 
           v    v
  matches("?", "b")? Yes and update the pattern to "b"
pattern = "b" -- chunks = [ "g", "?"]
           |    ╭────────────╯ 
           v    v
  matches("b", "g")? No, so the pattern must be length > 1
-------------------------- ----------------------------------
pattern = "?b" -- chunks = ["g?"]
           |     ╭───────────╯ 
           v     v
  matches("?b", "g?")? Yes, update pattern to "bg" and there are no chunks left so length is 2
```

### The Code

#### Common code for both parts

```python
import fileinput

def matches(pattern, string):
    rv = []
    for p, s in zip(pattern, string):
        if p == s or p == "?":
            rv.append(s)
        elif s == "?":
            rv.append(p)
        else:
            return None
    return rv


def solve(string):
    l = 1
    while l < len(string):
        pattern = string[:l]
        for i in range(l, len(string), l):
            pattern = matches(pattern, string[i:i+l])
            if pattern is None:
                break
        else:
            return l
        l += 1
    return l
```

#### Part 1 Driver

```python
print(sum(solve(line.strip()) for line in fileinput.input()))
```

#### Part 2 Driver

```python
print(solve("".join(fileinput.input()).replace("\n", "")))
```

## Final Grade

A-. This is a good problem and I'm a fan of expanding window scans. It is a
classic AOC style problem where the first part is sum of subproblems and the
second is consider the full input as a single problem. Could be an A but for me
the second part was only writing the drive code because the solution I came up
with was fast enough for both parts. 

I expect that the hangup here might be trying to brute force the repeated
string by testing all combinations of characters of increasing lengths, which
is infeasible for part 2, but is probably doable for part 1 as the max length
of any subproblem is 8, but I didn't even consider that method until writing
this part of the write up, and only then because the subproblem whole problem
AOC problems usually have that type of hang up in them. 

Interestingly when I was first reading through this problem I thought it was
going to be dynamic programming, "?" style pattern matching often is.

Solve times:
Part 1: 13:30
Part 2: 2:42
Total: 16:12

## Note From later on

After watching some other solutions on this I came up with a much more straight forward solution

```python
import fileinput

def solve(string):
    for l in range(1, len(string)):
        if all(len(set(string[i::l]) - {"?"}) <= 1 for i in range(l)):
            return l
    return len(string)


print(sum(solve(line.strip()) for line in fileinput.input()))
print(solve("".join(fileinput.input()).replace("\n", "")))


```

This one looks at every `l`th character for increasing values of `l` and sees
if they are all the same or a "?". By converting the string slices into a set
and removing "?" we can easily test if that a single character by looking at
the length of the set. 

I like this solution because it uses the third parameter of string slices and
set differences, both of which are not super utilized in programming in
general. This also just feels a lot cleaner than substituting the "?" in the
pattern in the above solution, pulling together characters that need to be the
same, rather than creating an updating a pattern to solve apply against chunks.

