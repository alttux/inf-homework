p = list(range(12, 29))
q = list(range(8, 17))
a = list(range(1, 100))

for x in range(1, 1000):
    if ((x in a) <= ((x in p) and (not(x in q)))) == False:
        a.remove(x)

print(a)
print(28 - 17)