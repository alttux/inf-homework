for A in range(1, 1000):
    if all( (x >= 46) or (x < 9*y) or (y * x < A)  for x in range(1, 1000) for y in range(1, 5000)):
        print(A)