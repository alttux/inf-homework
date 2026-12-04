with open('17.txt') as f:
    a = [int(x) for x in f]

def tr(n):
    return 100 <= abs(n) <= 999

m = max(x for x in a if tr(x) and abs(x) % 100 == 12)

c = 0
mn = 10**9
for x, y in zip(a, a[1:]):
    if (tr(x) or tr(y)) and (x + y)**2 < m**2:
        c+=1
        mn = min(mn, sum(int(d) for d in str(abs(x))))
        mn = min(mn, sum(int(d) for d in str(abs(y))))

print(c, mn)
