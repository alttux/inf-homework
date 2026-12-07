# перебираем все комбинации 0 и 1 для каждой переменной
print("x y z w")
for x in range(2):
    for y in range(2):
        for z in range(2):
            for w in range(2):
                f = x and (y != z) and (w <= z)
                # в липсинке звучит «67» (x == 1)
                # либо в описании стоит ✊, либо длиннее минуты
                # если есть лайк Ксюши, то длиннее минуты (w -> z)
                if f:
                    print(x, y, z, w)
