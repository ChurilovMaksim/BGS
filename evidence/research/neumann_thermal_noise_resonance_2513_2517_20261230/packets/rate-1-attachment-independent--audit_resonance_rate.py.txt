#!/usr/bin/env python3
"""Independent finite tests for quantitative proof; no author code or data."""
import json,itertools,math
from collections import Counter
import numpy as np
from scipy.linalg import expm
G=np.random.default_rng(550314); C=Counter(); maxima={}
def check(y,key):
 if not y: raise AssertionError(key)
 C[key]+=1
def invlog(Y):
 a,V=np.linalg.eigh((Y+Y.conj().T)/2); return (V*np.log(a))@V.conj().T
for n in [3,5,8,11]:
 for rep in range(10):
  uu=lambda:np.linalg.qr(G.normal(size=(n,n))+1j*G.normal(size=(n,n)))[0]
  P=uu();Q=uu();A=(P*G.uniform(0,.35,n))@P.conj().T;P=uu();B=(P*G.uniform(0,.35,n))@P.conj().T;D=expm(-A);T=D@Q;z=np.linalg.eigvals(T);s=-np.log(abs(z))
  lhs=np.linalg.norm(expm(-A)@expm(-B)-expm(-A-B));rhs=np.linalg.norm(A@B-B@A)/2;check(lhs<=rhs+1e-14,'positive_Duhamel_half_commutator');check(lhs>1e-6,'noncommutation_not_dropped')
  for m in [2,3,7,10]:
   qm=[np.linalg.matrix_power(Q,j) for j in range(1,m+1)]; As=[x.conj().T@A@x for x in qm];S=sum(As);Tm=np.linalg.matrix_power(T,m);W=qm[-1].conj().T@Tm;exact=np.eye(n,dtype=complex)
   for X in As:exact=expm(-X)@exact
   check(np.linalg.norm(W-exact)<1e-12,'actual_product_order');check(np.linalg.norm(W-exact.conj().T)>1e-7,'reverse_order_fails');comm=sum(np.linalg.norm(x@y-y@x) for i,x in enumerate(As) for y in As[i+1:])/2
   check(np.linalg.norm(W-expm(-S))<=comm+1e-12,'multiword_positive_semigroup');logW=invlog(W.conj().T@W)/2;check(np.linalg.norm(logW+S)<=np.exp(2*m*.35)*comm+1e-10,'integral_log_HS');check((m*s)@(m*s)<=np.linalg.norm(logW)**2+1e-10,'actual_nonnormal_exterior_maj')
# Discrete genuine near-return geometry: automorphism on a prime torus, all (A^k-I) nonsingular examples.
A=np.array([[2,1],[1,1]],dtype='int64');p=127;Z=np.array(list(itertools.product(range(p),repeat=2))); I=np.eye(2,dtype='int64')
for k in range(1,8):
 D=np.linalg.matrix_power(A,k)-I
 if int(round(np.linalg.det(D)))%p==0: continue
 q=(Z@D.T+p//2)%p-p//2;cen=(Z+p//2)%p-p//2
 for rad in [2,5,9,16,24]:
  check(np.sum((q*q).sum(1)<=rad**2)==np.sum((cen*cen).sum(1)<=rad**2),'torus_near_return_disk_exact')
# Nonlinear area-preserving sheared cat heat kernel: inverse-Fourier Gaussian, compare to true Taylor-frozen multiplier at fixed normalized displacement.
x=G.uniform(.1,.9,size=(1000,2));v=G.normal(size=(1000,2))*.3
def g(x):return np.stack([x[:,0]+.13*np.sin(2*np.pi*x[:,1])/(2*np.pi),x[:,1]],1)@A.T
def Dgv(x,v):return np.stack([v[:,0]+.13*np.cos(2*np.pi*x[:,1])*v[:,1],v[:,1]],1)@A.T
dv=Dgv(x,v);base=np.exp(-np.pi*(dv*dv).sum(1));errs=[]
for R in [8,16,32,64]:
 d=R*(g(x)-g(x-v/R));actual=np.exp(-np.pi*(d*d).sum(1));e=np.max(abs(actual-base));errs.append(e);check(e<=np.sqrt(2*np.pi/np.e)*np.linalg.norm(A[:,0])*np.pi*.13*np.max(v[:,1]**2)/R + 1e-12,'true_nonlinear_Taylor_frozen_kernel');check(e>1e-6/R,'nonlinear_need_freeze_error')
maxima['kernel_errors_R8_16_32_64']=errs
# Constant inverse branch can be close, positive isotropic angular convolution bound is not available signed before shift.
print(json.dumps({'counts':dict(C),'sample_errors':maxima,'scope':'finite nonlinear Taylor, bare return and nonnormal matrix algebra; not a native asymptotic estimate'},indent=2))
