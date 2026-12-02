from itertools import product

c = 0
for i in product('01234567', repeat=5):
    i = ''.join(i)
    if i[0] not in '0246' and i[-1] not in '15' and i.count('7') <= 1:
        c+=1

print(c)