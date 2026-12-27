#!/usr/bin/env python3
"""Independent exact finite guards for the Cartan upper-tail corollary; no new native propagator evaluation."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as F
D=F(41,5)
pi_lo=F(314159,100000); pi_hi=F(22,7)
assert F(207,1000)**2>F(42762,10**6)
w=D/(2*pi_lo)*(pi_hi/2*F(6804,10**6)+F(207,1000)+F(91,10000)+F(37449+7438,10**6)+F(115,10**27))
assert w<F(355,1000)
cap=4*D/8*F(355,1000)
assert cap==F(14555,10000)
# For a candidate bound e on the void H(L), test the optimizer via 2 ell(L+sqrt(L^2-D^2))>=cap.
for l,e in [(D,F(8875,100000)),(2*D,F(24,1000)),(100,F(365,100000))]:
    z=cap/(2*e)-l
    assert z<=0 or z*z<=l*l-D*D
# Triangle sums on shifted unit lattices: exhaustive exact finite rational evaluation.
for i in range(1,182):
    a=F(i,17); m=i//17; r=a-m; best=a*a-min(r,1-r)**2
    for j in range(42):
        c=F(j,41)
        actual=sum(max(0,a-abs(c-k)) for k in range(-13,15))
        assert actual>=best>=max(0,(4*a*a-1)/4)
    center=F(1,2)
    assert sum(max(0,a-abs(center-k)) for k in range(-13,15))==best
# Discrete bare cycles at two levels and every eigenangle tooth occupied by eight primitive cycles.
for n in (1,2):
    q=41**n; T=5*q//41
    roots=[a for a in range(q) if (a*a-6*a+1)%q==0]
    for a in roots:
        left={j for j in range(q) if j%41}; cycles=[]
        while left:
            x=min(left); l=0
            while x in left:
                left.remove(x); l+=1; x=x*a%q
            cycles.append(l)
        assert cycles==[T]*8
print('PASS: W1<',float(w),'; gap moment <',float(cap),'; 3 void guards, 7602 shifted triangle sums, 4 explicit cycle decompositions at 41 and 1681')
# Independent J100 two-leg L2/L1 transport and exact piecewise best bound.
def cc(L):
    k=L//D
    assert k>=1
    return ((2*k+1)*D-L)/(k*(k+1)*D)
a=F(233,1000); b=F(1614,100000)
assert 4*D*(a+b)/8==F(1021474,1000000)
assert (a+b)/8==F(311425,10000000) and (a+b)/8<F(31143,1000000)
for L,r,c in [(9,F(2,5),F(626,100000)),(10,F(9,10),F(391,100000)),(2*D,F(18,10),F(215,100000)),(100,F(56,10),F(215,1000000))]:
    assert cc(L-2*r)/8*(b+a*a/(4*r))<c
for n in range(1,90):
    ell=D*(1+F(n,13)); k=ell//D; test=(2*k+1)*D
    phi=lambda z:max(j*z-j*j*D for j in range(21))
    assert cc(ell)*phi(test)==test-ell
    for j in range(1,89):
        g=F(j,5)*D
        assert max(0,g-ell)<=cc(ell)*phi(g)
print('PASS: J100 true void guards at 8.2, 9, 10, 16.4, 100 and exact polygonal optimizer')
