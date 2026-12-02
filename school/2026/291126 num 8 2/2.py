from itertools import product

c = 0
for i in product('01234567', repeat=5):
    i = ''.join(i)
    if i.count('4') == 2 and i[0] != '0' and all(f'{nch}4' not in i and f'4{nch}' not in i for nch in '1357'):
        c+=1


print(c)