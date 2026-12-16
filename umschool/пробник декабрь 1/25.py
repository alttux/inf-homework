def prost(n):
    for t in range(2, n):
        if n % t == 0:
            return False
    return True
for i in range(3_244_160_521, 3_244_170_521):
    t_min = 0
    t_max = 0
    for t in range(2, i):
        if i % t == 0 and prost(t):
            t_min = t
            t_max = i // t_min
            break
    # for t in range(i-1, 1, -1):
    #     if i % t == 0 and prost(t):
    #         t_max = t
    #         break
    m = t_max - t_min
    if prost(m) and str(m).count('2') >= 3:
        print(i, m)