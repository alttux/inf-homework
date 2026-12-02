from fnmatch import fnmatch


for i in range(2417, 10**8, 2417):
    if fnmatch(str(i), '12*632?'):
        print(i, i//2417)