for A in range(1, 1000):
    if all( ((x & 28 == 0) and (x & 35 != 0)) <= ((x & 71 == 0) <= (x & A == 0)) for x in range(1, 10000)):
        print(A)