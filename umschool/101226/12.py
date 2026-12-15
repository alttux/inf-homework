def ugol(a, b, c):
    return a + b + c == 180

for a in range(1, 1000):
    if all(ugol(47, a, x + 40) == (ugol(a, x, 45) and (not((a +30) < 156))) for x in range(1, 1000)):
        print(a)