#!/usr/bin/env python3
import json, math
import numpy as np
from collections import Counter
rng=np.random.default_rng(921249)
C=Counter()
def ck(b,k):
 if not b: raise ArithmeticError(k)
 C[k]+=1
def h(A,v):
 w,U=np.linalg.eigh(A); return (U*np.exp(1j*v*w))@U.conj().T
for N in [5,7,9,13]:
 L=max(2,N//3); j=np.arange(N); q=2*np.pi/N; g=np.exp(-np.pi*np.minimum(j,N-j)**2/N); g/=np.linalg.norm(g); G=np.array([np.roll(g,a)*np.exp(1j*q*b*j) for a in range(N) for b in range(N)]); E=np.einsum('ai,aj->aij',G,G.conj())/N
 H=np.linalg.qr(rng.normal(size=(N,N))+1j*rng.normal(size=(N,N)))[0]; theta=rng.uniform(-np.pi,np.pi,size=N); U=(H*np.exp(1j*theta))@H.conj().T; P=[np.linalg.matrix_power(U,l) for l in range(L)]; Ej=np.array([V@E@V.conj().T for V in P]); A=Ej.mean(axis=0); Zx=sum((L-1-l)*Ej[l] for l in range(L-1))/L
 cap=1+2*sum(max(abs(np.einsum('ai,ij,aj->a',G.conj(),V,G))) for V in P[1:]); ck(np.linalg.eigvalsh((A@A).sum(axis=0))[-1]<=cap/N/L+2e-12,'all_state_variance_operator');
 for draw in range(10):
  xi=rng.normal(size=N*N); X=xi@E.reshape(N*N,N*N); X=X.reshape(N,N); Y=np.einsum('a,aij->ij',xi,A); Z=np.einsum('a,aij->ij',xi,Zx); ck(np.max(abs(X-Y-Z+U@Z@U.conj().T))<1e-12,'cohomological_telescoping');
  s=.015+rng.random()*.06; W=h(Z,-s)@h(X,s)@U@h(Z,s); Wminus=h(Z,s)@h(X,-s)@U@h(Z,-s); M=np.linalg.norm(X,2)
  for sign,V in [(1,W),(-1,Wminus)]:
   ck(np.linalg.norm(V-(np.eye(N)+1j*sign*s*Y)@U,2)<=.5*(2*L+1)**2*s*s*M*M+3e-13,'true_static_unitary_linear_remainder');
  rows=[]; bulk2=[]
  for V in (W,Wminus):
   e,F=np.linalg.eig(V); F/=np.linalg.norm(F,axis=0); B=abs(H.conj().T@F)**2; alpha=np.angle(e); ck(np.max(abs(B.sum(axis=0)-1))<2e-10 and np.max(abs(B.sum(axis=1)-1))<2e-10, 'two_stochastic_marginals')
   d=((alpha[None,:]-theta[:,None]+np.pi)%(2*np.pi)-np.pi); theta0=np.exp(1j*theta); chord=np.linalg.norm((V-U)@H,axis=0)**2
   ck(np.max(abs(np.einsum('ij,ij->i',B,abs(np.exp(1j*d)-1)**2)-chord))<2e-11,'each_source_chord_square');
   amp=np.einsum('ij,ij->i',B,np.exp(1j*d)-1); ck(np.max(abs(amp-np.exp(-1j*theta)*np.diag(H.conj().T@(V-U)@H)))<2e-11,'each_signed_source_first_character');
   rows.append((B*d).sum(axis=1)); bulk2.append((B*d**2).sum(axis=1));
   m=np.arange(1,2*N+1); w=16*np.maximum(0,1-4*abs(m/N-1.5))**2; K=lambda a: np.einsum('...m,m->...',np.exp(1j*a[...,None]*m),w)/N
   K0=K(theta[:,None]-theta[None,:]); K1=K(alpha[:,None]-alpha[None,:]); exact=np.sum(w*(abs(np.exp(1j*alpha[:,None]*m).sum(axis=0))**2-abs(np.exp(1j*theta[:,None]*m).sum(axis=0))**2))/N**2
   ck(abs((np.sum(B@K1@B.T-K0)/N)-exact)<2e-10,'product_kernel_recovers_actual_band');
   d=d*N/(2*np.pi)
   for a in range(N):
    for b in range(N):
     hdiff=d[a,:,None]-d[b,None,:]; pb=B[a,:,None]*B[b,None,:]; ck(abs(np.sum(pb*hdiff)-(np.sum(B[a]*d[a])-np.sum(B[b]*d[b])))<2e-10,'conditional_pair_marginals');
  bias=abs((rows[0]+rows[1])/2); rem=.5*s*s*(2*L+1)**2*M*M; ck(np.max(bias-(rem+.5*(bulk2[0]+bulk2[1])))<1e-10,'opposite_gaussian_bias_cancellation');
for N in range(4,180):
 n=rng.multinomial(2*N,rng.dirichlet(np.ones(N))); bins=np.arange(N); w=1/(1+np.minimum(bins,N-bins))**2; val=sum(w[s]*(n@np.roll(n,s)) for s in bins); ck(val<=w.sum()*(n@n)+1e-9,'cyclic_crowding_bound')
print(json.dumps(dict(sorted(C.items())),indent=2))
