# Day 11

## Part 1

The problem asks us to apply a series of operations to a single value. These
include addition and subtractoinn using the value and sometimes only applying
those conditionally. 

The given code is extremely close to valid python, so we in this case add jsut
enough code to make it valid python and feed it to `exec()` to do the
evaluation for us

```python
import fileinput

instrs = [line.strip() for line in fileinput.input()]

acc = 2026

for instr in instrs:
    if "if" in instr:
        instr += " else acc"
    exec(instr)

print(acc)
```

Yeah nothing special here, Part 2 much more interesting. Nice to be able to use
generated code though

## Part 2

### Naive approach

This problem asks us to find find all preimages the evaluate to a certain
value. Naively we can just calculate all preimage values and keep track of
them.

In this case when we get a pure mathematical operation, we just apply that
operation to all existing values. When we get a conditional operation, we have
to evaluate whether there is a valid preimage in each of the branches and keep
track of all of those values. 

```python
import fileinput

instrs = [line.strip() for line in fileinput.input()][::-1]

vals = {2026}

for line in instrs:
    parts = line.split()
    match parts[2:5]:
        case ["acc", "+", i]:
            i = int(i)
            new_vals = {v - i for v in vals}
        case [i , "-", acc]:
            i = int(i)
            new_vals = {i - v for v in vals}


    match parts[7:]:
        case []:
            vals = new_vals
        case [">", j]:
            j = int(j)
            v1 = {v for v in vals if v <= j}
            v2 = {v for v in new_vals if v > j }
            vals = v1 | v2
        case ["<", j]:
            j = int(j)
            v1 = {v for v in vals if v >= j}
            v2 = {v for v in new_vals if v < j }
            vals = v1 | v2

print(len(vals))

```

The only problem
```sh
$ grep -c "if" input
90
```

Yikes, with the possible number of preimages to keep track of doubling for
every if statement theres no way we have enough memory (or time) to track all
the possible values. We're going to have to find a new strategy

### Range Mapping

Looking at the example, it seems like values can come in clusters so the
strategy we can use is to track ranges of numbers instead of individual numbers.

There are a lot of ways that you can represent these ranges, but in this case
we represent the ranges as `(low, high)` tuples with low and high both being
included in the range. Alternative ways would be excluding high, or encoding as
`(low, length)`. Either of these could work here but I didn't go with those
because I didn't think either of those encodings made the code better


### Combining range

One of the cores of this algorithm is combinging small ranges into bigger
ranges. Sort the ranges by the low value and keep on combining ranges while
they overlap.

### All together

```python
import fileinput

instrs = [line.strip() for line in fileinput.input()][::-1]

vals = [(2026, 2026)]

def combine(arr):
    arr.sort()
    rv = arr[:1]
    for ll, hh in arr[1:]:
        l, h = rv[-1]
        if h + 1 >= ll:
            rv[-1] = (l, hh)
        else:
            rv.append((ll, hh))
    return rv



for i, line in enumerate(instrs):
    print(f"{i} =>  {len(vals)} => {line}")
    parts = line.split()
    match parts[2:5]:
        case ["acc", "+", i]:
            i = int(i)
            new_vals = [(l - i, h - i) for l, h in vals]
        case [i , "-", "acc"]:
            i = int(i)
            new_vals = [(i - h, i - l) for l, h in vals]


    match parts[7:]:
        case []:
            vals = new_vals

        case [">", j]:
            j = int(j)
            v1 = [(l, h) for l, h in vals if h <= j]
            v2 = [(l, j) for l, h in vals if l <= j < h]
            v3 = [(l, h) for l, h in new_vals if l > j ]
            v4 = [(j, h) for l, h in new_vals if l <= j < h]
            vals = combine(v1 + v2 + v3 + v4)


        case ["<", j]:
            j = int(j)
            v1 = [(l, h) for l, h in vals if l >= j]
            v2 = [(j, h) for l, h in vals if h >= j > l]
            v3 = [(l, h) for l, h in new_vals if h < j ]
            v4 = [(l, j) for l, h in new_vals if l <= j < h]

            vals = combine(v1 + v2 + v3 + v4)


print(sum(h - l + 1 for l, h in vals))
```

## Final Grade

A. Yeah this is cool problem. I like it and range combining (or range
splitting) is a classic AOC technique that is alway fun to revisit. I like that
we were able to use code generation in part 1


