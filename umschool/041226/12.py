for A in range(1, 1000):
    if all((3 * y - x < A) or (x >= 35) or (y >= 51) for x in range(1, 1000) for y in range(1, 1000)):
        print(A)