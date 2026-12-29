"""Finite register calculation using explicit rank-one eigenvectors and null spaces."""
if not __debug__:raise RuntimeError('optimized Python prohibited')
import numpy as np
from itertools import product
from fractions import Fraction as Q
from collections import Counter
import json
rng=np.random.default_rng(20261229);C=Counter();worst=0.
for P in (2,3,4,5):
 for nq in range(P+2,P+8):
  T=P*nq
  for rep in range(3):
   alpha=rng.random()
   # Strictly interior points; in each bin two copies of exact same angle provide repeated global eigenphases.
   n=rng.integers(1,6,T)
   if rep==0:n[:]=3
   N=sum(n);cap=N//T;mins=[min([cap]+[n[a+b*nq] for b in range(P)])for a in range(nq)]
   nsel=P*sum(mins);ranktotal=0
   for ell in range(1,max(mins)+1):
    ids=[j for j in range(T) if mins[j%nq]>=ell];m=len(ids)
    s=np.array([alpha+j/T for j in ids])*2*np.pi
    t=s+(1+np.array([(j*7+1)%11 for j in ids]))/(15*T)*2*np.pi
    a=np.exp(1j*s);b=np.exp(1j*t);u=np.exp(1j*sum(s-t))
    # Ratio via distinct poles, independent of sine-table derivation.
    c=np.array([np.prod(bb-a)/np.prod(bb-np.delete(b,j)) for j,bb in enumerate(b)])
    p=-c/(b*(u-1));assert np.max(abs(p.imag))<2e-10 and min(p.real)>0 and abs(sum(p)-1)<2e-9
    v=np.sqrt(p.real);B=np.diag(b);A=(np.eye(m)+(u-1)*np.outer(v,v))@B
    assert np.linalg.norm(A.conj().T@A-np.eye(m))<1e-8
    # In a constructed comparator eigenbasis, pole-resolvent of the rank-one diagonal update is explicit.
    eig=np.array([v/(b-z) for z in a]).T
    eig/=np.linalg.norm(eig,axis=0)
    assert np.linalg.norm(A@eig-eig@np.diag(a))<1e-8 and np.linalg.norm(eig.conj().T@eig-np.eye(m))<1e-8
    C['explicit_interlacing_matrices']=C['explicit_interlacing_matrices']+1
    qs=[k for k in range(nq) if mins[k]>=ell]
    J=np.stack([sum(eig[:,ids.index(k+i*nq)]for i in range(P))/np.sqrt(P) for k in qs],axis=1)
    stacks=[];powJ=J
    for i in range(P-1):
     stacks.append((v.conj()@B)@powJ);powJ=A@powJ
    L=np.stack(stacks);_,sig,vt=np.linalg.svd(L,full_matrices=True);rank=np.count_nonzero(sig>1e-9)
    X=J@vt.conj().T[:,rank:];ranktotal+=X.shape[1];assert X.shape[1]>=m//P-(P-1)
    for h in range(1,P):
     if X.shape[1]:
      err=np.max(abs(X.conj().T@(b[:,None]**h*X)))
      worst=max(worst,float(err));assert err<5e-8
      C['native_unchanged_powers_on_common_domain']+=1
   assert ranktotal*P>=nsel-cap*P*(P-1) and ranktotal*P<=N
   C['independent_capped_multi_layer_allocation']+=1
# Exact cyclic Fourier orthogonality using non-colliding integer frequencies and finite common offset.
for n in (17,31,43):
 for k in range(1,7):
  for h in range(1,7):
   z=sum(np.exp(2j*np.pi*(k-h)*t/n) for t in range(n))/n
   assert abs(z-int(k==h))<1e-13;C['one_common_offset_not_independent_bins']+=1
print(json.dumps(dict(C,largest_native_off_diagonal_residue=worst),indent=2))
