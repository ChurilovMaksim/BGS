if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')
from fractions import Fraction as F
from itertools import product,combinations
from math import gcd, factorial
# exact connected profile factor: integrate x^p ((1+3x²)/4)^q, compare to 1/(p+1)
from math import comb
n=0
for p in range(0,80):
 for q in range(0,25):
  J=sum(F(comb(q,j)*3**j,(4**q)*(p+2*j+1)) for j in range(q+1))
  assert 0<=1-(p+1)*J<=F(3*q,2*(p+3))
  n+=1
print('exact triple-integral losses',n)
# global entropy cyclic scalar inequality on 1/300 grid
n=0
for i in range(201):
 for j in range(201):
  x=F(i,300);y=F(j,300)
  f=F(2,3)-(2*x+y)/3-min(y,max(0,1-x-y))
  assert f>=0
  assert (f==0)==(x+2*y==1 or x==y==F(2,3))
  n+=1
print('cyclic tile inequalities',n)
# 661 root-of-unity obstruction (b=2)
n=0
for M in range(1,24):
 for g in range(1,24):
  if (g//gcd(M,g))%2==0:continue
  for k in range(g):
   assert (2*k*M)% (2*g) !=g
   n+=1
print('two residue filter obstructions',n)
# 659 exact Hessian exceptional phase logic sampled rational torus, all fine-grid points
def circ(x): return abs(x-round(x))
n=0
for i,j in product(range(-60,61),repeat=2):
 if not(i or j):continue
 x=F(i,121);y=F(j,121);rho=max(abs(x),abs(y));u=rho/1000
 w={a:circ(a*x+y) for a in (0,1,6,7,8)}
 if sum(w[a]>=u for a in (6,7,8))>=2:
  assert F(6)**4*(4*u/800)**2>F(1,10**8)*rho**2
 else:
  assert w[6]<u and w[8]<u and abs(y)<7*u and abs(x)==rho
  assert w[7]>=rho-u and w[1]>=rho-7*u
  assert 36*16*(rho-u)*(rho-7*u)/400**2-64*F(44,7)**2*7*u*u/(200*800)>F(1,10**8)*rho**2
 n+=1
print('mixed Hessian witness checks',n)
# chirp exact algebra identity
n=0
for rs,ru in product((F(7,10),F(3,4)),(F(-7,10),F(-3,4))):
 for q,p in product(range(-12,13),repeat=2):
  assert -rs*p*p-q*p+(q+rs*p)**2/(rs-ru)==(q+rs*p)*(q+ru*p)/(rs-ru)
  n+=1
print('chirp identities',n)
