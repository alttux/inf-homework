from functools import cache
from sys import setrecursionlimit, set_int_max_str_digits

set_int_max_str_digits(10**6)
setrecursionlimit(10**6)
@cache
def f(n):
    if n == 1:
        return 1
    elif n > 1:
        return n * f(n-1)

print( (f(2846)//2 + f(2845)) / f(2844) )
print(f(2846))