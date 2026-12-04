ans = 0
for a in range(0, 70):
    for b in range(a, 71):
        if all(((6 <= x <= 50) == (10 <= x <= 60)) <= (not (a < x <= b)) for x in [i/10 for i in range(0, 701)]):
            ans = max(ans, b-a)

print(ans)
