#!/usr/bin/env python3
"""Finite constituent checks using exact native structural root groups and toy
orbit-invariant coefficients; cyclic averaging and Fourier positivity algebra.
No simulation of physical W6 pressure or unmarked phase cancellation."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from itertools import product
from collections import Counter,deque
from fractions import Fraction as Q
import math,random,json,cmath
L=((3,-4),(-2,3));I=((1,0),(0,1))
def mul(A,B):return tuple(tuple(sum(A[i][k]*B[k][j] for k in range(2)) for j in range(2)) for i in range(2))
def powm(m):
    a=I
    for _ in range(m):a=mul(a,L)
    return a

def mi(A):return tuple(tuple(A[i][j]-int(i==j) for j in range(2)) for i in range(2))
def mv(A,x,D):return tuple(sum(A[i][k]*x[k] for k in range(2))%D for i in range(2))
def roots(m):
    B=mi(powm(m));D=abs(B[0][0]*B[1][1]-B[0][1]*B[1][0]);gens=((B[1][1]%D,(-B[1][0])%D),((-B[0][1])%D,B[0][0]%D));S={(0,0)};q=deque(S)
    while q:
        x=q.popleft()
        for g in gens:
            y=((x[0]+g[0])%D,(x[1]+g[1])%D)
            if y not in S:S.add(y);q.append(y)
    assert len(S)==D;P={x for x in S if all(mv(mi(powm(j)),x,D)!=(0,0) for j in range(1,m))};return D,P

def orbit_fourier():
    rng=random.Random(7411);cases=0;worst=0.;rr=0
    for m in range(2,7):
        D,P=roots(m);pending=set(P);b={};orbdata=[];dm=Counter()
        while pending:
            x=pending.pop();orb=[x]
            for _ in range(m-1):orb.append(mv(L,orb[-1],D))
            assert len(set(orb))==m and set(orb)<=P;w=rng.randrange(1,9);ph=rng.random()*2*math.pi;v=math.sqrt(w)*cmath.exp(1j*ph)
            for u in orb:
                pending.discard(u);b[u]=v
                for y in orb:dm[((y[0]-u[0])%D,(y[1]-u[1])%D)]+=w
            orbdata.append((orb,w));rr+=m*m
        Z=sum(w*m for _,w in orbdata);assert sum(dm.values())==m*Z and dm[(0,0)]==Z
        for n in [(0,0),(1,0),(0,1),(2,3),(-7,9)]+[(rng.randrange(-50,51),rng.randrange(-50,51)) for _ in range(25)]:
            def f(x):return cmath.exp(-2j*math.pi*((n[0]*x[0]+n[1]*x[1])%D)/D)
            # normalize by exact positive total for comparable finite errors
            Dhat=sum(w*f(a) for a,w in dm.items())/(m*Z)
            expected=sum(w*abs(sum(f(x) for x in orb))**2 for orb,w in orbdata)/(m*Z)
            err=abs(Dhat-expected);assert err<1e-10 and Dhat.real>=-1e-10 and abs(Dhat.imag)<1e-10;worst=max(worst,err)
            Fhat=abs(sum(v*f(x) for x,v in b.items()))**2/(m*Z);Rhat=Fhat-Dhat.real;assert Rhat>=-Dhat.real-1e-10
            if n==(0,0):assert abs(Dhat-1)<1e-10
            cases+=1
    return cases,rr,worst

def cyclic_jensen():
    rng=random.Random(56);cases=0
    for m in range(2,31):
        for R in range(1,m+1):
            f=[Q(rng.randrange(-7,8),rng.randrange(1,9)) for _ in range(m)];a=Q(rng.randrange(-7,8),3)
            avg=sum(f)/m;wins=[sum(f[(u+k)%m] for k in range(R))/R for u in range(m)]
            assert sum(wins)/m==avg
            assert (avg-a)**2<=sum((w-a)**2 for w in wins)/m
            cases+=1
    return cases
if __name__=='__main__':
    a,b,e=orbit_fourier();c=cyclic_jensen();print(json.dumps({'diagonal_fourier_cases':a,'exact_reroot_pairs':b,'cyclic_window_jensen_cases':c,'fourier_max_defect':e,'status':'PASS'},sort_keys=True))
