from itertools import permutations

def f(x, y, z):
    return (x and (not z)) or ((not y) and (not z))

tables = [(0,0,0), (0,0,1), (0,1,0), (0,1,1), (1,0,0), (1,0,1), (1,1,0), (1,1,1)]

for w in permutations('xyz'):
    if [f(**dict(zip(w, table))) for table in tables] == [1, 1, 0, 1, 0, 0, 0, 0]:
        print(w)