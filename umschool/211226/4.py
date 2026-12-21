f = open('4.txt')
c = 0
for l in f:
    s = list(map(int, l.split()))
    p = [x for x in s if s.count(x) > 1]
    np = [x for x in s if s.count(x) == 1]
    if len(set(s)) == 4 and sum(p) > 2*sum(np):
        c+=1

print(c)