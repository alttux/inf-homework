f = open('1.txt')
c = 0
for l in f:
    s = list(map(int, l.split()))
    if s[0] + s[1] == s[2] or s[1] + s[2] == s[0] or s[2] + s[0] == s[1]:
        c+=1

print(c)