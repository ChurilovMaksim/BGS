#!/usr/bin/env python3
"""Independent exact CRT oracle in the ambient group algebra F_p[C_q]."""
from itertools import combinations, permutations
from collections import Counter
from math import factorial
def verify(q):
    if not q: raise ArithmeticError('CRT reduction mismatch')
def check(p,P,q,wp,wm):
    n=P*q
    k=len(set(wp+wm))
    verify(k==1+max(wp+wm) and len(wp)==len(wm))
    e=[wp.count(j)-wm.count(j) for j in range(k)]
    iv=pow(4,-1,q)
    lam=pow(P,-1,q)
    def action(word,v):
        x=[v[j] for j in word]
        return sum(x[i]*(x[(i+1)%len(x)]-3*x[i]) for i in range(len(x)))
    def exponent(v):
        return lam*iv*(action(wp,v)-action(wm,v))%q
    actual=Counter()
    for vals in permutations(range(1,n),k-1):
        a=(0,)+vals
        if sum(v*c for v,c in zip(a,e))%n==0:
            actual[exponent(a)]+=1
    pred=Counter({0:(-1)**(k-1)*factorial(k-1)})
    for t in range(1,k):
        for B in combinations(range(1,k),t):
            E=sum(e[i] for i in B)
            if E%p==0:
                continue
            mu=(-1)**(k-2)*factorial(t-1)*factorial(k-t-1)
            pred[0]+=mu
            for u in range(1,q):
                if E*u%q==0:
                    pred[exponent(tuple(u if i in B else 0 for i in range(k)))]+=mu
    verify(all((actual[j]-pred[j])%p==0 for j in range(q)))
    return sum(actual.values()),tuple(pred[j]%p for j in range(q))
patterns=[
 ((0,1),(2,3)),
 ((0,0,1),(2,2,3)),
 ((0,0,0),(1,1,1)),
 ((0,0,0),(1,1,2)),
 ((0,1,1,3),(2,2,3,4)),
 ((0,0,1,1),(0,0,1,1)),
 ((0,0,0,0),(1,1,1,1)),
 ((0,1,2,3),(0,1,2,4))]
for p,P,q in ((3,3,5),(5,5,3),(3,3,7),(7,7,3),(3,9,5),(5,5,7),(7,7,5)):
    print(p,P,q,[check(p,P,q,*pat) for pat in patterns])
