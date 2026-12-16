p = list(range(3, 14))
q = list(range(12, 23))
a = list(range(1, 100))

for x in range(1, 1000):
    if (((x in a) <= (x in p)) or (x in q)) == False:
        a.remove(x)

print(a)
print(22 - 2)