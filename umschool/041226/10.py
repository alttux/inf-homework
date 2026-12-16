for A in range(1, 1000):
    if all(((x & 57 != 0) and (x & 38 != 0)) or (x & 9 == 0) or (x & A == 0) for x in range(-1000, 1000)):
        print(A)