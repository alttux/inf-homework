for a in range(0, 10000):
    if all(((x > a) or (y > a) or ((x + 2*y) < 94)) for x in range(10000) for y in range(1000)):
        print(a)