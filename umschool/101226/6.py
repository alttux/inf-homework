q = range(25, 31)
p = range(12, 51)
a = []

for x in range(1000):
    if not ((x not in a) <= (x not in p) and (x not in q)):
        a.append(x)

print(a)
print(50-12)