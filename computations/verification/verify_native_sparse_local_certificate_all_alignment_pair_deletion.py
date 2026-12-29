#!/usr/bin/env python3
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

"""Finite overlapping-certificate partial-bijection and sparse marker tests."""
from itertools import product
import random
import json
rng=random.Random(20261230)

# Equality relation across both shores: every covered date is linked to the
# other shore by its start partition. Thus compatible assignments are a partial bijection.
checks=0
for _ in range(120):
    m=rng.randint(4,8);n=rng.randint(4,8);L=rng.randint(2,min(m,n));R=2
    # Two distinct occurrence types, possible overlaps; use at least one each.
    xs=[0,2] if m>=5 else [0];ys=[0,2] if n>=5 else [0]
    # Partition all starts into one type or matching types.
    groups=[(xs,ys)] if len(xs)!=len(ys) or rng.randrange(2)==0 else [([a],[b]) for a,b in zip(xs,ys)]
    X=sorted({(j+i)%m for j in xs for i in range(L)});Y=sorted({(j+i)%n for j in ys for i in range(L)})
    assert len(X)>=R*len(xs) and len(Y)>=R*len(ys)
    xmap={};ymap={}
    for u in product((0,1),repeat=len(X)):
        ux=dict(zip(X,u))
        for v in product((0,1),repeat=len(Y)):
            vy=dict(zip(Y,v))
            good=True
            for gx,gy in groups:
                words=[tuple(ux[(j+i)%m] for i in range(L)) for j in gx]+[tuple(vy[(j+i)%n] for i in range(L)) for j in gy]
                if len(set(words))!=1:good=False;break
            if good:
                assert u not in xmap or xmap[u]==v
                assert v not in ymap or ymap[v]==u
                xmap[u]=v;ymap[v]=u
    assert len(xmap)==len(ymap);checks+=1

# Finite marker coloring with prime field for the fixture; production may use
# a power-of-two field. Encode local IDs by polynomial coefficients in F_p.
markers=0
for n in (30,50,80):
    for R in (2,3,4):
        L=3*R;p=101
        for _ in range(10):
            u=[rng.randrange(3) for _ in range(n)]
            ids=[tuple(u[(j+i)%n] for i in range(L)) for j in range(n)]
            elig=[all(ids[j]!=ids[(j+d)%n] for d in range(-R+1,R) if d) for j in range(n)]
            def poly(ID,t):
                v=0
                for a in reversed(ID):v=(v*t+a)%p
                return v
            colors={}
            for j in range(n):
                if not elig[j]:continue
                neigh=[(j+d)%n for d in range(-R+1,R) if d]
                t=next(t for t in range(p) if all(poly(ids[j],t)!=poly(ids[k],t) for k in neigh))
                colors[j]=(t,poly(ids[j],t))
            selected=set()
            for c in sorted(set(colors.values())):
                now=[j for j,v in colors.items() if v==c and all((j+d)%n not in selected for d in range(-R+1,R) if d)]
                selected.update(now)
            assert all((j+d)%n not in selected for j in selected for d in range(-R+1,R) if d)
            assert all(j in selected or any((j+d)%n in selected for d in range(-R+1,R) if d) for j in colors)
            for j in range(n):
                if elig[j]:continue
                d=next(d for d in range(1,R) if ids[j]==ids[(j+d)%n] or ids[j]==ids[(j-d)%n])
                start=j if ids[j]==ids[(j+d)%n] else (j-d)%n
                assert all(u[(start+i)%n]==u[(start+d+i)%n] for i in range(L))
            markers+=1
print(json.dumps({'overlapping_partial_bijection_fixtures':checks,'deterministic_sparse_marker_fixtures':markers,
 'scope':'finite compatibility and marker construction controls only'},sort_keys=True, indent=2))
