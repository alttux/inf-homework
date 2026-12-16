from itertools import product

print('x y z w |F1 F2')
for x, y, z, w in product([0, 1], repeat=4):
    f1 = (x <= w) and (z <= y)
    f2 = (y <= z) <= ((not x) == w)
    print(x, y, z, w, '|', int(f1), int(f2))