f = open('3.txt')
c = 0
for l in f:
    s = list(map(int, l.split()))
    if len(set(s)) == len(s) and (max(s)+min(s)) >= (sum(s)-max(s)-min(s)):
        c+=1

print(c)