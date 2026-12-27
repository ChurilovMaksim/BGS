#!/usr/bin/env python3
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')
from fractions import Fraction as F
from math import gcd
from collections import Counter

# TRACE368: independent Smith gcd/bare clock arithmetic, all relevant divisors.
hs=[1]; vs=[0]
for i in range(1,92):
    hs.append(hs[-1]+2*vs[-1]); vs.append(hs[-2]+vs[-1])
count=0
for r in range(3,92,2):
    n=hs[r]
    for j in range(1,r):
        d=gcd(j,r); h,v=hs[d],vs[d]
        a=h*h+2*v*v-1; b=2*h*v
        assert gcd(a,b)==2*h
        assert abs(a*a-2*b*b)==4*h*h
        assert n%h==0 and h**3<n
        count+=1
    # Independent coefficient telescoping for B-Ad B=A-Q.
    K=[F(r-1-j,r) for j in range(r)]
    assert [K[j]-K[j-1] for j in range(r)]==[1-F(1,r)]+[-F(1,r)]*(r-1)

# TRACE370: finite support cumulative edge identity for a signed eigenvalue,
# represented by exact rational geometric eigen-coordinates (no integer-cat claim).
cases=0
for a in [F(2),F(-2),F(3,2),F(-3,2)]:
    c={h:F(h*h-5*h+2,17) for h in range(-5,6)}
    for r in range(-10,11):
        A,D=F(3,7)*a**(-r),F(2,5)*a**r
        early=sum(a**(-(r-h))*(F(3,7)*a**(-h))*ch for h,ch in c.items() if h<=r)
        late=sum(-a**(-(h-r))*(F(2,5)*a**h)*ch for h,ch in c.items() if h>r)
        assert early+late==A*sum(ch for h,ch in c.items() if h<=r)-D*sum(ch for h,ch in c.items() if h>r)
        cases+=1

# Independent rational outward Cauchy and trigonometric estimates.
pilo=F(333,106); piup=F(355,113)
tau=F(1,10**80); kmax=F(1,10**12)
# Entropy remainder divided by tau^2.
assert F(24,100)*F(1,10**183)/(tau*tau*(1-F(1,10**61)))<F(3,10**24)
# TRACE372: root-energy constants, signed mark cost at all three dimensions.
c1=2*piup*F(7491,1000); c2=(2*piup)**2*F(51871,1000)
mu=1-106*tau*tau
assert c1*c1*tau*tau*10**154/4+c2*tau/4<F(56,100000)
assert ((c1*c1/4+106)*tau*tau*10**154+c2*tau/4)/mu<F(67,100000)
for n in (3**109-2,3**109,3**109+2):
    e=(c1*c1*n*tau*tau+c2*tau)/4
    assert 2*e+n*(1/mu**2-1)<F(11,10**78)
# TRACE373: entire stencil constants; elementary upper bounds sin x<=x,
# sinh x<=x/(1-x^2) for 0<=x<1.
rt2lo=F(1414213562,10**9); rt2hi=F(1414213563,10**9)
assert 2*c1/rt2lo<67
x=F(14,100)*piup; y=piup/10
assert x*x+(y/(1-y*y))**2<F(36,100)
assert 670*2*piup*kmax<F(1,1000000)
# 0.36 exp(1/10^6) < 1/2 < exp(-1/2) (e^(1/2)<2).
assert F(36,100)/(1-F(1,1000000))<F(1,2)

print(dict(pell_clock_pairs=count, signed_orbit_coefficients=cases, entropy_tail='strict', finite_energy_constants='strict', stencil_bounds='strict'))
