for n in range(2,1000):
    b=bin(n)[2:]
    r=int(b+b[1]+b[0],2)
    if r>74:
        print(n)
        break
