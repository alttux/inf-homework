q = list(range(18, 31))
p = list(range(12, 25))
a = []
for x in range(1000):
    if ((x not in a) <= ((x in p) <= (x not in q))) == False:
        a.append(x)

print(a)
print(24 -18)