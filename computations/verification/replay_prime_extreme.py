#!/usr/bin/env python3
"""Independent exact check of the prime bare maximal-charge count and square classes."""
from collections import Counter
from itertools import combinations, permutations
from math import factorial, prod

def verify(q):
    if not q:
        raise ArithmeticError("prime extreme identity failed")

def one(p,m):
    SS=list(combinations(range(p),m))
    inv4=pow(4,-1,p)
    def Q(w):
        return inv4*sum(w[i]*(w[(i+1)%m]-3*w[i]) for i in range(m))%p
    A=[]
    for S in SS:
        # Keep the cycle root multiplicity even for m=1.
        coef=Counter(Q((S[0],)+w) for w in permutations(S[1:]))
        A.append((sum(S)%p,sum(1<<j for j in S),coef))
    C=[0]*p
    for s,bs,a in A:
        for t,bt,b in A:
            if s==t and not bs&bt:
                for q,v in a.items():
                    for r,w in b.items():
                        C[(q-r)%p]+=m*m*v*w
    direct=sum(C)
    T0=prod(range(p-2*m+1,p+1))
    T1=(-1)**m*factorial(m)*p*prod(p-j for j in range(m+1,2*m))
    # Translation removes one common free residue, after the barycentre test.
    verify((T0+(p-1)*T1)==p*direct)
    verify(all(c%p==0 for c in C))
    Z=[c//p for c in C]
    verify(sum(Z)%p==factorial(2*m-1)*(sum(pow(j,-1,p) for j in range(1,m+1))-1)%p)
    Sq={u*u%p for u in range(1,p)}
    Ns=set(range(1,p))-Sq
    a,b,c=Z[0],Z[min(Sq)],Z[min(Ns)]
    verify(all(Z[i]==b for i in Sq) and all(Z[i]==c for i in Ns))
    if p%4==3:
        verify(b==c)
    print(p,m,direct,a,b,c,(2*a-b-c)**2-p*(b-c)**2)

for p in (5,7,11,13,17):
    for m in range(1,min(5,(p-1)//2)+1):
        one(p,m)
