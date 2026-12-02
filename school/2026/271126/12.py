from math import sqrt


def prost(n):
    for i in range(2, int(sqrt(n))+1):
        if n % i == 0:
            return False
    return True

for i in range(4_752_321, 4_762_321):
    deletely = []
    for n in range(2, int(sqrt(i))+1):
        if i % n == 0:
            deletely.append(n)
            deletely.append(i//n)
    if len(deletely) == 2 and prost(deletely[0]) and prost(deletely[1]) and (str(deletely[0]).count('2.py') > 0 or str(deletely[0]).count('5') > 0) and (str(deletely[1]).count('2.py') > 0 or str(deletely[1]).count('5') > 0):
        print(i, max(deletely))