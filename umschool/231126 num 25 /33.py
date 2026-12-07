for i in range(700_001, 700_000 + 1_00):
    f = 0
    for j in range(2, i):
        if i % j == 0:
            f = i//j - j
            break

    if f != 0 and f % 7 ==0:
        print(i, f)