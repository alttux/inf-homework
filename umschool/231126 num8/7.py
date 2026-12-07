from itertools import permutations


c = 0

for i in permutations(sorted('ТАВРИЯ'), r=5):
    word = ''.join(i)
    if i[0] != 'В' and 'ИЯ' not in word:
        c+=1

print(c)