#!/usr/bin/env python3
"""Independent exact finite matrix inner Dirichlet and Fejer tests."""
if not __debug__:
 raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as Q
import numpy as np
from itertools import product
import math,json
from math import sqrt
rng=np.random.default_rng(59)
cnt=dict(hardy_coefficient_orthogonality=0,dirichlet_coefficient_orthogonality=0,degree_clock=0,stationary_loewner=0,rank_bound=0)
def eye(n):return np.array([[Q(int(i==j))for j in range(n)]for i in range(n)],dtype=object)
def con(a,b):
 n=a[0].shape[0];o=[np.zeros((n,n),dtype=object)for _ in range(len(a)+len(b)-1)]
 for i,x in enumerate(a):
  for j,y in enumerate(b):o[i+j]+=x@y
 return o
def dot(x,y):return sum(x[i,j]*y[i,j]for i in range(x.shape[0])for j in range(x.shape[1]))
for n in (2,3,4):
 for tr in range(5):
  Id=eye(n);d=n
  phi=[np.zeros_like(Id),Id.copy()]
  for p in range(3):
   v=[Q(int(rng.integers(-4,5)))for _ in range(n)]
   if not any(v):v[0]=Q(1)
   den=sum(x*x for x in v);P=np.array([[a*b/den for b in v]for a in v],dtype=object)
   assert np.array_equal(P@P,P)
   phi=con(phi,[Id-P,P]);d+=1
  # Noncommuting rank-one factors; choose a different final signed reversal.
  U=np.array([[Q((-1)**i if j==n-1-i else 0)for j in range(n)]for i in range(n)],dtype=object)
  phi=[x@U for x in phi]
  powers={1:phi}
  for k in range(2,6):powers[k]=con(powers[k-1],phi)
  for k,l in product(range(1,6),repeat=2):
   D0=sum(dot(x,y)for x,y in zip(powers[k],powers[l]));D1=sum(m*dot(x,y)for m,(x,y)in enumerate(zip(powers[k],powers[l])))
   assert D0==(n if k==l else 0);cnt['hardy_coefficient_orthogonality']+=1
   assert D1==(k*d if k==l else 0);cnt['dirichlet_coefficient_orthogonality']+=1
   if k==l:
    assert Q(D1,D0)==Q(k*d,n);cnt['degree_clock']+=1
for n in (5,9,13,41):
 for tr in range(6):
  F,_=np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))
  eig=np.exp(1j*rng.uniform(-np.pi,np.pi,size=n))
  M=np.abs(F)**2;J=np.ones((n,n))/n;B=M@M.T-J
  for T in (1,2,4,8):
   # T times Fejer stationary-compression bound on the centered space.
   H=np.zeros((n,n))
   for j in range(1,T):
    A=np.abs((F*eig**j)@F.conj().T)**2-J
    H+=(1-j/T)*(A+A.T)
   upper=(np.eye(n)-J+H)/T
   assert min(np.linalg.eigvalsh(upper-B))>-1e-10
   cnt['stationary_loewner']+=1
   beta=np.linalg.eigvalsh(B)[::-1][:-1]
   for k,b in enumerate(beta,1):
    assert b<=1/T+np.linalg.norm(H,'fro')/(T*sqrt(k))+1e-10
    cnt['rank_bound']+=1
print(json.dumps(dict(counts=cnt,scope='independent exact noncommuting finite inner polynomial echoes and deterministic Fejer upper-bound diagnostics only',status='PASS'),sort_keys=True))
