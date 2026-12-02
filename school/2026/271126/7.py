from math import sqrt

for i in range(3_200_000, 3_300_000):
    m = 0
    for x in range(1, int(sqrt(i))+1):
        if i % x == 0:
            m+=x
            m+=i//x
            break
    if str(m)[-1] == '8':
        print(i, m)