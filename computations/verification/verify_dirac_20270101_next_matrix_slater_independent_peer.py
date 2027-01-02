#!/usr/bin/env python3
"""Independent finite tests for matrix gas inverse and colored Slater closure."""
if not __debug__:
 raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
import os
for k in ('OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','OMP_NUM_THREADS'):os.environ[k]='1'
import numpy as np
from itertools import product
from fractions import Fraction as Q
from math import floor,prod,sqrt
import json
rng=np.random.default_rng(59)
cnt=dict(layer_cake=0,purification=0,frobenius_square_root=0,tail_factorization=0,mixed_carrier_cycles=0,hidden_singular_dust=0,step_grid_count=0)
def unitary(n):
 U,r=np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))
 return U
def matrix(vals):
 U=unitary(len(vals));return (U*np.array(vals))@U.conj().T
def psqrt(X):
 l,V=np.linalg.eigh(X);assert min(l)>-1e-10
 return (V*np.sqrt(np.maximum(l,0)))@V.conj().T
def tn(X):return float(np.linalg.svd(X,compute_uv=False).sum())
def hs(X):return float(np.linalg.norm(X,'fro'))
max_projector_ratio=0.;max_overlap_ratio=0.
for n in (2,3,7,12):
 for tr in range(10):
  a=rng.random(n);b=rng.random(n);A=matrix(a);B=matrix(b)
  assert (np.trace(A@B)).real<=np.dot(sorted(a),sorted(b))+1e-10
  cnt['layer_cake']+=1
  diff=tn(A-B);I=np.eye(n);VA=np.vstack((psqrt(A),psqrt(I-A)));VB=np.vstack((psqrt(B),psqrt(I-B)))
  PA=VA@VA.conj().T;PB=VB@VB.conj().T
  gap=hs(PA-PB)**2
  assert gap<=8*diff+1e-9
  ov=abs(np.linalg.det(VA.conj().T@VB))**2
  assert 1-ov<=gap/2+1e-9
  assert sqrt(max(0,1-ov))<=2*sqrt(diff)+1e-9
  max_projector_ratio=max(max_projector_ratio,gap/diff);max_overlap_ratio=max(max_overlap_ratio,sqrt(max(0,1-ov))/(2*sqrt(diff)))
  cnt['purification']+=3
  assert hs(psqrt(A)-psqrt(B))**2<=diff+1e-9
  cnt['frobenius_square_root']+=1
for d in (3,8,17,32):
 for tr in range(8):
  A=[matrix(rng.random(d))for _ in range(4)]
  norm=sum(np.trace(a).real for a in A);A=[a/norm for a in A]
  S=sum(A);l,U=np.linalg.eigh(S);ii=np.argsort(l)[::-1];U=U[:,ii]
  P=[U.conj().T@a@U for a in A]
  for t in (0.,.17,.9,2.1):
   K=sum(a*np.exp(2j*np.pi*t*i)for i,a in enumerate(P))
   assert tn(K)<=1+1e-10
   for M in (1,min(3,d-1),d-1):
    assert hs(K[M:,:])<=1/sqrt(M+1)+1e-10
    assert hs(K[:,M:])<=1/sqrt(M+1)+1e-10
    cnt['tail_factorization']+=2
# Exact scalar mixed carrier cycles on a fixed spatial box.
# Each profile contributes two fixed offsets. The phase integral factorizes
# coordinate-wise; even c0+c2=2*c1 cannot erase a changed neighboring label.
def exact_box_char(freq,L):
 return L*np.sinc(freq*L)*np.exp(1j*np.pi*freq*L)
for q in (2,3,4):
 rows=[]
 for gap in (16,64,256):
  vmax=0.
  for labels in product(range(3),repeat=q):
   if len(set(labels))==1:continue
   for roff in product((0,.13),repeat=q):
    ff=[gap*labels[i]+roff[i]for i in range(q)]
    g=[ff[i]-ff[(i-1)%q]for i in range(q)]
    assert max(map(abs,g))>=gap-.13
    v=abs(prod(exact_box_char(x,sqrt(2))/sqrt(2) for x in g))
    vmax=max(vmax,v)
    assert v<=1/(np.pi*sqrt(2)*(gap-.13))+1e-12
    cnt['mixed_carrier_cycles']+=1
  rows.append(vmax)
 assert rows[-1]<rows[0]
# One momentum cell, rank N in N independent colors gives singular trace
# measure as N→∞ while every fixed nontrivial cycle carries 1/N^(q-1).
for n in (41,64,128,1681):
 for q in range(2,7):
  cycle=Q(n,n**q)
  assert cycle==Q(1,n**(q-1))
  assert cycle<=Q(1,n)
  fact=prod(Q(n-j,n)for j in range(q))
  assert Q(0)<=fact<=1
  assert 1-fact<=Q(q*(q-1),2*n)
  cnt['hidden_singular_dust']+=1
for N in (41,127,1681,4001):
 for tr in range(20):
  # fixed disjoint step intervals, each with a finite number of rational eigenvalues.
  widths=[Q(1,7),Q(1,8),Q(1,9)]
  vals=[[Q(int(rng.integers(0,6)),10)for j in range(3)]for _ in widths]
  assert sum(w*sum(v)for w,v in zip(widths,vals))<=1
  total=0
  for w,v in zip(widths,vals):
   m=floor(N*w)
   for lam in v:
    prev=0
    for s in range(1,m+1):
     occ=floor(lam*s)-floor(lam*(s-1));assert occ in (0,1);prev+=occ
     assert abs(prev-lam*s)<1
    total+=prev;cnt['step_grid_count']+=1
  assert total<=N
print(json.dumps(dict(counts=cnt,max_projector_gap_to_trace=max_projector_ratio,max_overlap_distance_to_bound_ratio=max_overlap_ratio,scope='independent finite positive matrix/purification/escape/rounding controls, not proof of actual native law',status='PASS'),sort_keys=True))
