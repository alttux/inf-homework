def moves(p):
    a, b = p
    m = []
    if a >= 2:
        m.append((a-2, b))
    if b >= 2:
        m.append((a, b-2))
    m.append((a//3, b))
    m.append((a, b//3))
    return m

def win1(p):
    return sum(p) > 51 and any(sum(m) <= 51 for m in moves(p))

def lose1(p):
    return sum(p) > 51 and all(win1(m) for m in moves(p))

def win2(p):
    return sum(p) > 51 and not win1(p) and any(lose1(m) for m in moves(p))

ans = 0
for s in range(32, 1000):
    p = (31, s)
    if not win1(p) and all(win1(m) or win2(m) for m in moves(p)) and not all(win1(m) for m in moves(p)):
        ans = max(ans, s)

print(ans)
