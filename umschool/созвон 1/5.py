from itertools import product, permutations


def f(x, y, w, z):
    return ((z <= y) == (x <= (not w))) and (x or y)


for a in product([0, 1], repeat=2):
    table = [(0, 1, 1, 1), (1, 0, 1, 0), (a[0], 0, 0, a[1])]\

    for w in permutations('xywz'):
       if [f(**dict(zip(w, t))) for t in table] == [0, 1, 1]:
           print(w)