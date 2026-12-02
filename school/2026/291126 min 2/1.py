from itertools import product, permutations, repeat


def f(x, y, z ,w):
    return ((z <= y) == (x <= (not w))) and (x or y)

for i in permutations('xyzw'):
    for a in product([0, 1], repeat=2):
        tablo = [(0, 1, 1, 1), (1, 0, 1, 0), (a[0], 0, 0, a[1])]
        if [f(**dict(zip(i, s))) for s in tablo] == [0, 1, 1]:
            print(i)