from itertools import product


for num, i in enumerate(product(sorted('YEA'), repeat=5), 1):
    word = ''.join(i)
    if num == 50:
        print(word)
