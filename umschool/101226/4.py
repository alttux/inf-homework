q = range(12, 23)
p = range(3, 14)
a = list(range(1000))

for x in range(1000):
    if (((x in a) <= (x in p)) or (x in q)) == False:
        a.remove(x)

print(a)
print(22-3)