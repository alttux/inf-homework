c = 0
for line in open('9.csv'):
    a = list(map(int, line.split(',')))
    neg = [x for x in a if x < 0]
    pos = [x for x in a if x > 0]
    if len(neg) == 0:
        sr = 0
    else:
        sr = sum(neg)/len(neg)
    sixth = sorted(a, reverse=True)[5]
    if len(neg) < len(pos) and sr > sixth:
        c+=1

print(c)
