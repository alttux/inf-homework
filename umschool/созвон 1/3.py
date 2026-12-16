from itertools import permutations, product


def f(x, y, z, w):
    return ((x <= y) <= z) or (not w)

for a in product([0, 1], repeat=7):
    table = [(a[0], 0, a[1], 0), (1, a[2], a[3], a[4]), (0, 1, a[5], a[6])]
    if len(set(table)) == len(table):
        for word in permutations('xywz'):
            if [f(**dict(zip(word, t))) for t in table] == [0,0,0]:
                print(word)