from itertools import product


for num, i in enumerate(product('АКРУ', repeat=5), 1):
    i = ''.join(i)
    if i == 'РУКАА':
        print(num)