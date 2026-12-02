from itertools import product
from fnmatch import fnmatch


c = 0
for i in product('0123456', repeat=8):
    i = ''.join(i)
    if i[:4].count('0') == 1 and i[4:].count('0') == 1  and i[:4].count('6') == 0 and i[4:].count('6') == 1 and sum([int(x) for x in i[:4]]) == sum([int(y) for y in i[4:]]) and fnmatch(i, '*0????0*'):
        c+=1

print(c)