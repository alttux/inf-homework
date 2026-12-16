from itertools import *

def f(x, y, w, z):
    return ((w <= y) and z ) or (not x)

tables = [(0, 0, 1, 0), (1, 1, 1, 0), (0, 1, 1, 0)]

for word in permutations('xywz'):
    if [f(**dict(zip(word, table))) for table in tables] == [0, 1, 0]:
        print(''.join(word))