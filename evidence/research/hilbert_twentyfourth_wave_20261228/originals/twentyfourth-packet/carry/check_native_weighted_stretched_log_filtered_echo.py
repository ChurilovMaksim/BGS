#!/usr/bin/env python3
"""Finite exact effective-weight filter and scaled gauge controls.
No native asymptotic gap or independent Gaussian assertion by enumeration."""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
from itertools import product, permutations
from fractions import Fraction as Q
from math import gcd, factorial
import numpy as np
import sympy as sp


def effective_filter():
    z=sp.Symbol('z');count=0;nonunit=0;empty=0;aliases=0
    for K in (9,15,21,25,27,41,81):
        phi=sp.Poly(sp.cyclotomic_poly(K,z),z)
        # Check the +q filter character. The negative filter is identical
        # after q->-q; exact composite orthogonality, no inverse of b.
        cache={}
        for r in range(K):
            v=[0]*K
            for u in range(K):v[r*u%K]+=1
            cache[r]=sp.Poly(sum(c*z**i for i,c in enumerate(v)),z).rem(phi)==sp.Poly(K if r==0 else 0,z)
            assert cache[r]
        for target,b,m in product((-7,-3,-1,1,2,6,9),(-9,-5,-3,-1,1,2,6,15),range(-16,17)):
            q=7*abs(target)
            assert target*(-7) in (-q,q)
            r=(b*m-q)%K;s=(b*m+q)%K;assert cache[r] and cache[s]
            for j in (2,3,7,10):
                assert b**(j+1)*Q(m,q)**j==b*Q(b*m,q)**j
                if abs(b*m)==q:assert b*Q(b*m,q)**j==b*(1 if b*m==q else (-1)**j)
            if gcd(b,K)>1:nonunit+=1
            if q%b!=0:empty+=1
            if (r==0 or s==0) and abs(b*m)!=q:
                # For large K>2q the aliased integer effective harmonic
                # must have magnitude at least K-q.
                if K>2*q:assert abs(b*m)>=K-q
                aliases+=1
            count+=1
    assert nonunit and empty and aliases
    print(f"Exact composite effective-weight filter: {count} target/weight/spatial harmonics ({nonunit} nonunit, {empty} no-exact-slice, {aliases} alias candidates).")


def scaled_gauge():
    rng=np.random.default_rng(20261228);cases=0;nonunit=0
    def det(x,y):return x[0]*y[1]-x[1]*y[0]
    for N in (9,15,21,25,27,41,81):
        inv2=pow(2,-1,N)
        C=lambda x:((3*x[0]+4*x[1])%N,(2*x[0]+3*x[1])%N)
        def path(bs):
            pos=[(0,0)];phase=0
            for b in bs:
                v=C(pos[-1]);phase=(phase-inv2*det(v,(0,b)))%N
                pos.append((v[0],(v[1]+b)%N))
            return pos,phase
        for _ in range(30):
            bs=list(map(int,rng.integers(0,N,size=6)))
            # Close by last two marks, columns Cv0=(4,3),v0=(0,1).
            p,_=path(bs);end=C(C(p[-1]));last2=(-end[0]*pow(4,-1,N))%N;last1=(-end[1]-3*last2)%N
            bs.extend((last2,last1));p,e=path(bs);assert p[-1]==(0,0)
            for a in (-15,-7,-3,-1,1,2,6,10,21):
                pa,ea=path([(a*b)%N for b in bs]);assert pa[-1]==(0,0)
                assert pa==[(a*x%N,a*y%N) for x,y in p] and ea==(a*a*e)%N
                # Exact product harmonic shift for mixed exponents.
                p0,q0=2,1;ell=17
                assert ((ell-a*a*(p0-q0))*e+(p0-q0)*ea)%N==ell*e%N
                cases+=1
                if gcd(a,N)>1:nonunit+=1
    assert nonunit>300
    print(f"Exact modular scaled closed gauges and quadratic phase: {cases} cases ({nonunit} genuine nonunit weights).")


def weight_invariants():
    cases=0
    for a in ((-3,-3,2,2,2),(1,3,7),(2,2,-2),(4,4,4,4),(1,-1,1,-1,2),(-5,5,10,15)):
        count=sum(all(a[p[i]]==a[i] for i in range(len(a))) for p in permutations(range(len(a))))
        expected=1
        for v in set(a):expected*=factorial(a.count(v))
        assert count==expected;cases+=1
    print(f"Exact weight-equality permutation factors: {cases} joint moment rank controls.")


if __name__=='__main__':
    effective_filter();scaled_gauge();weight_invariants()
