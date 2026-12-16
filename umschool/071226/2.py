p = list(range(5, 42))
q = list(range(12, 30))
a = []

for x in range(1000):
    if (((x in a) and (x in p)) or (not(x in q))) == False:
        a.append(x)

print(a)
print(29 - 12)