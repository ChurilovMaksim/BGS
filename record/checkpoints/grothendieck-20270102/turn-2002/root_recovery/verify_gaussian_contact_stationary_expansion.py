import json, math, functools, itertools
import numpy as np
from numpy.polynomial.legendre import leggauss
rng=np.random.default_rng(20270102)
# Polynomial helpers, exponent counts finite; Gaussian moments via Wick recurrence.
def pmul(A,B):
 C={}
 for a,x in A.items():
  for b,y in B.items():
   c=(a[0]+b[0],a[1]+b[1]); C[c]=C.get(c,0)+x*y
 return C
def padd(A,B):
 C=A.copy()
 for a,x in B.items(): C[a]=C.get(a,0)+x
 return C
def moments(K):
 V=np.linalg.inv(K)
 # diagonal determinant branch equals actual product of square roots of eigenvalues
 # for these real-positive Hermitian part matrices; use direct determinant principal,
 # tested signature(1,1) and near diagonal branch.
 base=2*math.pi/np.sqrt(np.linalg.det(K))
 @functools.lru_cache(None)
 def rel(a,b):
  if a<0 or b<0:return 0j
  if a+b==0:return 1+0j
  if (a+b)%2:return 0j
  if a: return (a-1)*V[0,0]*rel(a-2,b)+b*V[0,1]*rel(a-1,b-1)
  return (b-1)*V[1,1]*rel(0,b-2)
 return lambda a,b:base*rel(a,b)
points,weights=leggauss(210); r=.95; x=(r*points)[:,None]; y=(r*points)[None,:]; W=r*r*weights[:,None]*weights[None,:]
cases=0; mon_cases=0; max_mom_error=0.; worst_ratio=0.; max_error_q6=0.; improvements=0
for rep in range(8):
 H=np.array([[1.1+.4*rng.random(),.03*rng.normal()],[0.,-.8-.4*rng.random()]]); H[1,0]=H[0,1]
 Q=np.array([[1.6+.3*rng.random(),.1*rng.normal()],[0.,1.4+.3*rng.random()]]);Q[1,0]=Q[0,1]
 c1,c2,c3=.025*rng.normal(size=3)
 A={(0,0):1+.02j,(1,0):.15,(0,1):-.12j,(2,0):.11,(1,1):-.07j}
 phi3={(3,0):c1,(2,1):c2,(1,2):c3}; psi3={(3,0):.018,(0,3):-.02}
 for N in (60,120,240,480):
  L=N**.9;K=L*Q-1j*N*H; M=moments(K)
  qq=K[0,0]*x*x+2*K[0,1]*x*y+K[1,1]*y*y
  G=np.exp(-qq/2)
  for a,b in [(0,0),(2,0),(1,1),(0,2),(4,0),(2,2),(3,1),(0,4),(1,0)]:
   actual=np.sum(W*G*x**a*y**b); err=abs(actual-M(a,b))
   # finite cube truncation is exponentially small for N>=60; absolute check.
   if err>3e-10: raise ArithmeticError(('Gaussian moment',rep,N,a,b,err))
   max_mom_error=max(max_mom_error,float(err));mon_cases+=1
  R={a:1j*N*v for a,v in phi3.items()};R=padd(R,{a:-L*v for a,v in psi3.items()})
  Rxy=sum(v*x**a*y**b for (a,b),v in R.items()); Axy=sum(v*x**a*y**b for (a,b),v in A.items())
  actual=np.sum(W*G*Axy*np.exp(Rxy)); P={(0,0):1.}; total=P.copy();errs=[]
  for q in range(0,7):
   if q:
    P={a:v/q for a,v in pmul(P,R).items()};total=padd(total,P)
   if q in (0,2,4,6):
    p=pmul(A,total); pred=sum(v*M(a,b) for (a,b),v in p.items());errs.append(abs(actual-pred))
  if errs[-1]>3e-10:raise ArithmeticError(('stationary',rep,N,errs))
  if errs[-1]<errs[0]: improvements+=1
  max_error_q6=max(max_error_q6,float(errs[-1]));worst_ratio=max(worst_ratio,float(errs[-1]/max(errs[0],1e-300)));cases+=1
print(json.dumps(dict(complex_Gaussian_moment_controls=mon_cases,stationary_polynomial_controls=cases,improved_over_degree_zero=improvements,max_moment_error=max_mom_error,max_q6_error=max_error_q6,max_q6_over_q0=worst_ratio),sort_keys=True,indent=2))
