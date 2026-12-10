for A in range(1, 1000):
    if all( (2 * x - y < A) or (x > 55) or (y > 32) for x in range(1, 1000) for y in range(1, 1000)):
        print(A)