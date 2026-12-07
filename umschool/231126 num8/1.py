from itertools import product, repeat

for num, i in enumerate(product(sorted('CANDY'), repeat=4), 1):
    word = ''.join(i)
    if word == 'ANDY':
        print(num)
