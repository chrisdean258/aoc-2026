#!/usr/bin/env python3

import fileinput

print(6 * len(fileinput.input().readline().strip()) - 5)
