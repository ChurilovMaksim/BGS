#!/usr/bin/env python3
"""Finite constituent group-fiber, same-orbit reroot mass and entropy controls.
Exact integer roots and gcd counts; finite toy orbit-invariant weights only,
not a replacement/simulation of the literal W6 Gibbs probability."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from itertools import product
from collections import Counter,defaultdict,deque
from fractions import Fraction
from math import gcd,log,ceil
import json,random
L=((3,-4),(-2,3));I=((1,0),(0,1))
def mul(A,B):return tuple(tuple(sum(A[i][k]*B[k][j] for k in range(2)) for j in range(2)) for i in range(2))
def powm(m):
    a=I
    for _ in range(m):a=mul(a,L)
    return a

def minusI(A):return tuple(tuple(A[i][j]-int(i==j) for j in range(2)) for i in range(2))
def mv(A,x,D):return tuple(sum(A[i][k]*x[k] for k in range(2))%D for i in range(2))
def matD(m):
    B=minusI(powm(m));return abs(B[0][0]*B[1][1]-B[0][1]*B[1][0])
def roots(m):
    B=minusI(powm(m));D=matD(m);gens=((B[1][1]%D,(-B[1][0])%D),((-B[0][1])%D,B[0][0]%D))
    S={(0,0)};q=deque(S)
    while q:
        x=q.popleft()
        for g in gens:
            y=((x[0]+g[0])%D,(x[1]+g[1])%D)
            if y not in S:S.add(y);q.append(y)
    assert len(S)==D and all(mv(B,x,D)==(0,0) for x in S)
    return D,S

def H(p):return -sum(float(x)*log(float(x)) for x in p if x)

def group_controls():
    rng=random.Random(741);fiber_cases=point_checks=0;entropy_cases=0;maxdef=0.
    for m in range(2,7):
        D,G=roots(m);maps=[minusI(powm(j)) for j in range(1,m)];P=set(G)
        for j,B in enumerate(maps,1):
            fibers=Counter(mv(B,x,D) for x in G);expect=matD(gcd(j,m));assert set(fibers.values())=={expect};fiber_cases+=1;point_checks+=len(G)
            P={x for x in P if mv(B,x,D)!=(0,0)}
        if not P:continue
        # Assign toy positive integer weights by complete geometric orbit, not
        # independently per root. Each x has exactly m distinct reroots.
        wt={};pending=set(P)
        while pending:
            x=pending.pop();orb=[x]
            for _ in range(m-1):orb.append(mv(L,orb[-1],D))
            assert len(set(orb))==m and mv(L,orb[-1],D)==x and set(orb)<=P
            w=rng.randrange(1,8)
            for v in orb:wt[v]=w;pending.discard(v)
        total=sum(wt.values());mass=Counter();Hj=[]
        for j,B in enumerate(maps,1):
            out=Counter()
            for x,w in wt.items():
                y=mv(B,x,D);assert y!=(0,0);out[y]+=w;mass[y]+=w
            assert sum(out.values())==total
            h=H(Fraction(x,total) for x in out.values());h0=H(Fraction(x,total) for x in wt.values())
            assert h<=h0+1e-10 and h>=h0-log(matD(gcd(j,m)))-1e-10;Hj.append(h);entropy_cases+=1
        norm=(m-1)*total;assert sum(mass.values())==norm and (0,0) not in mass
        # Independent direct orbit ordered-pair enumeration: exact same-root weights.
        direct=Counter()
        for x,w in wt.items():
            y=x
            for _ in range(m-1):
                y=mv(L,y,D);a=((y[0]-x[0])%D,(y[1]-x[1])%D);direct[a]+=w
        assert direct==mass
        hm=H(Fraction(x,norm) for x in mass.values());avg=sum(Hj)/(m-1);assert hm>=avg-1e-10 and hm<=avg+log(m-1)+1e-10
        maxdef=max(maxdef,abs(sum(float(Fraction(x,norm)) for x in mass.values())-1))
        # Typical-set support upper bound exact for any subset.
        T=set(sorted(wt,key=lambda x:(-wt[x],x))[:max(1,len(P)//3)]);lib={mv(B,x,D) for x in T for B in maps};assert len(lib)<=(m-1)*len(T);assert Fraction(sum(mass[a] for a in lib),norm)>=Fraction(sum(wt[x] for x in T),total)
    return fiber_cases,point_checks,entropy_cases,maxdef

def lag_controls():
    ncases=0
    for m in range(2,1001):
        hist=Counter(gcd(j,m) for j in range(1,m));rhs=0;numdiv=0
        for k in range(1,m+1):
            if m%k:continue
            numdiv+=1
            if k==1:continue
            phi=sum(gcd(a,k)==1 for a in range(1,k));assert hist[m//k]==phi;rhs+=(m//k)*phi
        assert rhs==sum(d*c for d,c in hist.items())<=m*numdiv
        for denom in (3,5,11,30):
            bad=sum(c for d,c in hist.items() if d*denom>m);assert bad<=sum(k for k in range(2,denom));ncases+=1
    return ncases
if __name__=='__main__':
    a,b,c,e=group_controls();d=lag_controls();print(json.dumps({'exact_gcd_fiber_cases':a,'root_point_checks':b,'entropy_chain_cases':c,'lag_exception_cases':d,'mass_defect':e,'status':'PASS'},sort_keys=True))
