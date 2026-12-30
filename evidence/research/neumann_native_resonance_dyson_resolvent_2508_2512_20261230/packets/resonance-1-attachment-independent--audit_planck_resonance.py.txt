#!/usr/bin/env python3
import json, math, itertools
from collections import Counter
import numpy as np
R=np.random.default_rng(20261230); C=Counter(); error={}
def ck(b,k):
 if not b:raise ArithmeticError(k)
 C[k]+=1
def maxerr(k,x):error[k]=max(abs(float(x)),error.get(k,0))
for n in [3,5,7,9]:
 ix=np.arange(n); g=np.exp(-np.pi*(ix[:,None]+n*np.arange(-5,6))**2/n).sum(axis=1); g/=np.linalg.norm(g); cen=(ix+n//2)%n-n//2; q0=np.exp(-np.pi*(cen[:,None]**2+cen[None,:]**2)/n)
 WW=[np.diag(np.exp(2j*np.pi*v*ix/n))@np.roll(np.eye(n),u,axis=0) for u,v in itertools.product(ix,repeat=2)]; W=np.array(WW); G=W@g; gram=abs(G.conj()@G.T)**2; c=np.abs(G@g.conj())**2; c=c.reshape(n,n); b=np.fft.ifft2(np.fft.fft2(c)**2).real.ravel()/n
 mat=W.reshape(n*n,-1).T/np.sqrt(n); K=np.einsum('ai,bj->abij',G,G.conj()).reshape(n**4,n*n).T; B=(K*gram.ravel()/n**2)@K.conj().T
 ck(np.max(abs(mat.conj().T@B@mat-np.diag(b)))<3e-12,'direct_true_physical_gram'); ck(abs(b.sum()-n)<3e-12,'exact_trace'); ck(np.max(abs(gram.sum(axis=1)-n))<3e-12,'label_scalar_cap');
 Kc=(K*(gram-1/n).ravel()/n**2)@K.conj().T; ck(np.max(abs(Kc-(B-np.eye(n*n)/n)))<3e-12,'label_center_physical_shift'); ck(np.linalg.eigvalsh(gram-np.ones_like(gram)/n)[0]>-1e-10,'label_psd_center');
 U=np.linalg.qr(R.normal(size=(n,n))+1j*R.normal(size=(n,n)))[0]; Q=np.kron(U,U.conj()); Bell=np.eye(n).ravel()/np.sqrt(n)
 for a in [1,1+1/n]:
  D=np.eye(n*n)-B/a; T=D@Q; d=1-b/a; z=np.linalg.eigvals(T); s=-np.log(abs(z)); th=z/abs(z)
  ck(np.max(abs(T@Bell-(1-b[0]/a)*Bell))<1e-12 and np.max(abs(T.conj().T@Bell-(1-b[0]/a)*Bell))<1e-12,'bell_reducing'); ck(abs(s.sum()+np.log(d).sum())<1e-10,'logdet_physical');
  tt=T*(a if a!=1 else 1); zz=np.linalg.eigvals(tt); ss=-np.log(abs(zz)); ck(abs(np.sum(ss)-(sum(s)-n**2*np.log(a)))<1e-10,'signed_depth_shift')
  for m in [1,2,3,7,11]:
   Wm=np.linalg.matrix_power(T,m); sing=np.linalg.svd(Wm,compute_uv=False); ck(m*m*np.sum(s*s)<=np.sum(np.log(sing)**2)+1e-8,'nonnormal_radial_majorization'); ck(np.sum(sing**2)>=sum(np.abs(z)**(2*m))-1e-10,'schur_hilbert_schmidt');ck(np.mean(abs(z)**(2*m))>=np.exp(-2*m*np.mean(s))-1e-12,'jensen_survival');
   rev=np.linalg.matrix_power(np.linalg.inv(T).conj().T,m); rhs=np.sum(th**m*(np.exp(m*s)-np.exp(-m*s))); ck(abs((rev-Wm).trace()-rhs)<1e-7,'inverse_adjoint_angle'); ck(np.sum(1-sing**2)<=2*m*np.sum(b)/a+1e-9,'weighted_logapprox_mass');
for n in [5,8,11]:
 Q=np.linalg.qr(R.normal(size=(n,n))+1j*R.normal(size=(n,n)))[0]; T=np.diag(R.uniform(.5,1,size=n))@Q; z=np.linalg.eigvals(T); s=-np.log(abs(z)); th=z/abs(z)
 for m in [1,2,3]:
  good=np.trace(np.linalg.matrix_power(np.linalg.inv(T).conj().T,m)-np.linalg.matrix_power(T,m)); bad=np.trace(np.linalg.matrix_power(np.linalg.inv(T),m)-np.linalg.matrix_power(T,m)); right=np.sum(th**m*(np.exp(m*s)-np.exp(-m*s))); ck(abs(good-right)<1e-8 and abs(bad-right)>1e-4,'nonsymmetric_wrong_inverse_negative')
S=np.array([[3,4],[2,3]],int); Si=np.array([[3,-4],[-2,3]],int)
for n in [771,1021,1493]:
 l=math.ceil(5*np.sqrt(n)); v=np.arange(-l,l+1); X,Y=np.meshgrid(v,v,indexing='ij'); a=np.vstack([X.ravel(),Y.ravel()]); first=np.exp(-np.pi*(a*a).sum(axis=0)/n); norm=2*np.sum(2.**(-np.arange(1,100))/np.arange(1,100)**2)
 for A in [np.eye(2,dtype=int),S,Si,S@S,Si@Si]:
  ph=((A@a+n//2)%n)-n//2; out=first@np.exp(-np.pi*(ph*ph).sum(axis=0)/n)/n; exact=np.linalg.det(np.eye(2)+A.T@A)**-.5; maxerr('gaussian_tangent_overlap',out-exact);ck(abs(out-exact)<2e-6,'bare_finite_tangent_overlap')
 value=-np.log(1-.5*np.exp(-np.pi*(a*a).sum(axis=0)/(2*n))).sum()/n; ck(abs(value-norm)<1e-9,'dilog_mass_mesh')
print(json.dumps({'counts':dict(sorted(C.items())),'errors':error,'scope':'finite actual Gaussian frame and generic unitary tests, no native limit proof'},indent=2))
