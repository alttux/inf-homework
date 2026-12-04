def n_to_x(n, x):
    s = ''
    while n > 0:
        s = str(n % x) + s
        n //= x
    return s

ans = 0
for x in range(1, 6001):
    v = 4*7**140 - 7**10 + 13*7**5 + x
    if n_to_x(v, 7).count('0') == 6:
        ans = max(ans, x)

print(ans)
