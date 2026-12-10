from itertools import product

print('x y z w | F')
for x, y, z, w in product([0, 1], repeat=4):
    f = ((not x) or (y or z)) == (w or z)
    print(x, y, z, w, '|', int(f))