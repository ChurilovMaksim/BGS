#!/usr/bin/env python3
"""Exact finite mincut/cyclic translations and negative hypotheses.
The colour energies below are finite test families, not a purported
numerical value of the genuine nonlinear homoclinic activation barrier."""
import sys
if sys.flags.optimize or not __debug__:raise RuntimeError('optimized Python refused')
from itertools import product,combinations
from fractions import Fraction as Q
from math import prod
from collections import deque
import json
def ck(q,m):
    if not q:raise ArithmeticError(m)
def cut(W,a):return sum(w for i,j,w in W if a[i]!=a[j])
def conn(k,E):
    seen={0}
    for _ in range(k):
        for i,j,_ in E:
            if i in seen or j in seen:seen.update((i,j))
    return len(seen)==k
def graphs():
    total=parts=two=0;bad=0;structured=[]
    for k in range(2,6):
        ed=list(combinations(range(k),2));alph=3 if k<5 else 2
        for ids in product(range(alph),repeat=len(ed)):
            E=[(*e,w)for e,w in zip(ed,ids)if w]
            if not conn(k,E):continue
            F=[(0,)+s for s in product(range(2),repeat=k-1)if any(s)]
            cmin=min(cut(E,a)for a in F)
            cands=[]
            for s in product(range(3),repeat=k-1):
                a=(0,)+s
                if not any(a):continue
                V=lambda x,y,b:0 if x==y else 1+(abs(x-y)-1)**2+(b!=0)
                for b in (0,1):
                    cost=sum(w*V(a[i],a[j],b)for i,j,w in E);cands.append(cost);ck(cost>=cmin,'any color classes, physical base varying')
                    for col in set(a):
                        ck(cut(E,[i==col for i in a])<=cut(E,a),'whole single class-cut')
                    parts+=1
            ck(min(cands)==cmin,'mincut sharp realized by one moving color')
            two+=sum(cut(E,a)==cmin for a in F);total+=1
        for tag,E in [('complete',[(i,j,1)for i,j in ed]),('path',[(i,i+1,1)for i in range(k-1)])]+([('cycle',[(i,(i+1)%k,1)for i in range(k)])]if k>2 else []):
            z=min(cut(E,(0,)+w) for w in product(range(2),repeat=k-1)if any(w))
            ck(z==({'complete':k-1,'path':1,'cycle':2}[tag]),'explicit graph')
            structured.append([k,tag,z])
    E=[(0,1),(1,2),(2,0)]
    ds=[sum((0 if a[i]==a[j]else 1 if(a[j]-a[i])%3==1 else 4)for i,j in E)for a in product(range(3),repeat=3)if len(set(a))>1]
    ck(min(ds)==3>2,'nonsymmetric sensor directed cycle refutes naive min-cut equality');bad+=1
    vs=[(0,1),(1,2),(0,2)]
    hs=[sum(0 if a[i]==a[j]else 1 if tuple(sorted((a[i],a[j])))==vs[l] else 4 for l,(i,j)in enumerate(E))for a in product(range(3),repeat=3)if len(set(a))>1]
    ck(min(hs)==3>2,'heterogeneous symmetric edges fail to share one optimal shape');bad+=1
    return dict(graphs=total,configurations=parts,two_color_minimizers=two,structured=structured,negative_hypotheses=bad)
def mass():
    charts=holder=0;worst=Q(0)
    for D in (2,3,7,9,13):
        b=[1+(i*i+2*i)%5 for i in range(D)]
        for k in (2,3,4,5):
            H=sum(t**k for t in b)
            for d in product(range(min(D,4)),repeat=k-1):
                off=(0,)+d;A=sum(prod(b[(i+t)%D]for t in off)for i in range(D))
                ck(A<=H,'translated positive Hölder over actual finite group');holder+=1;worst=max(worst,Q(A,H))
            for w in range(1,D+1):
                J=list(range(0,D,w));U=set(range(w));ts=[(-j)%D for j in J]
                cs=min(Q(b[(x+t)%D],b[x])for x in range(D)for t in ts)
                for x in range(D):ck(any((x+t)%D in U for t in ts),'true cover images')
                ck(len(J)*sum(b[i]**k for i in U)>=cs**k*H,'cover surgery with cost and multiplicity');charts+=1
    return dict(group_Holder=holder,cover_surgeries=charts,max_ratio=str(worst))
print(json.dumps(dict(scope='exact finite kernels; not the value of nonlinear Delta',graph=graphs(),mass=mass()),sort_keys=True,indent=2))
