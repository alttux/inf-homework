print("k w g m v")
for k in range(2):
    for w in range(2):
        for g in range(2):
            for m in range(2):
                for v in range(2):
                    f = (((not m) or ((not g) and v)) <= w) == (not k)
                    if f:
                        print(k, w, g, m, v)