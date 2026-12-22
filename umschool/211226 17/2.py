f = open('2.txt')
data = [int(x) for x in f]
res = []
for i in range(len(data)-1):
    n1 = data[i]
    n2 = data[i+1]
    if (n1 > 500 or n2 > 500):
        res.append(n1**2 + n2**2)

print(len(res), max(res))