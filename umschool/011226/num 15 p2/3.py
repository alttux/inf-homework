for A in range(1, 1000):
    if all( (x & 45 != 0) <= ((x & 23 == 0) <= (x & A != 0)) for x in range(1, 1000)):
        print(A)