#!/usr/bin/env python3
"""Independent bare bounded-offset word and literal entropy budget guards."""
from fractions import Fraction as Q
from itertools import product

def safe(q):
    if not q: raise ArithmeticError('bounded-offset entropy guard')
def log5ceil(q):
    n=0
    while 5**n<q:n+=1
    return n
for H in (1,2,6,9,24,49,100,321,1000):
    L=2*log5ceil(H+1)+2
    n=0
    for a,b in product(range(-H,H+1),repeat=2):
        c,d=a,b
        for _ in range(L-1):
            c,d=d,6*d-c
            if abs(d)>H:break
        else:
            n+=1
            safe(a==b==0)
    safe(n==1)
    print(H,L,n)
for H in (1000,10000,15624):
    L=2*log5ceil(H+1)+2
    B=(2*H+1)**L*L*2*10**4*(1+H)*Q(1,10**80)
    safe(B<Q(1,4))
    print('margin',H,L,float(B))
