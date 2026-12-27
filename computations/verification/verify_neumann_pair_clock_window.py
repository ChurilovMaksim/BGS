"""Exact finite coefficient-Parseval and unitary commutator identities.
Sine Dirichlet spectral value supplementary floating-point checks."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

import math
from fractions import Fraction as Q
import sympy as S
from itertools import product
# Exact scalar coefficient identity for arbitrary integer tapers.
for J in range(1,11):
 for seed in range(1,7):
  a=[(j*j+seed*j+seed*3)%11-5 for j in range(J)]
  b=[0]+a+[0]
  assert sum((b[j+1]-b[j])**2 for j in range(J+1))==2*sum(x*x for x in a)-2*sum(a[j]*a[j+1]for j in range(J-1))
for J in (1,2,7,30,300):
 a=[math.sqrt(2/(J+1))*math.sin(math.pi*(j+1)/(J+1))for j in range(J)]
 b=[0]+a+[0]
 assert abs(sum(x*x for x in a)-1)<1e-12
 assert abs(sum((b[j+1]-b[j])**2 for j in range(J+1))-4*math.sin(math.pi/(2*(J+1)))**2)<1e-12
# Exact toy action on two adjoint pair Hilbert spaces, no native estimate.
U=S.diag(1,S.I);W=S.Matrix([[3,4],[-4,3]])/5
Qa=S.kronecker_product(U,U.conjugate());Ra=S.kronecker_product(W,W.conjugate())
Rc=S.kronecker_product(W,W.conjugate());I4=S.eye(4)
Qtot=S.kronecker_product(Qa,I4);Rt=S.kronecker_product(Ra,Rc)
X=S.Matrix([(j*j+4)%11-5+S.I*((j*3)%5-2) for j in range(16)])
norm2=lambda A:sum(x*S.conjugate(x)for x in A)
for j in range(8):
 Qj=Qtot**j
 lhs=norm2((Qj*Rt-Rt*Qj)*X)
 Vj=(Qa**(-j))*Ra*(Qa**j)
 rhs=norm2((S.kronecker_product(Vj.conjugate().T*Ra,I4)-S.eye(16))*X)
 assert S.simplify(lhs-rhs)==0
# Fixed L torsion: (L−I)/2 integral determinant −1; every rational
# fixed point over denominator m is exactly the half-grid if admissible.
L=((3,-4),(-2,3))
for m in range(1,61):
 fixes={(a,b)for a in range(m)for b in range(m)if (2*a-4*b)%m==0 and (-2*a+2*b)%m==0}
 half={(a,b)for a in range(m)for b in range(m)if 2*a%m==2*b%m==0}
 assert fixes==half
print('PASS exact 60 taper energy records, 8 complex double-clock commutator identities, actual half-torsion fixed grid; sine norm diagnostics')
