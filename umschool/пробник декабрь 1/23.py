def t23(s, e):
    if s > e:
        return 0
    elif s == e:
        return 1
    if str(s).count('1') != 0:
        n = int(str(s).replace('1', '3'))
        return t23(s + 1, e) + t23(n, e)
    else: return t23(s+1, e)

print(t23(12, 56))