def DEL(n, m):
    return n % m == 0

b = range(45, 91)

for a in range(1, 1000):
    if not any(DEL(x, 52) and (not((x not in b) or DEL(x, a))) for x in range(1, 1000)) :
        print(a)
