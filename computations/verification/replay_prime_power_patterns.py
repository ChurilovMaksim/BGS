#!/usr/bin/env python3
"""Independent exact injective barycentre checks for general integer charges."""
from itertools import combinations, permutations
from math import factorial, gcd

def verify(q):
    if not q:
        raise ArithmeticError("prime-power pattern identity failed")

def one(N, p, e):
    t=len(e)
    verify(sum(e)==0)
    # Exact translation quotient: anchor first site at zero.
    C0=sum(sum(a*b for a,b in zip(w,e[1:]))%N==0
           for w in permutations(range(1,N),t-1))
    cuts=0
    for d in range(t-1):
        for S in combinations(range(1,t),d):
            a=e[0]+sum(e[j] for j in S)
            cuts+=factorial(d)*factorial(t-d-2)*gcd(N,a)
    rhs=(-1)**(t-1)*factorial(t-1)+(-1)**(t-2)*cuts
    verify((C0-rhs)%N==0)
    if p:
        cuts_p=0
        for d in range(t-1):
            for S in combinations(range(1,t),d):
                a=e[0]+sum(e[j] for j in S)
                if a%p:
                    cuts_p+=factorial(d)*factorial(t-d-2)
        verify((C0-((-1)**(t-1)*factorial(t-1)+(-1)**(t-2)*cuts_p))%p==0)
    return C0

patterns = [
   (1,-1),(2,-2),(0,0),(2,-1,-1),(4,-3,-1),(9,-9,0),
   (1,1,-1,-1),(1,2,-1,-2),(6,-1,-2,-3),(1,-1,0,0),
   (0,0,0,0),(3,3,3,-4,-5),(2,2,2,-3,-3),(5,0,0,-1,-4)]
for N,p in ((5,5),(7,7),(9,3),(11,11),(15,0),(25,5),(27,3),(35,0)):
    print(N,p,[one(N,p,e) for e in patterns])
