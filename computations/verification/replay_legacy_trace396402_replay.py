#!/usr/bin/env python3
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')
from fractions import Fraction as F
from itertools import product
from math import isqrt, gcd

# TRACE396: exact grid character sums encoded by residue histogram (no floating roots).
grids=0
for B in range(2,50):
  for k1,k2 in [(5,6),(6,12),(13,-7),(3,3),(11,17)]:
    for m1,m2 in product(range(-2,3),repeat=2):
      t=m1*k1+m2*k2
      residues=[(t*h)%B for h in range(B)]
      g=gcd(t,B)
      assert len(set(residues))==B//g
      assert all(residues.count(r)==g for r in set(residues))
      assert (len(set(residues))==1)==(t%B==0)
      grids+=1
# TRACE398/402: exact elementary common-shift convolution formula,
# independently sum finite central + geometric tails.
coeffs=0
for rho in [F(1,2),F(2,3),F(1,5),F(3,4)]:
 for d in range(12):
  for a,b,A,B in [(1,2,3,4),(0,2,-1,3),(-3,0,0,4),(-2,7,3,-5)]:
    M=20
    v=lambda j,x,y: (x*rho**j if j>=0 else y*rho**(-j))
    finite=sum(v(j,a,b)*v(j+d,A,B) for j in range(-M,M+1))
    hi=a*A*rho**(2*(M+1)+d)/(1-rho*rho)
    lo=b*B*rho**(2*(M+1)-d)/(1-rho*rho)
    assert finite+hi+lo==rho**d*((a*A+rho*rho*b*B)/(1-rho*rho)+d*b*A)
    coeffs+=1

# TRACE398 exact bare algebraic values and physical transfer remainder.
def atan_bounds(x,n):
    s=sum((-1)**i*x**(2*i+1)/(2*i+1) for i in range(n))
    t=s+(-1)**n*x**(2*n+1)/(2*n+1)
    return min(s,t),max(s,t)
a,b=atan_bounds(F(1,5),65);c,d=atan_bounds(F(1,239),30)
pi0=16*a-4*d; pi1=16*b-4*c
D=10**90; q=isqrt(2*D*D);sqrt2lo=F(q,D);sqrt2hi=F(q+1,D)
assert sqrt2lo**2<2<sqrt2hi**2
C=F(4474105615829004203,4096000000000000)
E=F(373437185255489917,512000000000000)
M=F(-149973,12500000);Q=F(51398961,6400000000)
c_lo=(C-E*sqrt2hi)*pi0**4;c_hi=(C-E*sqrt2lo)*pi1**4
assert F("5925.073461687611362040684819823855317046870028977")<c_lo<c_hi<F("5925.073461687611362040684819823855317046870028978")
m_lo=(M+Q*sqrt2lo)*pi1**3;m_hi=(M+Q*sqrt2hi)*pi0**3
assert m_hi<0
tau=F(1,10**80);R=F(1,10**19);Sc=F(1,10**21);Ss=F(1,10**14)
x=tau/R
ce=F(12,100)/Sc**2*x/(1-x);me=F(6,100)/(Sc*Ss)*x/(1-x)
assert F("5925.0734616876113620406")<c_lo-ce and c_hi+ce<F("5925.0734616876113620407")
assert F("-0.01984919251671678120785833")<m_lo-me and m_hi+me<F("-0.01984919251671678120785832")
# TRACE402 cutoff inequalities, negative D included.
assert F(2,5)-F(14,5**4)>F(37,100)
assert F(15,1)/F(37,100)<5**3
assert F(518,5**8)<F(1,518)
assert F(4,25)*5**15-F(196,5**15)-324 >196*(1+6**7)*(1+6)
# TRACE400 cyclic overlap exact on finite circle, arbitrary equal/complement intervals.
overlap=0
for n in range(2,81):
  for w in range(n+1):
    A=set(range(w));J=set(range(n))-A
    for u in range(n):
      shift={ (j+u)%n for j in J }
      assert len(A&shift)==min(u,n-u,w,n-w)
      if 2*w<=n:
        shiftA={(j+u)%n for j in A}
        assert len(A&shiftA)==max(0,w-min(u,n-u))
      overlap+=1
# TRACE401 fourth moment exact piecewise bracket and finite crossing counts.
brackets=0
p=lambda t:max(0,1-t)
for i,j in product(range(101),repeat=2):
  a,b=sorted((F(i,40),F(j,40)))
  y=p(b)+2*p(a+b)-3*p(a)*p(b)
  z=0 if b>=1 else a*(1-3*b) if a+b<=1 else (1-b)*(-2+3*a)
  assert y==z and abs(y)<=2*a
  brackets+=1
for n in range(1,80):
  counts=[sum(i+j==k for i,j in product(range(n),repeat=2)) for k in range(2*n-1)]
  cross=sum(c*c for c in counts)
  assert cross==n*n+2*sum(j*j for j in range(1,n))
  assert F(2)+F(cross,n**3)==F(8,3)+F(1,3*n*n)
assert 3*F(19,20)**2>F(8,3)
print(dict(grid_relations=grids,geometric_convolutions=coeffs,arc_overlap_cases=overlap,fourth_bracket_cases=brackets,variance_intervals='strict',pole_cutoff='strict'))
