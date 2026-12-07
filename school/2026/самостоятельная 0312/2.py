from itertools import *

def f(w,x,y,z):
    return ((w<=y)<=x) or (not z)

for a1,a2,a3,a4,a5,a6,a7 in product([0,1],repeat=7):
    t=[(a1,a2,1,a3),(a4,0,a5,a6),(a7,1,0,0)]
    if len(t)==len(set(t)):
        for p in permutations('wxyz'):
            if [f(**dict(zip(p,r))) for r in t]==[0,0,0]:
                print(*p,sep='')
