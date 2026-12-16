from itertools import permutations, product

def f(x, y ,w, z):
    return (z <= (not(y <= x))) or w

for a in product([0,1], repeat=7):
    table = [(a[0], 1, a[1], a[2]), (a[3], a[4], 0, 0), (a[5], 0, 1, a[6])]
    if len(set(table)) == len(table):
        for w in permutations('xywz'):
            if [f(**dict(zip(w, t))) for t in table] == [0, 0,0]:
                print(w)