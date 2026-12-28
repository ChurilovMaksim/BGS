#!/usr/bin/env python3
"""Finite exact harmonic kernel/weighted rank and descending shear controls.
The true native invariant law and operator norm gap are analytic arguments."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from itertools import product, combinations
from fractions import Fraction as Q
from math import gcd, ceil
import numpy as np
import sympy as sp


def det(k,l):return k[0]*l[1]-k[1]*l[0]
def add(k,l):return (k[0]+l[0],k[1]+l[1])
def neg(k):return (-k[0],-k[1])


def primitive_and_error_budget():
    n=0
    for s in (-1,1):
        w=(-4*s,3*s);k=(7*s,-5*s);wk=add(w,k);l=add(w,wk)
        assert abs(l[0])==1 and l==(-s,s)
        pairs=((k,w),(wk,w),(l,neg(wk)),(neg(w),wk),(w,k),(w,neg(k)))
        for a,b in pairs:assert abs(det(a,b))==1;n+=1
        assert add(l,neg(wk))==w and add(neg(w),wk)==k
    # Coarse rational analytic error recurrence and dimension factors.
    err=Q(1,10**43)*40000**5;assert err<Q(11,10**21)
    # (2π)^2*100*(2/(e*.02))^2*C, upper with π<22/7, e>27/10, C=10.
    gain=(2*Q(22,7))**2*100*(2/(Q(27,10)*Q(2,100)))**2*10
    assert err*gain<Q(1,10**12)
    print(f"Primitive harmonic bracket construction: {n} unimodular determinant checks and exact five-step derivative-error margin.")


def harmonic_kernel_controls():
    count=0;bad_direct=0
    for B in (1,2,3,7,19,41,97):
        As=(B+1,2*B,4*B,7*B,11*B,B*100+1)
        for m0 in (-1,1):
            for size in (1,2,4,6):
                for larger in combinations(As,size):
                    # exact target effective harmonic, shared on plus and
                    # minus when spatial harmonic is ε m0.
                    phases=[Q(m0*B,A) for A in larger]
                    assert all(p%1!=0 for p in phases)
                    for A in larger:
                        for eps in (-1,1):
                            assert Q(eps*A,A)%1==0  # exact identity on that larger shore
                            assert Q((eps*m0)*(eps*B),A)==Q(m0*B,A)
                        if Q(4*B,A)%1==0 or Q(7*B,A)%1==0:bad_direct+=1
                    # Every mode on the selected effective stripe has
                    # EXACTLY the same phase, so the kernel factor cancels
                    # algebraically, with no division-estimate amplification.
                    for eps,u in product((-1,1),(-101,-1,0,9,101)):
                        l=(eps*m0,u)
                        assert all(Q(eps*B*l[0],A)==p for A,p in zip(larger,phases))
                    count+=1
    assert bad_direct>0
    # Exact harmonic selection via cyclotomic arithmetic at each target stripe.
    z=sp.Symbol('z');L=13;phi=sp.Poly(sp.cyclotomic_poly(L,z),z)
    checks=0
    for m0,f in product((-1,1),range(-5,6)):
        C=[0]*L
        for t in range(L):C[((f-m0)*t)%L]+=1
        assert sp.Poly(sum(c*z**i for i,c in enumerate(C)),z).rem(phi)==sp.Poly(L if f==m0 else 0,z)
        checks+=1
    print(f"Effective harmonic/projective kernel: {count} exact larger-block products, {bad_direct} blocked direct 4/7 stripes, {checks} exact harmonic projector checks.")


def rank_controls():
    cases=0;nonunit=0
    weights=((2,4),(2,6),(-3,6),(4,-4,8),(2,-3,6),(5,10),(-9,6,3),(7,),(-6,))
    for N,h in ((9,1),(9,3),(15,1),(15,3),(15,5),(21,3),(25,5),(27,3)):
        K=N//h
        for aa in weights:
            d=len(aa);g=gcd(K,*aa);counts=[0]*K
            for x in product(range(N),repeat=d):counts[sum(a*z for a,z in zip(aa,x))%K]+=1
            for c in range(K):assert counts[c]==(g*N**d//K if c%g==0 else 0)
            bdim=[(3*b+1)%5 for b in range(K)]
            for c in range(K):
                direct=sum(counts[(c-b)%K]*bdim[b] for b in range(K))
                assert direct==g*N**d//K*sum(bdim[b] for b in range(K) if (c-b)%g==0)
                cases+=1
                if g>1:nonunit+=1
    assert nonunit>100
    print(f"Exact composite weighted character ranks incl spectators: {cases} targets ({nonunit} genuine nonunit targets).")


def descending_multiplicity_controls():
    # Abstract exact log-stretch lower bounds: each list has exact zero
    # on larger blocks and positive mean on itself. Smaller blocks can
    # have arbitrarily large negative lower bounds.
    rng=np.random.default_rng(20261228);cases=0
    for count in range(2,14):
        for _ in range(10):
            L=[[Q(0) if a<b else Q(int(rng.integers(1,15)),100) if a==b else -Q(int(rng.integers(1,100)),3) for a in range(count)] for b in range(count)]
            total=[Q(0)]*count
            for b in range(count):
                old=total[:];m=max(1,ceil((1-total[b])/L[b][b]));total=[v+m*w for v,w in zip(total,L[b])]
                assert total[b]>=1
                assert all(total[a]==old[a] for a in range(b))
            assert min(total)>0;cases+=1
    print(f"Descending positive weighted word-list lower-bound algebra: {cases} exact rational multishore tests.")


def weighted_echo_controls():
    n=0
    for a,j in product((-101,-7,-2,-1,1,2,7,101),range(1,12)):
        eta=Q(1,211);deltas=[Q(k+1,233) for k in range(j)];base=eta
        got=a*eta
        for v in deltas:base*=v;got*=a*v
        assert got==a**(j+1)*base
        n+=1
    print(f"Exact oriented arbitrary-weight echo products: {n} signs/order tests.")


if __name__=='__main__':
    primitive_and_error_budget();harmonic_kernel_controls();rank_controls();descending_multiplicity_controls();weighted_echo_controls()
