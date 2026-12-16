from itertools import permutations, product


def f(x, y, w, z):
    return (x ^ y) ^ (y <= z) or (y ^ (not w))

for a in product([0,1], repeat=7):
    tbl = [(a[0], 1, a[1], 1), (1, a[2], 1, a[3]), (1, a[4], 1, 1,), (a[5], 1, 1, a[6])]
    if len(set(tbl)) == len(tbl):
        for w in permutations('xywz'):
            if [f(**dict(zip(w, t))) for t in tbl] == [0,0,0,0]:
                print(w)