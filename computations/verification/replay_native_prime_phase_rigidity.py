#!/usr/bin/env python3
"""Exact prime residue overlaps and finite phases grouped in small cyclotomic fields."""
import itertools as it
import json
import math
import random

def check(x):
    if not x:
        raise ArithmeticError("prime phase rigidity replay failed")

prime=lambda n:n>1 and all(n%j for j in range(2,math.isqrt(n)+1))
instances=0; counts=0
for n in filter(prime,range(7,180)):
    for a in (1,-pow(2,-1,n)):
        S={a*x*x%n for x in range(n)}
        chi=lambda x:0 if x%n==0 else (1 if pow(x%n,(n-1)//2,n)==1 else -1)
        for b in range(1,n):
            overlap=len(S & {(x+b)%n for x in S})
            check(4*overlap==n+1+chi(pow(a,-1,n)*b)+chi(-pow(a,-1,n)*b))
            check(overlap>1 and len(S|{(x+b)%n for x in S})<n)
            cnt=sum(chi(x)*chi(x-b) for x in range(n))
            check(cnt==-1)
            counts+=n
            instances+=1

phases={2:((1,0),(-1,0)),3:((1,0),(0,1),(-1,-1)),4:((1,0),(0,1),(-1,0),(0,-1))}
fix=0; trial_maps=0; rng=random.Random(121120260021)
for n,q in ((11,2),(13,2),(11,3),(13,4)):
    a=-pow(2,-1,n)
    L=[(0,0)]*n
    slots=[a*x*x%n for x in range(n)]
    add=lambda x,y:(x[0]+y[0],x[1]+y[1])
    for j in slots:
        L[j]=add(L[j],(1,0))
    masks=(it.product(range(q),repeat=n) if q==2 else
           it.chain(((0,)*n,), (tuple(rng.randrange(q) for _ in range(n)) for _ in range(20000))))
    for label in masks:
        right=[(0,0)]*n
        for j,k in zip(slots,label):
            right[j]=add(right[j],phases[q][k])
        for b in range(n):
            first=(L[0][0]-right[-b%n][0],L[0][1]-right[-b%n][1])
            match=all((L[j][0]-right[(j-b)%n][0],L[j][1]-right[(j-b)%n][1])==first for j in range(n))
            check(match==(b==0 and not any(label)))
            trial_maps+=1
        fix+=1
print(json.dumps(dict(exact_quadratic_shift_cases=instances, exact_Legendre_products=counts,
    exact_phase_masks=fix, exact_trace_support_comparisons=trial_maps,
    scope='Finite trace coefficient arithmetic only; no numerical global isospectral test.'),indent=2))
