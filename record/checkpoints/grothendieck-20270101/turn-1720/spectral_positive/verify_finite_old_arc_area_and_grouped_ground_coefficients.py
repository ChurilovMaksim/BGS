#!/usr/bin/env python3
from fractions import Fraction as F
import random,json,math
from pathlib import Path
rng=random.Random(9202)
out={'status':'PASS','finite_rectangle':0,'monotone_finite_derivative':0,'ground_ratio_coefficient':0,'uniform_ground_norm':0,'period_product':0}
# Nonconstant q(u,s)=1+c*u*s, exact preserved by diagonal branch.
for _ in range(600):
 d=rng.randint(1,12);lam=5**d
 u=F(rng.randint(1,9),100);s=F(rng.randint(1,9),100);c=F(rng.randint(-3,3),5)
 def A(a,b):return a*b+c*a*a*b*b/4
 fi=u/lam;g=s/lam
 assert A(u,g)==A(fi,s)
 phase=A(u,s)-A(u,g)
 assert phase==A(u,s)-A(fi,s)
 out['finite_rectangle']+=1
 der=u-fi+c*s*(u*u-fi*fi)/2
 assert der==u*(1-F(1,lam))+c*u*u*s*(1-F(1,lam*lam))/2
 assert F(1,2)*u<der<2*u
 out['monotone_finite_derivative']+=1
# Exact scalar ground / small transverse eigenvalue formal ratio.
def polys(eigs,J):
 P=[{0:F(1)}]+[{} for _ in range(J)]
 for y in eigs:
  nxt=[{} for _ in P]
  for j in range(J+1):
   for r in range(j+1):
    for a,v in P[j-r].items():
     nxt[j][a]=nxt[j].get(a,F(0))+v*y**r
     if r:nxt[j][a+1]=nxt[j].get(a+1,F(0))-v*y**r
  P=nxt
 return P
def add(A,B,c=F(1)):
 C=A.copy()
 for k,v in B.items():C[k]=C.get(k,F(0))+c*v
 return {k:v for k,v in C.items() if v}
for _ in range(30):
 d=rng.randint(1,5);J=24
 # Normalize alpha=1, beta/alpha transverse ≤.175^d.
 q=F(1,7)**d;trans=[q,F(1,9)**d]
 P=polys([F(1)]+trans,J);H=polys(trans,J)
 pref={}
 for j in range(1,J+1):
  pref=add(pref,H[j-1])
  sh={a+1:v for a,v in pref.items()}
  expected=add(add(H[j],pref),sh,-1)
  assert {a:v for a,v in P[j].items() if v}==expected
  assert sum(abs(v) for v in expected.values())<10
  R=F(11,10)
  assert sum(abs(v)*R**(a*d) for a,v in expected.items())<10*R**d
  out['ground_ratio_coefficient']+=1;out['uniform_ground_norm']+=1
# Toy distinct-name count <=2^d; smallest period multiset maximizes adverse small product.
periods=[]
for d in range(1,16):periods.extend([d]*(2**d))
for k in (50,100,500,1000,10000,50000):
 ds=periods[:k];q=int(math.log(k)/(2*math.log(2)))
 assert sum(d<=q for d in ds)<=2*math.sqrt(k)
 assert sum(d>q for d in ds)>=k-2*math.sqrt(k)
 assert sum(math.log(d) for d in ds)>=(k-2*math.sqrt(k))*math.log(max(q,1))
 out['period_product']+=1
out['scope']='finite local area algebra, exact ground/transverse coefficient and count controls; not native branch proof'
Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out))
