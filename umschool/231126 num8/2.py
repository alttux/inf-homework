from itertools import product


for num, i in enumerate(product(sorted('STYLE'), repeat=4), 1):
    word = ''.join(i)
    if word == 'LETS':
        print(num)