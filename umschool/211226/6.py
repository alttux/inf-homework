f = open('6.txt','r')
c = 0

for l in f:
    s = list(map(int, l.split()))
    p = [x for x in s if s.count(x) == 2]
    np = [x for x in s if s.count(x) == 1]
    if len(p) == 2 and len(np) == 4 and max(np) - min(np) <= p[0]:
        c+=1

print(c)