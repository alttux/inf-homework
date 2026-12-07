from itertools import product


c = 0
for i in product(sorted('TOUGH'), repeat=4):
    if len(i) == len(set(i)) and i[0] != 'U':
        c+=1

print(c)