def g(x, s ,p, end):
    if x + s >= 157:
        return p in end
    if x + s < 157 and p == max(end):
        return False
    mov = [g(x+1, s, p+1, end), g(x, s+1, p+1, end), g(x*3, s, p+1, end), g(x, s*3, p+1, end)]
    if (p+1)%2 == (end[0]%2):
        return any(mov)
    else: return all(mov)

# for s in range(1, 140):
#     if not g(17, s, 0, [1]) and g(17, s, 0, [3]):
#         print(s)
#
for s in range(1, 140):
    if not g(17, s, 0, [2]) and g(17, s, 0, [2, 4]):
        print(s)