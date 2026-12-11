#!/usr/bin/env python3
"""Exact cyclotomic finite direct sum and mixed-Hessian Gauss identity."""
import functools
import itertools
import json
import random

def check(ok):
    if not ok:
        raise ArithmeticError('integer cyclotomic replay mismatch')

def divide(a, b):
    a = list(a)
    out = [0] * max(0, len(a)-len(b)+1)
    for k in range(len(out)-1,-1,-1):
        q = a[k+len(b)-1]
        out[k] = q
        for j,c in enumerate(b):
            a[k+j] -= q*c
    return tuple(out), tuple(a[:len(b)-1])

@functools.lru_cache(None)
def cyclotomic(n):
    a = [-1]+[0]*(n-1)+[1]
    for m in range(1,n):
        if n%m==0:
            a,r=divide(a,cyclotomic(m))
            check(not any(r))
    return tuple(a)

rng=random.Random(101220261949)
tried=sum_rows=defects=annihilated=closed_composites=0
for n,D in itertools.product((3,5,7,9,15),(0,1,2,3)):
    v=pow(8,-1,n)
    for case in range(24):
        edges=[]
        for _ in range(rng.randrange(1,9)):
            endpoints=[(rng.randrange(-1,D),rng.choice((-1,1)),rng.randrange(n)) for i in range(2)]
            edges.append((rng.choice((-1,1)),endpoints))
        H=[[0]*D for _ in range(D)]
        for sign,((i,s,_),(j,t,_)) in edges:
            if i>=0:
                H[i][i]-=3*sign
            if j>=0:
                H[j][j]-=3*sign
            if i>=0 and j>=0:
                H[i][j]+=sign*s*t
                H[j][i]+=sign*s*t
        fourier=[rng.randrange(n) for _ in range(D)]
        lst=list(itertools.product(range(n),repeat=D))
        zero=(0,)*D
        def phase(z):
            s=0
            for sign,((i,e,a),(j,f,b)) in edges:
                x=e*z[i]+a if i>=0 else a
                y=f*z[j]+b if j>=0 else b
                s+=sign*(-3*x*x+2*x*y-3*y*y)
            return (v*s+sum(f*k for f,k in zip(fourier,z)))%n
        origin=phase(zero)
        for z in lst[:min(4,len(lst))]:
            for h in lst[-min(4,len(lst)):]:
                measured=(phase(tuple(x+y for x,y in zip(z,h)))-phase(z)-phase(h)+origin)%n
                known=(2*v*sum(z[i]*H[i][j]*h[j] for i in range(D) for j in range(D)))%n
                check(measured==known)
        linear=[(phase(tuple(int(i==j) for j in range(D)))-origin-v*H[i][i])%n for i in range(D)]
        kernel=[z for z in lst if all(sum(a*b for a,b in zip(row,z))%n==0 for row in H)]
        weight=n**D*len(kernel) if all(sum(x*y for x,y in zip(linear,z))%n==0 for z in kernel) else 0
        hist=[0]*n
        for z in lst:
            hist[phase(z)]+=1
        autocorr=[sum(hist[x]*hist[(x-a)%n] for x in range(n)) for a in range(n)]
        autocorr[0]-=weight
        check(not any(divide(autocorr,cyclotomic(n))[1]))
        tried+=1
        sum_rows+=len(lst)
        defects+=len(kernel)>1
        annihilated+=not weight
        closed_composites+=n in (9,15)
print(json.dumps(dict(direct_cyclotomic_cases=tried,summed_grid_points=sum_rows,
    nontrivial_modular_kernels=defects,vanishing_linear_modulations=annihilated,
    composite_modulus_cases=closed_composites),indent=2))
