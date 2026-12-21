f = open('2.txt', 'r')
c = 0
for l in f:
    s = list(map(int, l.split()))
    if sum(s)/len(s) < 15:
        c+=1

print(c)