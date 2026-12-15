q = range(6, 15)
p = range(2, 11)
a = list(range(1000))

for x in range(1000):
    if (((x in a) <= (x in p)) or (x in q)) == False:
        a.remove(x)

print(a)
print(14-2)