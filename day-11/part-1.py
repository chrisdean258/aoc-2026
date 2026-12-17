#!/usr/bin/env python3

import fileinput

instrs = [line.strip() for line in fileinput.input()]

acc = 2026

for instr in instrs:
    if "if" in instr:
        instr += " else acc"
    exec(instr)

print(acc)


