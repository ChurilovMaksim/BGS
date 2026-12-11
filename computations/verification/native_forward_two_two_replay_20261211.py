#!/usr/bin/env python3
"""Exact signed Fourier paths, independent convolution and literal size guards. Stdlib."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from itertools import product
from collections import defaultdict
from fractions import Fraction as F
from math import factorial

def symbol():
    R = {0:4, 1:2, -1:2, 6:-1, -6:-1, 7:-2, -7:-2, 8:-1, -8:-1}
    out = {}
    for k,l in product(range(-9,10), (-1,0,1)):
        z = R.get(k,0)
        if l:
            x,y = -3*z,-4*l*z
        else:
            x,y = 2000*(abs(k)==7) + 100*z-400*(k==0), -5*(R.get(k-1,0)-R.get(k+1,0))
        v = 1-2*((k*l)%2)
        if x or y: out[k,l]=(v*x,v*y)
    assert all(out[-k,-l]==(x,-y) for (k,l),(x,y) in out.items())
    return out

S=symbol(); G={(3*k+2*l,4*k+3*l):xy for (k,l),xy in S.items()}
assert S[7,1]==(-6,-8) and sum(abs(x)+abs(y) for x,y in S.values())<8000
assert max(abs(k)+abs(l) for k,l in G)<=63 and max(abs(l) for _,l in G)<=36
assert {(k,l) for k,l in S if 3*k-2*l==19}=={(7,1)}
assert not {(k,l) for k,l in G if 3*k-2*l==19}
assert {(k,l) for k,l in S if (4*k-3*l,l)==(25,1)}=={(7,1)}
assert not {(k,l) for k,l in S if (l,4*k-3*l)==(25,1)}

def cm(a,b):
    return a[0]*b[0]-a[1]*b[1], a[0]*b[1]+a[1]*b[0]
def cadd(x,y):
    return x[0]+y[0],x[1]+y[1]

def words(kinds):
    sums={}; counts=defaultdict(int)
    for ks in product(*(a.items() for a in kinds)):
        x=sum(k for (k,l),val in ks); y=sum(l for (k,l),val in ks)
        if x%16 or y*2!=x*3 or not x: continue
        n=x//16; xx,yy=n,0; v=1,0
        for (k,l),val in ks:
            w=cm(v,val); t=xx*l-yy*k; v=w[0]*t,w[1]*t
            if v==(0,0): break
            xx+=k; yy+=l
        if v!=(0,0):
            sums[n]=cadd(sums.get(n,(0,0)),v)
            counts[n]+=1
    return {n:a for n,a in sums.items() if a!=(0,0)},dict(counts)

def convolution(kinds,n):
    # Independent state aggregation; first and last labels never enumerated together.
    v={(n,0):(1,0)}
    for sh in kinds:
        z={}
        for (a,b),A in v.items():
            for (p,q),B in sh.items():
                det=a*q-b*p
                if not det: continue
                x,y=cm(A,B); k=(a+p,b+q)
                z[k]=cadd(z.get(k,(0,0)),(x*det,y*det))
        v={k:w for k,w in z.items() if w!=(0,0)}
    return v.get((17*n,24*n),(0,0))

res=[]
for m in (1,2,3):
    val=(F(0),F(0))
    for j in range(m+1):
        kinds=[S]*j+[G]*(m-j)
        sums,counts=words(kinds)
        for n in range(-36*m//24-1,36*m//24+1):
            if n: assert sums.get(n,(0,0))==convolution(kinds,n),(m,j,n)
        den=4000**m*factorial(j)*factorial(m-j)
        for x,y in sums.values(): val=cadd(val,(F(x,den),F(y,den)))
        if m==3 and j in (1,2):
            expected=((-342160,-26880),8) if j==1 else ((749760,63320),9)
            assert sums=={1:expected[0],-1:(expected[0][0],-expected[0][1])}
            assert counts=={-1:expected[1],1:expected[1]}
            print(f"order {m}, native stages {j}: n=1 signed numerator {sums[1]}, {counts[1]} nonzero words")
        else: assert not sums
    res.append(val)
assert res==[(0,0),(0,0),(F(1019,160000000),0)]
print("signed Taylor coefficients for powers of 2 pi eta:", res)

tau=F(1,10**80); rho=F(1,10**8)
pi_lo=F(31,10); pi_hi=F(22,7)
# e^u<3/2: bound sum through cubic plus geometric tail at ratio u/5.
u=2*pi_hi*63/1000
assert 1+u+u*u/2+u**3/6+u**4/24/(1-u/5)<F(3,2)
assert 2*F(3,2)*63<200 and 2*F(3,2)*2*pi_hi*63**2<100000
shift=2*200*rho; lip=shift*5000
assert shift==F(4,10**6) and lip==F(1,50)
assert F(1,24000)+F(1,10000)<F(1,4000)
assert shift/24<F(1,10000) and lip/24<1 and F(24,1)/(24-lip)<2
assert shift<F(1,10000) and lip*F(7,4)<1 and 1/(1-lip*F(7,4))<2
assert 4*200000*tau < 1/(4800*pi_hi)
assert 4*200000*tau < F(1,4000)/pi_hi
err=12*10**32*tau
assert F(3,2000)<(2*pi_lo)**3*res[2][0]-err
assert (2*pi_hi)**3*res[2][0]+err<F(17,10000)
print("literal coefficient / tau^3 lies strictly in (3/2000,17/10000); complex-strip and Fourier-tag guards passed")

# Independent sign/ordinary-symbol calibration against existing TRACE-108.
# A one-step return has target (3n,4n) and four native increments with
# l=sign(n) at degree four. Degrees 1,2,3 cannot attain a nonzero n.
l1=[(k,v) for (k,l),v in S.items() if l==1]
quartic=(0,0); count=0
for path in product(l1,repeat=4):
    if sum(k for k,_ in path)!=2: continue
    a,b=1,0; v=1,0
    for k,w in path:
        h=cm(v,w); t=a-b*k; v=h[0]*t,h[1]*t; a+=k; b+=1
    if v!=(0,0): count+=1
    quartic=cadd(quartic,v)
assert count==175 and quartic==(-1032920,-658560)
assert F(2*quartic[0],24*4000**4)*16==F(-25823,4800000000000)
print("existing TRACE-108 quartic coefficient independently reproduced via 175 ordered physical Fourier paths")

# Check the zero-Hessian multiset selection using exact powers of S.
aa,bb=1,0; data=[]
for _ in range(24):
    aa,bb=3*aa+2*bb,4*aa+3*bb
    data.append((F(aa,bb),F(1,bb)))
pairs={}
for i,x in enumerate(data):
    for j in range(i,len(data)):
        y=data[j]; key=(x[0]+y[0],x[1]+y[1])
        assert key not in pairs
        pairs[key]=(i+1,j+1)
assert len(pairs)==300
print("off-balanced Hessian selection: all 300 unordered two-clock signatures distinct through clock 24")
