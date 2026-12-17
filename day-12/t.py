#!/usr/bin/env python3
def collapse(room, steps, doors, dir):
    dist, todo = {}, [(doors[dir], 0)]

    for u, cost in todo:
        if u in dist and cost >= dist[u]: continue
        p, d, dist[u] = *u, cost

        if p + d in room:
            todo.append(((p+d, -d), cost+1))

        for e, c in steps[room[p]][d].items():
            todo.append(((p, e), cost + c))

    return {e: dist[u] for e, u in doors.items()
                       if e != dir and u in dist}



rec, mun = {}, {}
parse = lambda L: {c+r*1000: x for r,l in enumerate(L)
                               for c,x in enumerate(l) if x != '#'}

for chunk in open('in.txt').read().split('Room "')[1:]:
    head, *lines = chunk.split()
    N = len(lines[0])

    rec[head[0]] = parse(lines[:N])
    mun[head[0]] = parse(lines[N:])



DIRS = L, R, U, D = -1, 1, -1000, 1000

doors = {d: (N // 2 * (R + D + d), d) for d in DIRS}
steps = {'.': {d: {e: 0 for e in DIRS} for d in DIRS}}

for rooms in [mun] + [rec] * 9:
    steps = {k: {d: collapse(rooms[k], steps, doors, d)
                        for d in DIRS} for k in rooms}

    print(steps['T'][L][R])
