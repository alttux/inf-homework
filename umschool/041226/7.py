def DEL(n, m):
    return n % m == 0

for A in range(1, 1000):
    if all(DEL(x, A) <= ((not(DEL(x, 28))) or DEL(x, 42)) for x in range(1, 10000)):
        print(A)