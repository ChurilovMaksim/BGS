#!/usr/bin/env python3
"""Independent exact product-sign orbit-count check for TRACE2045."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from itertools import permutations, product, combinations
from collections import Counter
from math import factorial,prod

def parity(p):return sum(p[i]>p[j] for i in range(len(p)) for j in range(i+1,len(p)))%2

def xor(a,b):return tuple(x^y for x,y in zip(a,b))

def check():
    ds=(3,4,5);ps=[[(p,parity(p)) for p in permutations(range(d))] for d in ds];cs=0
    signs=list(product((0,1),repeat=3))
    Hs=[]
    for mask in range(1,1<<len(signs)):
        H={s for i,s in enumerate(signs) if (mask>>i)&1}
        if (0,0,0) in H and all(xor(a,b) in H for a,b in product(H,repeat=2)):Hs.append(H)
    for distinct in signs:
        patterns=[tuple(range(d)) if b else tuple(i//2 for i in range(d)) for d,b in zip(ds,distinct)]
        reps=[];D=[]
        for pset,u in zip(ps,patterns):
            images=[set(),set()]
            for p,s in pset:images[s].add(tuple(u[i] for i in p))
            D.append(factorial(len(u))//prod(factorial(c) for c in Counter(u).values()));reps.append(images)
        J=[i for i,b in enumerate(distinct) if b]
        for H in Hs:
            orbit=set()
            for s in H:orbit.update(product(*(reps[i][s[i]] for i in range(3))))
            projected={tuple(s[i] for i in J) for s in H}
            assert len(orbit)*2**len(J)==prod(D)*len(projected);cs+=1
    for d in (3,4,5):
        for vec in product((-1,0,1),repeat=d):
            holds=True
            for i,j,k in combinations(range(d),3):
                new=list(vec);new[i],new[j],new[k]=vec[k],vec[i],vec[j]
                diff=[x-y for x,y in zip(new,vec)]
                if len(set(diff))!=1:holds=False;break
                assert sum(diff)==0
            assert holds==(len(set(vec))==1)
    return cs

if __name__=='__main__':print('PASS',check(),'exact product-sign orbit formulas and isolated 3-cycle constant-charge checks')
