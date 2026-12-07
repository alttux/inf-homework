for i in range(800000, 800000 + 1000):
    f = 0
    for j in range(16, i, 10):
        if i % j == 0:
            print(i, j)
            break