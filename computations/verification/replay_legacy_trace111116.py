if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent verifier as a script.')
from fractions import Fraction as F
from math import gcd
from itertools import product
import sympy as sp
def mm(a,b):return [[sum(x*y for x,y in zip(row,col)) for col in zip(*b)] for row in a]
S=[[3,4],[2,3]]
powers=[[[1,0],[0,1]]]
for j in range(1,81):powers.append(mm(powers[-1],S))
cnt=0
for r in range(3,40,2):
 a=powers[r][0][0];N=powers[r][0][1]//4;d=2*r
 assert a*a-8*N*N==1 and N%2==1
 assert all((powers[d][i][j]-int(i==j))%N==0 for i,j in product(range(2),repeat=2))
 for s in range(1,d):
  B=[[powers[s][i][j]-int(i==j) for j in range(2)] for i in range(2)]
  det=abs(B[0][0]*B[1][1]-B[0][1]*B[1][0])
  g=gcd(*[abs(x) for row in B for x in row])
  ker=gcd(N,g)*gcd(N,det//g)
  assert ker<=7*N
  cnt+=1
 orbit=[];v=(0,7%N)
 while v not in orbit:
  orbit.append(v);v=((3*v[0]+4*v[1])%N,(2*v[0]+3*v[1])%N)
 assert v==orbit[0] and d%len(orbit)==0
 assert N*F(17,100)**2/len(orbit)>=F(289,10000)*N/d
assert F(28)*F(59,50)**2/F(289,10000)<1350
print("exact Pell composite modular kernels and orbit lengths",cnt)
# direct exact finite derivative checks, repeated eigenvalues, all terms
I=sp.I
cnt=0
for N in (3,4,5):
 for shift in (0,1,2):
  lam=[I**((i+shift)%4) for i in range(N)];lam[-1]=lam[0]
  M=sp.diag(*lam)
  A=sp.Matrix(N,N,lambda i,j:sp.Rational(i+j+1,13)+I*sp.Rational(i-j,17) if i==j or lam[i]!=lam[j] else 0)
  assert A==A.H
  q=[A[i,i] for i in range(N)]
  beta=[sp.simplify(sum(A[i,j]*A[j,i]*(lam[i]+lam[j])/(lam[i]-lam[j]) for j in range(N) if lam[i]!=lam[j])/I) for i in range(N)]
  G=sp.zeros(N);direct=0
  for m in range(1,9):
   w=sp.Rational(1,m+1);p=sp.trace(M**m);pp=I*N*m*sp.trace(A*M**m);ppp=-N*N*m*sum(sp.trace(A*M**j*A*M**(m-j)) for j in range(m))
   direct+=w*(2*pp*sp.conjugate(pp)+2*sp.re(ppp*sp.conjugate(p)))/N**2
   X=sp.conjugate(p)*M**m
   G+=m*w*(X-X.H)/(2*I)
  test=2*sum(beta[i]*G[i,i] for i in range(N))
  for i,j in product(range(N),repeat=2):
   test-=(q[i]-q[j])**2*sum(sp.Rational(m*m,m+1)*sp.re((lam[i]/lam[j])**m) for m in range(1,9))
  assert sp.simplify(test-direct)==0
  p=lambda m:sp.trace(M**m)
  rhs=sum(sp.Rational(m*n,(m+1)*(n+1))*sp.re(sp.conjugate(p(m))*p(n)*p(m-n)-sp.conjugate(p(m))*sp.conjugate(p(n))*p(m+n)) for m,n in product(range(1,9),repeat=2))
  assert sp.simplify(rhs-2*sp.trace(G*G))==0
  cnt+=1
print("exact Hessian and signed double gradient with repeated roots",cnt)
# Hill determinant with nonconstant positive b and arbitrary negative diagonals.
cnt=0
for m in range(1,10):
 for seed in range(1,5):
  b=[F(1,4)+F((j+seed)%5,100) for j in range(m)]
  d=[-F(3,2)+F((2*j+seed)%7,100) for j in range(m)]
  H=sp.diag(*d)
  for j in range(m):H[j,(j+1)%m]+=b[j];H[(j+1)%m,j]+=b[j]
  T=[[1,0],[0,1]]
  for j in range(m):T=mm([[-d[j]/b[j],-b[(j-1)%m]/b[j]],[1,0]],T)
  assert T[0][0]*T[1][1]-T[1][0]*T[0][1]==1
  assert (-H).det()==sp.Rational(__import__('math').prod(b))*(T[0][0]+T[1][1]-2)
  cnt+=1
print("exact cyclic Hill determinant incl m1/m2 multiplicities",cnt)
# exact balanced rounding kernel step, arbitrary rational interpolation
# coordinates; validates preservation and termination, not spectral laws.
cnt=0
for M in range(1,5):
 for N in range(2*M+1,2*M+6):
  mats=sp.Matrix(2*M,N,lambda i,j:sp.Rational(((i+1)*(j+2)+i*i+j*j)%17-8,19))
  p=sp.Matrix([sp.Rational(j+1,N+1) for j in range(N)])
  target=mats*p
  while len(ids:=[j for j in range(N) if 0<p[j]<1])>2*M:
   v=mats[:,ids].nullspace()[0]
   lim=min((1-p[j])/v[i] if v[i]>0 else -p[j]/v[i] for i,j in enumerate(ids) if v[i])
   for i,j in enumerate(ids):p[j]+=lim*v[i]
   assert all(0<=x<=1 for x in p) and mats*p==target
  assert len([j for j in range(N) if 0<p[j]<1])<=2*M
  cnt+=1
print("balanced rounding rational kernel elimination",cnt)
# Poisson derivative identity and pair energy inequality Eq4 for exact
# spectra among fourth roots and rational parameters r=e^{-s/N}.
cnt=0
for r in (F(1,7),F(4,5),F(17,19)):
 for x in range(-10,11):
  c=F(x,10)
  assert (1+r*r-2*r*c)**2-(1-r*r)**2*(1-c*c)==(2*r-(1+r*r)*c)**2
  cnt+=1
 for n in range(2,7):
  for labels in product(range(4),repeat=n):
   cos=[1,0,-1,0]
   P=sum((1-r*r)/(1-2*r*cos[(i-j)%4]+r*r) for i in labels for j in labels)/n**2
   for L in range(1,5):
    delta=max([F(0)]+[sum(cos[(m*(i-j))%4] for i in labels for j in labels)/F(n*n) for m in range(1,L)])
    rhs=(1-delta)*(1+r**L)/(1-r**L)+delta*(1+r)/(1-r)
    assert P<=rhs
    cnt+=1
print("Poisson derivative and finite positive pair-energy bounds",cnt)
# Independent rational majorants for anisotropic trace-norm constants.
# Shell M=max(|kq|,|kp|): K<=M, K>=M/2 and shell count 8M.
b=F(1,1000);q=1/(1+b/4)
A=8*q*(1+q)/(1-q)**3
q2=1/(1+2*b);B=((1+q2)/(1-q2))**2
assert A<13824/b**3 and B<4/b**2
assert 20*A*B<10**22
assert 1/(1+b/2)+F(1,10**56)<F(7999,8000)
assert F(174,1000)*F(2415,1000)<F(421,1000)
assert F(209,174)<2
for m in (1,2,3,10,100,1000):
 t=F(7999,8000);assert m*t**(m-1)<=sum(t**j for j in range(m))<=8000
print("exact rational Fourier-shell bounds, perturbation and residual constants PASS")
