def DEL(n, m):
    return n % m == 0


for A in range(1, 1000):
    if all((DEL(x, A) and DEL(x, 7)) <= ((not(DEL(x, 7))) or DEL(x ,150))  for x in range(1, 10000)):
        print(A)

