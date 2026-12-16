from itertools import permutations, product


def f(x, y, w, z):
    return (y <= (not (x <= z))) or w

for a in product([0,1], repeat=7):
    table = [(a[0], 0, a[1], a[2]), (0, 1, a[3], a[4]), (1, a[5], a[6], 0)]
    if len(set(table)) == len(table):
        for w in permutations('xywz'):
            if [f(**dict(zip(w, t))) for t in table] == [0]*3:
                print(w)