def DEL(n, m):
    return n % m == 0

for A in range(1, 1000):
    if all( ((x + 40 < A) or (x + A < 40)) <= (DEL(x, A)) for x in range(1, 10000)):
        print(A)