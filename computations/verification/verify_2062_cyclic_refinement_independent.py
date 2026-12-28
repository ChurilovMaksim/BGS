#!/usr/bin/env python3
"""Independent exact integer kernel check; no Archimedean inference."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from itertools import product
from math import factorial
from random import Random

def val(x,p):
    assert x>0
    n=0
    while x%p==0:x//=p;n+=1
    return n

def period(a):
    return next(k for k in range(1,len(a)+1) if len(a)%k==0 and a==a[:k]*(len(a)//k))

def check(a,p):
    j=sum(a)
    if j:
        M=len(a);L=period(a)
        assert j%(M//L)==0
        assert val(L,p)>=max(0,val(M,p)-val(j,p))
        return 1
    return 0

if __name__=='__main__':
    tests=0
    for p in (2,3,5,41):
        for m in range(1,9):
            for a in product(range(3),repeat=m):tests+=check(a,p)
    rng=Random(2062)
    for M in (41,82,123,1681,3362):
        for L in range(1,M+1):
            if M%L==0:
                for j in range(15):
                    core=tuple(rng.randrange(84) for _ in range(L));a=core*(M//L)
                    tests+=check(a,41)
    vfac=0;checks=0
    for j in range(1,5001):
        vj=val(j,41);vfac+=vj
        assert 40*vj<=j-1 and 40*vfac<=j-1
        for h in (0,1,2,7,30):
            for n in (1,2,7,30):
                v=max(0,h-vj)+j*n-vfac
                assert v>=h+n
                if j>=2:assert v>=h+2*n
                checks+=1
    print('PASS cyclic composition divisibility',tests,'cases; local depth inequalities',checks,'cases')
