# Day 01

## Part 1

Part 1 starts out strong with asking us to find the three most common numbers
from a list and multiply them together. For this problem we will tackle it in 3
stages

### Stage 1: Input

For simple problems like this one the way I recommend to provide input into out
solver program is to copy the example and input from the Advent of Code site
into local files. I call mine `example` and `input`, respectively. 

The `example` file for this problem looks as follows:
```
57
57
55
57
76
78
57
45
43
78
43
76
43
78
57
45
57
76
43
43
76
```

Once you have local files I recommend using the `fileinput` module to get the
input into the program. `fileinput` is a built in python module that takes
input from either `stdin` or a file specifies the first aregument to the
program. In this case it allows you to run the program in one of the following
ways

```sh
$ ./part-1.py example
# or
$ ./part-1.py < example
```

If you call the `fileinput.input()` method you can iterate over the
lines of the file using a for loop or list comprehension. Not that
the lines you recieve back from this iterator will include the
newline character at the end.


### Stage 2: Parsing

Now that we have each one of the lines as a string with a newline, we need to
clean it up and convert it to an integer. Use python's `string.strip()` method
to remove any whitespace (including newlines) from the ends of the string and
then pass it to `int()` to convert it to an integer. 

```python
int(line.strip())
```

### Stage 3: Counting

This part would be hard but we're going to use python's built in
`collections.Counter` class to do the counting for us. We simple pass all the
integers we have produced to the Counter and it has a nice function
`counter.most_common()` that will give us the most common items from the
collection, and their counts of how often they appear. In this case we can even
call `counter.most_common(3)` to get the 3 most common items.


```python
counter = Counter(int(line.strip()) for line in fileinput.input())
most_common = counter.most_common(3)
print(most_common)
```

output:
```
[(57, 6), (43, 5), (76, 4)]
```

#### Generator expressions

In this line we use a generator expression to pass all the data to the Counter.
```python
counter = Counter(int(line.strip()) for line in fileinput.input())
```

This is just a pretty compact way to express the loop over all the lines. For
every line in the input, convert it to an integer and then pass all those to
the Counter.

### Finishing up:

Now we just have to pull all the data we want out of `most_common`, which in
this case is the first element of each, and then multiply it all together using
`math.prod` to multiply together all the elements of the list

```python
#!/usr/bin/env python3

import fileinput
import math

from collections import Counter

counts = Counter(int(line.strip()) for line in fileinput.input())
most_common = counts.most_common(3)
most_common_nums = [num[0] for num in most_common]

print(math.prod(most_common_nums))
```

## Part 2

This part wants us to print out the product of the three least common elements
of the list. This is largely the same as part 1, but Counter does not have a
`.least_common()` method. Since `.most_common()` with no number will give us a
list of all the counts of all the elements we can take the last 3 elements of
the list.

```python
most_common = counts.most_common()[-3:]
```

#### List slicing and negative indexing

Python support list slicing, which is a way of make a sub lsit out of a list.
`l[a:b]` will make a list from index a to (but not including) index b. It may
seem weird that it doesn't include index `b` but it means that `l[a:b] + l[b:c]
== l[a:c]` which means you don't have any pesky `+1` or `-1`. Its often the
behavior that makes most sense.

If there is nothing on the left of the colon that means "from the list's
beginning" and if there is nothing on the right that means "to the list's end"

Negative indices mean count back from the end of the list (e.g. the last
element is index -1). They can also be used in slicing.

So in this case `counts.most_common()[-3:]` will take from the `-3`rd element
(i.e. 3rd element from the end of the list) to the end of list which is the
last 3 elements of the list that we're loosing for


### Finishing up:

```python
#!/usr/bin/env python3

import fileinput
import math

from collections import Counter

counts = Counter(int(line.strip()) for line in fileinput.input())
most_common = counts.most_common()[-3:]
print(most_common)

most_common_nums = [num[0] for num in most_common]

print(math.prod(most_common_nums))
```

## Final thoughts:

The strengths of the 12 day AOC over the 25 day AOC are that we only have to do
1 of these problems, not 3. Fairly simple, bog standard opening for Advent of
Code, could see a beginner getting caught up in the best way to count items and
get an arbitrary number of maxs or mins and doing some horrendous hand written
3 max find algorithm or a lot of sorts.

Final grade: C, its a first day problem
