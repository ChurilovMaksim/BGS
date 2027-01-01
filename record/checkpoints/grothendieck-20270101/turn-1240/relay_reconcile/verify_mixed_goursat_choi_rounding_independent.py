#!/usr/bin/env python3
"""Independent finite normalization and Choi/polar tests, no native mixing."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
import json,math
import numpy as np
from scipy.linalg import expm
rng=np.random.default_rng(20270101);C={};E={}
def ck(k,b,e=0.):
    assert b,(k,e)
    C[k]=C.get(k,0)+1;E[k]=max(E.get(k,0.),float(e))
def adj(a):return a.conj().T
def fn(a):return np.linalg.norm(a,'fro')
def unit(n):return np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))[0]
def orth(n):return np.linalg.qr(rng.normal(size=(n,n)))[0]
def basis(n):
 out=[np.eye(n,dtype=complex)]
 for i in range(n):
  for j in range(i+1,n):
   x=np.zeros((n,n),complex);x[i,j]=x[j,i]=np.sqrt(n/2);out.append(x)
   x=np.zeros((n,n),complex);x[i,j]=-1j*np.sqrt(n/2);x[j,i]=1j*np.sqrt(n/2);out.append(x)
 for k in range(1,n):
  x=np.zeros(n);x[:k]=1;x[k]=-k;out.append(np.diag(x*np.sqrt(n/(k*(k+1)))).astype(complex))
 return out
for n in (3,4,5):
 d=n*n-1;bs=basis(n);a=np.array(bs[1:]);B=np.array([[[np.trace(1j*(x@y-y@x)@z).real/n for z in a]for y in a]for x in a]);S=np.array([[[np.trace((x@y+y@x)@z).real/n for z in a]for y in a]for x in a]);e=abs(np.sum(B**2)-2*n*n*d);ck('bracket_tensor_normalization',e<1e-8,e);e=abs(np.sum(S**2)-2*d*(n*n-4));ck('Jordan_tensor_normalization',e<1e-8,e)
 for k,t in [('B',B),('S',S)]:
  u=t/np.linalg.norm(t);r=u.reshape(d,-1)@u.reshape(d,-1).T;err=fn(r-np.eye(d)/d);ck('flat_one_leg_'+k,err<1e-10,err)
 for _ in range(8):
  U=unit(n);V=unit(n);R=lambda u:np.array([[np.trace(x@u@y@adj(u)).real/n for y in a]for x in a]);A=R(U);D=R(V);x=abs(np.trace(adj(U)@V)/n);goal=2*n*n/d*(1-x*x);e=abs(fn(A-D)**2/d-goal);ck('adjoint_projective_identity',e<1e-10,e);ck('projective_bound',2*(1-x)<=goal+1e-12)
  T=rng.normal(size=(d,d));T/=fn(T)/np.sqrt(d);L=orth(d);M=orth(d);X=L@T@M.T;c=lambda Q:(lambda s,v,w:(s*np.minimum(v,2))@w)(*np.linalg.svd(Q,full_matrices=False));e=fn(c(X)-c(T))**2;ck('odd_dilation_clipping_nonexpansive',e<=fn(X-T)**2+1e-10,max(0.,e-fn(X-T)**2))
 # Choi round numerical controls for HS-isometric unital real maps.
 for scale in (0.,.001,.01,.03,.1,.4,1.):
  for _ in range(4):
   X=rng.normal(size=(d,d));O=expm(scale*(X-X.T)/np.sqrt(d));Lmat=np.eye(n*n);Lmat[1:,1:]=O
   T=np.array([x.reshape(-1)/np.sqrt(n)for x in bs]).T;Q=T@Lmat@adj(T)
   def L(M):return (Q@M.reshape(-1)).reshape(n,n)
   U=np.eye(n*n).reshape(n*n,n,n);D=0.
   for x in U:
    for y in U:D+=fn(L(x@y)-L(x)@L(y))**2/n**3
   Choi=np.block([[L(U[i*n+j])/n for j in range(n)]for i in range(n)])
   ck('Choi_hermitian_trace_norm',fn(Choi-adj(Choi))<1e-11 and abs(np.trace(Choi)-1)<1e-11 and abs(fn(Choi)**2-1)<1e-11)
   e=fn(Choi@Choi-Choi)**2;ck('Choi_idempotence_defect_bound',e<=D+1e-11,max(0.,e-D))
   if D<1/64:
    ev,W=np.linalg.eigh(Choi);v=W[:,-1];ck('unique_large_eigenvalue',np.sum(ev>.5)==1 and ev[-1]>.75)
    err=fn(Choi-v[:,None]@v.conj()[None,:])**2;ck('rank_one_rounding',err<=8*D+1e-11,max(0.,err-8*D))
    V=(v.reshape(n,n).T)*np.sqrt(n);u,s,w=np.linalg.svd(V);Wop=u@w;CP=np.kron(V,np.conj(V));AW=np.kron(Wop,np.conj(Wop));r=fn(Q-CP)**2/n**2;e=abs(r-err);ck('exact_realignment_normalization',e<1e-9,e);ck('polar_op_rounding',fn(Q-AW)**2/n**2<=32*D+1e-10,max(0.,fn(Q-AW)**2/n**2-32*D))
print(json.dumps({'scope':'finite tensor normalization, dilation clipping, Choi realignment and polar only; no native same-fibre gap','checks':C,'total':sum(C.values()),'maximum_absolute_residual':E},sort_keys=True,indent=2))
