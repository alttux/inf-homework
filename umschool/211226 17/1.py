f = open('1.txt')
data = [int(x) for x in f]
res = []
for i in range(len(data)-1):
    n1 = data[i]
    n2 = data[i+1]
    if n1 % 8 == 0 and n2 % 8 == 0:
        res.append(abs(n1-n2))

print(len(res), min(res))