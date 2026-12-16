f = open('17.txt')
col = 0
c = 0
res = []
data = [int(l) for l in f]
for n in data:
    if n %100 == 0:
        col += 1

for i in range(len(data)-1):
    n1 = data[i]
    n2 = data[i+1]
    # print(n1, n2)
    if (n1 < 0 or n2 < 0) and sum([n1, n2]) < col:
        # print(n1, n2)
        c+=1
        res.append(sum([n1, n2]))

print(max(res), len(res), c)