#!/usr/bin/env python3
"""Independent finite exact tests for TRACE1587 geometry and normalization.
Nonnative finite lattice fixtures: no growing native reference or DPP limit is simulated.
"""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as F
from math import comb
from itertools import combinations
from random import Random
rng=Random(1587)
checks={'janossy':0,'template':0,'jitter':0,'sparse':0,'linear':0}
# Exact labelled inclusion-exclusion on a finite sample space with arbitrary
# correlated count law. rho(S)=P(S subset state), j(S)=P(state=S).
for grid in range(2,9):
    allsets=[frozenset(x) for k in range(grid+1) for x in combinations(range(grid),k)]
    w=[rng.randrange(1,20) for _ in allsets];z=sum(w);law={s:F(a,z) for s,a in zip(allsets,w)}
    rho={s:sum((law[t] for t in allsets if s<=t),F(0)) for s in allsets}
    for s in allsets:
        val=sum(((-1)**(len(t)-len(s))*rho[t] for t in allsets if s<=t),F(0))
        assert val==law[s];checks['janossy']+=1
    assert sum(law.values())==1
# Exact cyclic consecutive-template membership and bounded jitter, including seam,
# ties after displacement and arbitrary origin; templates are from original lifts.
for _ in range(60):
    N=rng.randrange(5,16); q=20; M=q*N; X=sorted(rng.sample(range(M),N)); ext=X+[x+M for x in X]; h=F(1,20)
    for k in range(2,min(N,5)+1):
        templates={tuple(F(ext[j+i]-ext[j],q) for i in range(1,k)) for j in range(N)}
        assert len(templates)<=N
        for s in range(0,M,3):
            width=min(M-1,4*q); rel=sorted(((x-s)%M,x) for x in X); win=[(F(r,q),x) for r,x in rel if r<=width]
            for i in range(max(0,len(win)-k+1)):
                tup=win[i:i+k]; v=tuple(y[0]-tup[0][0] for y in tup[1:]);assert v in templates;checks['template']+=1
                dv=[F(rng.randrange(-1,2),20) for j in tup]; vv=tuple(y[0]+dv[l]-tup[0][0]-dv[0] for l,y in enumerate(tup[1:],1))
                assert all(abs(a-b)<=2*h for a,b in zip(v,vv));checks['jitter']+=1
# Exact synthetic sparse replacement: circle of M=2N grid sites, original
# stationary lattice under common uniform origin, even block length B and count B/2.
# Replace inside count by uniformly chosen subset of block. For each window
# K of k grid sites, post-refresh count in intersection follows hypergeometric.
# This exercises *only* geometry, independent center averaging, reference/true
# difference scaling, boundary shell, common original exterior and count conservation.
for M,B in ((40,8),(80,16),(160,32),(200,40),(320,48)):
    n=M//2;f=F(B,M); orig=set(range(0,M,2));assert B%2==0 and B<M
    for k in (3,5,7):
        pre=[F(0)]*(k+1)
        for t in range(M):
            K={(t+i)%M for i in range(k)};pre[len(K&orig)]+=F(1,M)
        def hyp(a):
            return [F(comb(a,j)*comb(B-a,B//2-j),comb(B,B//2)) if 0<=j<=a and 0<=B//2-j<=B-a else F(0) for j in range(a+1)]
        ref=hyp(k);post=[F(0)]*(k+1);n_in=n_out=n_edge=0
        # Rotating s reduces to its parity; t relative to s ranges over whole circle.
        for s in (0,1):
            block={(s+j)%M for j in range(B)};assert len(block&orig)==B//2
            for r in range(M):
                t=(s+r)%M;K={(t+i)%M for i in range(k)};a=len(K&block);outside=len((K-block)&orig)
                dist=hyp(a);assert sum(dist)==1
                if a==0:n_out+=1;assert outside==len(K&orig)
                elif a==k:n_in+=1;assert dist==ref and outside==0
                else:n_edge+=1
                for j,p in enumerate(dist):post[outside+j]+=p/F(2*M)
                checks['sparse']+=1
        assert sum(post)==1
        assert n_in==2*(B-k+1) and n_edge==4*(k-1)
        # For all |F|<=1 (on local count), exact dual signed TV bound.
        residual=[(b-a)/f-(c-a) for a,b,c in zip(pre,post,ref)]
        assert sum(abs(v) for v in residual)<=F(6*(k-1),B)
        assert sum(j*v for j,v in enumerate(pre))==sum(j*v for j,v in enumerate(post))==F(k,2)
        checks['sparse']+=k+1;checks['linear']+=1
print('PASS TRACE1587 independent exact finite (synthetic):',checks)
