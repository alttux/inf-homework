from math import sqrt

for n in range(300_123, 300_141):
    dels = []
    for dl in range(1, int(sqrt(n))+1):
        if n/dl % 1 == 0:
            dels.append(dl)
            dels.append(n//dl)
    if len(set(dels)) == 4:
        print(n, sum(set(dels))/len(set(dels)))