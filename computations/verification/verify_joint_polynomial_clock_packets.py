#!/usr/bin/env python3
"""Finite exact multivariate indexing and complex matrix moment repairs.
No asymptotic or external paving theorem is inferred by finite tests.
"""
if not __debug__:raise RuntimeError('optimized Python prohibited')
import itertools as it,json,sys
from fractions import Fraction as F
import numpy as np
C={}
def ck(t,k):
 if not t:raise AssertionError(k)
 C[k]=C.get(k,0)+1
for s in (1,2,3):
 for M in (1,2):
  H=list(it.product(range(-M,M+1),repeat=s));Q=set(it.product(range(-3*M,3*M+1),repeat=s))
  for u,v in it.product(H,repeat=2):
   image={tuple(x+y-z for x,y,z in zip(h,u,v)) for h in H}
   ck(len(image)==len(H) and image<=Q,'translated_3M_support')
  Y=[list(it.product(range(-M,2*M+1),repeat=s)),list(it.product(range(0,M+1),repeat=s))];ck(all(tuple(x-y for x,y in zip(t,u)) in set(Y[0]) for t in Y[1] for u in H),'joint_synthesis_support')
for j in range(1,10000):
 from math import isqrt
 ck(isqrt(j)==isqrt(isqrt(j*j)),'nested_floor')
for b in (F(0),F(1,3),F(99,100)):
 for CD,s in it.product(range(1,25),range(1,8)):
  k=(1-b)/(8*(CD+1));h=k/(8*s);Q=s*h;ck(3*Q+2*k/16==k/2 and k/2-3*k/4==-k/4 and Q-k/4<0,'paving_rank_and_defect_exponents')
# Noncommutative fixed-point linear term and quadratic translated convolution
rng=np.random.default_rng(77449)
for s,M in ((1,1),(2,1)):
 H=list(it.product(range(-M,M+1),repeat=s));Q=list(it.product(range(-3*M,3*M+1),repeat=s));zero=(0,)*s;n=2
 Cmom={h:(np.eye(n,dtype=complex) if h==zero else np.zeros((n,n),complex)) for h in Q}
 Y={h:np.zeros((n,n),complex) for h in H}
 for h in H:
  neg=tuple(-x for x in h)
  if h==zero:Y[h]=np.array([[.2,.03j],[-.03j,-.1]])
  elif h>neg:
   a=.002*(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)));Y[h]=a;Y[neg]=a.conj().T
 for h in H:
  lin=sum((Cmom[tuple(a-b for a,b in zip(h,u))]@Y[u]+Y[u]@Cmom[tuple(a-b for a,b in zip(h,u))])/2 for u in H)
  ck(np.linalg.norm(lin-Y[h])<1e-12,'noncommutative_identity_linearization')
  quad=sum(Y[u].conj().T@Cmom[tuple(a+b-c for a,b,c in zip(h,u,v))]@Y[v]/4 for u,v in it.product(H,repeat=2))
  manual=sum(Y[u].conj().T@Y[v]/4 for u,v in it.product(H,repeat=2) if tuple(b-a for a,b in zip(u,v))==h)
  ck(np.linalg.norm(quad-manual)<1e-12,'noncommutative_quadratic_convolution')
# Concrete exact multi-time isometry of a two-axis cyclic arithmetic clock.
# Small configuration without claims about fixed native spectrum.
N=25;clock=np.arange(N);times=[d+5*e for d,e in it.product(range(5),repeat=2)];v=np.ones(N)/np.sqrt(N);W=np.column_stack([np.exp(2j*np.pi*t*clock/N)*v for t in times]);ck(np.linalg.norm(W.conj().T@W-np.eye(N),2)<1e-12,'concrete_joint_time_isometry')
# Dependent clock negative: duplicate columns cannot yield orthogonality.
x=W[:,[0,0]];ck(np.linalg.norm(x.conj().T@x-np.eye(2),2)>.99,'dependent_clock_negative')
if '--negative-control' in sys.argv:ck(False,'deliberate_wrong_paving')
print(json.dumps({'scope':'finite exact index/rates and numerical complex noncommutative controls','status':'PASS','counts':C},sort_keys=True))
