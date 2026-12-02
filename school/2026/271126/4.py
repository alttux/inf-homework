from math import sqrt

for i in range(23_456, 78_955):
    dls = []
    for d in range(1, int(sqrt(i))+1):
        if i/d % 1 == 0:
            dls.append(d)
            dls.append(i//d)
    if len(set(dls)) == 5:
        print(i, sorted(dls)[-2])