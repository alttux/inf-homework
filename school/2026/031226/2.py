from itertools import permutations

table = [
    [0, 1, None, None],
    [1, 1, None, None],
    [1, None, 1, None],
]

rows = []
for x in 0, 1:
    for y in 0, 1:
        for z in 0, 1:
            for w in 0, 1:
                f = (x <= y) and z and (not w)
                if f:
                    rows.append((x, y, z, w))

for p in permutations('xyzw'):
    for r1 in rows:
        for r2 in rows:
            for r3 in rows:
                if len({r1, r2, r3}) != 3:
                    continue
                ok = True
                for row, r in zip(table, (r1, r2, r3)):
                    for i in range(4):
                        if row[i] is not None and row[i] != r['xyzw'.index(p[i])]:
                            ok = False
                if ok:
                    print(''.join(p))
