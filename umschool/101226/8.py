p = range(30, 48)
q = range(6, 26)
a = list(range(1000))

for x in range(1000):
    if not (((x not in q) <= (x in p)) or (x not in a)):
        a.remove(x)
print(a)
print(25-6)