#!/usr/bin/env python3
"""Exact finite controls for digit-resolved matching and rank-robust bounds.
No native eigensolver or unproved asymptotic inference."""

if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as F
import itertools, random
from math import floor

def d(x,y,P):
    a=abs(x-y)%P
    return min(a,P-a)

def hfun(words,R,s):
    return sum(min(v,R)**s for v in words)

def brute():
    rng=random.Random(1891)
    count=0
    for N,T,h,P,R,teeth in ((4,2,1,16,3,(1,9)),(5,2,2,16,3,(0,8)),
                             (6,2,3,18,4,(2,11)),(6,3,2,18,2,(0,6,12))):
        source=tuple(x for y in teeth for x in [y]*h)
        arrays=[tuple(rng.randrange(P) for _ in range(N)) for __ in range(75)]
        arrays += [(u,)*N for u in range(P)]
        for target in arrays:
            for s in (1,2):
                # Full bijections, minimizing only the designated subset.
                mn=min(sum(min(d(y,target[j],P),R)**s for y,j in zip(source,perm))
                       for perm in itertools.permutations(range(N),len(source)))
                direct=0
                radial=0
                for y in teeth:
                    ds=sorted(d(y,x,P) for x in target)
                    direct+=hfun(ds[:h],R,s)
                    radial+=sum(((t+1)**s-t**s)*max(0,h-sum(v<=t for v in ds))
                                for t in range(R))
                assert mn==direct==radial
                count+=1
    # Overlapping balls: a single target point is attractive to both teeth.
    N,h,P,R=2,1,16,4
    xs=(0,2);ys=(1,9)
    separately=sum(min(R,min(d(x,y,P) for y in ys)) for x in xs)
    jointly=min(sum(min(d(x,ys[j],P),R) for x,j in zip(xs,perm)) for perm in itertools.permutations(range(N)))
    assert separately==2<jointly==5
    print(f"Exact partial matching identity: {count} exhaustive labeled permutation / nearest-radius / layer-cake comparisons (multiplicities, ties, seams). Overlap control separately={separately}, joint={jointly}.")

def tv():
    D=F(41,5);A=F('.24914')
    assert D*A==F('2.042948')
    table=(('0',32,'.0191'),('1',32,'.0127'),('2',64,'.0101'),('3',128,'.0057'),
           ('4',256,'.0014'),('5',65536,'.000008'))
    for p,m,tvmin in table:
        p=int(p);a=8-p;R=F(a,2);g=F(a,4)-D*A/a
        assert 0<g<D/2 and 2*R<D
        en=2*g**3/(3*D);ref=R**2/(4*m)
        tvlower=(en-ref)/R**2
        assert tvlower>F(tvmin)>0
        print(f"rank≤{p}: exact positive phase/Jensen gap; common-origin TV>{tvmin} on span (m−1)D+a, m={m}")
    assert (65536-1)*D+3==537390
    assert F(2,4)-D*A/2<0  # rank-six limitation of this proof

def evacuation():
    tests=matching=0;rng=random.Random(20261227)
    for D in (F(1),F(2),F(7,3),F(41,5)):
        for L in (3*D,F(37,4)*D,F(55,2)*D):
            for phase in (F(0),D/9,7*D/13):
                for b in (F(1),F(7,4)):
                    for s in (1,2):
                        H=((-L-b/2,-b/2),(b/2,b/2+L))
                        exact=F(0)
                        src=[]
                        for lo,hi in H:
                            j0=floor((lo-phase)/D)-1;j1=floor((hi-phase)/D)+1
                            for j in range(j0,j1+1):
                                y=phase+j*D
                                if lo<=y<=hi:
                                    exact+=min(y-lo,hi-y)**s
                                    src.append((y,lo,hi))
                        lower=2*L**(s+1)/(D*2**s*(s+1))-4*(L/2)**s
                        assert exact>=lower
                        tests+=1
                        # All sample target partners outside BOTH halo components.
                        P=F(100)*D+2*L+2*b
                        for y,lo,hi in src:
                            a=F(rng.randrange(100),100)
                            z=(a*(P/2-(L+b/2))+(L+b/2))*(1 if rng.randrange(2) else -1)
                            assert all(not(l<z<h) for l,h in H)
                            assert min(d(y,z,P),L/2)**s>=min(y-lo,hi-y)**s
                            matching+=1
    print(f"Evacuation geometry: {tests} exact rational tent-comb integral checks, {matching} individual circular partner-distance checks.")

if __name__=="__main__":
    brute();tv();evacuation()

