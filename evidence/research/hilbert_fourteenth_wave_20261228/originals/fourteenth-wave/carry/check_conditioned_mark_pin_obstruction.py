#!/usr/bin/env python3
"""Exact scalar carrier, affine fiber, and sparse-pin arithmetic controls.
Synthetic overwrite data, not a physical operator realization."""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
from fractions import Fraction as F
from itertools import product
from collections import defaultdict
from math import prod
import random


def apply(L,b,N):return tuple(sum(a*x for a,x in zip(row,b))%N for row in L)

def uniform_fibers():
    rng=random.Random(1938);ct=0
    for N,m in ((3,4),(5,3),(9,3)):
        G=list(product(range(N),repeat=m));o=(0,)*m
        for k in (1,2):
            # Unimodular pivot ensures surjectivity even for composite nine.
            L=[[int(j==i) if j<k else rng.randrange(N) for j in range(m)] for i in range(k)]
            A={b:rng.randrange(0,N**2+1) for b in G};B=A.copy();B[o]=N**2-A[o];delta=B[o]-A[o]
            fs=defaultdict(list)
            for b in G:fs[apply(L,b,N)].append(b)
            assert len(fs)==N**k and all(len(f)==N**(m-k) for f in fs.values())
            for y,f in fs.items():
                change=F(sum(B[b]-A[b] for b in f),len(f));assert change==(F(delta,N**(m-k)) if y==(0,)*k else 0)
                ct+=1
    print(f"Uniform affine fibers: {ct} exact scalar overwrite conditional tests, including composite modulus 9.")

def sparse():
    rng=random.Random(1939);checks=latent=0
    for N,m in ((3,3),(3,4),(5,3)):
        G=list(product(range(N),repeat=m));o=(0,)*m
        for trial in range(10):
            eps=[F(rng.randrange(0,6),5) for _ in range(m)]
            nu=[]
            for i in range(m):
                x=[rng.randrange(1,8) for _ in range(N)];d=sum(x);nu.append([F(a,d) for a in x])
            mu=[[ (1-e)*v+e/N for v in x] for x,e in zip(nu,eps)]
            P={b:prod(mu[j][x] for j,x in enumerate(b)) for b in G}
            assert sum(P.values())==1
            cap=prod(1-(1-F(1,N))*e for e in eps);assert P[o]<=cap
            S=sum(min(eps[j:j+3]) for j in range(0,m-2,3));assert sum(eps)>=3*S
            L=[[rng.randrange(N) for _ in range(m)]];fs=defaultdict(list)
            for b in G:fs[apply(L,b,N)].append(b)
            delta=F(rng.randrange(-N*N,N*N+1));A={b:F(rng.randrange(N*N+1)) for b in G}
            for y,bs in fs.items():
                p=sum(P[b] for b in bs)
                change=sum(P[b]*(delta if b==o else 0) for b in bs)/p
                assert change==(delta*P[o]/p if y==(0,) else 0)
                assert abs(change)<=abs(delta)*cap/p;checks+=1
            # Latent selector truncation: all marks can be fixed or from
            # corresponding uniforms, and event conditions count as well.
            for lim in (0,1,2,m):
                prob=F(0);pin=F(0)
                for sel in product((0,1),repeat=m):
                    if sum(sel)>lim:continue
                    w=prod(eps[j] if s else 1-eps[j] for j,s in enumerate(sel))
                    for b in G:
                        if apply(L,b,N)!=(0,):continue
                        v=w*prod(F(1,N) if sel[j] else nu[j][b[j]] for j in range(m));prob+=v
                        if b==o:pin+=v
                if prob:
                    assert pin<=P[o]<=cap and abs(delta*pin/prob)<=abs(delta)*cap/prob
                    latent+=1
    print(f"Sparse affine/latent conditioning: {checks} exact rational fiber overwrite controls and {latent} actual selector-event pin quotient bounds.")

if __name__=='__main__':uniform_fibers();sparse()
