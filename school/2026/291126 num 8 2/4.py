from itertools import product

c = 0
for i in range(2,6):
    for n in product('КОСМ', repeat=i):
        n = ''.join(n)
        if n == n[::-1]:
            c+=1

print(c)