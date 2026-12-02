from itertools import product


print('x y z | F')
for x, y, z in product([0,1], repeat=3):
    f = (y or x) <= (z == y)
    if not f:
        print(f'{x} {y} {z} | {int(f)}')