from itertools import permutations


c = 0
for i in permutations(sorted('БАВЛЫ'), r=4):
    word = ''.join(i)
    if i[0] != 'В' and 'АЫ' not in word:
        c+=1

print(c)