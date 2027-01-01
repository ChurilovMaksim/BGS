#!/usr/bin/env python3
"""Bounded controls of relative finite-event mixing, endpoint guard aggregation,
strict-vs-buffered rare survival and adverse forced endpoint atoms."""
from fractions import Fraction as F
from random import Random
import json,math

def check(x):
    if not x: raise RuntimeError('failed')

def matmul(A,B):return [[sum(x*y for x,y in zip(row,col)) for col in zip(*B)] for row in A]
def matpow(A,m):
    n=len(A);out=[[F(int(i==j)) for j in range(n)] for i in range(n)]
    while m:
        if m&1:out=matmul(out,A)
        A=matmul(A,A);m//=2
    return out

def rowmul(v,A):return [sum(x*y for x,y in zip(v,col)) for col in zip(*A)]

def nohit_bridge(P,H,d,forbid):
    n=len(P);v=[F(int(i==H)) for i in range(n)]
    for t in range(1,d+1):
        v=rowmul(v,P)
        if t in forbid:v[H]=F(0)
    return v[H]

# Reset-mixing chain: exact relative mixing for rare endpoints, past event
# can be arbitrary distribution of last state, independent of event probability.
rng=Random(60107); relcases=0
for _ in range(500):
    p=F(1,rng.randint(10,1000)); pi=[p,(1-p)/3,2*(1-p)/3]; theta=F(1,3)
    P=[[theta*int(i==j)+(1-theta)*pi[j] for j in range(3)] for i in range(3)]
    g=rng.randint(5,30); M=matpow(P,g); raw=[F(rng.randint(0,20)) for _ in range(3)];
    if not sum(raw):raw[0]=1
    dist=[x/sum(raw) for x in raw]; tv=rowmul(dist,M)
    for j in range(3):check(abs(tv[j]/pi[j]-1)<=theta**g/min(pi)); relcases+=1

# Refractory rare-return chain: from safe0 go to H=T with p, otherwise stay;
# H->T-1->...->0. Genuine short return exclusion to T.
checks=guardcases=adverse=0; max_guard_ratio=0.; max_hazard_rel=0.
for p in (F(1,80),F(1,150),F(1,300)):
 for T in (2,4):
    n=T+1; H=T;P=[[F(0) for _ in range(n)] for _ in range(n)];P[0][0]=1-p;P[0][H]=p
    for j in range(1,n):P[j][j-1]=1
    piH=p/(1+T*p)
    for mult in (1,2,4):
        d=mult*int(1/p)+T+1; allforbid=set(range(1,d)); exact=nohit_bridge(P,H,d,allforbid); expected=p*(1-p)**(d-T-1);check(exact==expected);checks+=1
        # Buffered core excludes guard dates of length a on both sides. Compare
        # exact strict/buffered loss RELATIVE to exponentially small survival.
        for a in (5,8,12):
            core=set(range(a+1,d-a)); buffered=nohit_bridge(P,H,d,core)
            if buffered<=0:raise RuntimeError('no core')
            lost=1-exact/buffered
            bound=4*a*p # broad union bound allowing both guards and endpoints
            check(0<=lost<=bound);max_guard_ratio=max(max_guard_ratio,float(lost/bound));guardcases+=1
        # Endpoint event forcing next return at T+1. If this lies outside core,
        # buffered survival positive but strict is identically zero on that atom.
        a=T+2; force=T+1; v=[F(int(i==H)) for i in range(n)]
        for t in range(1,d+1):
            v=rowmul(v,P)
            if t==force:v=[v[i] if i==H else F(0) for i in range(n)]
            if a<t<d-a:v[H]=0
        check(v[H]>0);adverse+=1
        # analytic survival hazard match on this exactly return-free toy, errors O(p T+p²d).
        target=math.exp(-d*float(piH))*float(p); rel=abs(float(exact)/target-1); max_hazard_rel=max(max_hazard_rel,rel)
        pp=float(p); logbound=d*pp*pp*(T+1/(2*(1-pp)))+(T+1)*pp/(1-pp)
        check(abs(math.log(float(exact)/target))<=logbound+1e-12)
print(json.dumps(dict(status='PASS',relative_mixing_cases=relcases,strict_return_cases=checks,aggregate_guard_cases=guardcases,forced_atom_adverse=adverse,max_guard_fraction_ratio=max_guard_ratio,max_hazard_relative_error=max_hazard_rel),sort_keys=True))
