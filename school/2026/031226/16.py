import sys
from functools import lru_cache

sys.setrecursionlimit(5000)

@lru_cache(None)
def F(n):
    if n <= 2:
        return 1
    return 3*n*F(n-2)

print((F(2026) - 3*F(2025)) // F(2024))
