#!/usr/bin/env python3
"""Independent exact finite overlap/noise identities and Gaussian color counts."""
from collections import defaultdict
from fractions import Fraction as Q
import itertools as it
from math import comb, factorial, prod
import json, random

def check(x):
    if not x:
        raise ArithmeticError('high-charge replay mismatch')

def comp(m,n):
    if n==1:
        return [(m,)]
    return [(j,)+k for j in range(m+1) for k in comp(m-j,n-1)]

def moment(a,b,c,d,p):
    if a+b!=c+d:
        return Q(0)
    return factorial(c)*factorial(d)*sum(
      comb(a,k)*comb(b,c-a+k)*p**(c-a+2*k)
      for k in range(a+1) if 0<=c-a+k<=b and k<=d)

gauss=0
ps=[Q(0),Q(1,3),Q(2,3),Q(1)]
for degree in range(7):
    for a,c,p in it.product(range(degree+1),range(degree+1),ps):
        pos=[0]*a+[1]*(degree-a)
        minus=[0]*c+[1]*(degree-c)
        pin=sum(p**sum(pos[i]!=minus[j] for i,j in enumerate(permutation))
                for permutation in it.permutations(range(degree)))
        val=moment(a,degree-a,c,degree-c,p)
        check(pin==val)
        check(0<=val<=factorial(degree))
        gauss+=1

rng=random.Random(20920262010)
fourier=matchings=squarefree=0
for n,m,p in it.product((2,3,4),(1,2,3),ps):
    T={v:rng.randrange(-5,6) for v in comp(m,n)}
    F=defaultdict(int)
    for a,b in it.product(T,repeat=2):
        F[tuple(x-y for x,y in zip(a,b))]+=T[a]*T[b]
    P=defaultdict(list)
    for a,b in it.product(T,repeat=2):
        P[tuple(x+y for x,y in zip(a,b))].append((a,b,T[a]*T[b]))
    square_sum=Q(0)
    for total,terms in P.items():
        for (a,b,c),(d,e,f) in it.product(terms,repeat=2):
            # Sum directly over kept-vs-refreshed sites instead of using p^support.
            overlap=Q(0)
            for bits in it.product((0,1),repeat=n):
                if all(flag or x==y for flag,x,y in zip(bits,b,e)):
                    kept=sum(bits)
                    overlap+=p**kept*(1-p)**(n-kept)
            square_sum+=c*f*overlap
            if max(total,default=0)<=1:
                g=prod(moment(a0,b0,d0,e0,p) for a0,b0,d0,e0 in zip(a,b,d,e))
                check(g==overlap)
                squarefree+=1
            matchings+=1
    check(sum(p**sum(y!=0 for y in x)*f*f for x,f in F.items())==square_sum)
    fourier+=len(F)
# Independent literal finite unitary powers over a complete phase grid.
import mpmath as mp
mp.mp.dps=135
n=3
def rr(q):
    return (1-mp.cos(14*mp.pi*q))*(1+mp.cos(2*mp.pi*q))
A=mp.matrix(n)
for x in range(n):
    q=mp.mpf(x)/n
    midpoint=mp.mpf((x+pow(2,-1,n))%n)/n
    A[x,x]=mp.cos(14*mp.pi*q)+rr(q)/10+rr(q)*mp.sin(2*mp.pi*q)/100-mp.mpf(1)/10
    A[x,(x+1)%n]=rr(midpoint)*mp.mpc(-3,-4)/1000
    A[(x+1)%n,x]=A[x,(x+1)%n].conjugate()
M=mp.matrix(n)
for x,y in it.product(range(n),repeat=2):
    b=(-pow(8,-1,n)*(3*x*x-2*x*y+3*y*y))%n
    M[x,y]=mp.exp(2j*mp.pi*b/n)/mp.sqrt(n)
U=mp.expm(1j*n*mp.mpf(10)**(-80)*A)*M
actual_paths=measured=combined=0
for m in (3,4):
    T=defaultdict(mp.mpc)
    for x in it.product(range(n),repeat=m):
        T[tuple(x.count(z) for z in range(n))]+=mp.fprod(U[x[(i+1)%m],x[i]] for i in range(m))
        actual_paths+=1
    F=defaultdict(mp.mpc)
    for a,b in it.product(T,repeat=2):
        F[tuple(x-y for x,y in zip(a,b))]+=T[a]*T[b].conjugate()
    k=2*m+1
    phases=[mp.exp(2j*mp.pi*s/k) for s in range(k)]
    tbl={}
    for v in it.product(range(k),repeat=n-1):
        Phi=mp.diag([1]+[phases[j] for j in v])
        V=(Phi*U)**m
        tbl[v]=abs(sum(V[i,i] for i in range(n)))**2
        measured+=1
    p=mp.mpf(1)/3
    matches=mp.mpf(0)
    for keep in it.product((0,1),repeat=n):
        free=[i for i in range(n) if not keep[i]]
        weight=p**sum(keep)*(1-p)**len(free)/k**(len(free)+n-1)
        acc=mp.mpf(0)
        for zr in it.product(range(k),repeat=len(free)):
            z=[0]*n
            for i,r in zip(free,zr): z[i]=r
            for u,w in tbl.items():
                displaced=tuple((a+b-z[0])%k for a,b in zip(u,z[1:]))
                acc+=w*tbl[displaced]
                combined+=1
        matches+=weight*acc
    predicted=mp.fsum(p**sum(y!=0 for y in e)*abs(f)**2 for e,f in F.items())
    check(abs(matches-predicted)<mp.mpf(10)**(-126))

print(json.dumps(dict(exact_Gaussian_Wick_color_counts=gauss,exact_phase_noise_fixtures=36,
    exact_Fourier_modes=fourier,exact_total_occupation_color_comparisons=matchings,
    exact_square_free_equivalences=squarefree,literal_paths=actual_paths, literal_phase_matrices=measured,
    direct_coupled_literal_lookup_terms=combined, native_digits=135,native_residual_upper='1e-126',
    scope='Finite root-of-unity quadrature, literal matrix powers and color-matching algebra; not the asymptotic.'),indent=2))
