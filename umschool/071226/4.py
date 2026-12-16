p = list(range(3, 26))
q = list(range(8, 57))
a = list(range(1, 100))

for x in range(1, 1000):
    if (((x in p) <= (x in q)) <= (not(x in a))) == False:
        a.remove(x)

print(a)
print(7 - 2)