#!/usr/bin/env python3
"""Finite constituent checks only; executable normally, never under -O/-OO."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from collections import Counter, defaultdict
from fractions import Fraction
from math import gcd, comb
from itertools import product
import json


def matpower(h):
    a,b,c,d=1,0,0,1
    for _ in range(h): a,b,c,d=3*a-4*c,3*b-4*d,-2*a+3*c,-2*b+3*d
    return a,b,c,d


def group(m):
    a,b,c,d=matpower(m); a-=1; d-=1
    D=abs(a*d-b*c); step=((d%D,-c%D),(-b%D,a%D)); zero=(0,0)
    arr=[zero]; prior={zero}
    for x,y in arr:
        for dx,dy in step:
            v=((x+dx)%D,(y+dy)%D)
            if v not in prior: prior.add(v); arr.append(v)
    assert len(arr)==D
    return D,arr


def word(v,D,m):
    def cent(x):
        x%=D
        return x-D if 2*x>=D else x
    x,y=map(cent,v); w=[]
    for _ in range(m):
        u,vv=3*x-4*y,-2*x+3*y; xx,yy=cent(u),cent(vv)
        n=((xx-u)//D,(yy-vv)//D)
        assert (n[0]*D,n[1]*D)==(xx-u,yy-vv)
        assert max(map(abs,n))<=4
        w.append(n); x,y=xx,yy
    assert (x%D,y%D)==v
    return tuple(w)


def block(w,o,t):
    return tuple(w[(o+j)%len(w)] for j in range(t))


def finite_checks():
    counts=Counter(); worst=0; neg_coset=False; pos_checks=0
    for m in range(1,7):
        D,G=group(m); W={v:word(v,D,m) for v in G}; assert len(set(W.values()))==D
        counts['native_integer_torus_points']+=D
        ords={v:D//gcd(D,gcd(*v)) for v in G}
        nonzero=lambda w:sum(a!=(0,0) for a in w)
        for h in range(1,m+1):
            if m%h: continue
            k=m//h; a,b,c,d=matpower(h); A=defaultdict(list)
            for x,y in G:A[(((a-1)*x+b*y)%D,(c*x+(d-1)*y)%D)].append((x,y))
            for key,vs in A.items():
                for r in range(h):
                    # Cover complete time-calendar by interlacing r,r+h,... .
                    zs=[Counter(block(W[v],r+i*h,h) for v in vs) for i in range(k)]
                    mx=max(max(z.values()) for z in zs); worst=max(mx,worst); assert mx<=9
                    if key!=(0,0) and mx>1:neg_coset=True
                    counts['coset_block_incidences']+=len(vs)*k
                    # Root-free exp(-g/2)=1/2 exact AM-GM and tilted list upper bound.
                    S=max(1,(m+2)//3); expo=2*m
                    high=sum(2**(expo-2*nonzero(W[v])) for v in vs if nonzero(W[v])>=S)
                    q=Fraction(1,2)
                    partition=sum(sum((q**(k*nonzero(w)))*multiplicity for w,multiplicity in z.items()) for z in zs)/k
                    assert Fraction(high,2**expo)<=q**S*partition
                    assert partition<=mx*(1+80*q**k)**h
                    counts['tilted_rational_coset_bounds']+=2
            vals=A[0,0]; tot=Counter()
            for v in vals:
                x=W[v]; j=nonzero(x[:h]); assert x==x[:h]*k and nonzero(x)==k*j
                tot[j]+=1
            for j in range(h+1):assert comb(h,j)<=tot[j]<=comb(h,j)*80**j
            # Verify actual binary words, importantly including half-open all-one ties.
            real=set(W[v][:h] for v in vals)
            for z in product(((0,0),(1,-1)),repeat=h):assert z in real; counts['binary_native_words']+=1
            z=Fraction(2,7)
            assert sum(tot[j]*z**(k*j) for j in range(1,h+1))>=(1+z**k)**h-1
            counts['binomial_mass_lower_checks']+=1
        for R in [2,3,5,8,13]:
            V=[v for v in G if ords[v]<=R]; J=0
            while 5**J<=3*R**2:J+=1
            for u in G[::max(1,D//7)][:8]:
                V0=[((u[0]+v[0])%D,(u[1]+v[1])%D) for v in V]
                for o in range(m):
                    assert len({block(W[v],o,2*J) for v in V0})==len(V0)
                    counts['translated_mixed_block_incidences']+=len(V0)
            # A mistaken single-order cutoff (rather than a bound on the DIFFERENCE order) fails.
            for a in V:
                for b in V:
                    w=((a[0]-b[0])%D,(a[1]-b[1])%D)
                    assert ords[w]<=R*R
                    if ords[w]>R:pos_checks+=1
    assert neg_coset  # cannot replace the nine-list bound on all affine cosets by periodic injectivity
    assert pos_checks>0
    # Annihilator readout on the true finite torus (Z/4)^2 as abstract character-orthogonality fixture.
    G4=list(product(range(4),repeat=2)); roots=(1,1j,-1,-1j)
    def plus(u,v):return tuple((a+b)%4 for a,b in zip(u,v))
    for seed in range(11):
        B={u:complex((5*u[0]+seed*u[1])%7-3,(2*u[1]+seed*u[0])%5-2) for u in G4}
        C={v:sum(B[plus(x,v)]*B[x].conjugate() for x in G4) for v in G4}
        def chi(z,x):return roots[(z[0]*x[0]+z[1]*x[1])%4]
        T={z:sum(B[x]*chi(z,x).conjugate() for x in G4) for z in G4}
        for gen in G4:
            H={tuple((i*a)%4 for a in gen) for i in range(4)}; ann={z for z in G4 if all(chi(z,x)==1 for x in H)}
            assert len(H)*len(ann)==len(G4)
            for u in G4:
                lhs=sum(T[plus(u,z)]*T[plus(u,z)].conjugate() for z in ann)
                rhs=len(ann)*sum(C[v]*chi(u,v).conjugate() for v in H)
                assert lhs==rhs;counts['exact_conditional_readouts']+=1
    return {**counts,'worst_affine_block_multiplicity_observed':worst,'distinct_order_difference_negative_controls':pos_checks,'affine_not_always_injective':neg_coset,'scope':'finite arithmetic, coding, binomial, conditional orthogonality and tilted bounds only'}


if __name__=='__main__':print(json.dumps(finite_checks(),sort_keys=True,indent=2))
