from fnmatch import fnmatch


for i in range(151, 10**8, 151):
    if fnmatch(str(i), '10?4??9'):
        print(i, i//151)