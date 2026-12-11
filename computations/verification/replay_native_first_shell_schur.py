#!/usr/bin/env python3
"""Exact rational Hessian controls, and small Gaussian-integer Hardy checks."""
import itertools as it
import json
import random
from collections import defaultdict
from fractions import Fraction as Q

def check(x):
    if not x:
        raise ArithmeticError("independent root replay failed")

def det(A):
    n=len(A)
    z=Q(0)
    for p in it.permutations(range(n)):
        s=(-1)**sum(p[i]>p[j] for i in range(n) for j in range(i+1,n))
        for i in range(n):
            s*=A[i][p[i]]
        z+=s
    return z

count=0
min_d=None
for t in range(3):
    for flags in it.product(it.product((0,1),(-1,1)),repeat=t):
        for edge_sign in (-1,1):
            # Model Hessian in physical units multiplied by 4: endpoints each
            # have 2 plus/2 minus incidences before elimination, hence diagonal 0.
            H=[[Q(0) for j in range(t+2)] for i in range(t+2)]
            H[0][1]=H[1][0]=edge_sign
            M=[Q(0),Q(0)]
            for k,(v,s) in enumerate(flags,start=2):
                H[k][k]=-6*s
                H[v][k]=H[k][v]=s
                M[v]+=Q(s,6)
            schur=M[0]*M[1]-1
            hd=det(H)
            D=1
            for k in range(2,t+2):
                D*=H[k][k]
            check(hd == D*schur and schur <= -Q(35,36))
            min_d = abs(schur) if min_d is None else min(min_d,abs(schur))
            count+=1

def compositions(m,n):
    if n==1:
        yield (m,)
    else:
        for j in range(m+1):
            for rest in compositions(m-j,n-1):
                yield (j,)+rest

def nrm(d):
    return sum(int(w.real)**2+int(w.imag)**2 for w in d.values())

def alter(v,j,t):
    return v[:j]+(v[j]+t,)+v[j+1:]

rng=random.Random(161220261956)
controls=pairs=0
for n,m in it.product((2,3,4,5),(2,3,4,5)):
    basis=list(compositions(m,n))
    for case in range(7):
        T={v:complex(rng.randint(-11,11),rng.randint(-11,11)) for v in basis}
        S=defaultdict(complex);D=defaultdict(complex); W=defaultdict(complex)
        for v,a in T.items():
            for j,vj in enumerate(v):
                if vj:
                    u=alter(v,j,-1)
                    S[u]+=a
                    D[u]+=vj*a
                    W[(j,u)]+=a
        diag=nrm(W)
        exact=0j
        for v,u in it.product(basis,repeat=2):
            diff=[a-b for a,b in zip(v,u)]
            if sum(max(0,x) for x in diff)==1:
                exact+=T[v]*T[u].conjugate()
                pairs+=1
        check(nrm(S)-diag == exact)
        collision_mass=sum(sum(a*(a-1)//2 for a in v)*nrm({v:z}) for v,z in T.items())
        check(0 <= m*nrm(T)-diag <= collision_mass)
        check(nrm({u:S[u]-D[u] for u in S}) <= (m-1)*collision_mass)
        controls+=1

print(json.dumps(dict(units="native Hessian scale multiplied by 4",hessians=count,
    smallest_abs_schur_determinant=str(min_d),hardy_cases=controls,explicit_signed_occupation_pairs=pairs,
    scope="Finite exact rational Hessians and Gaussian-integer Hardy identities only."),indent=2))
