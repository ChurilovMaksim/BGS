"""Independent true Gram/Ky Fan check in all ranks and all origins; finite
weak-majorization versus false elementwise interpretation."""
import numpy as np,math,json
from collections import Counter
from fractions import Fraction as Q
ct=Counter();rg=np.random.default_rng(216147)
for n in (11,23,41,63):
 for b0 in (.55,1.3,1.8):
  j=round(b0*n);b=j/n;L=math.ceil(6*b)+2
  for scene in range(5):
   th=(np.arange(n)/n if scene==0 else rg.random(n) if scene==1 else np.r_[np.zeros(n//scene),rg.random(n-n//scene)])
   x=np.exp(2j*np.pi*np.arange(j)[:,None]*th);A=x.conj().T@x/n;lam=np.maximum(0,np.linalg.eigvalsh(A)[::-1]);lamP=np.cumsum(lam)
   for ang in (0.,.61/n,.89/n):
    inds=np.floor((th-ang)%1*n).astype(int)%n;ns=np.bincount(inds,minlength=n);z=np.sort(ns)[::-1];den=np.maximum(1,np.cumsum(z));lo=b/(2*L);hi=1+4*np.pi*b
    assert np.min(lamP/den)>=lo-1e-10 and np.max(lamP/den)<=hi+1e-10;ct['true_all_rank_Ky_Fan_values']+=n
    for p in (1,1.5,2,3,7):
      assert np.all(np.cumsum(lam**p)+1e-7>=(lo**p)*np.cumsum(z**p)) and np.all(np.cumsum(lam**p)<=hi**p*np.cumsum(z**p)+1e-6);ct['true_all_rank_convex_power_costs']+=n
   if scene==0 and j<n:assert lam[-1]<1e-10 and min(1,np.min(lam))<1e-6;ct['false_elementwise_control']+=1
# Exact finite summation-by-parts dual weights, independent rank cap on every prefix.
for k in range(1,11):
 for r in range(1,24):
  d=sorted([int(z) for z in rg.integers(0,15,size=r)],reverse=True);w=[Q(int(z),9) for z in rg.integers(0,13,size=r)];cap=max(Q(2),sum(w)/k);assert sum(a*b for a,b in zip(d,w))<=cap*sum(d[:k]);ct['exact_dual_weight_Abel_sums']+=1
print(json.dumps(dict(**ct,status='PASS'),sort_keys=True))
