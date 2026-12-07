for i in range(150_446, 150_437-1, -1):
    dels = []
    for j in range(1, i+1):
        if i % j == 0:
            dels.append(j)
    if len(dels) == 4:
        print(i, sum(dels)/len(dels))
