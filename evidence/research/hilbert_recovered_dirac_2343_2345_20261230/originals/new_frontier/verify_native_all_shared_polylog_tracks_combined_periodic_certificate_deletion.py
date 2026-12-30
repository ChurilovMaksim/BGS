#!/usr/bin/env python3
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

"""Finite minimum-period starts, combined partial-bijection and event identities."""
from itertools import product
import random
import json
rng=random.Random(20261230)

def per(w,d):return all(w[j]==w[j+d] for j in range(len(w)-d))
def minper(w,R):return next((d for d in range(1,R) if per(w,d)),None)
def glob(u,R):return any(all(u[j]==u[(j+d)%len(u)] for j in range(len(u))) for d in range(1,R))
def starts(u,R,L):
    n=len(u);out=[]
    for i in range(n):
        w=tuple(u[(i+j)%n] for j in range(L));d=minper(w,R)
        if d is not None and u[(i-1)%n]!=u[(i+d-1)%n]:out.append((i,d))
    return out

period_checks=0;coverage_checks=0
for R in (2,3,4,5):
    L=4*R;n=3*L+7
    words=[]
    for _ in range(30):
        u=[rng.randrange(3) for _ in range(n)];p=rng.randrange(1,R);template=[rng.randrange(3) for _ in range(p)]
        at=rng.randrange(n)
        for j in range(L+rng.randrange(1,L)):u[(at+j)%n]=template[j%p]
        words.append(u)
    for p in range(1,R):
        nn=((n+p-1)//p)*p;template=[rng.randrange(3) for _ in range(p)];words.append([template[j%p] for j in range(nn)])
    for u in words:
        m=len(u);J=starts(u,R,L)
        for a,p in J:
            for b,q in J:
                if a!=b:assert (b-a)%m>L-2*R
        if glob(u,R):assert not J
        period_checks+=1
        has=any(minper(tuple(u[(i+j)%m] for j in range(L)),R) is not None for i in range(m))
        assert has==(bool(J) or glob(u,R))
        coverage_checks+=1

# Fine-Wilf in the stronger p+q length and template extension, exhaustive binary.
from math import gcd
fw_checks=0
for p in range(1,5):
    for q in range(1,5):
        for w in product((0,1),repeat=p+q):
            if per(w,p) and per(w,q):assert per(w,gcd(p,q));fw_checks+=1

# Combined event identity under the global-period incompatibilities.
union_checks=0
for Gx,Gy,Px,Py,C in product((0,1),repeat=5):
    if Gx and (Px or C) or Gy and (Py or C):continue
    E0=int(Px or Py or C)
    assert int(Gx or Gy or Px or Py or C)==E0+Gx+Gy-Gx*Gy-Gx*Py-Gy*Px
    union_checks+=1

# Partial bijection after the periodic labels (including predecessors) fixed.
label_checks=0
for _ in range(60):
    m=5;n=6;L=3;xs=[0,2];ys=[1,3];groups=[([0],[1]),([2],[3])]
    fixedx={4:rng.randrange(2)};fixedy={0:rng.randrange(2),5:rng.randrange(2)}
    X=sorted(set(fixedx)|{(j+i)%m for j in xs for i in range(L)})
    Y=sorted(set(fixedy)|{(j+i)%n for j in ys for i in range(L)})
    xmap={};ymap={}
    for u in product((0,1),repeat=len(X)):
        xx=dict(zip(X,u))
        if any(xx[i]!=v for i,v in fixedx.items()):continue
        for v in product((0,1),repeat=len(Y)):
            yy=dict(zip(Y,v))
            if any(yy[i]!=z for i,z in fixedy.items()):continue
            if not all(tuple(xx[(a+i)%m] for i in range(L))==tuple(yy[(b+i)%n] for i in range(L)) for gx,gy in groups for a in gx for b in gy):continue
            assert u not in xmap or xmap[u]==v
            assert v not in ymap or ymap[v]==u
            xmap[u]=v;ymap[v]=u
    assert len(xmap)==len(ymap);label_checks+=1
print(json.dumps({'periodic_start_spacing_checks':period_checks,'low_period_coverage_checks':coverage_checks,
 'strong_fine_wilf_checks':fw_checks,'global_local_union_logic_checks':union_checks,
 'combined_fixed_label_partial_bijection_checks':label_checks,'scope':'finite categorical logic only'},sort_keys=True, indent=2))
