from math import sqrt

for i in range(800_000, 900_000):
    dls = []
    for d in range(2, int(sqrt(i))+1):
        if i/d % 1 == 0 and d != 9 and str(d)[-1] == '9':
            dls.append(d)
    if dls:
        print(i, min(dls))