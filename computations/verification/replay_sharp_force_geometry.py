#!/usr/bin/env python3
"""Independent exact tests of the native residual-four recurrence geometry."""
from itertools import product
from random import Random

def safe(q):
    if not q: raise ArithmeticError('force-four recurrence assertion')
def force(d,N):
    C=lambda x:min(x%N,(-x)%N)
    return [C(d[i-1]-6*d[i]+d[(i+1)%len(d)]) for i in range(len(d))]
def rules(m):
    all4=all5=0
    for d in product((-1,0,1),repeat=m):
        r=force(d,101)
        if max(r)<=4:
            safe(len(set(d))==1)
            all4+=1
        if max(r)<=5:
            all5+=1
    safe(all4==3)
    return all4,all5
for m in range(1,11): print('low',m,*rules(m))
for p,m in ((9,4),(11,4),(13,5),(21,4)):
    R=lambda x:((x+p//2)%p)-p//2
    count=active=0
    # Iterable enumeration, independent of global determinant/fiber counts.
    for seed in product(range(-p//2+1,p//2+1),repeat=2):
        for ups in product(range(-4,5),repeat=m-2):
            d=list(seed)
            for e in ups:d.append(R(6*d[-1]-d[-2]+e))
            if max(force(d,p))>4:continue
            count+=1
            if (M:=max(map(abs,d)))>1:
                safe(8*M>=p-4);active+=1
    print('periodic',p,m,count,active)
