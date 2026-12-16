f = open('24.txt')
data = f.readline()
print()
for i in range(2,8):
    data = data.replace('+'*i, ' ')
for i in range(2,8):
    data = data.replace('*' * i, ' ')

data = data.replace('+*', ' ').replace('*+', ' ').split(' ')
print(data)
