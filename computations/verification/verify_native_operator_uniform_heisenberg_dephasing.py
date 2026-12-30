#!/usr/bin/env python3
"""Finite rational circle and exact chronological response controls only."""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
import cmath
from fractions import Fraction as F
import json
import math
import random


def gaps(a,n):
    return [b-c for c,b in zip(a,a[1:]+[a[0]+n])]


def kernel(delta,n,m):
    delta=delta % n
    if delta==0:
        return 1.
    return (math.sin(math.pi*float((F(m)*delta/n)%2)) /
            (m*math.sin(math.pi*float(delta/n))))**2


def check(a):
    n=len(a)
    a=sorted(a)
    assert len(set(a))==n
    d=gaps(a,n)
    M=sum((max(F(0),x-1) for x in d),F(0))
    assert M==sum((max(F(0),1-x) for x in d),F(0))
    H=M/n
    events=sorted(set([F(0),F(1)]+[p%1 for p in a]))
    best=None
    for x,y in zip(events,events[1:]):
        z=(x+y)/2
        cells={}
        for i,p in enumerate(a):
            k=int((p-z)%n)
            cells.setdefault(k,i)
        h=n-len(cells)
        if best is None or h<best[0]:
            best=(h,sorted(cells.values()),z,cells)
    h,good,z,cells=best
    assert h<=M
    g=[a[i] for i in good]
    gg=gaps(g,n)
    G=sum((abs(x-1) for x in gg),F(0))
    assert G<=2*M+h<=3*M
    w=[sum(((abs(gg[(i+r)%len(g)]-1)+abs(gg[(i-1-r)%len(g)]-1))/F(r+1)**2
            for r in range(len(g))),F(0)) for i in range(len(g))]
    assert sum(w)==2*G*sum((F(1,k*k) for k in range(1,len(g)+1)),F(0))
    for k,i in enumerate(g):
        for l,j in enumerate(g):
            if k==l:
                continue
            fw=(j-i)%n
            bw=n-fw
            step=(l-k)%len(g) if fw<=bw else (k-l)%len(g)
            delta=min(fw,bw)
            assert delta>step-1
            if fw<=bw:
                ss=sum((gg[(k+r)%len(g)]-1 for r in range(step)),F(0))
            else:
                ss=sum((gg[(k-1-r)%len(g)]-1 for r in range(step)),F(0))
            assert delta==step+ss
            assert abs(ss)/F(step)**2<=w[k]
    lower=sum(kernel(x,n,n) for x in d)/n
    assert lower+1e-10>=4/math.pi**2*float(H)**2
    checks=0
    for q in (1,2,7):
        for j in sorted(set((0,-(q*n//2),q*n//2,1,-1))):
            m=q*n+j
            assert m>=q*n/2
            jitter=2*math.pi**2*(j/(q*n))**2
            row=[]
            for k,i in enumerate(g):
                vals=[kernel(x-i,n,m) for l,x in enumerate(g) if l!=k]
                row.append(max(vals,default=0.))
                assert row[-1]<=8*math.pi*float(w[k])+jitter+1e-10
            upper=(sum(row)+2*h)/n
            bound=(8*math.pi**3+2)*float(H)+jitter
            assert upper<=bound+1e-10
            # A cyclic spectral successor is a true unitary witness.
            response=sum(kernel(x,n,m) for x in d)/n
            assert response<=upper+1e-10
            # Direct finite geometric sum versus sine expression.
            for x in d[:3]:
                direct=abs(sum(cmath.exp(2j*math.pi*s*float(x/n))
                               for s in range(m))/m)**2
                assert abs(direct-kernel(x,n,m))<1e-9
            checks+=1
    return checks


def main():
    rng=random.Random(778383)
    count=0
    tests=0
    for n in (3,7,9,16,19,25,41,53):
        arrays=[[F(i) for i in range(n)],
                [F(i,1000) for i in range(n)],
                [F(i) + F((-1)**i,100) for i in range(n)]]
        for _ in range(12):
            arrays.append([F(k,36) for k in rng.sample(range(36*n),n)])
            arrays.append([(F(i)+F(rng.randrange(-7,8),36))%n for i in range(n)])
        for a in arrays:
            a=[x%n for x in a]
            tests+=check(a)
            count+=1
    print(json.dumps({"simple_exact_rational_arrays":count,
                      "q_j_clock_response_checks":tests,
                      "scope":"rational gap geometry and direct finite clock kernels; finite controls, not native asymptotics"},
                      sort_keys=True))

if __name__=="__main__":
    main()
