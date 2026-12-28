#!/usr/bin/env python3
"""Exact finite controls: rank-free dated polynomial subgroup preimages."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from itertools import product
from random import Random
from math import gcd
L=(3,4,2,3);Li=(3,-4,-2,3);I=(1,0,0,1);O=(0,0,0,0)
def add(a,b):return tuple(x+y for x,y in zip(a,b))
def sc(k,a):return tuple(k*x for x in a)
def mm(a,b):
    x,y,z,w=a;u,v,s,t=b
    return (x*u+y*s,x*v+y*t,z*u+w*s,z*v+w*t)
def det(a):return a[0]*a[3]-a[1]*a[2]
def mv(a,x,q):return ((a[0]*x[0]+a[1]*x[1])%q,(a[2]*x[0]+a[3]*x[1])%q)
def pw(n):
    k=abs(n);b=L if n>=0 else Li;x=I
    while k:
        if k&1:x=mm(x,b)
        k//=2;b=mm(b,b)
    return x
def poly(terms):
    v=O
    for a,t in terms:v=add(v,sc(a,pw(t)))
    return v
def image(c,x,q):return tuple(z for D in c for z in mv(D,x,q))
def sumset(A,B,q):return {tuple((x+y)%q for x,y in zip(a,b)) for a in A for b in B}
def roots(m,q):return [x for x in product(range(q),repeat=2) if mv(pw(m),x,q)==x]
rng=Random(316719);cases=members=nontrivial=0
for q in range(2,8):
    for r in (1,2):
        for s in (2,3,4):
            for _ in range(8):
                ms=[rng.randint(1,8) for j in range(s)]
                Gs=[roots(m,q) for m in ms]
                cols=[]
                for j in range(s):
                    c=[poly([(rng.randint(-2,2),rng.randint(-4,4)) for i in range(3)]) for _ in range(r)]
                    if not any(det(a) for a in c):c[0]=pw(rng.randint(-5,5))
                    cols.append(c)
                for j in range(s):
                    other=[u for u in range(s) if u!=j and rng.random()<.8]
                    H={tuple([0]*(2*r))}
                    for u in other:H=sumset(H,{image(cols[u],x,q) for x in Gs[u]},q)
                    K=[x for x in Gs[j] if image(cols[j],x,q) in H]
                    D=next(a for a in cols[j] if det(a))
                    Q=I
                    for u in other:Q=mm(Q,add(pw(gcd(ms[j],ms[u])),sc(-1,I)))
                    DQ=mm(D,Q);d=abs(det(DQ))
                    assert d>0
                    for x in K:
                        assert mv(DQ,x,q)==(0,0)
                        assert all(d*a%q==0 for a in x)
                        members+=1
                    cases+=1;nontrivial+=len(K)>1
print({"rankfree_polynomial_column_preimages":cases,"exact_kernel_member_checks":members,"nontrivial_preimages":nontrivial,"status":"PASS"})
