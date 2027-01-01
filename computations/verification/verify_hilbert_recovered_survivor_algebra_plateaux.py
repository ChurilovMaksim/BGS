#!/usr/bin/env python3
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
import json
import numpy as np
from scipy.linalg import block_diag,expm
rng=np.random.default_rng(41361429)
def U(n):
 a=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));q,r=np.linalg.qr(a);return q*np.diag(r)/abs(np.diag(r))
def units(d,t):
 for i in range(d):
  for j in range(d):
   z=np.zeros((d,d));z[i,j]=1;yield np.kron(z,np.eye(t))/np.sqrt(t)
alg=blocks=uniq=nest=clamps=btest=0;worst=0
for typ in [[(2,2),(1,3)],[(3,2),(2,1),(1,2)],[(1,2),(2,2),(1,3),(1,1)],[(4,2),(2,3)]]:
 n=np.array([d*t for d,t in typ]);N=sum(n);e=np.r_[0,np.cumsum(n)];r=sum(d*d for d,t in typ)
 E=[]
 for i,(d,t) in enumerate(typ):
  for mat in units(d,t):
   z=np.zeros((N,N));z[e[i]:e[i+1],e[i]:e[i+1]]=mat;E.append(z)
 E=np.array(E)
 for run in range(19):
  HH=U(N);HH=(HH+HH.conj().T)/2
  g=expm(1j*HH*(1 if run%3==0 else .015))@block_diag(*[np.kron(U(d),U(t)) for d,t in typ]) if run%2 else U(N)
  direct=np.sum(abs(np.einsum('iab,jab->ij',E,(g@E@g.conj().T).conj()))**2)/r;m=np.zeros((len(n),len(n)));pur=m.copy();score=0.
  for i,(di,ti) in enumerate(typ):
   for j,(dj,tj) in enumerate(typ):
    B=g[e[i]:e[i+1],e[j]:e[j+1]];m[i,j]=np.linalg.norm(B)**2
    R=B.reshape(di,ti,dj,tj).transpose(0,2,1,3).reshape(di*dj,ti*tj)/max(1e-120,np.sqrt(m[i,j]))
    pur[i,j]=np.linalg.norm(R@R.conj().T)**2;score+=m[i,j]**2*pur[i,j]/(ti*tj*r);blocks+=1
  assert abs(score-direct)<1e-13 and np.max(np.abs(m.sum(0)-n))<2e-14 and np.max(np.abs(m.sum(1)-n))<2e-14;alg+=1
  u=m/np.sqrt(n[:,None]*n[None,:]);good=u>1/np.sqrt(2);assert max(good.sum(1))<=1 and max(good.sum(0))<=1
  for mask in range(1,2**len(n)-1):
   C=np.array([bool((mask>>i)&1) for i in range(len(n))]);D=good[:,C].any(1)
   Q=np.diag(np.repeat(C,n));V=np.diag(np.repeat(D,n));los=np.linalg.norm(g@Q@g.conj().T-V)**2/N
   assert abs(los-(m*(C[None,:]!=D[:,None])).sum()/N)<1e-13 and los<=(m*(~good)).sum()/N+1e-13;uniq+=1
# Two partial factors: compare rectangular overlap formula to physical unit matrix bases under independently chosen embeddings.
for d1,d2,t1,t2,k in [(3,4,4,3,1),(5,6,3,2,2),(2,2,4,4,3),(3,3,3,4,1),(4,5,4,3,2),(2,3,3,2,1)]:
 n1=d1*t1;n2=d2*t2;N=max(n1,n2)+k;J1=U(N)[:,:n1]
 for _ in range(12):
  J2=U(N)[:,:n2];B=J2.conj().T@J1;m=np.linalg.norm(B)**2;v=B.reshape(d2,t2,d1,t1).transpose(0,2,1,3).reshape(d1*d2,t1*t2)/np.sqrt(m)
  lam=np.linalg.svd(v,compute_uv=False)**2
  E=np.array([J1@M@J1.conj().T for M in units(d1,t1)]);F=np.array([J2@M@J2.conj().T for M in units(d2,t2)])
  overlap=(abs(np.einsum('iab,jab->ij',E,F.conj()))**2).sum()/d1**2
  assert abs(overlap-m**2/(d1*d1*t1*t2)*(lam**2).sum())<3e-14
  assert max(lam)<=d1*t2/m+1e-14 and m*m/(d1*d1*t1*t2)<=d2/d1+1e-13;nest+=1
# Direct finite spectral-layer integral, with no min gap. Some matrices have exact or 1e-12 flat clusters.
for N in [4,7,9,16,25]:
 for ix in range(25):
  lam=np.sort(rng.uniform(size=N));lam[N//3:2*N//3]=lam[N//3]+(np.arange(N//3,2*N//3)-N//3)*(1e-12 if ix%2 else 0);lam/=sum(lam);ss=np.sqrt(lam)
  D=U(N);uu=abs(D)**2;h=(uu*(ss[:,None]-ss[None,:])**2).sum()
  for ii in range(3):
   u,v=sorted(rng.uniform(0,max(lam),2));w=v-u;real=0
   joins=np.r_[u,lam[(lam>u)&(lam<v)],v]
   for l,b in zip(joins,joins[1:]):
    p=lam>(l+b)/2;real+=(b-l)*uu[np.ix_(~p,p)].sum()
   cap=np.clip(lam,u,v);cost=(uu*np.maximum(0,cap[None,:]-cap[:,None])).sum()
   ran=((lam>u)&(lam<v)).sum()
   assert abs(real-cost)<2e-14 and real<=w*h/(np.sqrt(v)-np.sqrt(u))**2+2*np.sqrt(v)*np.sqrt(2*ran*h)+1e-13;clamps+=1
# Independent extremal argument for capped simplex; sample extreme arbitrary rank counts and exact gap.
for z in np.linspace(1,1.4,440):
 cap=1/z;ext=cap**2+(1-cap)**2
 assert abs(1-z*ext-(z-1)*(2-z)/z)<1e-14
 for _ in range(5):
  lam=rng.dirichlet(np.ones(rng.integers(3,10)))
  if max(lam)<=cap:assert sum(lam**2)<=ext+1e-13;btest+=1
print(json.dumps(dict(direct_physical_operator_Gram_vs_reshuffle=alg,individual_rectangular_block_purities=blocks,
central_union_reconstruction_controls=uniq,nested_partial_factor_overlap_and_Schmidt_caps=nest,exact_coarea_and_no_gap_band_bounds=clamps,
capped_simplex_extrema_controls=btest),sort_keys=True,indent=2))
