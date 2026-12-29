#!/usr/bin/env python3
"""Finite layer/Clark construction and exact/rejected shortcuts; no asymptotic inference."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as F
from itertools import product
import numpy as np
import json
from math import gcd,pi
rng=np.random.default_rng(426167)
def one(P,idx,s,t):
 m=len(s);assert m==len(t)>0 and all(s[i]<t[i]<(s[i+1] if i+1<m else s[0]+1) for i in range(m))
 beta=np.exp(2j*pi*t);alpha=np.exp(2j*pi*s);u=np.exp(2j*pi*sum(s-t));D=np.diag(beta)
 p=np.array([-np.prod(np.sin(pi*(a-s)))/(np.sin(pi*sum(s-t))*np.prod(np.sin(pi*(a-np.delete(t,i))))) for i,a in enumerate(t)])
 assert np.min(p)>0 and abs(sum(p)-1)<3e-12
 v=np.sqrt(p);W=(np.eye(m)+(u-1)*np.outer(v,v))@D
 assert np.linalg.norm(W.conj().T@W-np.eye(m),2)<5e-12
 EV=v[:,None]/(alpha[None,:]-beta[:,None]); EV/=np.linalg.norm(EV,axis=0)[None,:]
 assert np.linalg.norm(W@EV-EV*alpha,2)<1e-11 and np.linalg.norm(EV.conj().T@EV-np.eye(m),2)<1e-11
 # Wrong sign and forgotten beta in determinant are meaningful, not just a label change.
 assert max(abs((u-1)*p))>1.e-4
 assert max(abs(np.linalg.det(z*np.eye(m)-W)/np.prod(z-beta)-np.prod(z-alpha)/np.prod(z-beta)) for z in (.1+.2j,-.2+.11j))<1e-11
 if P==1:return (0,0)
 index=sorted(set(idx));r=len(index); D0=np.zeros((m,r),complex)
 for i,k in enumerate(idx):D0[i,index.index(k)]=P**-.5
 J=EV@D0; JT=[EV@(D0*(alpha**k)[:,None]) for k in range(P)];G=np.column_stack(JT)
 assert np.linalg.norm(G.conj().T@G-np.eye(m),2)<1e-11 and len(JT)==P
 C=np.array([(v.conj()*beta)@Y for Y in JT[:-1]])
 _,sv,Z=np.linalg.svd(C,full_matrices=True); rk=sum(sv>1e-10); B=Z[rk:].conj().T
 assert B.shape[1]>=r-(P-1)
 if B.shape[1]>0:
  JTnew=np.column_stack([(beta**k)[:,None]*(J@B) for k in range(P)])
  assert np.linalg.norm(JTnew.conj().T@JTnew-np.eye(P*B.shape[1]),2)<2e-10
  assert np.linalg.norm(JTnew-np.column_stack([Y@B for Y in JT]),2)<1e-10
 # Ordinarily the original full comparator logical register is NOT exact for D.
 G0=np.column_stack([(beta**k)[:,None]*J for k in range(P)])
 return (B.shape[1],int(np.linalg.norm(G0.conj().T@G0-np.eye(m),2)>1e-5))
lay=surv=wrong=0
for P in (2,3,4,5):
 H=P-1
 for Q in (P+2,P+4,2*P+3):
  T=P*Q; offset=.023/T; num=np.maximum(0,rng.integers(1,7,T));N=int(sum(num)); cap=N//T
  counts=np.array([min(cap,*num[a::Q]) for a in range(Q)])
  size=[];rr=0
  for l in range(1,max(counts)+1):
   bins=[j for j in range(T) if counts[j%Q]>=l];ix=[j%Q for j in bins]
   s=np.array([offset+j/T for j in bins]);t=s+rng.uniform(.12,.88,len(bins))/T
   n,w=one(P,ix,s,t);rr+=n;wrong+=w;size.append(len(s));lay+=1
  assert P*rr>=sum(size)-P*H*cap and P*rr<=N;surv+=rr
# Strict alternation allowed empty gaps, and one-level case; perturbation zero only on endpoints.
one(1,[0],np.array([.19]),np.array([.68]));native_traj=0
# Exact rational finite check of rotation-mask cap and max-to-second-moment inequality, with adversarial depleted bins.
cases=strong=0
for P,Q in product(range(2,8),range(2,10)):
 T=P*Q
 for seed in range(25):
  n=[(j*(5*seed+9)+j*j*(2*P+1)+7*Q)%(19+seed)+1 for j in range(T)];N=sum(n);cap=N//T
  m=[min(cap,*n[a::Q]) for a in range(Q)]
  d=[F(T*v,N)-1 for v in n]; M=P*sum(m)
  maxavg=sum(max(abs(x) for x in d[a::Q]) for a in range(Q))/Q
  assert 1-F(M,N)<=F(T,N)+maxavg
  assert maxavg**2<=F(P,T)*sum(z*z for z in d);assert max(m)<=cap;cases+=1
  if any(min(n[a::Q])>cap for a in range(Q)):strong+=1
# Exact Fourier grid Parseval with Gaussian-rational coefficients at a 4-point offset mesh;
# shows cross terms vanish under ONE shared offset, unlike a fixed offset with aliasing.
pp=0
for k in range(1,8):
 for l in range(1,8):
  a=complex(k,-l);b=complex(l+1,k-2);root=1j
  avg=sum(abs(a*root**j+b*root**(2*j))**2 for j in range(4))/4
  assert abs(avg-(abs(a)**2+abs(b)**2))<1e-12;pp+=1
# Atomic endpoints are avoided by only finitely many offsets. A single *global* poor offset has no guarantee.
ends=0
for n in range(2,20):
 for T in (5,11,17,23):
  ang=[F(i*i+1,n+1)%1 for i in range(n)]
  forbidden={(a-F(j,T))%1 for j in range(T) for a in ang}
  off=F(1,(n+1)*T*3); assert off not in forbidden;ends+=1
print(json.dumps(dict(genuine_noncommuting_clark_layers=lay,nontrivial_exact_logical_survivors=surv,uncorrected_comparator_not_exact=wrong,rankone_scalar_layer=1,exact_occupancy_rotation_bounds=cases,cap_can_really_bind=strong,single_offset_frequency_orthogonality=pp,finite_endpoint_offsets=ends),sort_keys=True,indent=2))
