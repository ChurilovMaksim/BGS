#!/usr/bin/env python3
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from itertools import product
from functools import lru_cache
from fractions import Fraction as F
import numpy as np
import math,json
rng=np.random.default_rng(4117003)
def part(n,m=None):
 if n==0:yield ();return
 for a in range(min(n,m or n),0,-1):
  for b in part(n-a,a):yield (a,)+b
@lru_cache(None)
def tr(a):return tuple(sum(s>=i for s in a) for i in range(1,max(a,default=0)+1))
def transmin(a):return tuple(t-1 for t in a if t>1)
@lru_cache(None)
def hor(a):
 return tuple(tuple(i for i in b if i) for b in product(*[range(a[i+1] if i+1<len(a) else 0,a[i]+1) for i in range(len(a))]))
ps=[list(part(n)) for n in range(14)]
def det(M):
 n=len(M);s=F(1)
 for i in range(n):
  piv=next((k for k in range(i,n) if M[k][i]),None)
  if piv is None:return F(0)
  if piv!=i:M[i],M[piv]=M[piv],M[i];s=-s
  v=M[i][i];s*=v
  for k in range(i+1,n):
   f=M[k][i]/v
   for j in range(i+1,n):M[k][j]-=f*M[i][j]
 return s
checks=neg=wv=joint=0
for trial in range(5):
 P=[None,*map(F,map(int,rng.integers(-4,6,size=26)))];V=[None,*map(F,map(int,rng.integers(-5,5,size=26)))]
 if trial==4:
  z=[F(1,2),F(2,3),F(3,5),F(7,5),F(4,3),F(8,3),F(13,5)];P=[None,*[sum(x**j for x in z) for j in range(1,27)]];V=[None,*[sum(x**(-j) for x in z) for j in range(1,27)]]
 def H(p,sg):
  h=[F(1)]
  for i in range(1,27):h.append(sum(((-1)**(j-1) if sg else 1)*p[j]*h[i-j] for j in range(1,i+1))/i)
  return h
 hp,hq,ep=H(P,False),H(V,False),H(P,True)
 @lru_cache(None)
 def sk(a,b,flag):
  if len(b)>len(a) or any(t>s for s,t in zip(a,b)):return F(0)
  h=hp if not flag else hq
  return det([[h[k] if (k:=a[i]-(b[j] if j<len(b) else 0)+j-i)>=0 else F(0) for j in range(len(a))] for i in range(len(a))])
 @lru_cache(None)
 def R(a,b):
  return sum((-1)**k*sum(sk(a,s,0)*sk(b,tr(s),1) for s in ps[k]) for k in range(min(sum(a),sum(b))+1))
 for d in range(1,10):
  for i in range(1,d+1):
   for a,b in product(ps[i],ps[d-i]):
    l=len(a);base=transmin(a);v=0;wrong=0
    for A,B in product(hor(base),hor(b)):
     u=sum(base)-sum(A);s=sum(b)-sum(B);k=l+u-s
     if k>=0:v+=(-1)**(u+s)*ep[k]*R(A,B)
     if not s:wrong+=(-1)**u*ep[l+u]*R(A,B)
    assert v==R(a,b);checks+=1;neg+=int(v!=wrong)
    if trial==4 and len(a)+len(b)<=len(z) and (d<=5 or (sum(a)+len(a)+len(b))%5==1):
     n=len(z);w=list(a)+[0]*(n-len(a)-len(b))+[-u for u in b[::-1]];num=det([[x**(n-1-i+w[i]) for i in range(n)] for x in z]);den=det([[x**(n-1-i) for i in range(n)] for x in z])
     assert num==v*den;wv+=1
# Exact integral Casimir centered variance and three height bounds over all sampled finite shapes, incl. long thin cols.
C=0;probes=[]
for N in [5,7,9,15,31,41,97]:
 for _ in range(65):
  l1=int(rng.integers(0,(N-1)//2+1));l2=int(rng.integers(0,(N-1)//2+1))
  a=sorted(map(int,rng.integers(1,10,l1)),reverse=True);b=sorted(map(int,rng.integers(1,11,l2)),reverse=True)
  dd=sum(a)+sum(b);bb=F(sum(a)-sum(b),N);w=a+[0]*(N-l1-l2)+[-u for u in b[::-1]];l=max(l1,l2)
  for m in [-4,0,3]:
   cas=F(sum((v+m)**2+(N-1-2*i)*(v+m) for i,v in enumerate(w)),N);bd=(m+bb)**2+F(dd*dd,N*N)+max(F(dd,2),dd-F(dd*dd,N),dd*(1-F(l,N)))
   assert cas>=bd;C+=1
# Uniform M-cap at and just past the analytic radius across 100,000-dimensional range, with a saturating abstract envelope.
for a in [1.32,1.5,2.,3.8]:
 for N in [401,1301,10007,65537,200003]:
  t=2*np.log(a);ln=np.log(N);J=int(np.log(N)/np.log(a));j=np.arange(1,max(200,J*4));p=np.minimum(N,np.exp(np.minimum(np.log(a)*j,65)))
  def logM(r):
   w=r**j;return -np.log1p(-w*w).sum()+(2*w*p*p/(j*(1+w))).sum()
  if a**-2*np.exp(2/ln)>=1:continue
  A=logM(a**-1)*ln/N;B=logM(a**-2*np.exp(2/ln))/(1+np.log(ln))
  assert A<55 and B<2e4
  probes.append(dict(a=a,N=N,scaled_macroscopic_diagonal=float('%.7g'%A),scaled_tilted_diagonal=float('%.7g'%B)))
# Determinant repair changes a whole mixed character by the homogeneous total charge, not by arbitrary phases.
for N in [5,9,21,41]:
 for _ in range(16):
  y=np.exp(2j*np.pi*(np.arange(N)+rng.uniform(-.24,.24,N))/N)
  z=np.exp(2j*np.pi*rng.random());phase=(np.angle(z)-np.angle(np.prod(y)))/N;v=y*np.exp(1j*phase)
  assert abs(np.prod(v)-z)<5e-14 and abs(phase)<=2*np.pi/N+1e-14
  for a,b in [((1,),()),((2,),(1,)),((2,1),(1,1)),((2,1),(2,1))]:
   if len(a)+len(b)>N:continue
   w=np.array([*a,*(0 for k in range(N-len(a)-len(b))),*(-k for k in b[::-1])]);r=np.arange(N)[::-1]
   def val(u):return np.linalg.det(u[:,None]**(r+w))/np.linalg.det(u[:,None]**r)
   assert abs(val(v)-val(y)*np.exp(1j*(sum(a)-sum(b))*phase))<5e-12;joint+=1
print(json.dumps(dict(exact_rational_mixed_Bernstein_column_recursions=checks,wrong_missing_second_alphabet_rejected=neg,
exact_Weyl_outputs_at_invertible_rational_diagonal_GL_specializations=wv,exact_three_region_Casimir_and_median_variance_checks=C,
determinant_repaired_charge_covariance=joint,analytic_cap_numeric_scales=probes),sort_keys=True,indent=2))
