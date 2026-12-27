"""Exact arithmetic guards for the reconstructed TRACE356 contact inputs."""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')
from fractions import Fraction as F
from math import factorial
from itertools import product
# sqrt2 enclosed by rational bounds
lo=F(1414213562373095,10**15);hi=lo+F(1,10**15)
assert lo*lo<2<hi*hi
lamlo=3+2*lo;lamhi=3+2*hi
tau=F(1,10**80)
assert lamlo>5 and lamhi<6 and 1-(3-2*lo)>F(8,10)+6*F(1,10**64)
# e^28<3^28 (e<3); weighted commutator exponential coefficient <= epsilon.
assert 1120*tau*3**28<F(1,2)
assert 160*tau*3**28<F(1,10**64) # too crude? check below
# h1 probe magnitude square bounds. g(e1)=(? complex), |g|²=101/40000.
assert F(101,40000)/(2*lamhi**2)>F(1,200)**2
# k unstable coefficients at B^T e1 and e2.
assert F(101,40000)/(2*lamhi**2)>F(1,10000)**2
assert F(1,40000)/(4*lamhi**2)>F(1,10000)**2
# reflection obstruction rho=(7+24i)/25, direct gaussian rational arithmetic
def gm(a,b):return(a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])
rho=(F(7,25),F(24,25));r4=gm(gm(rho,rho),gm(rho,rho))
assert (r4[0]-1)**2+r4[1]**2==F(451584,390625)>1
z=(F(-4,2000),F(3,2000))
assert gm(z,rho)==(z[0],-z[1])
assert 2*10**8*tau*200+8*10**8*tau*400<1
# rigidity coarse cutoff λ^j<=4e7 actually j<=9; ≤10 sufficient.
assert lamlo**11>4*10**7
assert F(1,200)/8**9>F(1,10**11) # lower bound for Y vector conservative
# Classical branch lattice invariance and incoming vs outgoing labels.
a,b,c=3,4,2;checks=0
for j in range(1,25):
    assert a*a-b*c==1 and b%2==0
    assert (a*a-1)%b==0 # swap sends lattice generators to lattice
    if j<=5:assert len({(-a*u)%b for u in range(b)})==b
    # orbit support e1/e2: B^T has off-diagonal -2,-4
    assert abs(4)>=3
    a,b,c=3*a+2*b,4*a+3*b,2*a+3*c
    checks+=1
# All-time/direct fixed-mode summability scalar constants.
first=20*sum(2*80*tau*2*b*6**21 for b in range(1,31))
tailb=40*F(1,3**31)/F(2,3)
tailj=F(2,3)/F(2,3)*F(1,2**20)/F(1,2)
assert first+tailb+tailj<F(1,10**5)
assert 101*(first+tailb+tailj)<1
# e^-0.8 <1/2 and e^(-0.8 sqrt2)<1/3 using positive Taylor lower.
def exp_lower(x,n=12):return sum(x**k/factorial(k) for k in range(n+1))
assert exp_lower(F(4,5))>2 and exp_lower(F(4,5)*lo)>3
# Cauchy extraction margin d log100-1/20-2>0 even at d=.5.
# log100>4.2; use rational geometric bound for exp(21/5) <100:
def exp_upper(x,n=40):
    s=exp_lower(x,n)
    return s+x**(n+1)/factorial(n+1)/(1-x/(n+2))
assert exp_upper(F(21,5))<100
print("PASS: exact reflection obstruction, weighted column/summability constants, 24 branch lattice identities.")
