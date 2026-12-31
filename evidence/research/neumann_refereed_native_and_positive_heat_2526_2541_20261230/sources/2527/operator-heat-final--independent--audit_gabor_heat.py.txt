#!/usr/bin/env python3
"""Independent true Gabor random-unitary and exact passive two-sided telescoping checks."""
from collections import Counter
import itertools,json,numpy as np
from scipy.linalg import expm
r=np.random.default_rng(814513);C=Counter();E={}
def ck(b,k):
 if not b:raise ArithmeticError(k)
 C[k]+=1
def err(x,k,t=1e-10):
 E[k]=max(abs(float(x)),E.get(k,0));ck(abs(x)<t,k)
for n in [3,5,7]:
 ix=np.arange(n);g=np.exp(-np.pi*(ix[:,None]+n*np.arange(-6,7))**2/n).sum(1);g/=np.linalg.norm(g);ds=list(itertools.product(ix,repeat=2))
 W=np.array([np.diag(np.exp(2j*np.pi*v*ix/n))@np.roll(np.eye(n),u,axis=0) for u,v in ds]);Z=W@g;q=abs(Z@g)**2;P=(Z[:,:,None]*Z[:,None,:].conj())/n;label=abs(Z.conj()@Z.T)**2
 # Raw matrix on row-major vec(A): P_x A P_y -> kron(P_x,conj P_y).
 B=sum(np.kron(P[x],sum(label[x,y]*P[y].conj() for y in range(n*n))) for x in range(n*n));a=q@q/n
 QQ=np.array([np.kron(w,w.conj()) for w in W]); prob=q*q/(n*a);B2=sum(prob[j]*QQ[j] for j in range(n*n));err(np.max(abs(a*B2-B)),'true_Choi_Weyl_normalization');err(abs(sum(prob)-1),'probability_mass')
 la,LL=np.linalg.eigh(label);H=np.einsum('ij,ixy->jxy',LL*np.sqrt(la.clip(0)),P);S=sum(X@X for X in H);err(np.max(abs(S-a*np.eye(n))),'real_Brownian_scalar_compensator')
 I=np.eye(n*n);C2=sum((np.kron(h,np.eye(n))-np.kron(np.eye(n),h.T))@(np.kron(h,np.eye(n))-np.kron(np.eye(n),h.T)) for h in H);err(np.max(abs(-C2/2-(B-a*I))),'double_commutator_not_one_shore')
 U=np.linalg.qr(r.normal(size=(n,n))+1j*r.normal(size=(n,n)))[0];Q=np.kron(U,U.conj());b=np.fft.ifft2(np.fft.fft2(q.reshape(n,n))**2).real.ravel()/n;ZW=W.reshape(n*n,-1).T/np.sqrt(n);P0=np.maximum(0,(b/a)**2);PP=(ZW*P0)@ZW.conj().T
 for s in [.004,.08,.91]:
  rho=np.exp(-s*a);D=expm(s*(B-a*I));T=D@Q;S0=PP@Q;d=np.exp(-s*(a-b));p=P0;den=np.sqrt(np.clip(1-p*p,0,None)*np.clip(1-d*d,0,None));hh=np.divide(d-p,den,out=np.zeros_like(d),where=den>1e-12);err(np.max(abs((d-p)-hh*den)),'two_sided_defect_factorization')
  x=r.normal(size=n*n)+1j*r.normal(size=n*n);y=r.normal(size=n*n)+1j*r.normal(size=n*n);x/=np.linalg.norm(x);y/=np.linalg.norm(y)
  for m in [1,2,4,9]:
   tm=np.linalg.matrix_power(T,m);sm=np.linalg.matrix_power(S0,m);tr=np.trace(tm).real;ck(tr>=rho**m*abs(np.trace(np.linalg.matrix_power(U,m)))**2-1e-10,'probabilistic_no_jump_lower')
   js=range(m);dsum=sum(np.linalg.norm((np.sqrt(np.clip(1-p*p,0,None))*(ZW.conj().T@np.linalg.matrix_power(S0.conj().T,m-1-j)@y)))**2 for j in js);tsum=sum(np.linalg.norm(np.sqrt(np.clip(1-d*d,0,None))*(ZW.conj().T@Q@np.linalg.matrix_power(T,j)@x))**2 for j in js)
   err(dsum-(1-np.linalg.norm(sm.conj().T@y)**2),'left_adjoint_telescope');err(tsum-(1-np.linalg.norm(tm@x)**2),'right_true_pre_damping_telescope')
   ck(abs(y.conj()@(tm-sm)@x)<=max(abs(hh))*np.sqrt(max(0,dsum*tsum))+1e-9,'one_Cauchy_no_date_factor')
print(json.dumps({'counts':dict(C),'errors':E,'scope':'clean finite true coherent field map, CP/Brownian identity, generic U temporal propagation, no static spectrum inference'},indent=2))
