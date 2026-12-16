for A in range(1, 1000):
    if all( ((y + 10*x != 28) or (A > x - 1)) and (A < y + 50) for x in range(1, 1000) for y in range(1, 1000)):
        print(A)