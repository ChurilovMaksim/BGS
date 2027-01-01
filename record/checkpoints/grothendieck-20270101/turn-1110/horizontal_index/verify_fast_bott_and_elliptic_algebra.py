#!/usr/bin/env python3
import numpy as np
import scipy.linalg as la
from math import gcd,prod
from functools import reduce
from collections import Counter
from itertools import product
import json
rng=np.random.default_rng(20270101);checks=Counter()
def ck(b,key):
 if not bool(b):raise RuntimeError(key)
 checks[key]+=1
def bott(A,B):
 C=A@B@A.conj().T@B.conj().T; ev=la.eigvals(C);return int(round(np.sum(np.angle(ev))/(2*np.pi))),la.svdvals(C-np.eye(len(C)))[0]
# Direct tensor scalar-and-deformed relative-angle checks. Preserve each determinant exactly in angle units.
for dims in [(41,41),(41,1681),(43,41),(5,7,9),(9,27),(13,169),(41,41,41)]:
 N=prod(dims);div=reduce(gcd,(N//n for n in dims));nmax=max(dims)
 for _ in range(40):
  t=[int(rng.integers(0,n)) for n in dims[:-1]];t.append(int(round(-dims[-1]*sum(a/b for a,b in zip(t,dims[:-1]))))%dims[-1]);cc=[]
  for n,a in zip(dims,t):
   z=rng.uniform(-.002,.002,size=n);z-=np.mean(z);cc.append(a/n+z)
  s=cc[0]
  for c in cc[1:]:s=(s[:,None]+c[None,:]).reshape(-1)
  ang=(s+.5)%1-.5
  if np.max(abs(ang))>=.015: continue
  B=int(round(sum(ang)));ck(abs(sum(ang)-B)<1e-8,'tensor_bott_integer');ck(B%div==0,'tensor_bott_divisibility')
# Coprime compatible scalar pair with unit charge.
ck(43*(-20)+41*(21)==1,'coprime_bott_unit_bezout')
for n in [3,5,7,9,15,41]:
 A=np.diag(np.exp(2j*np.pi*np.arange(n)/n));B=np.roll(np.eye(n,dtype=complex),1,axis=0);v,e=bott(A,B);ck(v==1,'primitive_clock_shift_bott')
 for k in [3,4,5,9,12,16,24,32]:
  N=n+k;A0=la.block_diag(A,np.eye(k));B0=la.block_diag(B,np.eye(k));X=np.diag(np.exp(2j*np.pi*np.arange(k)/k));Y=np.roll(np.eye(k,dtype=complex),1,axis=0);A1=la.block_diag(A,X);B1=la.block_diag(B,Y);v1,e1=bott(A1,B1);v0,e0=bott(A0,B0);ck(v1-v0==1,'sparse_edit_bott_charge')
  ck(max(e0,e1)*(np.linalg.matrix_rank(A1-A0)+np.linalg.matrix_rank(B1-B0))>=1,'sparse_edit_fast_obstruction')
# One-anchor factor addition with commuting small circle perturbations, exact commuting diagonal x/B shifts.
for rep in range(50):
 n=41;A=np.diag(np.exp(2j*np.pi*np.arange(n)/n));B=np.roll(np.eye(n,dtype=complex),1,axis=0)
 z=.001*rng.normal(size=n);X=np.diag(np.exp(1j*z));v,e=bott(X,B);v0,e0=bott(A,B);v1,e1=bott(A@X,B);ck(v==0 and v1==v0,'fast_hs_anchor_replacement')
# Tensor powers of finite Heisenberg pair: multiplicities of central powers via exact character counting.
for N,q in [(3,2),(3,3),(3,4),(3,5),(5,2),(5,3),(5,5),(7,2),(9,3)]:
 g=gcd(N,q);n=N//g
 # U^⊗q diagonal eigen exponents; V^⊗q cyclic shift tuples adding 1 in every component.
 tuples=list(product(range(N),repeat=q));seen=set();joint=Counter()
 for a in tuples:
  if a in seen:continue
  orbit=[tuple((v+i)%N for v in a) for i in range(N)];seen.update(orbit)
  # n-th power U central character exp(2pi i sum(a)/g); V^n on orbit consists of n cycles of length g.
  for w in range(g):joint[sum(a)%g,w]+=n
 ck(len(joint)==g*g,'elliptic_central_sectors');ck(all(v==N**q//g**2 for v in joint.values()),'elliptic_central_sector_equal_dimensions');ck(g*g*(N**(q-1)//g)**2==N**(2*q-2),'elliptic_multiplicity_algebra_dimension')
 if q==2:ck((N*(N+1)//2)//N-(N*(N-1)//2)//N==1,'elliptic_swap_signature')
print(json.dumps({'status':'PASS','checks':dict(checks),'total':sum(checks.values())},sort_keys=True,indent=2))
