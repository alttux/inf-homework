for A in range(1, 1000):
    if all(((x & 46 == 0) or (x & 18 == 0)) <= ((x & 115 != 0) <= (x & A == 0)) for x in range(0, 1000)):
        print(A)