for A in range(1, 100):
    if all((x & 15 != 0) or (x & 34 == 0) or (x & A != 0) for x in range(1, 10000)):
        print(A)