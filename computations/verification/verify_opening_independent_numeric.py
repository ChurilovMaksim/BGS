#!/usr/bin/env python3
"""Independent dense matrices and discrete phase projections; finite checks only."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from itertools import product
import numpy as np

def main():
 rng=np.random.default_rng(20261228); M=5;q=7
 for N in [5,8,11]:
  U,_=np.linalg.qr(rng.normal(size=(N,N))+1j*rng.normal(size=(N,N))); E,_=np.linalg.qr(rng.normal(size=(N,N))+1j*rng.normal(size=(N,N)));U=E.conj().T@U@E
  for J in [(),(0,),(1,),(0,1),(0,2)]:
   keep=[i for i in range(N) if i not in J];A=U[np.ix_(keep,keep)];mean=np.zeros(M,complex)
   for phases in product(range(q),repeat=len(J)):
    d=np.ones(N,complex);d[list(J)]=np.exp(2j*np.pi*np.array(phases)/q);V=d[:,None]*U
    mean += np.array([np.trace(np.linalg.matrix_power(V,m)) for m in range(1,M+1)])/q**len(J)
   target=np.array([np.trace(np.linalg.matrix_power(A,m)) for m in range(1,M+1)])
   assert np.max(abs(mean-target))<2e-13,(N,J,mean,target)
  # Independent finite discrete group projection union in L2, exact cubic grid sample.
  arr=np.zeros((q,q,q),complex)
  for i,j,k in product(range(q),repeat=3):
   d=np.ones(N,complex);d[:3]=np.exp(2j*np.pi*np.array([i,j,k])/q);arr[i,j,k]=np.trace(np.linalg.matrix_power(d[:,None]*U,5))
  a=arr.mean(axis=(0,1),keepdims=True);b=arr.mean(axis=(1,2),keepdims=True);c=arr.mean()
  x=np.mean(a*b.conj());assert abs(x-abs(c)**2)<1e-13
  print('N',N,'union complex residual',abs(x-abs(c)**2))
 print('independent discrete phase projection and dense compression PASS')
if __name__=='__main__': main()
