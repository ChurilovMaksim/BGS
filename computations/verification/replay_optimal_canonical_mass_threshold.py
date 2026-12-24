#!/usr/bin/env python3
"""Exact algebraic certificates for the positive Fourier band-hole bound."""
import sympy as s
x=s.symbols('x',real=True);r=s.sqrt(3);F=s.Rational

def require(c,msg):
    if c is not True: raise RuntimeError(msg)
P=1+7*(8-4*r)/12*s.chebyshevt(5,x)+(7-4*r)*s.chebyshevt(6,x)+5*(8-4*r)/12*s.chebyshevt(7,x)
A=-F(2,5)+7*r/10
Q=x**4+A*x**3+(F(7,20)-r/10)*x*x+(F(1,10)-r/40)*x+r/40
u=F(17,400)+r/25;v=F(2,25)+r/100;z=-F(1,400)+r/40
beta=(2+r)/8
require(bool(s.expand(P-320*(2-r)/3*(x+1)*(x-r/2)**2*Q)==0),'factorization')
require(bool(s.expand(Q-(x*x+A*x/2-F(1,20))**2-u*x*x-v*x-z)==0),'SOS')
require(bool(s.expand(4*u*z-v*v-F(39,8000)-9*r/4000)==0),'positive discriminant guard')
require(u.is_positive is True and (4*u*z-v*v).is_positive is True,'positive quadratic')
require(bool(s.simplify(P.subs(x,1)*beta-1)==0),'reciprocal optimal mass')
b0=beta;b6=(2-r)/8
nodes=[s.simplify(b0+s.cos(s.pi*j/6)/2+b6*(-1)**j) for j in range(12)]
require(all(y.is_nonnegative is True for y in nodes),'nonnegative interpolated knots')
require(all(nodes[j]==0 for j in (5,6,7)) and nodes[0]==1,'zero band and total mass')
expected=[b0,F(1,4),0,0,0,0,b6,0,0,0,0,F(1,4)]
for n in range(12):
 a=s.simplify(sum(nodes[j]*s.cos(s.pi*n*j/6) for j in range(12))/12)
 b=s.simplify(sum(nodes[j]*s.sin(s.pi*n*j/6) for j in range(12))/12)
 require(bool(s.simplify(a-expected[n])==0 and b==0),'Fourier nodal weight mismatch')
print('PASS: exact quadratic-field factorization, SOS, 12 nonnegative Fourier coefficients; beta* = (2+sqrt(3))/8')
