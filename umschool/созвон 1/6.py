from itertools import permutations

def f(x, y, w, z):
    return ((x and (not y)) ^ (w or x)) and (not z)

table = [(0,1,0,0), (0,0,1,1), (0,1,1,1), (0,0,1,0)]

for w in permutations('xywz'):
    if [f(**dict(zip(w, t))) for t in table] == [0, 1, 0, 1]:
        print(w)