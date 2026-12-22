def fu(n):
    if n > 0:
        return n**0.5 == int(n**0.5)
    return False
f = open('6.txt')
data = [int(x) for x in f]
res = []
for i in range(len(data)-1):
    n1 = data[i]
    n2 = data[i+1]
    if (n1**2 + n2**2) % 2 == 0 and (n1**2 + n2**2) > 80:
        res.append([sum([n1, n2]), max(n1, n2)])


print(len(res), sorted(res)[:6])