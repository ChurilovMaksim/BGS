if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')
from fractions import Fraction as F
import sympy as s
import numpy as np
from math import ceil
n=0
def ck(b):
 global n
 assert b
 n+=1
# Explicit margins for 1425 across broad alpha and sigma.
for an in range(1,100):
 alpha=F(an,100)
 for sigma in (F(501,1000),F(51,100),F(3,5),F(1)):
  eps=min((sigma-F(1,2))/2,(1-alpha)/(4*alpha),F(1,100))
  A=F(1,2)+eps; B=alpha*A; theta=(F(3,8)+1-A)/2
  q=(F(1,2)+min(1,(A-theta)/(1-2*theta)))/2
  ck(A<sigma and B<F(1,2) and F(3,8)<theta<1-A and theta<A)
  ck(4*theta>F(3,2) and 1-theta-A>0 and 1-2*B>0)
  ck(F(1,2)<q<1 and q*(1-2*theta)<A-theta)
# Cayley residue exact rational simple diagonal matrices.
w,x=s.symbols('w x',real=True)
A=s.diag(w*(1-s.I*x)-(1+s.I*x),w+1)
F0=A.det(); D=s.diag(1-s.I*x,1)
for k in range(1,10):
 xx=F(k,13); eig=(1+s.I*xx)/(1-s.I*xx)
 for j,z in enumerate([eig,-1]):
  R=(A.adjugate()*D).subs({w:z,x:xx})/s.diff(F0,w).subs({w:z,x:xx})
  expected=s.diag(1-j,j)
  ck(all(s.simplify(v)==0 for v in R-expected))
# Jensen polynomial majorant constant coefficient.
for K in range(1,10):
 for r in [F(1,5),F(1,2),F(2,3),F(9,10)]:
  c=(1-r*r)/(1-r**(K+1))**2 *sum(r**(2*j) for j in range(K+1))
  ck(c-1==2*r**(K+1)/(1-r**(K+1)))
# Paired physical/squeezed parameter identities.
for a in [F(9,20),F(1,2),F(11,20)]:
 for k in [F(1,100),F(1,50)]:
  ck((a-k)+(1-a-k)==1-2*k)
  p=min(a,1-a)
  ck(2*(p-k)-(1-p-k)==3*p-1-k)
# Radial formula effective ranks and dyadic exponents.
for N in range(2,50):
 for D in range(N+1):
  ranks=[max(j,2*j-D) for j in range(N+1)]
  ck(all(ranks[j]-ranks[j-1]==(1 if j<=D else 2) for j in range(1,N+1)))
  ck(sum(2-ranks[j]+ranks[j-1] for j in range(1,N+1))==D)
# Planck Poisson bound |lambda-zeta|² (1-r²)/|1-r λ/ζ|² ≤ (1-r²)/r.
for r in [F(1,2),F(9,10),F(99,100)]:
 for j in range(101):
  u=F(4*j,100)
  ck(u*(1-r*r)/((1-r)**2+r*u)<=(1-r*r)/r)
print("exact guards:",n)
