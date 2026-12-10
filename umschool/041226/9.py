for A in range(1, 1000):
    if all(((x & 14 != 0) or (x & 78 != 0)) <= ((x & A != 0) or (x & 89 != 0)) for x in range(1, 1000)):
        print(A)