def DEL(n, m):
    return n % m > (m/2)

for A in range(1, 1000):
    if all((DEL(x, 7) and DEL(x, 23)) or (DEL(5, x) <= DEL(A, x)) for x in range(2, 10000, 2)):
        print(A)