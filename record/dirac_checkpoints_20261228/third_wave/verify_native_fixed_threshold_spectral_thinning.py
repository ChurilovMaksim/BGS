#!/usr/bin/env python3
"""BGS-TRACE-2018: exact finite controls and adverse spectra.
Asymptotic quenched convergence is not established by finite samples."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from collections import Counter
from fractions import Fraction as F
from itertools import permutations, product
from math import comb, factorial, prod, sqrt
from random import Random


def thin(x,p):
    return [sum((v*comb(n,k)*p**k*(1-p)**(n-k) for n,v in enumerate(x) if n>=k),F(0))
            for k in range(len(x))]


def tv(x,y):
    return sum(abs(a-b) for a,b in zip(x,y))/2


def parity_controls():
    cnt=0
    for m in range(2,18):
        for p in (F(1,7),F(1,3),F(1,2),F(4,5)):
            parity=[]
            for e in (0,1):
                row=[F(2,m)*F(comb(m,k),2**(m-1)) if k%2==e else F(0)
                     for k in range(m+1)]
                row[0]+=1-F(2,m)
                assert sum(row)==1 and sum(k*x for k,x in enumerate(row))==1
                parity.append(row)
            a,b=parity; ap,bp=thin(a,p),thin(b,p)
            assert all(aa-bb==p**m*(a0-b0) for aa,bb,a0,b0 in zip(ap,bp,a,b))
            assert tv(a,b)==F(2,m) and tv(ap,bp)==F(2,m)*p**m
            assert thin(ap,1/p)==a and thin(bp,1/p)==b
            cnt+=1
    return cnt


def simplex_controls():
    cnt=0
    for n in (3,5,11,41):
        for c in (F(1,4),F(1),F(3,2),F(5,2)):
            s=[max(0,1-k*c/n)**(n-1) for k in range(min(7,n)+1)]
            for k in range(1,len(s)):
                # Specific bit pattern with a retained and k-a discarded labels.
                pattern=[sum((-1)**j*comb(k-a,j)*s[a+j] for j in range(k-a+1)) for a in range(k+1)]
                assert min(pattern)>=0 and sum(comb(k,a)*pattern[a] for a in range(k+1))==1
                if k>=2:
                    assert s[2]<=s[1]**2
                cnt+=1
    return cnt


roots=((1,0),(0,1),(-1,0),(0,-1))


def mul(x,y):
    return (x[0]*y[0]-x[1]*y[1],x[0]*y[1]+x[1]*y[0])


def gp(z):
    a=(1,0)
    for x in z:
        a=mul(a,x)
    return a


def gs(z):
    a,b=0,0
    for u,v in z:
        a+=u;b+=v
    return a,b


def charges(p,ms):
    used=set()
    out=[]
    for i in range(len(p)):
        if i not in used:
            s=0
            while i not in used:
                used.add(i);s+=ms[i];i=p[i]
            out.append(s)
    return out


def cycle_controls():
    cnt=0
    for phases in ((0,1,2),(0,0,1),(0,1,2,3)):
        for k in (1,2,3,4):
            for ms in product((-1,0,2),repeat=k):
                numer=(0,0)
                tot=[0,0]
                for ix in product(range(len(phases)),repeat=k):
                    w=prod(factorial(a) for a in Counter(ix).values())
                    rr=roots[sum(phases[y]*t for y,t in zip(ix,ms))%4]
                    tot[0]+=w*rr[0];tot[1]+=w*rr[1]
                actual=gs(gp(gs(roots[(u*c)%4] for u in phases) for c in charges(p,ms))
                          for p in permutations(range(k)))
                assert tuple(tot)==actual
                cnt+=1
    return cnt


def zero_cyclotomic(exponents, h, p=41, n=2):
    """Test F(zeta_(2N))=0: reduce by z^N=-1, then by Phi_(2p^n)."""
    N=p**n;M=N//p
    a=[0]*N
    for b in exponents:
        u=(b*h)%(2*N)
        a[u%N]+=1 if u<N else -1
    return all(a[r+j*M]==(-1)**j*a[r] for r in range(M) for j in range(p))


def clock_controls():
    q=41;M=41;N=q*M
    eq=[2*j for j in range(N)]
    ca=[2*q*k+j for k in range(M) for j in range(q)]
    assert len(set(eq))==len(set(ca))==N
    for h in range(1-M,M):
        assert zero_cyclotomic(eq,h)==zero_cyclotomic(ca,h)==(h!=0)
    assert zero_cyclotomic(eq,M) and not zero_cyclotomic(ca,M)
    def void(ex):
        gap2=[b-a for a,b in zip(ex,ex[1:]+[2*N+ex[0]])]
        return F(sum(max(v-2,0) for v in gap2),2*N)
    assert void(eq)==0 and void(ca)==F(20,41)
    return 2*M-1


def numeric_haar():
    rng=Random(201841)
    n,reps,c=41,3500,1.25
    both=[0]*3
    for _ in range(reps):
        raw=[rng.expovariate(1.) for _ in range(n)]
        s=sum(raw)/n
        for k in (1,2,3):
            both[k-1]+=all(y>c*s for y in raw[:k])
    out=[]
    for k in (1,2,3):
        q=(1-k*c/n)**(n-1)
        v=both[k-1]/reps
        assert abs(v-q)<6*sqrt(q*(1-q)/reps)+1/reps
        out.append((k,round(v,5),round(q,5)))
    return out


def main():
    print("PASS exact parity/Hölder inverse obstructions:",parity_controls())
    print("PASS exact simplex inclusion-exclusion:",simplex_controls())
    print("PASS finite signed clock-cycle formula versus index expansion:",cycle_controls())
    print("PASS exact cyclotomic two-spectrum moment-prefix tests, plus first differing clock and void contrast:",clock_controls())
    print("PASS Haar detection numerical (k,observed,exact):",numeric_haar())
    print("Scope: finite algebra controls and nonnative adverse fixtures; not proof of quenched asymptotics.")


if __name__=="__main__":
    main()
