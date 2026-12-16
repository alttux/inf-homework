from itertools import product

print('x y z w | F')
for x, y, z, w in product([0, 1], repeat=4):
    f = ((z <= y) == (w <= x)) or (x and z)
    if not f:
        print(x, y, z, w, '|', int(f))