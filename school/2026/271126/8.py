nm = []
for i in range(1, 100):
    for j in range(1, 10000, 2):
        n = 117 * j + 3**i
        if len(str(n)) == 6 and str(n).count('1') == 0:
            nm.append([n, i])
            # print(n, i)
print(sorted(nm)[:3])