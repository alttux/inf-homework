q = range(12, 69)
p = range(10, 58)
a = list(range(1000))

for x in range(1000):
    if not (((x in q) <= (x in p)) <= (x not in a)):\
        a.remove(x)

print(a)
print(68-57)