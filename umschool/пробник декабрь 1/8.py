from itertools import product

c = 0
for num, i in enumerate(product(sorted('АЕИКМР'), repeat=5), 1):
    i = ''.join(i)
    if (num % 2 != 0) and ('А' not in i) and ('Е' not in i) and ('И' not in i) and i.count('М') == 2 and i.count('Р') == 1:
        print(i, num)
        c+=1

print(c)