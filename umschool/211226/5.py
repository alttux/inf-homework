f = open('5.txt','r')
c = 0
for l in f:
    s = list(map(int, l.split()))
    p = [x for x in s if s.count(x) > 1]
    np = [x for x in s if s.count(x) == 1]
    if p != [] and sum(np) % 2 != 0:
        c+=1

print(c)