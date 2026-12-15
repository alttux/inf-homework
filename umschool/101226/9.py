q = list(range(42, 103))
p = list(range(22, 73))
a = []

for x in range(1000):
    if not ((not((x not in a) and (x in p))) or (x in q)):
        a.append(x)
print(a)
print(42-22)