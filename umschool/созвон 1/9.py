from itertools import permutations

def f(x, y, w, z):
    return (not (((((x and (not w)) <= (w <= z <= y)) and (not((not y) <= w))) or (x and (not (x <= z)))) == (z == (not(z <= y)))))

table = [(0, 1, 1, 0), (1, 0, 0, 1), (1, 0, 0, 0), (1, 0, 1, 0), (1, 1, 1, 0), (0, 0, 0, 1)]

for w in permutations('xywz'):
    if [f(**dict(zip(w, t))) for t in table] == [1,1,1,1,1,1]:
        print(w)