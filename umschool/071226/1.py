p = list(range(10, 48))
q = list(range(17, 92))
a = []

for x in range(1000):
    if (((x in p) and (x in q)) <= (x in a)) == False:
        a.append(x)

print(a)
print(47 - 17)