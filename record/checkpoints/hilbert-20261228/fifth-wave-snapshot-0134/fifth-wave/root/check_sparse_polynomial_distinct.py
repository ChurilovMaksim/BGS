#!/usr/bin/env python3
"""Exact integer largest-gap / kernel and unique reroot controls."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from random import Random
from itertools import product
L=(3,4,2,3);I=(1,0,0,1);O=(0,0,0,0);Li=(3,-4,-2,3)
def add(a,b):return tuple(x+y for x,y in zip(a,b))
def sc(k,a):return tuple(k*x for x in a)
def mm(a,b):
    x,y,z,w=a;u,v,s,t=b
    return (x*u+y*s,x*v+y*t,z*u+w*s,z*v+w*t)
def det(a):return a[0]*a[3]-a[1]*a[2]
def adj(a):return (a[3],-a[1],-a[2],a[0])
def power(n):
    v=I;b=L if n>=0 else Li;k=abs(n)
    while k:
        if k&1:v=mm(v,b)
        b=mm(b,b);k//=2
    return v
def poly(terms):
    v=O
    for a,t in terms:v=add(v,sc(a,power(t)))
    return v
def kills_g(D,m):
    B=add(power(m),sc(-1,I))
    num=mm(D,adj(B));d=abs(det(B))
    return all(x%d==0 for x in num)
def compress(terms,m):
    z={}
    for a,t in terms:z[t%m]=z.get(t%m,0)+a
    z={t:a for t,a in z.items() if a}
    if not z:return [],0,0
    ts=sorted(z)
    gaps=[((ts[(j+1)%len(ts)]-ts[j])%m or m,j) for j in range(len(ts))]
    g,j=max(gaps)
    start=ts[(j+1)%len(ts)]
    out=[(z[t],(t-start)%m) for t in ts]
    T=max(t for a,t in out)
    assert T==m-g and T*len(ts)<=m*(len(ts)-1)
    return out,-start,T
rng=Random(601981)
controls=singular=zero_lag=0
for m in range(2,19):
    for h in range(1,8):
        for trial in range(8):
            terms=[(rng.randint(-5,5),rng.randint(-4*m,4*m)) for _ in range(h)]
            ts,shift,span=compress(terms,m)
            D=poly(ts);orig=mm(power(shift),poly(terms))
            assert kills_g(add(D,sc(-1,orig)),m)
            if det(D)==0:
                assert D==O;singular+=1
            if ts:
                assert abs(det(D))<=len(ts)**2*max(abs(a) for a,t in ts)**2*6**span
            controls+=1
# Exact characteristic-polynomial identities including after shifting.
for m in range(3,14):
    for a in range(-m,m):
        D=poly([(1,a+2),(-6,a+1),(1,a)])
        assert D==O
        singular+=1
# Unique canceled pair lag for low-determinant rows, including shifted and scalar rows.
for m in range(6,23):
    for a,t in product((-m,-1,0,2,m+1),(0,1,m//2,m-1)):
        D=mm(sc(2,I),power(a));E=sc(-1,mm(D,power(t)))
        z=[u for u in range(m) if kills_g(add(E,mm(D,power(u))),m)]
        assert z==[t]
        zero_lag+=1
print({"largest_gap_exact_cases":controls,"singular_zero_cases":singular,"unique_lag_cases":zero_lag,"status":"PASS"})
