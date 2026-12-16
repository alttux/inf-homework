f = open('9.txt')

for num, l in enumerate(f, 1):
    s = sorted(list(map(int, l.split())))
    # print(s)
    if len(s) == len(set(s)) and 2*sum(s[:3]) < sum(s[3:]):
        print(num)