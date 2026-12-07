from itertools import product


c = 0
for i in product(sorted('БЛАНК'), repeat=6):
    word = ''.join(i)
    if word[0] == "К" and word.count('Н') == 2:
        c+=1

print(c)