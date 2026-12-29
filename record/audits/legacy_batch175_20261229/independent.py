"""Independent exact finite controls. No root asymptotics/native gap are inferred."""
from fractions import Fraction as F
from itertools import product
from math import prod
checks=0
def ck(x):
 global checks
 if not x: raise RuntimeError('guard failed')
 checks+=1
def newton(d,a,lam,early=None):
 N=2*d+1;c=[F(0)]*(N+1);c[0]=1;c[d]=-a;c[d+1]=lam*a;c[N]=-lam
 for j,v in (early or {}).items():c[j]=v;c[N-j]=-lam*v
 p=[F(0)]*(7*N//4+1)
 for m in range(1,len(p)):
  p[m]=-(m*c[m] if m<=N else 0)-sum(c[j]*p[m-j] for j in range(1,min(N,m-1)+1))
 return p
def V(p,N):
 return sum(16*max(0,1-4*abs(F(m,N)-F(3,2)))**2*(p[m]/N)**2 for m in range(1,len(p)))
def formula(N,a):
 return 8*(1-F(6,N))**2*(1+F(1,N*N))*a**6+8*(1-F(2,N))**2*(9+F(1,N*N))*a*a*(1-a*a)**2
for d in range(4,32):
 N=2*d+1
 for a,lam in product([F(-3,2),F(-9,10),F(-1,3),F(0),F(1,8),F(1,3),F(9,10),F(1),F(2)],[-1,1]):
  p=newton(d,a,lam)
  ck(all(x==0 for x in p[1:d]))
  ck(V(p,N)==formula(N,a))
  ck(all(p[m]==0 for m in range(1,len(p)) if 5*N<4*m<7*N and m not in range(3*d,3*d+4)))
  ck(p[3*d]/(3*d)==a**3/3)
  ck(p[3*d+1]/(3*d+1)==lam*a*(1-a*a))
  ck(p[3*d+2]/(3*d+2)==-a*(1-a*a))
  ck(p[3*d+3]/(3*d+3)==-lam*a**3/3)
  # Algebraic comparison does not require Q0 roots to lie on the circle.
  e=F(1,10**9);q=newton(d,a,lam,{1:e/2,d-1:-e/2})
  ck(abs(V(q,N)-formula(N,a))<=49*(132*1600*e+(1600*e)**2))
 ck(formula(N,F(1,3))>F(8,3))
 ck(all(formula(N,F(i,300))<formula(N,F(i+1,300)) for i in range(100)))
for N in range(41,1000,2):
 ck(8*(1-F(6,N))**2*F(9,10)**6>F(151,50))
 ck(F(N, (N-1)//2)*(1+F(1,10**9))<3)
ck(F(1,10)-160*F(1,10**9)>F(9,100))
# At d=3 quartic clock lies in band: degree cutoff is essential.
ck(5*7<4*12<7*7)
# Mask Boolean selectors with history-dependent predicates and phase.
for B in range(1,7):
 masks=list(product((0,1),repeat=B))
 coeff=[[0]*3 for _ in masks]; independent=[[0]*3 for _ in masks]
 for labels in product((0,1,2),repeat=B):
  register=0;phase=1;success=[]
  for j,l in enumerate(labels):
   ok=(l==register)
   success.append(int(ok));phase*=(-1)**(l+j)
   register=(register+l+j)%3
  true=tuple(1-s for s in success)
  independent[masks.index(true)][register]+=phase
  for i,mask in enumerate(masks):
   w=prod((1-s if f else s) for s,f in zip(success,mask))
   ck(w==int(mask==true))
   coeff[i][register]+=phase*w
 ck(coeff==independent)
 # Finite multi-affine Parseval exactly on Rademacher vertices.
 rho=[F(j+1,4*(B+1)) for j in range(B)]
 cweights=[prod(r for r,f in zip(rho,mask) if f) for mask in masks]
 expected=sum(sum(x*x for x in v)*r*r for v,r in zip(coeff,cweights))
 obs=F(0)
 for signs in product((-1,1),repeat=B):
  v=[sum(c[u]*r*prod(s for s,f in zip(signs,m) if f) for c,r,m in zip(coeff,cweights,masks)) for u in range(3)]
  obs+=sum(x*x for x in v)/F(2**B)
 ck(obs==expected)
 ck(sum(cweights)==prod(1+r for r in rho))
 ck(sum(r*r for r in cweights)==prod(1+r*r for r in rho))
 for theta in [F(1,2),F(1,10),F(1,100),F(1,1000)]:
  allowed=[r for r in cweights if r>=theta]
  ck(theta**3*sum(r**-2 for r in allowed)<=sum(cweights))
  ck(theta**3*sum(r**-1 for r in allowed)<=sum(r*r for r in cweights))
 # per-mask different Fourier coset tests; parity characters on Z/2.
 for a,b in product(range(-2,3),repeat=2):
  for target in (0,1):
   chi0=a+b;chi1=a-b
   ck((chi0+(-1)**target*chi1)/F(2)==(a,b)[target])
for h in range(1,1001):
 l=F(h,1000);r=l/4
 ck(1-l+r*(2-l)<=1-l/2)
 ck(r*r<=l/16)
print(f'PASS {checks} independent exact finite controls: Newton clocks / near-flat error / mask predicates / Parseval / weighted cost / Fourier and negative boundary')
