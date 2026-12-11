#!/usr/bin/env python3
"""Independent enumeration of all-unit charge slices, including repeated occupations."""
from collections import Counter, defaultdict
from itertools import combinations_with_replacement
from math import factorial, prod

def verify(q):
    if not q:
        raise ArithmeticError("prime unit-slice identity failed")

def poly_mul(a,b,r,p):
    return [sum(a[i]*b[j-i] for i in range(j+1))%p for j in range(r+1)]

def one(p,m):
    counts=defaultdict(list)
    for S in combinations_with_replacement(range(p),m):
        q=Counter(S)
        counts[sum(S)%p].append((tuple(q[j] for j in range(p)),
              factorial(m)//prod(factorial(k) for k in q.values())))
    matches=Counter()
    for block in counts.values():
        for q,a in block:
            for t,b in block:
                ds=[v-w for v,w in zip(q,t)]
                if max(map(abs,ds))==1:
                    h=ds.count(1)
                    matches[h]+=a*b
    for h in range(1,m+1):
        if 2*h>=p:
            continue
        r=m-h
        J=[pow(factorial(k),-2,p) for k in range(r+2)]
        B=[]
        for i in range(r+1):
            B.append(((i+1)*J[i+1]-sum(J[j]*B[i-j] for j in range(1,i+1)))%p)
        bb=[1]+[0]*r
        for _ in range(2*h):
            bb=poly_mul(bb,B,r,p)
        w=(sum(pow(i,-1,p) for i in range(1,h+1))-1)*factorial(2*h-1)*pow(factorial(h),-2,p)
        verify(matches[h]%p==0)
        verify(matches[h]//p%p==factorial(m)**2*w*bb[r]%p)
    print(p,m,sum(map(len,counts.values())),tuple(sorted(matches.items())))

for p in (5,7,11,13):
    for m in range(1,5):
        one(p,m)

max_empirical=0
for p in (11,29,101,571,997,5003,99991):
    zeros=[]
    z=0
    for h in range(1,(p-1)//2+1):
        z=(z+pow(h,-1,p))%p
        if z==1:
            zeros.append(h)
    gaps=Counter(b-a for a,b in zip(zeros,zeros[1:]))
    verify(all(v<=d-1 for d,v in gaps.items()))
    if gaps:
        max_empirical=max(max_empirical,max(gaps.values()))
    print("density",p,len(zeros),max(gaps.values(),default=0))
