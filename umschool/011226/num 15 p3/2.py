for A in range(60, 1, -1):
    if all( (15*x - y + 40 != 0) or (A < x) or (A < y) for x in range(1, 5000) for y in range(1, 5000)):
        print(A)