#!/usr/bin/env python3
"""Exact finite controls: all-phase product characters and true residual traces."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from collections import Counter
from fractions import Fraction as F
from itertools import product, permutations
from math import lcm


def check(j,h,k):
    n=j*h; mod=lcm(j,h); labs=list(product(range(j),range(h)))
    fibres=[[] for _ in range(h)]
    for q in product(labs,repeat=k):
        us,aa=zip(*q)
        if sum(us)%j: fibres[sum(aa)%h].append(q)
    for t,qs in enumerate(fibres):
        assert len(qs)==h**(k-1)*(j**k-j**(k-1))==n**k//h-n**(k-1)
        assert len(set(qs))==len(qs)
        for q in qs:
            # One-body conjugating column shift multiplies by this nontrivial root.
            shift=(sum(u for u,a in q)*(mod//j))%mod
            assert shift and sum(a for u,a in q)%h==t
        for q in qs[:4]:
            shift=(sum(u for u,a in q)*(mod//j))%mod
            for pi in permutations(range(k)):
                hist=Counter()
                for pt in product(labs,repeat=k):
                    if all(pt[i]==pt[pi[i]] for i in range(k)):
                        ang=sum(u*r*(mod//j)+a*i*(mod//h) for (u,a),(r,i) in zip(q,pt))%mod
                        hist[ang]+=1
                # Direct trace contraction exhibits an exact nontrivial rotation,
                # hence sum of roots vanishes even for composite root order.
                assert all(hist[t]==hist[(t+shift)%mod] for t in range(mod))
        # Sample distinct labels and verify tensor orthogonality by the
        # exact one-coordinate geometric-sum rule.
        for q,z in zip(qs[:20],qs[1:21]):
            assert any(((u-v)%j or (a-b)%h) for (u,a),(v,b) in zip(q,z))
    return sum(map(len,fibres))

def actual_tracial_toy():
    j=h=4; n=j*h
    roots=((1,0),(0,1),(-1,0),(0,-1))
    step=lambda b:(b//h)*h+(b%h+1)%h
    prev=lambda b:(b//h)*h+(b%h-1)%h
    g=[[F(int(a==b)) for b in range(n)] for a in range(n)]
    l,r=0,h+1; g[l][l]=g[r][r]=F(3,5); g[l][r]=F(-4,5); g[r][l]=F(4,5)
    u=[[g[prev(i)][b] for b in range(n)] for i in range(n)]
    base=F(1,n)*sum((u[i][b]-int(i==step(b)))**2 for i,b in product(range(n),repeat=2))
    assert base>0
    nonz=0
    for v,a in product(range(j),range(h)):
        value=lambda b:(v*(b//h)+a*(b%h))%4
        err=F(0)
        for i,b in product(range(n),repeat=2):
            x=roots[value(b)]; y=roots[(value(i)-a)%4]
            err+=u[i][b]**2*((x[0]-y[0])**2+(x[1]-y[1])**2)/n
        assert err<=4*base
        nonz+=bool(err)
    assert nonz>0
    return nonz

def markov_and_semantics():
    # A rank-one projection onto the equal sum of d basis vectors has
    # every diagonal = 1/d while its full-span norm is 1. Trace cutoff
    # removes one direction. (No false termwise-to-uniform conversion.)
    for d in (4,9,16,25,41):
        gram=lambda i,j:F(1,d)
        assert sum(gram(0,j)*gram(j,0) for j in range(d))==gram(0,0)
        assert sum(gram(0,j) for j in range(d))==1 and gram(0,0)==F(1,d)
        tr=sum(gram(i,i) for i in range(d)); threshold=F(1,2)
        assert 1*threshold<=tr and d-1>=d-tr/threshold
    # The outgoing reduced state of normalized vec of a diagonal unitary
    # is exactly flat, but a direct operator-pair factor is pure.
    for n,k in [(3,2),(4,2),(3,3)]:
        d=n**k
        tuples=list(product(range(n),repeat=k))
        def amplitude(x,y): return (-1)**sum(x) if x==y else 0
        for x,y in product(tuples,repeat=2):
            assert F(sum(amplitude(x,z)*amplitude(y,z) for z in tuples),d)==F(int(x==y),d)
        trpur=F(0); tails=list(product(range(n),repeat=k-1))
        for i,j,u,v in product(range(n),repeat=4):
            coeff=F(sum(amplitude((i,)+a,(j,)+b)*amplitude((u,)+a,(v,)+b)
                        for a,b in product(tails,repeat=2)),d)
            trpur+=coeff*coeff
        assert trpur==1 and F(1,d)<1

def main():
    counts=[check(*x) for x in ((2,2,1),(3,2,2),(3,3,2),(2,3,3),(4,2,3))]
    nonz=actual_tracial_toy(); markov_and_semantics()
    print("All phase-fibre cardinalities, tensor characters and every permutation-trace test PASS:", counts)
    print("Actual 16x16 rational perturbed shift, four-root tests with nonzero residual:", nonz, "PASS")
    print("Markov codimension, rank-one full-span negative fixture and marginal grouping PASS")
    print("Finite checks do not certify a speed for the native Rokhlin stages, or an eigenvalue of D.")

if __name__=="__main__": main()
