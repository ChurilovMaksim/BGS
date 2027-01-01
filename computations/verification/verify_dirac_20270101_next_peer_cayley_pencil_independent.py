#!/usr/bin/env python3
"""Independent finite actual-shape unitary coincidence Cayley and rank test, synthetic inputs."""
if not __debug__:
 raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
import os
for k in ('OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','OMP_NUM_THREADS'):os.environ[k]='1'
import numpy as np
from itertools import product
import json
rng=np.random.default_rng(59)
cnt=dict(exact_gap_spectrum=0,raw_trace=0,rank_compression=0,low_rank_pencil=0,uniform_variation_probe=0)
worst=0.
def H(A):return (A+A.conj().T)/2
def pencil(S,K):
 l,V=np.linalg.eigh(S);assert min(l)>0
 X=(V*l**(-.5))@V.conj().T
 return np.linalg.eigvalsh(H(X@K@X))
for n in (3,4,5,7):
 for trial in range(6):
  F,_=np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))
  phi=np.linspace(-2.8,2.7,n)+rng.uniform(-.13,.13,n);e=np.exp(1j*phi)
  U=(F*e)@F.conj().T;W=np.kron(U,U.conj())
  Q=[i*n+j for i in range(n)for j in range(n)if i!=j];d=len(Q)
  C=W[np.ix_(Q,Q)];A=np.eye(d)-C;S=H(A);K=(A-A.conj().T)/(2j)
  expected=np.sort([-1/np.tan((phi[i]-phi[j])/2)for i in range(n)for j in range(n)if i!=j])
  got=pencil(S,K);err=float(np.max(np.abs(got-expected)))
  worst=max(worst,err);assert err<3e-7;cnt['exact_gap_spectrum']+=d
  T=-np.linalg.solve(A,A.conj().T)
  for m in (-3,-1,0,1,2,5):
   a=np.trace(np.linalg.matrix_power(T,m)).real+n
   b=abs(np.trace(np.linalg.matrix_power(U,m)))**2
   assert abs(a-b)<3e-7;cnt['raw_trace']+=1
  for r in (1,min(3,d-1)):
   V,_=np.linalg.qr(rng.normal(size=(d,d-r))+1j*rng.normal(size=(d,d-r)))
   comp=pencil(H(V.conj().T@S@V),H(V.conj().T@K@V))
   for a in np.linspace(min(got)-1,max(got)+1,19):
    assert 0<=np.count_nonzero(got>a)-np.count_nonzero(comp>a)<=r;cnt['rank_compression']+=1
   # Direct positive-rank K surgery (S unchanged) and matching common
   # nullspace. Count perturbation by rank, not inverse norm.
   v=rng.normal(size=d)+1j*rng.normal(size=d);KK=K+np.outer(v,v.conj())
   moved=pencil(S,KK)
   for a in np.linspace(min(got)-1,max(got)+1,19):
    assert abs(np.count_nonzero(got>a)-np.count_nonzero(moved>a))<=1;cnt['low_rank_pencil']+=1
for N in (13,41,127):
 m=np.arange(N,2*N+1);f=lambda x:16*np.maximum(1-4*np.abs(x-1.5),0)**2
 h=f(m/N);theta=np.linspace(-np.pi,np.pi,8192)
 values=np.cos(theta[:,None]*m)@h/N
 assert max(abs(values))<=np.sum(h)/N+1e-10
 tv=float(np.sum(abs(np.diff(values))));assert tv<100;cnt['uniform_variation_probe']+=1
print(json.dumps(dict(counts=cnt,max_gap_error=worst,scope='synthetic finite unitary coincidence pencil, rank interlacing and signed pulse diagnostics only',status='PASS'),sort_keys=True))
