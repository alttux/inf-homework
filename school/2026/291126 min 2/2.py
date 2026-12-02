from itertools import permutations, product


def f(x, y, z, w):
    return (x or y) and (not(y==z)) and (not w)

for i in permutations('xyzw'):
    for a in product([0, 1], repeat=4):
        tablo = [(a[0], a[1], a[2], 1), (0, 1, 0, 0), (1, 0, 0, a[3])]
        if [f(**dict(zip(i, s))) for s in tablo] == [1, 1, 1]:
            print(i)
