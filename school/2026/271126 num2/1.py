from itertools import product


print('x y z w | F')
for x, y, z, w in product([0,1], repeat=4):
    f = x and (not(w)) and (y or (not(z)))
    if f:
        print(f'{x} {y} {z} {w} | {int(f)}')