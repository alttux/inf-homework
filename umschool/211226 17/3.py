f = open('3.txt')
data = [int(x) for x in f]
res = []
for i in range(len(data)-1):
    n1 = data[i]
    n2 = data[i+1]
    if abs(n1)+abs(n2) > 650:
        res.append(n1)
        res.append(n2)


print(len(res)/2, max(res))