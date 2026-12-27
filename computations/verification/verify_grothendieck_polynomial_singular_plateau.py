#!/usr/bin/env python3
"""Exact finite controls for the strengthened hard-monitor singular plateau.
All fixtures use exact rational or integer arithmetic. They do not measure
the native collision dimension, long-time Egorov accuracy or entropy of BGS.
"""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from fractions import Fraction as F
from itertools import product
from math import prod


def inside(k,a):
    # max(|k1+k2/sqrt(2)|,|k1-k2/sqrt(2)|)<=a, tested exactly.
    x,y=k
    return abs(x)<=a and y*y<=2*(a-abs(x))**2

def tc(k):
    x,y=k
    return 3*x+2*y,4*x+3*y

def centered(k,N):
    return tuple((u+N//2)%N-N//2 for u in k)

def bridge():
    N,a=101,2
    g={(x,y) for x,y in product(range(-7,8),repeat=2) if inside((x,y),a)}
    buf={(x,y) for x,y in product(range(-10,11),repeat=2) if inside((x,y),2*a)}
    jump=((0,0),(1,0),(-1,0),(0,1),(0,-1))
    w=(F(1,2),F(-1,3),F(2,7),F(1,11),F(-3,13))
    mask=lambda x: F(1) if x in g else F(2,5)
    comparisons=0; intermediate_excursions=0
    for start in sorted(g):
        # Hard and enlarged softly weighted path sums (signed coefficients),
        # plus exact counts with a bit recording whether a path left G.
        hard={start:F(1)}; smooth={start:F(1)}; paths={(start,False):1}
        for t in range(1,11):
            def step(inp,allowed,sm):
                ans={}
                for x,v in inp.items():
                    u=tc(x)
                    for e,wei in zip(jump,w):
                        raw=(u[0]+e[0],u[1]+e[1])
                        y=centered(raw,N)
                        if y in allowed:
                            assert y==raw
                            ans[y]=ans.get(y,0)+v*wei*(mask(y) if sm else 1)
                return ans
            hard=step(hard,g,False); smooth=step(smooth,buf,True)
            nex={}
            for (x,exc),ct in paths.items():
                u=tc(x)
                for e in jump:
                    raw=(u[0]+e[0],u[1]+e[1]); y=centered(raw,N)
                    if y in buf:
                        assert raw==y
                        key=(y,exc or y not in g)
                        nex[key]=nex.get(key,0)+ct
            paths=nex
            intermediate_excursions+=sum(ct for (y,exc),ct in paths.items() if exc)
            assert all(y not in g for (y,exc),ct in paths.items() if exc and ct)
            assert all(hard.get(y,0)==smooth.get(y,0) for y in g)
            comparisons+=len(g)
    assert intermediate_excursions>0
    # Without the soft intermediate cut P Q^t P fails in the finite fibre:
    # this deterministic modular metaplectic label leaves G, then returns.
    z=(1,0); assert z in g
    x=centered(tc(z),N); assert x not in g
    m=1
    while x not in g:
        x=centered(tc(x),N); m+=1; assert m<=N*N
    print(f"hard/smooth lift: {comparisons} exact signed endpoint values; {intermediate_excursions} stopped path prefixes outside G; unrestricted modular return after {m} steps")

def cutoff():
    # Middle frame = two equally weighted rational orthonormal bases with
    # opposite tiny rotations on (0,2) and (1,3). M_T is diagonal by symmetry
    # but has rank > J. The positive threshold retains phase volume, not the
    # algebraic rank of the raw nonorthogonal survivor frame sum.
    done=0; strict=0
    for m in (3,7,17,31,67):
        c,s=F(m*m-1,m*m+1),F(2*m,m*m+1)
        assert c*c+s*s==1 and c*c>F(1,2)
        for k in (1,2):
            frm=[]
            for sign in (-1,1):
                for i in range(4):
                    v=[F(0)]*4
                    if i<2: v[i]=c; v[i+2]=sign*s
                    else: v[i]=c; v[i-2]=-sign*s
                    frm.append((i,v,F(1,2)))
            def effect(ff):
                return [[sum((w*v[i]*v[j] for _,v,w in ff),F(0)) for j in range(4)] for i in range(4)]
            I=effect(frm); assert all(I[i][j]==(i==j) for i,j in product(range(4),repeat=2))
            G=[x for x in frm if x[0]<k]
            mg=effect(G); assert all(mg[i][j]==0 for i,j in product(range(4),repeat=2) if i!=j)
            diag=[mg[i][i] for i in range(4)]; J=[v>=F(1,2) for v in diag]
            assert sum(J)==k<=2*sum(diag)
            assert sum(v!=0 for v in diag)>sum(J)
            for _,v,_ in G:
                miss=sum(v[i]**2 for i in range(4) if not J[i])
                tail=sum((1-diag[i])*v[i]**2 for i in range(4))
                assert 0<miss<=2*tail
                done+=1; strict+=int(miss<2*tail)
    print(f"middle positive cutoff: {done} packets ({strict} strict inequalities); raw survivor frame has greater exact rank than the capturing projector")

def thickening():
    # A finite nonlinear pointwise analogue, not a proof of native Hölder
    # dynamics: signed positive integer multipliers and quadratic remainder.
    n=0
    for h in range(1,7):
        for multipliers in product((2,3),repeat=h):
            endpoint=prod(multipliers)
            rho=F(1,16*h*endpoint)
            u=rho; e=1
            for b in multipliers:
                u=b*u+u*u; e*=b
                assert u<=2*e*rho
            n+=1
    print(f"stopped-thickening bootstrap: {n} nonlinear recursive rational test words")

def traces():
    # Singular-value squares are rational perfect squares; q=k/2 moments
    # and near-one/bulk/tail bounds are then checked with no logs or floats.
    n=0
    for N,h,k in product((4,8,16),(1,2,3),(1,2,3,4,5)):
        d=N**2; rank=max(1,d//2**h)
        assert rank<d
        L=3; gamma=1; floor=1-F(1,N**gamma); tail=F(1,N**L)
        sig=[F(1)-F(i+1,2*N*(rank+1)) for i in range(rank)]
        sig+= [tail*F((i%3)+1,4) for i in range(d-rank)]
        assert all(t*t>=floor for t in sig[:rank]) and all(t<tail for t in sig[rank:])
        for threshold in (tail,2*tail,F(1,2),floor):
            assert sum(t>=threshold for t in sig)==rank
        m=sum((t**k for t in sig),F(0))
        assert rank*floor**k<=m<=rank+(d-rank)*tail**k
        n+=1
    # A negligible but nonzero tail makes exact rank an invalid inference.
    assert sum(t!=0 for t in sig)==len(sig)>rank
    print(f"positive moments: {n} rank-split rational tests at orders 1/2, 1, 3/2, 2, 5/2; exact rank remains strictly larger")

if __name__=="__main__":
    bridge(); cutoff(); thickening(); traces()
    print("PASS (finite fixtures; analytic pressure, semiclassical recurrence and entropy limits are not certified by these tests)")
