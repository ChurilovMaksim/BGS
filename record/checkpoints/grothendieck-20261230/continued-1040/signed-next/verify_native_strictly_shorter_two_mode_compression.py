#!/usr/bin/env python3
"""Finite exact vector compression/shift boundary controls, not native limits."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as Q
from random import Random
import json
rng=Random(5500346)
ortho_cases=0; exact_projection_cases=0; shifted_boundary_cases=0
for N in range(2,101):
    for m in range(N+1,2*N+1):
        c=Q(m-N,m)
        u=[int(j<N)-Q(N,m) for j in range(m)]
        v=[Q(j)-Q(N-1,2) if j<N else Q(0) for j in range(m)]
        uu=sum(x*x for x in u); vv=sum(x*x for x in v)
        assert sum(u)==sum(v)==sum(x*y for x,y in zip(u,v))==0
        assert uu==N*c and vv==Q(N*(N*N-1),12)
        ortho_cases+=1
        # exact prefix tail, arbitrary I allowed
        p=Q(rng.randrange(-100,101),19)
        S=Q(rng.randrange(-30,31),23)
        B=[Q(rng.randrange(-10,11),7) for _ in range(N-1)]
        B.append(p-N*S-sum(B)); B.extend([-S]*(m-N))
        assert sum(B)==p-m*S
        assert sum(a*b for a,b in zip(u,B))==c*p
        exact_projection_cases+=1
        if m not in (N+1,N+N//2,2*N):
            continue
        for _ in range(8):
            a=rng.randrange(0,8); r=rng.randrange(a+1); s=rng.randrange(a+1)
            for x,y,factor in ((u,u,1),(u,v,N),(v,u,N),(v,v,N*N)):
                old=sum(t*z for t,z in zip(x,y))
                new=sum(x[j+r]*y[j+s] for j in range(max(m-a,0)))
                assert abs(old-new)<=8*factor*(a+r+s)
                shifted_boundary_cases+=1
print(json.dumps({
 'orthogonal_two_mode_norm_cases':ortho_cases,
 'exact_shorter_projection_cases':exact_projection_cases,
 'shifted_identity_boundary_cases':shifted_boundary_cases,
 'scope':'finite exact rational vector algebra only'
},sort_keys=True,indent=2))
