def DEL(n, m):
    return n % m == 0

for A in range(1, 1000):
    if all( (DEL(x, 2) <= (not(DEL(x, 5)))) or (x + A >= 70) for x in range(1, 10000)):
        print(A)