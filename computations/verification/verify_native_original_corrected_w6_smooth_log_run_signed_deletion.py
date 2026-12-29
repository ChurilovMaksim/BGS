#!/usr/bin/env python3
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

"""Finite parity, first/last crossing, and Fourier-scale checks only."""
import json
from fractions import Fraction as Q
import math
import random
import sympy as sp

rng=random.Random(20261230)
P=sp.diag(1,1,-1,-1); vacuum=sp.diag(1,0,0,0)
# Degree-one projector (from conjugation by an odd matrix) and an arbitrary
# parity-respecting ordered word, with the even vacuum at both ends.
parity_checks=0
for _ in range(12):
    X=sp.Matrix(4,4,lambda i,j:sp.Rational(rng.randint(-3,3),4) if (i<2)!=(j<2) else 0)
    t0=sp.Matrix(4,4,lambda i,j:sp.Rational(rng.randint(-3,3),5) if (i<2)==(j<2) else 0)
    t1=sp.Matrix(4,4,lambda i,j:sp.Rational(rng.randint(-3,3),5) if (i<2)!=(j<2) else 0)
    p0=vacuum; p1=X*p0-p0*X
    assert P*t0*P==t0 and P*t1*P==-t1 and P*p1*P==-p1
    a0=sp.eye(4); a1=sp.zeros(4)
    for s in range(11):
        c1=p1*a0*p0+p0*a1*p0+p0*a0*p1
        assert c1[0,0]==0
        a1,a0=t1*a0+t0*a1,t0*a0
        parity_checks+=1

# Exact rational first and last crossing identities reused for this theorem.
Po=sp.diag(1,1,0,0); Qi=sp.eye(4)-Po
crossing_checks=0
for _ in range(6):
    T=sp.Matrix(4,4,lambda i,j:sp.Rational(rng.randint(-4,4),5))
    a=Qi*T*Qi
    def qpow(j): return Qi if j==0 else a**j
    for s in range(1,8):
        L=sp.zeros(4); R=sp.zeros(4); D=qpow(s)
        for j in range(s):
            L+=qpow(j)*Qi*T*Po*(Po*T**(s-j-1)*Po)
            R+=(Po*T**(s-j-1)*Po)*Po*T*Qi*qpow(j)
        for i in range(s-1):
            for j in range(s-1-i):
                D+=qpow(i)*Qi*T*Po*(Po*T**(s-i-j-2)*Po)*Po*T*Qi*qpow(j)
        assert L==Qi*T**s*Po and R==Po*T**s*Qi and D==Qi*T**s*Qi
        crossing_checks+=3

# Positive packet weight logarithm has a linear Lipschitz displacement bound.
weight_checks=0
for _ in range(500):
    q,p,dq,dp=[rng.uniform(-1e4,1e4) for _ in range(4)]
    delta=rng.uniform(-.02,.02); theta=.1
    def logw(x,y):
        return theta*(math.hypot(1,y)-math.hypot(1,x))+delta*(math.hypot(1,y)+math.hypot(1,x))
    assert abs(logw(q+dq,p+dp)-logw(q,p)) <= (theta+abs(delta))*(abs(dq)+abs(dp))+1e-10
    weight_checks+=1

# Gevrey exponent margins and geometric convolution with two complementary intervals.
assert Q(1,2)-2*(1-Q(9,10))==Q(3,10)>0
assert 2*Q(9,10)==Q(9,5)>1
assert Q(4,10)**2*6<1
assert Q(22,100)*Q(583,100)/Q(223,100)<Q(58,100)
q=Q(2,5); rho=Q(5,12) # sqrt-lambda inverse approximately, q<rho
conv_checks=0
for s in range(30):
    v=sum(q**i*q**j*rho**(s-i-j) for i in range(s+1) for j in range(s-i+1))
    assert v<=rho**s/(1-q/rho)**2
    conv_checks+=1

# Exact cyclic rooted smooth start and two-sided difference identities.
cyclic_checks=0
for m in range(4,13):
    xs=[Q(rng.randint(0,6),6) for _ in range(m)]
    def prod(xs):
        out=Q(1)
        for x in xs: out*=x
        return out
    def S(r): return sum(prod(xs[(i+j)%m] for j in range(r)) for i in range(m))
    for r in range(1,m-1):
        v=sum((1-xs[(i-1)%m])*prod(xs[(i+j)%m] for j in range(r)) for i in range(m))
        w=sum((1-xs[(i-1)%m])*(1-xs[(i+r)%m])*prod(xs[(i+j)%m] for j in range(r)) for i in range(m))
        assert v==S(r)-S(r+1) and w==S(r)-2*S(r+1)+S(r+2)
        cyclic_checks+=2

print(json.dumps({'degree_one_parity_checks':parity_checks,'exact_noncommuting_crossing_checks':crossing_checks,
 'packet_weight_linear_checks':weight_checks,'geometric_convolution_checks':conv_checks,
 'cyclic_smooth_start_end_checks':cyclic_checks,'gevrey_and_scale_margins':'PASS',
 'scope':'finite matrix, scalar, and scaling controls only'},sort_keys=True, indent=2))
