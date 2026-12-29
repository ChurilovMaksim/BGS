"""Independent exact Laurent constant terms for fusing charges in C_beta_E; supplementary noninteger-beta exterior of size one."""
from fractions import Fraction as Q
from math import comb,factorial,prod
from itertools import combinations, product
from functools import lru_cache
import json
from collections import Counter
C=Counter()
def ck(key,t):
 if not t: raise ArithmeticError(key)
 C[key]+=1
def cf(a,j):
 if abs(j)>a:return 0
 return (-1 if j%2 else 1)*comb(2*a,a+j)
@lru_cache(None)
def CT(aa,l):
 m=len(aa); es=list(combinations(range(m),2));v=0
 for h in product(range(-l,l+1),repeat=len(es)):
  d=[0]*m;c=1
  for (i,j),q in zip(es,h):d[i]+=q;d[j]-=q;c*=cf(l,q)
  v+=c*prod(cf(a,j) for a,j in zip(aa,d))
 return v
for l in (1,2,3):
 for k in (3,4,5,7):
  for m in ((1,2,3,4) if l==1 else (1,2,3)):
   a=l*k;Z=CT((a,)*m,l); mass=prod(Q(factorial(l*(j+2*k))*factorial(l*(j+1)),factorial(l*(j+k))**2*factorial(l)) for j in range(m));ck('Morris CT exact normalizer',Z==mass)
   M=4*m*Q(CT((a-1,)+(a,)*(m-1),l),Z)
   M2=16*m*Q(CT((a-2,)+(a,)*(m-1),l),Z)
   if m>1: M2+=16*m*(m-1)*Q(CT((a-1,)*2+(a,)*(m-2),l),Z)
   ref=Q(2*l*k*m*(m+2*k),(2*k+1)*(2*l*k-1));ck('true Fourier CT of fused susceptibility',M==ref)
   ck('positive variance and inverse Hessian upper',0<=M2-M*M<=Q(2,l*k)*M2)
   ck('self-consistent solved variance bound',M2-M*M<=Q(2,l*k-2)*M*M)
for l in (Q(1,7),Q(1,2),Q(3,5),Q(7,3),Q(11,2)):
 for k in (20,21,32,55):
  a=l*k;m=1;M=2*a/(2*a-1);M2=M*(2*a-2)/(2*a-3)
  ck('noninteger beta environment size one',M==2*l*k*m*(m+2*k)/((2*k+1)*(2*l*k-1)))
  ck('noninteger beta inverse Hessian',0<=M2-M*M<=2*M*M/(l*k-2))
for n in range(3,14):
 for k in range(2,n+1):
  a=Q(k,n);env=(1-a*a)/4;chord=a*a/6
  ck('finite screening/chord and Jacobi constants',env+chord==Q(1,4)-a*a/12 and (env+chord)/8==Q(1,32)-a*a/96)
print(json.dumps(dict(C),sort_keys=True))
