r = list(range(12, 31))
q = list(range(8, 16))
p = list(range(10, 21))
a = []
for x in range(1000):
    if (((x in a) or (x in p)) or ((x in q) <= (x in r)))== False:
        a.append(x)

print(a)
print(20-8)