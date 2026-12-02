from math import sqrt

for i in range(300_000, 400_000):
    m = 0
    for x in range(2, int(sqrt(i))+1):
        if i % x == 0:
            m+=x
            m+=i//x
            break
    if str(m)[-1] == '4':
        print(i, m)