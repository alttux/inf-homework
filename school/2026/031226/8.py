from itertools import permutations

c = 0
for p in permutations('01234567', r=4):
    if p[0] != '0' and '3' in p:
        c+=1

print(c)
