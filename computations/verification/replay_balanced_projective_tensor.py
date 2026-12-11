#!/usr/bin/env python3
"""Independent exact finite balanced trace tensor and factorial-label checks."""
from collections import Counter
from itertools import product, permutations
from math import factorial
import json

def check(ok, text):
    if not ok: raise ArithmeticError(text)
def parts(s,m=1):
    if s==0:
        yield ()
    for j in range(m,s+1):
        for rest in parts(s-j,j):
            yield (j,)+rest
def multiply(p,q,L):
    z=Counter()
    for a,v in p.items():
        for b,w in q.items(): z[(a+b)%L]+=v*w
    return +z
def trace_product(e,cl,L):
    z=Counter({0:1})
    for j in cl: z=multiply(z,Counter((j*a)%L for a in e),L)
    return z
def cover(cl):
    dst=[];low=0
    for j in cl:
        dst.extend(low+(k+1)%j for k in range(j))
        low+=j
    return dst
def explicit_tensor(e,cl,L):
    z=Counter();dst=cover(cl)
    for x in product(range(len(e)), repeat=len(dst)):
        if all(x[j]==x[dst[j]] for j in range(len(dst))):
            z[sum(e[i] for i in x)%L]+=1
    return z
def neg(p,L):
    return Counter({(-a)%L:v for a,v in p.items()})
def setpart(lst):
    if not lst:
        yield []
        return
    a,*tail=lst
    for p in setpart(tail):
        yield [[a]]+p
        for i in range(len(p)):
            yield p[:i]+[[a]+p[i]]+p[i+1:]
def factorial_distinct(e,q,L):
    expected=Counter()
    for x in permutations(range(len(e)),len(q)):
        expected[sum(e[x[i]]*q[i] for i in range(len(q)))%L]+=1
    obs=Counter()
    for partition in setpart(list(range(len(q)))):
        c=1; v=Counter({0:1})
        for block in partition:
            c*=(-1)**(len(block)-1)*factorial(len(block)-1)
            p=sum(q[i] for i in block)
            v=multiply(v,Counter((p*x)%L for x in e),L)
        for k,r in v.items(): obs[k]+=c*r
    check(+obs==expected and all(x>=0 for x in obs.values()),'factorial eigenlabels')
def run():
    totals=dict(tensor_products=0,balanced_pair_products=0,factorial_correlation_checks=0)
    for N,L in ((3,11),(4,13),(5,17),(7,19)):
        e=[(i*i*3+i*7+1)%L for i in range(N)]
        for s in range(1,7):
            cache={}
            for cl in parts(s):
                a=trace_product(e,cl,L);b=explicit_tensor(e,cl,L)
                check(a==b,'cycle tensor trace')
                cache[cl]=(a,b);totals['tensor_products']+=1
            for (p,q),(r,t) in product(cache.values(),repeat=2):
                check(multiply(p,neg(r,L),L)==multiply(q,neg(t,L),L),'balanced left/right tensor')
                totals['balanced_pair_products']+=1
        for k in range(2,6):
            for q in product((-2,-1,0,1,2),repeat=k-1):
                if abs(sum(q))>3:continue
                factorial_distinct(e,q+(-sum(q),),L)
                totals['factorial_correlation_checks']+=1
    return totals
if __name__=='__main__':
    print(json.dumps(dict(scope='exact finite formal root-of-unity trace coefficients; not a dynamical limit',**run()),indent=2))
