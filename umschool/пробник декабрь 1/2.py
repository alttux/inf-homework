from itertools import product, permutations

print('x y w z | F')
for x, y, w, z in product([0, 1], repeat=4):
    f = x and ((z <= y) == w)
    if f:
        print(x, y, w, z, '|', int(f))

def f (x, y, w, z):
    return x and ((z <= y) == w)

for a in product([0, 1], repeat=3):
    table = [(a[0], 0, 1, 0), (1, a[1], 1, 0), (0, a[2], 1, 1)]
    if len(set(table)) == len(table):
        for b in permutations('xywz'):
            if [f(**dict(zip(b, t)))for t in table] == [1, 1, 1]:
                print(''.join(b))