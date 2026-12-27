if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')
from fractions import Fraction as F
from itertools import product
import sympy as s
checks=0
q,p,h=s.symbols('q p h', real=True)
rho=1+q+p+q*p+q*q*p
vq=q*(rho.subs(q,0)-1); vp=s.integrate(rho-rho.subs(q,0),(p,0,p))
assert s.simplify(s.diff(vq,q)+s.diff(vp,p)-rho+1)==0
for v in [vq,vp]:
 assert v.subs(q,0)==0 and v.subs(p,0)==0
checks+=5
# commuting coordinate derivative and one-step mixed phase identities on test polynomials
D=lambda f:-s.I*h*s.diff(f,q)
I=lambda f:(q*D(f)+D(q*f))/2
for n in range(9):
 f=q**n
 assert s.expand(q*q*D(D(f))-(I(I(f))+2*s.I*h*I(f)-3*h*h*f/4))==0
 checks+=1
# Deficit spectral count: bounded eigenvalues [0,2] and average >= c force positive fraction >= c/4.
for M in range(1,41):
 for c in [F(1,10),F(1,4),F(1,2),F(1)]:
  for k in range(M+1):
   if k < c*M/8:
    assert 2*k+(M-k)*c/4 < c*M
   checks+=1
# exact threshold one-dimensional Dirichlet rank bound, with coarse pi enclosure
assert F(400,1)/F(44,7) > 4*F(22,7)**2
assert 7*F(3,10)**2 < 1 and 7*F(1,4)**2 < 1
checks+=3
print('exact scalar and symbolic checks:',checks)
