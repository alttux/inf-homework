from fnmatch import fnmatch


for i in range(42, 1000000, 42):
    if fnmatch(str(i), '123*5*'):
        print(i, i//42)