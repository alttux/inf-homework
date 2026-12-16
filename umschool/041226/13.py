for A in range(0, 1000):
    if all((x >= 19) or (2 * x < y) or (y * x < A) for x in range(1, 1000) for y in range(1, 1000)):
        print(A)