def treug(n, m, k):
    a, b, c = sorted((n, m, k))
    return a + b > c  # невырожденный треугольник

def formula_true(A, x):
    t1 = treug(x, 11, 24)
    q = not (max(x, 7) > 32)
    t2 = treug(x, A, 7)

    return not ((t1 == q) and t2)

def works(A):
    # При x > A + 6 треугольник (x, A, 7) невозможен,
    # поэтому достаточно проверить x от 1 до A + 6.
    for x in range(1, A + 7):
        if not formula_true(A, x):
            return False
    return True

# Для A >= 29 формула уже не будет тождественно истинной,
# поэтому достаточно проверить A от 1 до 28.
good = [A for A in range(1, 29) if works(A)]

print(good)
print(max(good))