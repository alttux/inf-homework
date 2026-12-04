from functools import lru_cache

@lru_cache(None)
def f(n, flag):
    if n == 15:
        return int(flag)
    if n < 15:
        return 0
    return f(n-4, flag or n-4 == 61) + f(n//2, flag or n//2 == 61)

print(f(210, False))
