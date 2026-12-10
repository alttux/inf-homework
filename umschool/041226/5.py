from itertools import product

print('x y z w | F')
for x, y, z, w in product([0, 1], repeat=4):
    f = (x or (not z)) == ((w <= y) == (x<= (not w)))
    print(x, y, z, w, '|', int(f))