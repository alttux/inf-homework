from itertools import product

c = 0
for i in product('0123456789ABCDEFGHI', repeat=6):
    i = ''.join(i)
    if i.count('5') and i[0] != '0' and sum(i.count(x) for x in 'FGHI') >= 2:
        # print(i)
        c+=1

print(c)