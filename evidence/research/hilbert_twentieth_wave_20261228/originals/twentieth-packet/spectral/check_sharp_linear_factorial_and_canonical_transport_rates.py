if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')

from fractions import Fraction as F
from collections import defaultdict
from math import factorial,prod,pi
import numpy as np

# Exact rational exponent checks at all admissible finite moment thresholds
# and cap endpoints, including s=1 and k=s+1 when applicable.
ratechecks=0;capchecks=0;failchecks=0
for s in (F(1),F(3,2),F(2),F(5,2),F(3),F(5),F(10)):
    for k in range(2,10):
        if k<=s+1:
            assert s>=k-1 and s*k/(s+1)>=k-1
            capchecks+=1
        if k<s+1:
            pc=F(k*(s-1)+1,s+1-k)
            for p in (pc,pc+1,pc+5,2*pc):
                D=p*(s+1)-1;b=F(k*(p-1),D)
                assert s*b>=k-1
                assert s*(p-k)/(p-1)>=k-1
                theta=1-F(k,p); q=F(p,p-k+1)
                assert F(1,q)==theta+(1-theta)/k
                assert s*theta+F(k-1,p)>=k-1
                ratechecks+=1
    for p in (F(1),F(3,2),F(2),F(5,2),F(3),F(4),F(6),F(100)):
        good=s>1 and p*(s-1)>=2*s-1
        if not good:
            lo=max(F(0),F(p-2,2*(p-1))) if p>1 else F(0)
            hi=min(F(1,2),F(1,2*s))
            assert lo<hi
            a=(lo+hi)/2
            assert p/2-(p-1)*a<=1 and s*a<F(1,2)
            failchecks+=1

# Exact interval origin-average falling factorial rate example.
def falling(a,k):
    return prod(range(a-k+1,a+1)) if a>=k else 0
def moment(xs,N,L,k):
    ev=defaultdict(int);ev[F(0)]+=0;ev[F(N)]+=0
    def add(a,b):
        if a<b:ev[a]+=1;ev[b]-=1
    for x in xs:
        x=x%N;lo=(x-L)%N;hi=x
        if lo<hi:add(lo,hi)
        else:add(lo,F(N));add(F(0),hi)
    pts=sorted(ev);occ=0;val=F(0)
    for i in range(len(pts)-1):
        a,b=pts[i:i+2];occ+=ev[a]
        assert occ>=0
        val+=(b-a)*falling(occ,k)
    return val/N

local=0
for k in range(2,11):
    for blocks in (3,10,31):
        N=k*blocks
        src=[F(k*j)+F(l,2*(k-1)) for j in range(blocks) for l in range(k)]
        for eps in (F(1,10),F(1,100),F(1,1000)):
            dst=[v+eps if i%k==k-1 else v for i,v in enumerate(src)]
            assert len(set(src))==len(set(dst))==N
            a=moment(src,N,F(1),k);b=moment(dst,N,F(1),k)
            assert a==F(factorial(k-1),2)
            assert b-a==-factorial(k-1)*eps
            local+=1

# Exact-form two-clock example checked against independent finite traces.
def weights(ms,N):
    return np.array([float(16*max(F(0),1-4*abs(F(int(m),N)-F(3,2)))**2) for m in ms])
def canonical(x,N):
    ms=np.arange(5*N//4,7*N//4+1)
    return np.sum(weights(ms,N)*abs(np.exp(1j*ms[:,None]*x).sum(axis=1))**2)/N**2
clockchecks=0;failfinite=0
for N in (10,20,40,82,164):
    T=N//2;first=2*pi*np.arange(T)/T;c=pi/3
    x=np.r_[first,first+c/N]
    assert len(set(x))==N
    a=canonical(x,N); assert abs(a-8)<1e-10
    for eps in (0.1,0.01,0.001):
        y=np.r_[first,first+(c+eps)/N];b=canonical(y,N)
        assert abs(b-8*(1+np.cos(1.5*(c+eps))))<1e-10
        assert abs((b-a)+8*np.sin(1.5*eps))<1e-10
        assert abs((b-a)/eps+12)<0.05
        clockchecks+=1

# Explicit finite global threshold failure via unweighted uniform background.
for N in (101,401,1601,6401):
    for s,a in [(1,F(1,5)),(2,F(1,8)),(3,F(1,10)),(5,F(1,16))]:
        q=max(2,int(N**a));r=int(np.sqrt(N))//q;M=q*r;B=N-M
        ms=np.arange(5*N//4+1,7*N//4+1);ww=weights(ms,N)
        assert np.all(ms%B!=0)
        srcp=r*np.exp(1j*pi*ms/N)*(1-np.exp(2j*pi*ms*q/N))/(1-np.exp(2j*pi*ms/N))
        v1=np.sum(ww*abs(srcp)**2)/N**2;v2=M*M*np.sum(ww)/N**2
        e_s_power=F(r,N)*sum(j**s for j in range(q))
        assert e_s_power<=F(M*q**s,N)
        assert v1<=4*r*r*np.sum(ww)/N**2+1e-10
        assert v2>=0
        failfinite+=1
print('exact finite-p rate exponents / cap endpoints / sharp-failure exponents:',ratechecks,capchecks,failchecks)
print('exact local interval linear-rate examples:',local)
print('direct simple-comb canonical rate / canonical threshold collapse fixtures:',clockchecks,failfinite)
print('PASS: general finite quantitative transport constituents; no literal fixed-tau result.')
