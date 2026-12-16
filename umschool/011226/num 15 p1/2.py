def DEL(n, m):
    return n % m == 0


for A in range(1, 1000):
    if all(DEL(x, A) <= (DEL(x, 24) or (not(DEL(x,3))))  for x in range(1, 1000)):
        print(A)

