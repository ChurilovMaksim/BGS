#!/usr/bin/env python3
"""Finite exact arithmetic for the entire-prefix clustered carry corollary."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from fractions import Fraction as F
# Re-check the rational outward logarithm brackets used in the theorem.
def log_interval(x,n=100):
    z=(F(x)-1)/(F(x)+1)
    center=2*sum(z**(2*j+1)/F(2*j+1) for j in range(n))
    radius=2*abs(z)**(2*n+1)/((2*n+1)*(1-z*z))
    return center-radius,center+radius
l2,u2=log_interval(2); _,u3=log_interval(3); exc,_=log_interval(F(100,42))
l8=3*l2; u81=4*u3
assert u2<F('.694') and u81<F('4.395') and exc>F('.867') and l8>F('2.079')
for eps,D,logA,primitive in [(F('.30'),F(1,4),u81,False),(F('.19'),F(1,4),u81,True),(F('.12'),F(2),u81,True),(F('.70'),F(2),u2,True)]:
    rho=F(1,200)
    H=eps*logA+2*rho
    assert (1-eps)*l8-H-10*rho>F('.01')
    assert F('.71')-H*D/2>F('.01')
    if primitive: assert exc-H>F('.01')
for target in range(1,101):
    rho=min(F(1,200),F(1,100*(target+1)))
    assert F(1,100)/rho>=target+1
print('PASS four exact entire-prefix margins including dimension factor; 100 outward accuracy choices')
