from fnmatch import fnmatch


for i in range(443, 10**9, 443):
    if i % 12 != 0 and str(i).count('6') == 2 and fnmatch(str(i), '45??93*3'):
        print(i)