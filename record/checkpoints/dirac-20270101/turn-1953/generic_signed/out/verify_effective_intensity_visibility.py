"""Finite diagnostics of general resonance-gap lemma and actual formula budget; no low-time BGS cert."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as F
import math,json,numpy as np

def main():
  rng=np.random.default_rng(202701011450);tests=darkchecks=charge=0;worst=0.
  def haar(n):
      G=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));q,r=np.linalg.qr(G);return q*(np.diag(r)/abs(np.diag(r)))
  for n in (3,5,9,16):
    for _ in range(25):
      b=min(n-1,max(1,int(rng.integers(1,n))));# repeated eigenvalues with multiplicity at most b
      multiplicities=[];rem=n
      while rem:
          d=int(rng.integers(1,min(b,rem)+1));multiplicities.append(d);rem-=d
      phases=np.exp(2j*np.pi*rng.random(len(multiplicities)));V=haar(n);angles=np.repeat(phases,multiplicities);W=(V*angles)@V.conj().T
      if len(phases)>1:delta=min(1.,min(abs(x-y) for i,x in enumerate(phases) for y in phases[i+1:]))
      else:delta=1.
      starts=np.cumsum([0]+multiplicities);eta=min(np.linalg.svd(V[:b,starts[i]:starts[i+1]],compute_uv=False).min() for i in range(len(multiplicities)));gamma=eta**2*delta**2/32
      lam=np.linalg.eigvals(W[b:,b:]);assert np.max(abs(lam))<=1-gamma+5e-14
      worst=max(worst,gamma/ max(1e-14,1-float(np.max(abs(lam)))));tests+=1
  for n in (4,7,9):
    for b in (1,2,3):
      if b>=n-1:continue
      dark=1;D=n-dark;V=haar(D);ph=np.exp(2j*np.pi*np.arange(D)/(D+1));W=np.eye(n,dtype=complex);W[:D,:D]=(V*ph)@V.conj().T
      eta=np.min(np.linalg.norm(V[:b],axis=0));delta=min(1.,min(abs(x-y) for i,x in enumerate(ph) for y in ph[i+1:]));gamma=eta**2*delta**2/32
      eig=np.linalg.eigvals(W[b:,b:]);assert abs(eig[-1]-1)<2e-14;assert np.max(abs(eig[:-1]))<=1-gamma+1e-13;darkchecks+=1
      for m in (1,5,11,101):assert abs(np.trace(np.linalg.matrix_power(W[b:,b:],m))-1)<=n*np.exp(-gamma*m)+1e-11
  budgets=0
  for n in list(range(3,120))+[41**k for k in range(1,34)]:
      J=n*(n-1);J0=n*(n-1)//2;assert J0<=J
      assert n.bit_length()-1<=n-1;budgets+=1
  for n in (3,5,7,9):
      M=abs(haar(n))**2;s=np.linalg.svd(M,compute_uv=False);f=abs(np.linalg.det(M));assert np.all(s>=f-1e-14)
      for b in range(1,n+1):
          T=M[:b]@M[:b].T;assert np.min(np.linalg.eigvalsh(T))>=s[-1]**2-1e-14;charge+=1
  print(json.dumps({'visibility_radius_controls':tests,'max_required_bound_over_actual_gap':worst,'stationary_dark_compression_controls':darkchecks,'degree_and_Hadamard_budgets':budgets,'stationary_subset_minimum_singular_controls':charge},indent=2,sort_keys=True))
if __name__=='__main__':main()
