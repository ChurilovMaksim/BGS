#!/usr/bin/env python3
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
"""Finite exact recurrence/control tests. No finite test certifies pressure asymptotics."""
from fractions import Fraction as Q
import random
import json
from math import comb

Z=(Q(0),Q(0)); I=(Q(1),Q(0))
def add(a,b): return (a[0]+b[0],a[1]+b[1])
def neg(a): return (-a[0],-a[1])
def mul(a,b): return (a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])
def conj(a): return (a[0],-a[1])
def scale(a,x): return (a[0]*x,a[1]*x)
def sumz(a):
    z=Z
    for v in a:z=add(z,v)
    return z
def ab1(a): return abs(a[0])+abs(a[1])
def ab2(a): return a[0]*a[0]+a[1]*a[1]
def root(t): return ((1-t*t)/(1+t*t),2*t/(1+t*t))
def timespoly(c,z):
    return [add(c[i] if i<len(c) else Z,neg(mul(z,c[i-1])) if i else Z) for i in range(len(c)+1)]

def check(nodes,M,r):
    n=len(nodes); K=M+n-1; powers=[[I] for _ in nodes]
    for i,z in enumerate(nodes):
        assert ab2(z)==1
        for _ in range(K): powers[i].append(mul(powers[i][-1],z))
    p=[sumz(v[k] for v in powers) for k in range(K+1)]
    q=list(reversed(p)); c=[I]
    for z in nodes:c=timespoly(c,conj(z))
    a=[sumz(mul(c[j],q[i-j]) for j in range(min(i,n)+1)) for i in range(K+1)]
    assert all(v==Z for v in a[n:])
    h=[I]
    for i in range(1,K+1):h.append(neg(sumz(mul(c[j],h[i-j]) for j in range(1,min(n,i)+1))))
    rec=0
    for k in range(K+1):
        assert sumz(mul(a[j],h[k-j]) for j in range(min(k,n-1)+1))==q[k]
        rec+=1
    assert q[K]==(Q(n),Q(0))
    # A finite, exact L1 version of the coefficient budget used by the proof.
    # B is computed as a weighted coefficient envelope, not assumed from Cauchy.
    B=max([ab1(v)*r**i for i,v in enumerate(c)]+[ab1(v)*r**i for i,v in enumerate(h)])
    E=max(ab1(v) for v in q[:n])
    assert E>0
    for j in range(n):assert ab1(a[j]) <= (j+1)*E*B*r**(-j)
    assert Q(n)<=n*n*E*B*B*r**(-K)
    assert E>=r**K/(n*B*B)
    # The generic binomial envelope, squared magnitude form avoids square roots.
    # Each h_j is sum of binom(j+n-1,n-1) unit-modulus monomials.
    for j,z in enumerate(h): assert ab2(z)<=comb(j+n-1,n-1)**2
    return rec,len(a)-n,len(h)

rng=random.Random(310629)
counts=[0,0,0]; cases=0; repeats=0
for n in range(1,8):
    for i in range(30):
        z=[root(Q(rng.randint(-6,6),rng.randint(1,6))) for _ in range(n)]
        if i%3==0:z=[z[0]]*n
        repeats+=len(set(z))<n
        M=rng.randint(1,5*n+1);r=Q(rng.randint(1,9),10)
        cc=check(z,M,r)
        counts=[a+b for a,b in zip(counts,cc)];cases+=1
# Exact cyclic-root group traces and sharpness of the window length.
clock_checks=0
for n in range(3,120,2):
    p=lambda m:n if m%n==0 else 0
    for M in range(n,4*n):
        assert max(p(m) for m in range(M,M+n))==n
        clock_checks+=1
    assert all(p(m)==0 for m in range(n+1,2*n))
    assert all(p(m)==0 for m in range(5*n//4+1,(7*n+3)//4))
print(json.dumps({'exact_gaussian_rational_cases':cases,'repeated_spectrum_cases':repeats,'reverse_convolution_identities':counts[0],'zero_numerator_tail':counts[1],'reciprocal_coefficient_bounds':counts[2],'clock_window_checks':clock_checks},sort_keys=True))
