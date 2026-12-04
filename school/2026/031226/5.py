def n_to_3(n):
    s = ''
    while n > 0:
        s = str(n % 3) + s
        n //= 3
    return s

ans = 0
for n in range(3, 10000):
    s = n_to_3(n)
    if s.count('0') >= 3:
        i = s.find('0')
        s = s[:i] + '1' + s[i + 1:]
        i = s.find('0')
        s = s[:i] + '1' + s[i+1:]
        s = s + '2'
    else:
        s = s + s[0]*2
    r = int(s, 3)
    if r < 200:
        ans = max(ans, n)

print(ans)
