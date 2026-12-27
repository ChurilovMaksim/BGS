#!/usr/bin/env python3
"""Exact symbolic guards for FM-002--004; no analytic-limit certification."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')
import sympy as S
from fractions import Fraction

def zero(f):
    assert S.factor(f)==0, S.factor(f)

l,r,c,t,u=S.symbols('l r c t u',positive=True)
zero(l*((1+2*r)*l-r)-l**3-2*(r-l)**2-(2*r-l)*(l*l+l-r))
# Transform radial differential operator, and all tangent estimates at l0.
r=(1-t*t)/(4*t*t); l0=(1/t-1)/2; d=c*t**3*(1-t*t)**2; G=(1-t*t)**2/(2*t)
K=r*u+r-r*r/u; J=2*r*u+r-r*r/u; F=-u*u+(2*r-1)*u+3*r-2*r*r/u
D=lambda f:(1-t*t)**3*S.diff(f,t,2)+(1-t*t)**2*(2/t-3*t)*S.diff(f,t)
y=t*t*(1-t*t)
zero(D(l0)-8*K.subs(u,l0)-G)
zero(D(d)/G-6*c*y*(4-21*y))
zero(8*S.diff(K,u).subs(u,l0)*d/G-8*c*t*t*(1+t))
zero(F.subs(u,l0))
zero(32*(J.subs(u,l0)+S.diff(J,u).subs(u,l0)*d)*S.diff(F,u).subs(u,l0)*d/G**2-16*c*(1+c*(-2*t**7+2*t**6+10*t**5+6*t**4))/(1+t))
# Exact Gram determinant after projecting off 1 and X=Re P.
L,C,Q,R=S.symbols('L C Q R',positive=True)
A=3*Q/8+R/2-L**2/4-9*C**2/(8*L)
B=Q/8-L**2/4-3*C**2/(8*L)
D0=3*Q/8-R/2-L**2/4-C**2/(8*L)
zero(4*(A*D0-B**2)+(R-C**2/L)**2-(Q-C**2/L)*(Q-L**2-2*C**2/L)/2)
# Correct positivity of margin, via comparing squared positive sides.
assert Fraction(369,512)**2 > Fraction(9,32)
# Odd Pell sparse-orbit rational threshold and centered variance.
N,F0=1,1
for _ in range(38): N,F0=N+2*F0,N+F0
assert N==423859315570607 and N>270**6
assert Fraction(66033,160000)-2*Fraction(7,2000000)==Fraction(1650797,4000000)
# Repeated-clock identity h at the one-upper solution, s>0.
s,m=S.symbols('s m',positive=True);r=1/(4*s*s)
L=(S.sqrt(1+s*s)/s-1)/2
zero(L*(1+L)-r)
Lp=-2*r/m; Lpp=4*r*(1+2*L)/m**2
h=16*((1+r)*L-r-L**3)-2*Lpp-4*Lp/s
zero(h-2*(m-S.sqrt(1+s*s))/(m*m*s**3))
print('PASS: 10 exact identities; rational margin, odd-Pell threshold, variance. Analysis not formalized.')
