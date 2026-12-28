"""Finite exact interface guards, not external theorem reproductions."""
if not __debug__: raise RuntimeError("Run without optimization; assertions required")
from fractions import Fraction as F
from sympy import Matrix, eye, Symbol, expand
from itertools import product
# Bare cyclic Hessian identity, including one and two repeated neighbors.
L=Matrix([[3,-4],[-2,3]])
for m in range(1,17):
 R=Matrix(m,m,lambda i,j: int((i-j)%m==1%m))
 Hess=-(6*eye(m)-R-R.T)/4
 assert abs(Hess.det())*4**m==abs((eye(2)-L**m).det())
# Exact parity cancellation in the actual odd lattice.
for N,nq,np in product(range(1,24,2),range(-12,13),range(-12,13)):
 assert (N*nq*np+nq*np)%2==0
# Even-base Fourier support: complement and shifted line have all digits distinct.
def digits(x,M,k):return tuple((x//M**i)%M for i in range(k))
count=0
for M in (4,6,8,10):
 for k in range(1,5):
  N=M**k;d=(N-1)//(M-1)
  for x in range(N):
   for y in (N-1-x,(x+d)%N):
    assert all(a!=b for a,b in zip(digits(x,M,k),digits(y,M,k)));count+=1
# Casimir from pair differences, U/SU correction.
cas=0
for N in range(3,34):
 for r in range(1,40):
  lam=[r]+[0]*(N-2)+[-r]
  rho=[F(N+1-2*(i+1),2) for i in range(N)]
  v=F(sum(x*x for x in lam)+sum(lam[i]-lam[j] for i in range(N) for j in range(i+1,N)),N)
  w=sum((x+y)**2-y*y for x,y in zip(lam,rho))/N
  assert v==w==F(2*r*(r+N-1),N);cas+=1
 for lam,full,traceless in [([1]+[0]*(N-1),F(1,2),F(1,2)-F(1,2*N*N)),([1]*N,F(1,2),F(0))]:
  gamma=F(sum(x*x for x in lam)+sum(lam[i]-lam[j] for i in range(N) for j in range(i+1,N)),2*N)
  assert gamma==full and gamma-F(sum(lam)**2,2*N*N)==traceless
# Ghanmi substitution and equality of exponents for positive real range.
mehler=0
for m in range(1,30):
 for i in range(1,30):
  r=F(i,30); nu=F(1,m);u=v=r*m
  assert nu**2*u*v==r*r
  assert nu**2*(u+v-2*nu*u*v)/(1-nu**2*u*v)==2*r/(m*(1+r));mehler+=1
print('PASS 16 cyclic Hessians, 7500 odd parity checks,',count,'exact supported digit pairs,',cas,'Casimirs, 62 central corrections,',mehler,'Mehler parameters')
