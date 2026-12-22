f = open('4.txt')
data = [int(x) for x in f]
res = []
for i in range(len(data)-2):
    n1 = data[i]
    n2 = data[i+1]
    n3 = data[i+2]
    if (n1 < 0)+(n2 < 0)+(n3 < 0) == 1:
        res.append(sum([n1, n2, n3]))


print(len(res), min(res))