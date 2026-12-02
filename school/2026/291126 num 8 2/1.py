from itertools import product

c = 0
for i in product('0123456', repeat=4):
    i = ''.join(i)
    if i[0] != '0' and i.count('5') == 1:
        for nch in '135':
            if f'{nch}2' in i or f'2{nch}' in i:
                break
        else: c+=1
print(c)