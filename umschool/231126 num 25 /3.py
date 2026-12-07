from fnmatch import fnmatch


for i in range(31, 10**8, 31):
    if fnmatch(str(i), '123*578'):
        print(i, i//31)