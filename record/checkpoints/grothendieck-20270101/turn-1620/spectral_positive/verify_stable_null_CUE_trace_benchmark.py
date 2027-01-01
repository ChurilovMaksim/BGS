#!/usr/bin/env python3
import json,itertools,math
from functools import lru_cache
from fractions import Fraction as Q
from pathlib import Path
import numpy as np
from scipy.integrate import quad

def cumul(N,ns):
 val=Q(0);n=len(ns)
 for m in range(1,n+1):
  for labels in itertools.product(range(m),repeat=n):
   if len(set(labels))!=m:continue
   u=[0]
   for j in range(m):u.append(u[-1]+sum(ns[i] for i in range(n) if labels[i]==j))
   tr=max(0,N-(max(u)-min(u))) if u[-1]==0 else 0
   val+=Q((-1)**(m-1),m)*tr
 return val

@lru_cache(None)
def partitions(n,largest):
 if n==0:return ((),)
 return tuple((i,)+p for i in range(min(n,largest),1-1,-1) for p in partitions(n-i,i))

@lru_cache(None)
def char_two(lam,a,b):
 # Independent Frobenius alternant coefficient [x^(lambda+delta)] Delta(x) p_a p_b.
 L=len(lam);target=[lam[i]+L-1-i for i in range(L)];ans=0
 for i in range(L):
  for j in range(L):
   v=target.copy();v[i]-=a;v[j]-=b
   if sorted(v)!=list(range(L)):continue
   inv=sum(v[k]<v[l] for k in range(L) for l in range(k+1,L))
   ans+=(-1)**inv
 return ans

ordered=0;schur=0
for N in (3,4,5,7,9,12):
 for p in range(N+2,2*N):
  for a in range(1,p-N):
   if not p-a>N:continue
   for b in range(1,p-N):
    if not p-b>N:continue
    expected=-max(0,N-p+a+b)
    got=cumul(N,[a,p-a,-b,-(p-b)])
    assert got==expected,(N,p,a,b,got,expected);ordered+=1
    if N<=7 or (N==9 and p<=15):
     h=sum(char_two(l,a,p-a)*char_two(l,b,p-b) for l in partitions(p,p) if len(l)<=N)
     assert h==(a*N if a==b else 0)+expected,(N,p,a,b,h,expected)
     schur+=1
# Exact Riemann finite expectation formula, compare smooth analytic integral.
def w(t):return 16*max(1-4*abs(t-1.5),0)**2
I0,I1=.42,.45
T0,T1=1.73,1.75
limit=-quad(lambda t:w(t)*quad(lambda x:quad(lambda y:(x+y+1-t)/((t-x)*(t-y)),I0,I1,epsabs=1e-14)[0],I0,I1,epsabs=1e-14)[0],T0,T1,epsabs=1e-14)[0]
assert limit<0
seq=[]
for N in (1001,4001,12001):
 a=np.arange(math.ceil(I0*N),math.floor(I1*N)+1,dtype=float);pvals=range(math.ceil(T0*N),math.floor(T1*N)+1)
 # all numerator positive here, separate sums to avoid giant matrices.
 val=0.
 for p in pvals:
  A=np.sum(1/(p-a));B=np.sum(a/(p-a));val-=w(p/N)*(2*A*B+(N-p)*A*A)/N**2
 seq.append({'N':N,'finite_CUE_reference':val,'relative_error':abs(val/limit-1)})
out={'status':'PASS','ordered_partition_cumulant_controls':ordered,'independent_Schur_character_controls':schur,'negative_limit':limit,'finite_Riemann':seq,'scope':'Haar trace benchmark with D_d=1/d, not native phase or weak Sine law'}
Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out))
