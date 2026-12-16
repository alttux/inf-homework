from itertools import product, permutations


def f(x, y, z, w):
    return (x or y) and (not (y == z)) and (not w)


for a in product([0, 1], repeat=4):
    table = [(a[0], a[1], a[2], 1), (0, 1, 0, 0), (1, 0, 0, a[3])]
    if len(set(table)) == len(table):
        for w in permutations('xyzw'):
            if [f(**dict(zip(w, t))) for t in table] == [1, 1, 1]:
                print(w)
