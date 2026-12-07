from math import sqrt
for i in range(34876, 323987+1):
    dels = []
    if sqrt(i) % 1 == 0:
        for j in range(1, i+1):
            if i % j == 0:
                dels.append(j)
    if len(dels) == 5:
        print(i, dels[-2])