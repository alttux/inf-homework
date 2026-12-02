from itertools import product

c = 0
for i in product('012345678', repeat=5):
    i = ''.join(i)
    if i[0] not in '04' and i.count('3') == 2:
        c+=1

print(c)