#!/usr/bin/env python3
"""Finite structural checks, not a proof of native analytic mixing or representation classification."""
if not __debug__:
 raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
import itertools
import numpy as np
rng=np.random.default_rng(20261227)
def weyls(N):
 Z=np.diag(np.exp(2j*np.pi*np.arange(N)/N))
 S=np.roll(np.eye(N),-1,axis=0)
 return [np.linalg.matrix_power(Z,a)@np.linalg.matrix_power(S,b) for a,b in itertools.product(range(N),repeat=2)]
def op_slot(W,pos,N,nslots):
 out=np.ones((1,1),complex)
 for i in range(nslots):out=np.kron(out,W if i==pos else np.eye(N))
 return out
def bell_insert(W,i,j,N,nslots):
 rest=[k for k in range(nslots) if k not in (i,j)]
 out=np.zeros((N**nslots,N**(nslots-2)),complex)
 for col,coords in enumerate(itertools.product(range(N),repeat=nslots-2)):
  v=[0]*nslots
  for k,x in zip(rest,coords):v[k]=x
  for a,b in itertools.product(range(N),repeat=2):
   v[i],v[j]=a,b
   row=np.ravel_multi_index(tuple(v),(N,)*nslots)
   out[row,col]=W[a,b]/np.sqrt(N)
 return out
def swap(i,j,N,nslots):
 ds=N**nslots
 out=np.zeros((ds,ds),complex)
 for col,t in enumerate(itertools.product(range(N),repeat=nslots)):
  v=list(t);v[i],v[j]=v[j],v[i]
  out[np.ravel_multi_index(tuple(v),(N,)*nslots),col]=1
 return out
for N,r in [(2,2),(2,3),(3,2)]:
 W=weyls(N); slots=2*r;ds=N**slots
 I=np.eye(ds); Cas=np.zeros((ds,ds),complex)
 for w in W:
  V=sum(op_slot(w,i,N,slots) for i in range(r))-sum(op_slot(w.T,j+r,N,slots) for j in range(r))
  Cas+=V.conj().T@V/(N*N)
 zps=[]
 for i,j in itertools.product(range(r),repeat=2):
  E=bell_insert(W[0],i,r+j,N,slots);zps.append(E@E.conj().T)
 Ps=sum(zps)
 Sh=sum(swap(i,j,N,slots)+swap(i+r,j+r,N,slots) for i,j in itertools.combinations(range(r),2))
 cmp=2*r*I+2/N*Sh-2*Ps
 err=np.linalg.norm(Cas-cmp,2)
 assert err<2e-12
 eig=np.linalg.eigvalsh(Cas)
 gap=min(e for e in eig if e>1e-8)
 assert abs(gap-2)<2e-12
 ovmax=0.
 rowmax=0.
 for k in range(1,min(3,N*N)+1):
  for i in range(r):
   Fs=[np.column_stack([bell_insert(w,i,r+j,N,slots) for w in W[:k]]) for j in range(r)]
   for E in Fs:assert np.linalg.norm(E.conj().T@E-np.eye(E.shape[1]),2)<1e-12
   for A,B in itertools.combinations(Fs,2):
    ov=np.linalg.norm(A.conj().T@B,2)
    assert ov<=k/N+1e-12
    ovmax=max(ovmax,ov/(k/N))
   Psum=sum(E@E.conj().T for E in Fs)
   row=np.linalg.norm(Psum,2)
   assert row<=1+(r-1)*k/N+1e-12
   rowmax=max(rowmax,row/(1+(r-1)*k/N))
 print("N,r",N,r,"Casimir identity err",err,"Haar dimension",sum(abs(e)<1e-8 for e in eig),"gap",gap,"overlap ratio max",ovmax,"row cap ratio",rowmax)
count=0
for N in range(2,10):
 for lrev in itertools.combinations_with_replacement(range(-5,6),N):
  l=lrev[::-1]
  if not any(l) or sum(l)!=0:continue
  prefix=[sum(l[:k]) for k in range(1,N)]
  assert min(prefix)>=1
  direct=sum(v*(v+N+1-2*(i+1)) for i,v in enumerate(l))
  assert direct==sum(v*v for v in l)+2*sum(prefix)
  assert direct>=2*N
  count+=1
print("exact integer balanced weight cases",count)


