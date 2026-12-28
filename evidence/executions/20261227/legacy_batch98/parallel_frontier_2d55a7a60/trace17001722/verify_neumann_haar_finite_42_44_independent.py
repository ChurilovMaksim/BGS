#!/usr/bin/env python3
"""Independent exact guards for n42–44 and enlarged scalar Schur budget."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from fractions import Fraction as F
from math import isqrt, factorial
p=41
def up(x,D=10**100):
 q=x*D**2;return F(isqrt(q.numerator//q.denominator)+1,D)
def Taylor(x,k):return sum(x**j/factorial(j) for j in range(k+1))
def test():
 L=15*10**40
 beta0=F(1,10**9);B=F(468,100)
 C=F(2365,1000);c0=F(46,1000)
 eps0=F(1,10**6)*c0*beta0**2
 coeff=(F(34,1000)*2*C+F(204,100)*C*B+2*C*C)*beta0**2+2*10**6*beta0
 extras=(F(34,1000)*4*B+F(408,100)*B**2)*beta0**2+8*eps0
 assert coeff<F(3,1000) and extras<F(1,10**4)
 assert (2+F(40001,10000*10**6))/F(717,1000)<F(279,100)
 assert C*up(F(279,100))+(1+F(2,10**6))*up(c0)<F(42,10)
 # singleton budget in units c
 relative=2+2*10**6*beta0*F(279,100)+F(204,100)*beta0**2*F(279,100)*c0+F(4,10**6)+2*C*C*beta0**2*F(279,100)+8*(F(1,10**6))**2*c0*beta0**2
 assert relative<F(2006,1000)
 eta0=F(58,p**3)+F(17*45*5*p**21*170,L)
 eta1=F(52,p**3)+F(17*23*5*p**21*170,L)
 assert eta0<F(33,1000) and eta1<F(17122,10**6)
 M=F(184,100);mu=F(17,10000)
 assert F(2*p**44,L**2)+F(148*44,L)<mu**4
 A=2*F(p**22,p**42)
 low0=4-8*F(33,1000)-2*(M-2*F(33,1000))*(1+A)-4*mu
 low1=4-8*F(17122,10**6)-2*M*(1+A)-4*mu
 assert low0>F(181,1000) and low1>F(176,1000)
 lnlo=F(230258,100000);lnhi=F(230259,100000)
 assert Taylor(lnlo,20)+lnlo**21/factorial(21)/(1-lnlo/22)<10
 assert Taylor(lnhi,18)>10
 assert Taylor(F(31,100)*lnlo,18)>2
 out=[]
 for n in [42,43,44]:
  N=p**n;Bta=F(N,10**80);m0=F(5*N,4);c=F(2000)/(Bta**2*m0)
  assert L*L>N and L<5*p**(n-1) and Bta<beta0 and 0<c<c0
  upper=(up(F(2006,1000)*c/F(405,1000))+F(168,10)*L*Bta**2*up(c))**2
  assert upper<F(94,1000)<min(low0,low1)
  pref=F(34*10**8,c*Bta**2)*N**4
  assert pref==F(2125*10**3)*N**5 and pref<2*10**361
  ex=c*Bta**2*(m0-1)
  assert ex>(507+F(36131,100))*lnhi
  out.append((n,float(Bta),float(c),float(upper),507))
 return float(eta0),float(eta1),float(low0),float(low1),float(relative),out
if __name__=="__main__":print("independent exact F10 and even-layer alternative guards:",test())

