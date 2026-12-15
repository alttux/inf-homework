q = list(range(8, 17))
p = list(range(12, 29))
a = list(range(1000))
for x in range(1000):
    if ((x in a) <= ((x in p) and (x not in q))) == False:
        a.remove(x)

print(a)
print(28-16)