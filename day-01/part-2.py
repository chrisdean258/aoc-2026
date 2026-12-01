#!/usr/bin/env python3

import fileinput
import math

from collections import Counter

counts = Counter(int(line.strip()) for line in fileinput.input())
most_common = counts.most_common()[:-4:-1]
print(most_common)

most_common_nums = [num[0] for num in most_common]

print(math.prod(most_common_nums))



