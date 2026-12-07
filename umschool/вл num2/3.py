print("t y i r e v")

for t in range(2):
    for y in range(2):
        for i in range(2):
            for r in range(2):
                for e in range(2):
                    for v in range(2):
                        f = (((v <= r) == (y or not i)) == e) and ((not t) or (not y))
                        if f:
                            print(t, y, i, r, e, v)