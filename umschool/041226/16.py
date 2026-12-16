for A in range(0, 1000):
    if all((x > 31) or (y < x) or (x * x < A) for x in range(1, 1000) for y in range(1, 1000)):
        print(A)