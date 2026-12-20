def g(s, p, e):
    if s >= 70:
        return p in e
    if p > max(e):
        return False
    mov = [g(s+2, p+1, e), g(s*3, p+1, e)]
    if (p+1) % 2 == e[0] % 2:
        return any(mov)
    else:
        return any(mov)

def g(x, s, p, e):
    if (x + s) >= 97:
        return p in e
    if (x+s) < 97 and p == max(e):
        return False
    mov = [g(x+3, s, p+1, e), g(x*2, s, p+1, e), g(x, s+3, p+1, e), g(x, s*2, p+1, e) ]
    if (p+1) % 2 == (e[0] % 2):
        return any(mov)
    else:
        return all(mov)